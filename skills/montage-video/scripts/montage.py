#!/usr/bin/env python3
"""Outils de montage pour le skill montage-video.

Sous-commandes :
  segments  Trouve les passages à garder (coupe silences et blancs) à partir des mots horodatés.
  couper    Coupe la vidéo selon les segments, avec option de recadrage vertical 9:16.
  remap     Recale les mots horodatés sur la vidéo coupée.
  habiller  Ajoute le B-roll et les zooms à partir d'un plan (plan.json).
  son       Nettoie la voix et mixe la musique dessous (la musique baisse quand la personne parle).
  ass       Génère les sous-titres style « Hormozi » (.ass) à partir des mots et du kit de marque.

Entrée « mots » acceptée :
  - JSON de Whisper (openai-whisper ou faster-whisper) avec segments[].words[] (word/start/end)
  - ou une liste [{"mot"|"word": "...", "debut"|"start": s, "fin"|"end": s}, ...]
  - "retirer": true sur un mot = il est coupé de la vidéo (reprise ratée, tic de langage)

Avec --kit 02-Marque/kit.json, les réglages choisis au questionnaire (section « montage »)
s'appliquent. Une option donnée dans la commande passe avant le kit.

Aucune dépendance en dehors de Python 3 et ffmpeg.
"""
import argparse
import json
import os
import re
import subprocess
import sys


# ---------- Lecture des mots ----------

def lire_mots(chemin):
    with open(chemin, encoding="utf-8") as f:
        data = json.load(f)
    brut = []
    if isinstance(data, dict) and "segments" in data:
        for seg in data["segments"]:
            brut.extend(seg.get("words") or [])
    elif isinstance(data, dict) and "words" in data:
        brut = data["words"]
    elif isinstance(data, list):
        brut = data
    mots = []
    for m in brut:
        texte = (m.get("mot") or m.get("word") or m.get("text") or "").strip()
        debut = m.get("debut", m.get("start"))
        fin = m.get("fin", m.get("end"))
        if texte and debut is not None and fin is not None and fin >= debut:
            mots.append({"mot": texte, "debut": float(debut), "fin": float(fin),
                         "retirer": bool(m.get("retirer", False))})
    mots.sort(key=lambda m: m["debut"])
    return mots


HESITATIONS = {"euh", "heu", "hum", "hmm", "um", "uh", "uhm", "ben", "eh"}


def est_hesitation(mot):
    return re.sub(r"[^\w]", "", mot.lower()) in HESITATIONS


def mots_gardes(mots, garder_hesitations=False):
    """Retire les hésitations et les mots marqués « retirer ».

    Chaque mot gardé reçoit coupe_avant = (début, fin) du passage retiré juste avant lui,
    pour que ce passage soit coupé même quand il est plus court que le silence max.
    """
    gardes, retire = [], None
    for m in mots:
        if m["retirer"] or (not garder_hesitations and est_hesitation(m["mot"])):
            retire = (retire[0] if retire else m["debut"], m["fin"])
            continue
        gardes.append({**m, "coupe_avant": retire})
        retire = None
    return gardes


def lire_kit(chemin):
    if not chemin:
        return {}
    with open(chemin, encoding="utf-8") as f:
        return json.load(f)


def reglage(valeur, section, cle, defaut):
    """Option de la commande, sinon réglage du kit, sinon valeur par défaut."""
    if valeur is not None:
        return valeur
    return section[cle] if section.get(cle) is not None else defaut


def garder_les_hesitations(a):
    section = lire_kit(a.kit).get("montage", {})
    return a.garder_hesitations or not section.get("couper_hesitations", True)


def ecrire_json(obj, chemin):
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)


# ---------- segments ----------

def cmd_segments(a):
    section = lire_kit(a.kit).get("montage", {})
    silence = float(reglage(a.silence, section, "silence_max", 0.45))
    marge = float(reglage(a.marge, section, "marge", 0.08))
    mots = mots_gardes(lire_mots(a.mots), garder_les_hesitations(a))
    if not mots:
        sys.exit("Aucun mot trouvé dans le fichier de transcription.")
    segments = []
    debut = max(0.0, mots[0]["debut"] - marge)
    if mots[0]["coupe_avant"]:
        debut = min(max(debut, mots[0]["coupe_avant"][1]), mots[0]["debut"])
    for prec, m in zip(mots, mots[1:]):
        retire = m["coupe_avant"]
        if not retire and m["debut"] - prec["fin"] <= silence:
            continue
        fin_seg, debut_seg = prec["fin"] + marge, m["debut"] - marge
        if retire:  # la marge ne doit pas laisser entendre le mot retiré
            fin_seg = max(prec["fin"], min(fin_seg, retire[0]))
            debut_seg = min(m["debut"], max(debut_seg, retire[1]))
        segments.append([round(debut, 3), round(fin_seg, 3)])
        debut = max(fin_seg, debut_seg)
    segments.append([round(debut, 3), round(mots[-1]["fin"] + marge, 3)])
    segments = [s for s in segments if s[1] - s[0] >= a.min_segment]
    ecrire_json({"segments": segments}, a.sortie)
    total = sum(s[1] - s[0] for s in segments)
    print(f"{len(segments)} segments gardés, durée finale ≈ {total:.1f} s "
          f"(silence max {silence} s, marge {marge} s) -> {a.sortie}")


# ---------- couper ----------

def cmd_couper(a):
    with open(a.segments, encoding="utf-8") as f:
        segments = json.load(f)["segments"]
    parts, labels = [], []
    for i, (d, f_) in enumerate(segments):
        parts.append(f"[0:v]trim=start={d}:end={f_},setpts=PTS-STARTPTS[v{i}];")
        parts.append(f"[0:a]atrim=start={d}:end={f_},asetpts=PTS-STARTPTS[a{i}];")
        labels.append(f"[v{i}][a{i}]")
    filtre = "".join(parts) + "".join(labels) + f"concat=n={len(segments)}:v=1:a=1[vc][ac]"
    if a.vertical:
        # Recadre au centre en 9:16 puis met à l'échelle 1080x1920.
        filtre += ";[vc]crop='min(iw,ih*9/16)':'min(ih,iw*16/9)',scale=1080:1920,setsar=1[vout]"
        vmap = "[vout]"
    else:
        vmap = "[vc]"
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-stats", "-y", "-i", a.video, "-filter_complex", filtre,
           "-map", vmap, "-map", "[ac]",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", str(a.crf), "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", a.sortie]
    subprocess.run(cmd, check=True)
    print(f"Vidéo coupée -> {a.sortie}")


# ---------- remap ----------

def cmd_remap(a):
    mots = mots_gardes(lire_mots(a.mots), garder_les_hesitations(a))
    with open(a.segments, encoding="utf-8") as f:
        segments = json.load(f)["segments"]
    sortie, decalage = [], 0.0
    for d, f_ in segments:
        for m in mots:
            if m["debut"] >= d - 1e-3 and m["fin"] <= f_ + 1e-3:
                sortie.append({"mot": m["mot"],
                               "debut": round(m["debut"] - d + decalage, 3),
                               "fin": round(m["fin"] - d + decalage, 3)})
        decalage += f_ - d
    ecrire_json(sortie, a.sortie)
    print(f"{len(sortie)} mots recalés -> {a.sortie}")


# ---------- habiller (B-roll et zooms) ----------

IMAGES = {".jpg", ".jpeg", ".png", ".webp"}


def duree_video(chemin):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", chemin], capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def verifier_plan(plan, duree):
    """Refuse un plan impossible plutôt que de sortir une vidéo ratée."""
    erreurs = []
    for nom in ("broll", "zooms"):
        fin_prec = 0.0
        for i, e in enumerate(sorted(plan.get(nom, []), key=lambda e: e["debut"]), 1):
            if not 0 <= e["debut"] < e["fin"]:
                erreurs.append(f"{nom} {i} : début {e['debut']} et fin {e['fin']} invalides")
            if e["fin"] > duree + 0.05:
                erreurs.append(f"{nom} {i} : finit à {e['fin']} s, la vidéo dure {duree:.1f} s")
            if e["debut"] < fin_prec - 1e-3:
                erreurs.append(f"{nom} {i} : chevauche le précédent")
            fin_prec = e["fin"]
            if nom == "broll" and not os.path.isfile(e["fichier"]):
                erreurs.append(f"broll {i} : fichier introuvable ({e['fichier']})")
            if nom == "broll" and e.get("affichage", "plein_ecran") not in ("plein_ecran", "ecran_divise"):
                erreurs.append(f"broll {i} : affichage « {e['affichage']} » inconnu")
    if erreurs:
        sys.exit("Plan à corriger :\n- " + "\n- ".join(erreurs))


def cmd_habiller(a):
    with open(a.plan, encoding="utf-8") as f:
        plan = json.load(f)
    duree = duree_video(a.video)
    verifier_plan(plan, duree)
    entrees = ["-i", a.video]
    filtre = ["[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1[v0]"]
    n = 0
    for z in plan.get("zooms", []):
        e = float(z.get("echelle", 1.08))
        # Punch-in : recadre autour du visage (40 % de la hauteur) pendant la phrase forte.
        filtre.append(f"[v{n}]split[b{n}][z{n}]")
        filtre.append(f"[z{n}]crop=iw/{e}:ih/{e}:(iw-ow)/2:(ih-oh)*0.4,scale=1080:1920,setsar=1[zz{n}]")
        filtre.append(f"[b{n}][zz{n}]overlay=enable='between(t,{z['debut']},{z['fin']})'[v{n + 1}]")
        n += 1
    total = 0.0
    for i, b in enumerate(plan.get("broll", []), 1):
        d = b["fin"] - b["debut"]
        total += d
        if os.path.splitext(b["fichier"])[1].lower() in IMAGES:
            entrees += ["-loop", "1", "-t", f"{d:.3f}", "-i", b["fichier"]]
        else:
            entrees += ["-ss", str(b.get("depart", 0)), "-t", f"{d:.3f}", "-i", b["fichier"]]
        divise = b.get("affichage", "plein_ecran") == "ecran_divise"
        h = 960 if divise else 1920
        quand = f"enable='between(t,{b['debut']},{b['fin']})'"
        # Un clip trop court reste figé sur sa dernière image au lieu de laisser un trou.
        filtre.append(f"[{i}:v]scale=1080:{h}:force_original_aspect_ratio=increase,crop=1080:{h},setsar=1,"
                      f"tpad=stop_mode=clone:stop_duration={d:.3f},trim=duration={d:.3f},"
                      f"setpts=PTS-STARTPTS+{b['debut']}/TB[r{i}]")
        source = f"[v{n}]"
        if divise:  # la personne descend dans la moitié du bas, le B-roll prend le haut
            filtre.append(f"[v{n}]split[p{n}][q{n}]")
            filtre.append(f"[q{n}]crop=1080:960:0:(ih-oh)*{float(b.get('cadre_y', 0.25))}[bas{n}]")
            filtre.append(f"[p{n}][bas{n}]overlay=0:960:{quand}[d{n}]")
            source = f"[d{n}]"
        filtre.append(f"{source}[r{i}]overlay=0:0:eof_action=pass:{quand}[v{n + 1}]")
        n += 1
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-stats", "-y", *entrees,
           "-filter_complex", ";".join(filtre), "-map", f"[v{n}]", "-map", "0:a?",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", str(a.crf), "-pix_fmt", "yuv420p",
           "-c:a", "copy", "-t", f"{duree:.3f}", "-movflags", "+faststart", a.sortie]
    subprocess.run(cmd, check=True)
    print(f"{len(plan.get('broll', []))} B-roll ({100 * total / duree:.0f} % de la vidéo) et "
          f"{len(plan.get('zooms', []))} zooms -> {a.sortie}")


# ---------- son (voix et musique) ----------

def cmd_son(a):
    kit = lire_kit(a.kit)
    reglages = kit.get("musique", {})
    duree = duree_video(a.video)
    voix = "highpass=f=80,afftdn=nf=-25," if kit.get("son", {}).get("nettoyer_voix", True) else ""
    voix += "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000"
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-stats", "-y", "-i", a.video]
    if a.musique and reglages.get("active", True):
        volume = float(reglage(a.volume, reglages, "volume", 0.08))
        fondu = min(1.5, duree / 4)
        # La piste tourne en boucle si elle est plus courte que la vidéo.
        cmd += ["-stream_loop", "-1", "-ss", str(a.depart), "-i", a.musique]
        filtre = (
            f"[0:a]{voix},asplit[voix][cle];"
            # Même volume de départ pour toutes les pistes, puis le niveau choisi dans le kit.
            # Le compresseur ramène la musique à ce niveau quand la personne parle (environ 8 dB de moins).
            f"[1:a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,atrim=duration={duree:.3f},"
            f"volume={volume * 2.5:.4f}[m];"
            f"[m][cle]sidechaincompress=threshold=0.05:ratio=3:attack=20:release=400,"
            f"afade=t=in:d=0.5,afade=t=out:st={duree - fondu:.3f}:d={fondu:.3f}[mus];"
            f"[voix][mus]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89:level=false[a]")
        fait = f"voix et musique (volume {volume})"
    else:
        filtre, fait = f"[0:a]{voix}[a]", "voix seulement, sans musique"
    cmd += ["-filter_complex", filtre, "-map", "0:v", "-map", "[a]", "-c:v", "copy",
            "-c:a", "aac", "-b:a", "192k", "-t", f"{duree:.3f}", "-movflags", "+faststart", a.sortie]
    subprocess.run(cmd, check=True)
    print(f"{fait} -> {a.sortie}")


# ---------- ass ----------

def hex_vers_ass(hex_couleur):
    h = hex_couleur.lstrip("#")
    if len(h) != 6:
        raise ValueError(f"Couleur invalide : {hex_couleur} (format attendu #RRGGBB)")
    r, g, b = h[0:2], h[2:4], h[4:6]
    return f"&H00{b}{g}{r}".upper()


def temps_ass(t):
    t = max(0.0, t)
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def nettoyer(mot):
    return mot.replace("{", "").replace("}", "").replace("\\", "")


def cmd_ass(a):
    mots = lire_mots(a.mots)
    kit = lire_kit(a.kit)
    st = kit.get("sous_titres", {})
    police = st.get("police", kit.get("police_titres", "Montserrat ExtraBold"))
    taille = int(st.get("taille", 80))
    couleur = hex_vers_ass(st.get("couleur_texte", "#FFFFFF"))
    accent = hex_vers_ass(st.get("couleur_accent", kit.get("couleurs", {}).get("accent", "#FFD400")))
    contour = hex_vers_ass(st.get("couleur_contour", "#000000"))
    epaisseur = st.get("epaisseur_contour", 6)
    max_mots = int(st.get("mots_max", 3))
    majuscules = bool(st.get("majuscules", True))
    hauteur = float(st.get("position_hauteur", 0.62))  # 0 = haut, 1 = bas
    pop = bool(st.get("animation_pop", True))
    mots_cles = {m.lower() for m in st.get("mots_cles", [])}

    marge_v = int(1920 * (1 - hauteur))
    entete = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Defaut,{police},{taille},{couleur},{accent},{contour},&H80000000,-1,0,0,0,100,100,0,0,1,{epaisseur},2,2,90,90,{marge_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    # Groupes de 1 à max_mots mots ; coupe aussi après une ponctuation forte ou une pause.
    groupes, courant = [], []
    for i, m in enumerate(mots):
        courant.append(m)
        pause = i + 1 < len(mots) and mots[i + 1]["debut"] - m["fin"] > 0.3
        ponctuation = re.search(r"[.!?,;:]$", m["mot"]) is not None
        if len(courant) >= max_mots or pause or ponctuation:
            groupes.append(courant)
            courant = []
    if courant:
        groupes.append(courant)

    # En écran divisé, les sous-titres vont sur la ligne du milieu pour ne pas cacher le visage.
    divises = []
    if a.plan:
        with open(a.plan, encoding="utf-8") as f:
            divises = [(b["debut"], b["fin"]) for b in json.load(f).get("broll", [])
                       if b.get("affichage") == "ecran_divise"]

    lignes = []
    for gi, g in enumerate(groupes):
        milieu = any(d < g[-1]["fin"] and g[0]["debut"] < f_ for d, f_ in divises)
        position = "{\\an5\\pos(540,960)}" if milieu else ""
        fin_groupe = g[-1]["fin"]
        if gi + 1 < len(groupes):
            fin_groupe = min(max(fin_groupe, groupes[gi + 1][0]["debut"]), fin_groupe + 0.4)
        # Une ligne par mot prononcé : le mot en cours est en couleur d'accent (effet karaoké).
        for wi, m in enumerate(g):
            debut = m["debut"]
            fin = g[wi + 1]["debut"] if wi + 1 < len(g) else fin_groupe
            morceaux = []
            for wj, autre in enumerate(g):
                t = nettoyer(autre["mot"])
                t = t.upper() if majuscules else t
                cle = re.sub(r"[^\w]", "", autre["mot"].lower()) in mots_cles
                if wj == wi or cle:
                    morceaux.append("{\\c" + accent + "}" + t + "{\\c" + couleur + "}")
                else:
                    morceaux.append(t)
            effet = "{\\fscx112\\fscy112\\t(0,90,\\fscx100\\fscy100)}" if (pop and wi == 0) else ""
            lignes.append(f"Dialogue: 0,{temps_ass(debut)},{temps_ass(fin)},Defaut,,0,0,0,,{position}{effet}{' '.join(morceaux)}")

    with open(a.sortie, "w", encoding="utf-8") as f:
        f.write(entete + "\n".join(lignes) + "\n")
    print(f"{len(groupes)} groupes de sous-titres -> {a.sortie}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)

    s = sp.add_parser("segments", help="Trouver les passages à garder")
    s.add_argument("--mots", required=True)
    s.add_argument("--sortie", default="segments.json")
    s.add_argument("--kit", help="02-Marque/kit.json (réglages de la section « montage »)")
    s.add_argument("--silence", type=float, help="Pause (s) au-delà de laquelle on coupe (défaut : kit, sinon 0.45)")
    s.add_argument("--marge", type=float, help="Marge (s) gardée avant/après la parole (défaut : kit, sinon 0.08)")
    s.add_argument("--min-segment", type=float, default=0.1)
    s.add_argument("--garder-hesitations", action="store_true", help="Ne pas couper les euh/hum")
    s.set_defaults(func=cmd_segments)

    c = sp.add_parser("couper", help="Couper la vidéo selon les segments")
    c.add_argument("--video", required=True)
    c.add_argument("--segments", required=True)
    c.add_argument("--sortie", required=True)
    c.add_argument("--vertical", action="store_true", help="Recadrer en 9:16 (1080x1920)")
    c.add_argument("--crf", type=int, default=20)
    c.set_defaults(func=cmd_couper)

    r = sp.add_parser("remap", help="Recaler les mots sur la vidéo coupée")
    r.add_argument("--mots", required=True)
    r.add_argument("--segments", required=True)
    r.add_argument("--sortie", default="mots_coupes.json")
    r.add_argument("--kit", help="Le même kit que pour « segments »")
    r.add_argument("--garder-hesitations", action="store_true")
    r.set_defaults(func=cmd_remap)

    h = sp.add_parser("habiller", help="Ajouter le B-roll et les zooms d'un plan.json")
    h.add_argument("--video", required=True, help="La vidéo coupée, en 9:16")
    h.add_argument("--plan", required=True)
    h.add_argument("--sortie", required=True)
    h.add_argument("--crf", type=int, default=20)
    h.set_defaults(func=cmd_habiller)

    m = sp.add_parser("son", help="Nettoyer la voix et mixer la musique")
    m.add_argument("--video", required=True)
    m.add_argument("--kit", help="02-Marque/kit.json (sections « son » et « musique »)")
    m.add_argument("--musique", help="Piste de 03-Musique (sans cette option : version sans musique)")
    m.add_argument("--depart", type=float, default=0, help="Seconde de la piste où commencer")
    m.add_argument("--volume", type=float, help="Musique sous la voix (défaut : kit, sinon 0.08)")
    m.add_argument("--sortie", required=True)
    m.set_defaults(func=cmd_son)

    q = sp.add_parser("ass", help="Générer les sous-titres .ass")
    q.add_argument("--mots", required=True)
    q.add_argument("--kit", help="02-Marque/kit.json")
    q.add_argument("--plan", help="plan.json de « habiller » (place les sous-titres en écran divisé)")
    q.add_argument("--sortie", default="sous-titres.ass")
    q.set_defaults(func=cmd_ass)

    a = p.parse_args()
    a.func(a)


if __name__ == "__main__":
    main()
