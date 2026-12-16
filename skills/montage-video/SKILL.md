---
name: montage-video
description: Monte une vidéo verticale (Reel, TikTok, Short) de A à Z selon les réglages de la personne : silences, hésitations, B-roll, zooms, musique, 9:16, sous-titres, logo, CTA, export, description, autres langues. À utiliser dès que la personne demande de monter, couper, sous-titrer ou exporter une vidéo.
---

# Montage vidéo

## Avant de commencer
1. Lire dans `02-Marque/` : `kit.json` (les réglages choisis), `REGLES-MONTAGE.md` (les règles apprises), `ENTRAINEMENT.md` (le niveau) et `RECETTE.md` (les commandes qui ont déjà marché). Ordre de priorité : ce que la personne vient de dire, puis `REGLES-MONTAGE.md`, puis `kit.json`, puis ce skill.
2. `kit.json` absent : lancer le skill `demarrage`. Si elle veut sa vidéo tout de suite, monter avec les réglages par défaut et poser les questions après.
3. `kit.json` sans section `montage`, `broll` ou `son`, ou `musique` sans `ambiance` (studio configuré avant la version 1.1) : poser seulement les blocs manquants du questionnaire, une seule fois.
4. Vérifier que `ffmpeg`, `python3` et la transcription répondent. Sinon, les installer selon la méthode officielle.

Le script `scripts/montage.py` est dans le dossier de ce skill. Le lancer avec son chemin complet. `python3 montage.py -h` affiche l'aide.

Tous les fichiers intermédiaires vont dans `06-Travail/<nom-de-la-video>/`. Les exports finaux vont dans `04-Exports/`.

## Les 3 niveaux d'entraînement
Les premières vidéos prennent plus de temps parce qu'on apprend le style de la personne. Ensuite, les questions disparaissent. Le niveau est écrit en haut de `02-Marque/ENTRAINEMENT.md` (absent = niveau 1).

| Niveau | Ce qu'on montre avant d'exporter | On monte au suivant quand |
|---|---|---|
| **1 - Apprentissage** | Selon `validation` du kit. `tout` : les coupes (étape 3), puis le plan d'images (étape 4). `resume` : un résumé en 5 lignes. `rien` : la vidéo finie | 3 vidéos livrées, et 2 corrections ou moins sur la dernière |
| **2 - Rodage** | Un seul résumé en 5 lignes : durée, coupes, images, son, fin | 2 vidéos de suite avec 0 ou 1 correction |
| **3 - Autopilote** | Rien : la vidéo finie, directement | |

- Une « correction » = un changement demandé après avoir vu une version.
- 3 corrections ou plus sur une vidéo au niveau 2 ou 3 : redescendre d'un niveau pour la suivante.
- À tous les niveaux, poser une question seulement si aucun fichier de `02-Marque/` n'y répond (nouveau format, invité, fichier manquant).
- La personne peut changer de niveau quand elle veut : « passe en autopilote », « remontre-moi tout ».
- Changer de niveau : le lui dire en une ligne et l'écrire dans `ENTRAINEMENT.md`.

## Étapes

### 1. Transcrire mot par mot
Avec faster-whisper, en gardant les horodatages de chaque mot, et sauver en JSON (`mots.json`) au format `segments[].words[]` (word, start, end). Langue : `langue_parlee` du kit, sinon la détecter. Exemple Python :
```python
from faster_whisper import WhisperModel
import json
m = WhisperModel("small", compute_type="int8")
segs, info = m.transcribe("VIDEO", word_timestamps=True, vad_filter=True)
out = {"langue": info.language, "segments": [{"words": [{"word": w.word, "start": w.start, "end": w.end} for w in s.words]} for s in segs]}
json.dump(out, open("06-Travail/NOM/mots.json", "w"), ensure_ascii=False)
```
Corriger dans `mots.json` les mots mal transcrits (noms propres, marque, termes du domaine) avant de continuer.

### 2. Trouver les reprises et les tics
Lire la transcription et marquer dans `mots.json` les mots à enlever avec `"retirer": true` (ne pas les supprimer : le script a besoin de savoir où couper).
- **Reprises** (même idée dite deux fois) : selon `montage.reprises`, garder la dernière prise, la meilleure, ou demander.
- **Tics** de `montage.tics_a_couper` : seulement quand la phrase se tient sans le mot (« genre, tu filmes » oui ; « ce genre de vidéo » non).

### 3. Couper silences et hésitations
```
python3 montage.py segments --mots mots.json --kit 02-Marque/kit.json --sortie segments.json
python3 montage.py couper --video RUSH --segments segments.json --sortie coupe.mp4 --vertical
python3 montage.py remap --mots mots.json --segments segments.json --kit 02-Marque/kit.json --sortie mots_coupes.json
```
- Le kit donne le silence max, la marge et quoi faire des « euh ». `--silence 0.5` le remplace pour une seule vidéo.
- `--vertical` recadre au centre. Si la vidéo est déjà en 9:16, l'omettre. Si la personne n'est pas centrée (`montage.cadrage`), ajuster le crop à la main dans ffmpeg. Un écran d'ordi filmé (`montage.tournage` = `ecran`) ne se recadre pas : le poser en pleine largeur sur un fond de la couleur du kit.
- Comparer la durée finale à `montage.duree_cible`. Trop long : proposer les phrases à enlever, sans les enlever soi-même.

### 4. Habiller : B-roll et zooms
Écrire `plan.json` à partir de `mots_coupes.json` (les temps de la vidéo déjà coupée), puis :
```
python3 montage.py habiller --video coupe.mp4 --plan plan.json --sortie habille.mp4
```
```json
{
  "zooms": [{"debut": 2.1, "fin": 4.0, "echelle": 1.08}],
  "broll": [
    {"fichier": "07-B-roll/chantier.mp4", "debut": 5.2, "fin": 7.6, "depart": 3},
    {"fichier": "07-B-roll/prix.png", "debut": 12.0, "fin": 14.5, "affichage": "ecran_divise"}
  ]
}
```
- **Quantité** (`broll.quantite`) : `un_peu` = 1 ou 2 moments clés ; `moyen` = une image aux 8-10 s ; `beaucoup` = une image aux 3-5 s ; `aucun` = liste vide.
- **Où** : sur le mot qui nomme la chose, de 1,5 à 3 s chaque fois. Garder le visage pendant la première seconde et pendant le CTA.
- **Quoi** : regarder une image de chaque clip de `07-B-roll` avant de le choisir. Respecter `a_montrer` et `a_eviter`. Il manque une image : la nommer et proposer une source permise par `broll.sources`. Un clip sans rapport est pire que pas de clip.
- **Zooms** : 1.08 pour `legers`, 1.15 pour `marques`, sur les phrases fortes seulement (2 à 4 par 30 s).
- `depart` = à quelle seconde du clip commencer. `ecran_divise` = B-roll en haut, la personne en bas (`cadre_y` de 0 à 1 ajuste son cadrage).
- Une image générée par IA illustre une idée. Ne jamais la faire passer pour un vrai client, un vrai lieu ou un vrai résultat.

### 5. Le son : voix et musique
```
python3 montage.py son --video habille.mp4 --kit 02-Marque/kit.json --musique 03-Musique/PISTE.mp3 --sortie master.mp4
```
- Le script nettoie la voix, règle le volume, met la musique loin dessous, la remonte quand personne ne parle et fait les fondus. La piste tourne en boucle si elle est trop courte. `--depart 12` commence la piste à 12 s (pour sauter une intro lente).
- **Choisir la piste** selon `musique.ambiance`, `genre`, `inspirations` et `paroles`, parmi celles de `03-Musique`. Selon `musique.rotation` : `rotation` = pas la même que les 2 dernières vidéos (colonne Musique de `ENTRAINEMENT.md`) ; `signature` = toujours la même ; `differente` = une piste jamais utilisée.
- `musique.active` à `false`, ou dossier vide : lancer la commande sans `--musique`, et le dire si elle voulait de la musique.
- `musique.version_sans_musique` à `true` : faire aussi `master-sans-musique.mp4` (même commande sans `--musique`), exporté avec le suffixe `- SANS MUSIQUE`. C'est la version à publier avec un son tendance ajouté dans l'app.
- Seulement des pistes libres de droits ou couvertes par son abonnement. Jamais une chanson commerciale dans le fichier.

`master.mp4` est le master sans sous-titres. Les versions dans d'autres langues partent de lui : on ne refait jamais le montage pour changer de langue.

### 6. Sous-titres
```
python3 montage.py ass --mots mots_coupes.json --kit 02-Marque/kit.json --plan plan.json --sortie sous-titres.ass
```
`--plan` remonte les sous-titres sur la ligne du milieu pendant l'écran divisé. Sauter cette étape si `sous_titres.actifs` est `false`.
Ajouter au besoin dans `kit.json > sous_titres > mots_cles` les mots à toujours mettre en couleur (chiffres clés, nom du produit).

### 7. Assembler l'export final
Un seul passage ffmpeg qui :
- brûle les sous-titres (`ass=sous-titres.ass`, avec `fontsdir` si la police n'est pas installée sur le système) ;
- pose le logo selon `logo_affichage` (`toujours` : petit, en haut, ~12 % de la largeur, opacité 85 % ; `fin` : avec le CTA ; `jamais`) ;
- affiche un titre court dans les 3 premières secondes si `accroche_ecran` est `true` ;
- affiche le bloc CTA par-dessus les 3-4 dernières secondes (texte du kit, `handle` et moyen de contact, couleurs du kit, sans chevaucher les sous-titres) ;
- encode en H.264 `yuv420p`, `-preset veryfast -crf 20`, `-c:a copy` (le son est déjà fait), `+faststart`, 1080x1920.

Nom du fichier : `04-Exports/AAAA-MM-JJ - Titre court - FR.mp4`.

### 8. Vérifier avant de livrer
- Extraire 3 images (début, milieu, CTA) et une image par B-roll, et les regarder : sous-titres lisibles, pas coupés par les bords, pas cachés par l'interface de l'app (garder le texte entre 15 % et 80 % de la hauteur), logo en place.
- `ffprobe` : 1080x1920, durée attendue, piste audio présente.
- Si quelque chose cloche, corriger avant d'annoncer que c'est prêt.

### 9. Livrer
- Le chemin de la vidéo.
- Une description courte au ton humain (pas de formules creuses), 3 à 6 hashtags pertinents, pour les `plateformes` du kit et sans les `mots_interdits`, sauf si `description_auto` est `false`.
- La transcription finale (`04-Exports/... .txt`).
- **L'entraînement, en une ligne** : « Vidéo 2, niveau Apprentissage. Appris : pas de zoom sur les chiffres. Je ne te le redemanderai pas. »
- Une question : « Qu'est-ce que tu veux changer ? »

### 10. Apprendre
C'est cette étape qui rend la prochaine vidéo plus rapide. La faire après chaque vidéo, avant de dire que c'est fini :
1. **`REGLES-MONTAGE.md`** : une ligne datée par correction, écrite comme une instruction (« Silence max 0,35 s », « Jamais de musique sur les vidéos éducatives »). Une correction qui change un réglage du kit va aussi dans `kit.json`.
2. **`RECETTE.md`** : dès que la personne approuve une vidéo, y garder les commandes exactes qui l'ont produite (surtout la longue commande ffmpeg de l'étape 7), avec des noms à remplacer pour les fichiers. La vidéo suivante part de là au lieu de tout rebâtir.
3. **`ENTRAINEMENT.md`** : ajouter la ligne de la vidéo (date, nom, piste de musique, nombre de corrections, ce qu'on a appris) et vérifier si le niveau change.

Si elle demande pourquoi c'est long : les questions et les corrections diminuent à chaque vidéo. Le temps de calcul (transcription, export), lui, dépend de son ordinateur et de la longueur de la vidéo.

## Versions dans une autre langue
1. Traduire `mots_coupes.json` groupe par groupe (garder les mêmes temps de début et de fin par groupe de 2-3 mots ; adapter le sens, pas mot à mot).
2. Régénérer seulement le `.ass` et refaire l'étape 7 à partir de `master.mp4`.
3. Exporter avec le suffixe de langue (`- EN.mp4`, `- ZH.mp4`…). Pour le chinois, le japonais ou le coréen, utiliser une police qui contient ces caractères (ex. Noto Sans CJK).

## Lot
Pour plusieurs vidéos : traiter chaque rush de `01-Rushs` qui n'a pas encore d'export, une après l'autre, avec les mêmes réglages, puis faire un récap (une ligne par vidéo).

## Aller plus loin (quand la base roule)
- Animations quand la personne explique quelque chose de technique (schéma, chiffres, étapes) et que `broll.animations` est `true` : Remotion ou HyperFrames, exportées en clip dans `07-B-roll`, puis placées dans `plan.json` en `ecran_divise`. Seulement quand ça aide vraiment à comprendre.
- Effets sonores (whoosh, pop) sur les transitions si `son.effets` le permet.
