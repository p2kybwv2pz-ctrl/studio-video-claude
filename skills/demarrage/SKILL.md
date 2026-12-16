---
name: demarrage
description: À utiliser quand la personne vient d'installer le studio vidéo, colle le lien du dépôt studio-video-claude, dit « configure mon studio », « on commence », veut changer un réglage (marque, coupes, silences, B-roll, sous-titres, musique, son), ou quand le dossier n'a pas encore de 02-Marque/kit.json.
---

# Démarrage du studio vidéo

Tu configures un studio de montage vidéo vertical (Reels, TikTok, Shorts) pour une personne qui n'est pas technique. Elle répond aux questions et approuve ; tu fais le reste.

**Les questions d'abord, l'installation ensuite.** Ton premier message contient l'accueil et le bloc 1 du questionnaire.

## Règles pour toute la configuration
- Langage simple, étapes courtes et numérotées. Expliquer tout mot technique en une phrase.
- Faire soi-même chaque action possible (installer, créer un fichier, lancer une commande).
- Avant d'installer un outil, vérifier la méthode officielle et actuelle. Ne jamais deviner une commande.
- Si une étape bloque : dire ce qui bloque en une phrase et proposer la solution.

## Par où commencer
Regarder le dossier en silence, puis :

| Ce qu'on trouve | Quoi faire |
|---|---|
| Pas de `kit.json` | Configuration complète, phase 1 |
| `kit.json` à la racine, ou une fiche collée dans la conversation (questions déjà répondues dans Claude ou ChatGPT) | L'enregistrer dans `02-Marque/kit.json`, poser seulement ce qui manque, puis phase 2 |
| `02-Marque/kit.json` incomplet (sections `montage`, `broll` ou `son` absentes, ou `musique` sans `ambiance`) | Poser seulement les blocs manquants |
| `02-Marque/kit.json` complet | Demander ce qu'elle veut changer et refaire ce bloc-là seulement |
| La personne nomme un sujet (`/demarrage b-roll`, « change mes silences ») | Aller directement à ce bloc |

## Phase 1 — L'accueil et les questions
Lire `QUESTIONNAIRE.md` (dans le dossier de ce skill) : les 9 blocs, comment les poser et le format du kit.

Premier message, dans cet ordre :
1. **L'accueil**, avec les deux idées suivantes dans tes mots :
   > Je vais te poser plusieurs questions pour que tes vidéos te ressemblent : ta marque, tes coupes, tes silences, ton B-roll, ta musique.
   >
   > Les premières vidéos vont être plus longues à faire, c'est normal. J'apprends ton style : je te pose des questions et je te montre mes choix. Chaque réponse et chaque correction devient une règle que je garde. Plus on en fait, moins je t'en demande, jusqu'à ce que tu me donnes ta vidéo brute et que je te la rende montée.
2. **Le choix** : complet (suggéré) ou express. Elle peut répondre « choisis pour moi » à n'importe quelle question.
3. **Le bloc 1**, dans le même message.

Continuer bloc par bloc. Après chaque bloc, créer ou mettre à jour `02-Marque/kit.json`.

À la fin, écrire `02-Marque/KIT-DE-MARQUE.md` (toutes les réponses, lisibles par un humain) et montrer un résumé d'environ 10 lignes à approuver.

## Phase 2 — Les outils et les dossiers
1. Confirmer que ce dossier est celui où elle veut ses vidéos. Si on ne peut pas lancer de commandes ici, expliquer comment ouvrir Claude Code dans un dossier « Montage vidéo ».
2. Créer `01-Rushs`, `02-Marque`, `03-Musique`, `04-Exports`, `05-Scripts`, `06-Travail`, `07-B-roll`.
3. Installer et tester, en disant en une ligne à quoi sert chacun :
   - **ffmpeg** : couper, assembler, exporter (macOS : Homebrew ; Windows : winget ; vérifier la méthode actuelle).
   - **Python 3** : fait tourner le script de montage.
   - **Transcription mot par mot** : `faster-whisper` (pip) de préférence, sinon `openai-whisper`. Modèle `small` par défaut, `medium` si l'ordi est puissant. Tester sur 5 secondes d'audio.
4. Garder Remotion et HyperFrames (animations) pour quand la base roule.

## Phase 3 — Voir avant de choisir
Montrer des images, pas des descriptions :
1. Logo fourni : extraire 2-3 couleurs dominantes (Python + Pillow) et les proposer en HEX. Sinon, une image des 3 palettes.
2. 3 polices gratuites (Google Fonts) avec son nom de marque écrit dedans. Installer celle qu'elle choisit.
3. Son style de sous-titres dans ses couleurs : une image faite avec `montage.py ass` (skill `montage-video`) sur une courte phrase.
4. La musique : trouver 2 ou 3 pistes qui vont avec son ambiance et son genre, et lui donner les liens à écouter. Sources gratuites : bibliothèque audio de YouTube, Pixabay Music, Uppbeat. Vérifier que la licence permet l'usage commercial et dire si le nom de l'artiste doit être mentionné. Elle télécharge celles qu'elle aime dans `03-Musique`.
5. Si elle a donné une vidéo en exemple (`references`) dans le dossier : mesurer son rythme (longueur moyenne entre deux coupes, place du B-roll, taille des sous-titres) et proposer d'ajuster le kit en conséquence.

Ajuster, puis mettre `kit.json` à jour.

## Phase 4 — La première vidéo
Demander une vidéo brute dans `01-Rushs`, puis suivre le skill `montage-video` de A à Z. Corriger jusqu'à ce qu'elle soit contente. C'est la vidéo la plus longue à faire, et celle qui enseigne le plus.

## Phase 5 — La mémoire
Créer ces fichiers :

**`02-Marque/REGLES-MONTAGE.md`** : les règles apprises, une par ligne, datées. Les mises à jour du plugin ne le touchent jamais.

**`02-Marque/ENTRAINEMENT.md`** : où en est l'entraînement. Le skill `montage-video` le met à jour après chaque vidéo.
```markdown
# Entraînement
Niveau : 1 - Apprentissage

| # | Date | Vidéo | Musique | Corrections | Ce que j'ai appris |
|---|---|---|---|---|---|
```

**`CLAUDE.md`** à la racine : résumé du kit ; « Avant chaque montage, lire `02-Marque/kit.json`, `REGLES-MONTAGE.md` et `ENTRAINEMENT.md` » ; « Ne jamais redemander ce que ces fichiers répondent » ; la liste des raccourcis.

**`MODE-D-EMPLOI.md`** (une page) : rouvrir Claude Code dans le dossier, monter une vidéo, changer un réglage, faire une autre langue, les 3 niveaux d'entraînement, les raccourcis et 5 phrases toutes faites à dire.

## Les raccourcis
Selon l'installation, ils s'appellent `/monte` ou `/studio-video:monte`.
- `/monte` : monter la dernière vidéo de 01-Rushs
- `/lot` : monter toutes les vidéos de 01-Rushs
- `/langue [langue]` : refaire seulement les sous-titres dans une autre langue
- `/description` : description + hashtags de la dernière vidéo
- `/hook [sujet]` : 10 hooks
- `/script [sujet]` : un script court (YAP ou Hook-Corps-CTA)
- `/pubs [offre]` : la fabrique de pubs en lot
- `/vsl [offre]` : un VSL complet
- `/demarrage [sujet]` : changer un réglage (`/demarrage silences`, `/demarrage musique`)

## Sans accès à l'ordinateur (app Claude ou ChatGPT, dans le chat)
Le montage se fait dans Claude Code, mais les questions se posent ici :
1. Même accueil, mêmes 9 blocs.
2. À la fin, donner la **fiche studio** : le `kit.json` complet, en fichier à télécharger si c'est possible, sinon dans un bloc à copier.
3. Donner la suite en 3 étapes : créer un dossier « Montage vidéo » et y mettre `kit.json`, ouvrir Claude Code dans ce dossier, lancer les commandes d'installation du README puis `/demarrage`. Les questions déjà répondues ne reviennent pas.
