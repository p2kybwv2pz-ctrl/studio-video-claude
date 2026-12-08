#!/usr/bin/env python3
"""Outils de montage pour le skill montage-video.

Sous-commandes :
  segments  Trouve les passages à garder (coupe silences et blancs) à partir des mots horodatés.
  couper    Coupe la vidéo selon les segments, avec option de recadrage vertical 9:16.
  remap     Recale les mots horodatés sur la vidéo coupée.
  ass       Génère les sous-titres style « Hormozi » (.ass) à partir des mots et du kit de marque.

Entrée « mots » acceptée :
  - JSON de Whisper (openai-whisper ou faster-whisper) avec segments[].words[] (word/start/end)
  - ou une liste [{"mot"|"word": "...", "debut"|"start": s, "fin"|"end": s}, ...]

Aucune dépendance en dehors de Python 3 et ffmpeg.
"""
import argparse
import json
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
            mots.append({"mot": texte, "debut": float(debut), "fin": float(fin)})
    mots.sort(key=lambda m: m["debut"])
    return mots


HESITATIONS = {"euh", "heu", "hum", "hmm", "um", "uh", "uhm", "ben", "eh"}


def sans_hesitations(mots, garder=False):
    if garder:
        return mots
    return [m for m in mots if re.sub(r"[^\w]", "", m["mot"].lower()) not in HESITATIONS]


def ecrire_json(obj, chemin):
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)


# ---------- segments ----------

def cmd_segments(a):
    mots = sans_hesitations(lire_mots(a.mots), a.garder_hesitations)
    if not mots:
        sys.exit("Aucun mot trouvé dans le fichier de transcription.")
    segments = []
    debut = max(0.0, mots[0]["debut"] - a.marge)
    fin = mots[0]["fin"] + a.marge
    for m in mots[1:]:
        if m["debut"] - fin > a.silence - 2 * a.marge:
            segments.append([round(debut, 3), round(fin, 3)])
            debut = max(fin, m["debut"] - a.marge)
        fin = m["fin"] + a.marge
    segments.append([round(debut, 3), round(fin, 3)])
    segments = [s for s in segments if s[1] - s[0] >= a.min_segment]
    ecrire_json({"segments": segments}, a.sortie)
    total = sum(s[1] - s[0] for s in segments)
    print(f"{len(segments)} segments gardés, durée finale ≈ {total:.1f} s -> {a.sortie}")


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
    mots = sans_hesitations(lire_mots(a.mots), a.garder_hesitations)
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
    kit = {}
    if a.kit:
        with open(a.kit, encoding="utf-8") as f:
            kit = json.load(f)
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

    lignes = []
    for gi, g in enumerate(groupes):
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
            lignes.append(f"Dialogue: 0,{temps_ass(debut)},{temps_ass(fin)},Defaut,,0,0,0,,{effet}{' '.join(morceaux)}")

    with open(a.sortie, "w", encoding="utf-8") as f:
        f.write(entete + "\n".join(lignes) + "\n")
    print(f"{len(groupes)} groupes de sous-titres -> {a.sortie}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)

    s = sp.add_parser("segments", help="Trouver les passages à garder")
    s.add_argument("--mots", required=True)
    s.add_argument("--sortie", default="segments.json")
    s.add_argument("--silence", type=float, default=0.45, help="Pause (s) au-delà de laquelle on coupe")
    s.add_argument("--marge", type=float, default=0.08, help="Marge (s) gardée avant/après la parole")
    s.add_argument("--min-segment", type=float, default=0.25)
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
    r.add_argument("--garder-hesitations", action="store_true")
    r.set_defaults(func=cmd_remap)

    q = sp.add_parser("ass", help="Générer les sous-titres .ass")
    q.add_argument("--mots", required=True)
    q.add_argument("--kit", help="02-Marque/kit.json")
    q.add_argument("--sortie", default="sous-titres.ass")
    q.set_defaults(func=cmd_ass)

    a = p.parse_args()
    a.func(a)


if __name__ == "__main__":
    main()
