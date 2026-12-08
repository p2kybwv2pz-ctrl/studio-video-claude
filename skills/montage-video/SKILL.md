---
name: montage-video
description: Monte une vidéo verticale (Reel, TikTok, Short) de A à Z aux couleurs de la marque : coupe des silences et des euh, 9:16, sous-titres style Hormozi, logo, CTA, musique, export, description, versions dans d'autres langues. À utiliser dès que la personne demande de monter, couper, sous-titrer ou exporter une vidéo.
---

# Montage vidéo

## Avant de commencer
1. Lire `02-Marque/kit.json`, `02-Marque/KIT-DE-MARQUE.md` et `02-Marque/REGLES-MONTAGE.md` (s'ils existent). Les règles de `REGLES-MONTAGE.md` passent avant celles de ce skill.
2. Si `kit.json` n'existe pas, proposer de lancer le skill `demarrage` d'abord (ou monter avec les réglages par défaut si la personne est pressée).
3. Vérifier que `ffmpeg`, `python3` et la transcription (faster-whisper ou whisper) répondent. Sinon, les installer selon la méthode officielle.

Le script `scripts/montage.py` est dans le dossier de ce skill. Le lancer avec son chemin complet. `python3 montage.py -h` affiche l'aide.

Tous les fichiers intermédiaires vont dans `06-Travail/<nom-de-la-video>/`. Les exports finaux vont dans `04-Exports/`.

## Étapes

### 1. Transcrire mot par mot
Avec faster-whisper, en gardant les horodatages de chaque mot, et sauver en JSON (`mots.json`) au format `segments[].words[]` (word, start, end). Détecter la langue parlée. Exemple Python :
```python
from faster_whisper import WhisperModel
import json
m = WhisperModel("small", compute_type="int8")
segs, info = m.transcribe("VIDEO", word_timestamps=True, vad_filter=True)
out = {"langue": info.language, "segments": [{"words": [{"word": w.word, "start": w.start, "end": w.end} for w in s.words]} for s in segs]}
json.dump(out, open("06-Travail/NOM/mots.json", "w"), ensure_ascii=False)
```
Corriger dans `mots.json` les mots mal transcrits (noms propres, marque, termes du domaine) avant de continuer.

### 2. Trouver les reprises
Lire la transcription. Si la personne a recommencé une phrase (même idée dite deux fois), garder la **dernière** prise et retirer la ou les précédentes de `mots.json` (supprimer ces mots). Montrer en 2-3 lignes ce qui a été retiré.

### 3. Couper silences et hésitations
```
python3 montage.py segments --mots mots.json --sortie segments.json --silence 0.45
python3 montage.py couper --video RUSH --segments segments.json --sortie coupe.mp4 --vertical
python3 montage.py remap --mots mots.json --segments segments.json --sortie mots_coupes.json
```
- `--silence` : 0.35 = rythme très serré (style Hormozi), 0.6 = plus posé. Suivre le ton du kit.
- Les « euh / hum / heu » sont coupés par défaut (`--garder-hesitations` pour les garder).
- `--vertical` recadre au centre. Si la vidéo est déjà en 9:16, l'omettre. Si la personne n'est pas centrée, ajuster le crop à la main dans ffmpeg.

### 4. Sauver un master sans sous-titres
`coupe.mp4` est le master. Les versions dans d'autres langues partent de lui : on ne refait jamais le montage pour changer de langue.

### 5. Sous-titres
```
python3 montage.py ass --mots mots_coupes.json --kit 02-Marque/kit.json --sortie sous-titres.ass
```
Ajouter au besoin dans `kit.json > sous_titres > mots_cles` les mots à toujours mettre en couleur (chiffres clés, nom du produit).

### 6. Assembler l'export final
Un seul passage ffmpeg qui :
- brûle les sous-titres (`ass=sous-titres.ass`, avec `fontsdir` si la police n'est pas installée sur le système) ;
- pose le logo s'il est demandé (petit, en haut, ~12 % de la largeur, opacité 85 %) ;
- ajoute la musique de `03-Musique` sous la voix (volume du kit, ~0.10-0.15) avec `sidechaincompress` ou un volume fixe bas, fondu de sortie sur les 1,5 dernières secondes ;
- ajoute le bloc CTA à la fin (texte du kit + moyen de contact, 3-4 s minimum, couleurs du kit, sans chevaucher les sous-titres) ;
- encode en H.264 `yuv420p`, `-preset veryfast -crf 20`, AAC 192k, `+faststart`, 1080x1920.

Nom du fichier : `04-Exports/AAAA-MM-JJ - Titre court - FR.mp4`.

### 7. Vérifier avant de livrer
- Extraire 3 images (début, milieu, CTA) et les regarder : sous-titres lisibles, pas coupés par les bords, pas cachés par l'interface de l'app (garder le texte entre 15 % et 80 % de la hauteur), logo en place.
- `ffprobe` : 1080x1920, durée attendue, piste audio présente.
- Si quelque chose cloche, corriger avant d'annoncer que c'est prêt.

### 8. Livrer
- Le chemin de la vidéo.
- Une description courte au ton humain (pas de formules creuses), 3 à 6 hashtags pertinents.
- La transcription finale (`04-Exports/... .txt`).
- Une question : « Qu'est-ce que tu veux changer ? »

## Versions dans une autre langue
1. Traduire `mots_coupes.json` groupe par groupe (garder les mêmes temps de début et de fin par groupe de 2-3 mots ; adapter le sens, pas mot à mot).
2. Régénérer seulement le `.ass` et refaire l'étape 6 à partir du master `coupe.mp4`.
3. Exporter avec le suffixe de langue (`- EN.mp4`, `- ZH.mp4`…). Pour le chinois, le japonais ou le coréen, utiliser une police qui contient ces caractères (ex. Noto Sans CJK).

## Lot
Pour plusieurs vidéos : traiter chaque rush de `01-Rushs` qui n'a pas encore d'export, une après l'autre, avec les mêmes réglages, puis faire un récap (une ligne par vidéo).

## Le skill s'améliore à chaque vidéo
Après chaque correction demandée par la personne (rythme, taille du texte, couleur, musique trop forte…), ajouter une ligne datée dans `02-Marque/REGLES-MONTAGE.md` : la règle, écrite comme une instruction (« Silence max 0,35 s », « Jamais de musique sur les vidéos éducatives »). Si un réglage du kit change, mettre `kit.json` à jour aussi. La vidéo suivante applique ces règles sans qu'on ait à les redire.

## Aller plus loin (quand la base roule)
- Animations au-dessus ou en dessous de la personne quand elle explique quelque chose de technique (schéma, chiffres, étapes) : Remotion ou HyperFrames, en écran divisé. Seulement quand ça aide vraiment à comprendre.
- Zooms punch-in sur les phrases fortes (`zoompan` ou crop animé de 100 % à 110 %).
- B-roll par-dessus la voix, effets sonores (whoosh, pop) sur les transitions.
