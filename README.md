# Studio vidéo pour Claude Code

Transforme Claude Code en monteur vidéo personnel, à ton image de marque. Tu lui donnes une vidéo brute, il te sort un Reel / TikTok / Short prêt à publier : silences et « euh » coupés, format 9:16, sous-titres style Alex Hormozi dans tes couleurs, logo, appel à l'action, musique, description et versions dans d'autres langues.

En plus du montage : des scripts qui accrochent (YAP Triangle et Hook-Corps-CTA), la fabrique de pubs en lot à la Hormozi (150 à 750 pubs par tournage) et des VSL (vidéos de vente).

---

## Commence ici
Copie ce message et colle-le dans Claude ou ChatGPT :
```
Configure mon studio vidéo et pose-moi les questions tout de suite : https://github.com/p2kybwv2pz-ctrl/studio-video-claude
```
Il te pose des questions sur ta marque, tes coupes, tes silences, ton B-roll et ta musique, pour que tes vidéos te ressemblent. Tu peux répondre « choisis pour moi » n'importe quand.

## Plus long au début, rapide après
Les premières vidéos prennent plus de temps, et c'est normal : Claude apprend ton style. Il te pose des questions et te montre ses choix. Chaque réponse et chaque correction devient une règle qu'il garde.

| Niveau | Ce qui se passe | Tu passes au suivant quand |
|---|---|---|
| **1. Apprentissage** | Il te montre ses coupes et ses images avant d'exporter | 3 vidéos faites, et 2 corrections ou moins sur la dernière |
| **2. Rodage** | Il te montre un seul résumé en 5 lignes | 2 vidéos de suite avec 0 ou 1 correction |
| **3. Autopilote** | Tu donnes ta vidéo brute, il te rend la vidéo montée | |

Ce qui disparaît, c'est les questions et les allers-retours. Le temps de calcul, lui, dépend de ton ordi et de la longueur de ta vidéo.

## Pour l'assistant (Claude, ChatGPT ou autre)
La personne qui t'a donné ce lien veut configurer son studio vidéo. Ce qu'elle attend de toi, c'est les questions, pas un résumé de la page.

**Ta première réponse** contient, dans cet ordre :
1. L'accueil, en 3 phrases maximum : tu vas lui poser des questions pour que ses vidéos lui ressemblent ; les premières vidéos seront plus longues à faire parce que tu apprends son style ; ensuite ça va de plus en plus vite.
2. Le choix : complet (9 blocs, suggéré) ou express (blocs 1, 3, 5 et 6).
3. Les questions du bloc 1 :
   1. Ton nom ou ta marque, et ton @ sur les réseaux ?
   2. Tu parles de quoi, et à qui ?
   3. Logo et couleurs : (a) je te les donne (b) j'ai un logo, trouve mes couleurs dedans (c) propose-moi 3 palettes
   4. Ton ton : (a) énergique (b) calme (c) drôle (d) expert (e) motivant

**Ensuite**, un bloc à la fois. Les questions exactes, les choix et le format du kit sont dans [QUESTIONNAIRE.md](https://github.com/p2kybwv2pz-ctrl/studio-video-claude/blob/main/skills/demarrage/QUESTIONNAIRE.md) ([version texte](https://raw.githubusercontent.com/p2kybwv2pz-ctrl/studio-video-claude/main/skills/demarrage/QUESTIONNAIRE.md)). Si tu ne peux pas l'ouvrir, pose tes questions à partir de ce tableau :

| Bloc | Ce qu'on lui demande |
|---|---|
| 1. Sa marque | Nom, sujet, cible, logo, couleurs, ton |
| 2. Ses vidéos | Plateformes, façon de filmer, longueur, langues, montages qu'elle aime |
| 3. Coupes et silences | Rythme (serré 0,35 s, très serré 0,25 s, naturel 0,6 s, posé 0,9 s), « euh », tics de langage, reprises, zooms, transitions |
| 4. Sous-titres | Style (Hormozi, minimal, énergique, aucun), police, position, mots en couleur, titre au début |
| 5. B-roll | Quantité, d'où viennent les images, plein écran ou écran divisé, à montrer, à éviter, animations |
| 6. Musique | Oui ou non, volume, ambiance, genre, artistes qu'elle aime, paroles, piste fixe ou en rotation, version sans musique pour les sons tendance, où la trouver |
| 7. Voix et effets | Nettoyage de la voix, effets sonores |
| 8. Début, fin, publication | Logo, appel à l'action, contact, mots interdits, description |
| 9. Façon de travailler | Ce qu'elle veut approuver, une vidéo en exemple |

**Après les questions :**
- **Dans un chat** (app Claude, ChatGPT) : donne-lui sa fiche studio, un fichier `kit.json` au format du questionnaire, à télécharger ou à copier. Puis guide-la dans l'installation plus bas. Le montage se fait dans Claude Code ; les questions déjà répondues ne reviennent pas.
- **Dans Claude Code**, avec accès à son ordinateur : propose d'installer le plugin (commandes plus bas) et continue avec le skill `demarrage`.

---

## Ce qu'il te faut
- Un **ordinateur** (Mac ou Windows). Pas un cell.
- Un abonnement **Claude payant** qui inclut Claude Code (Pro ou Max).
- **Claude Code** installé : voir la [documentation officielle](https://docs.claude.com/en/docs/claude-code/overview). Tu peux l'utiliser dans l'app Claude pour ordinateur ou dans le Terminal.

## Installation
1. Crée un dossier vide **« Montage vidéo »** sur ton ordi. Si tu as déjà répondu aux questions dans Claude ou ChatGPT, mets ton fichier `kit.json` dedans.
2. Ouvre Claude Code dans ce dossier.
3. Tape ces deux commandes, une à la fois :
   ```
   /plugin marketplace add p2kybwv2pz-ctrl/studio-video-claude
   /plugin install studio-video@studio-video-claude
   ```
4. Redémarre Claude Code si on te le demande, puis tape :
   ```
   /demarrage
   ```
   Claude te pose les questions qui restent, installe les outils (ffmpeg, transcription), te montre tes polices et tes sous-titres en images, puis monte une première vidéo avec toi.

> Selon ta version de Claude Code, les raccourcis peuvent s'appeler `/demarrage` ou `/studio-video:demarrage`. Les deux marchent pareil.

## Les raccourcis
| Raccourci | Ce que ça fait |
|---|---|
| `/demarrage` | Configure ton studio |
| `/demarrage silences` | Change un seul réglage (marque, coupes, b-roll, sous-titres, musique…) |
| `/monte` | Monte la dernière vidéo de `01-Rushs` |
| `/lot` | Monte toutes les vidéos de `01-Rushs` d'un coup |
| `/langue anglais` | Refait seulement les sous-titres dans une autre langue |
| `/description` | Description + hashtags de la dernière vidéo |
| `/hook sujet` | 10 hooks pour ta prochaine vidéo |
| `/script sujet` | Un script complet (YAP ou Hook-Corps-CTA) |
| `/pubs offre` | La fabrique de pubs en lot (50 hooks × corps × CTA) |
| `/vsl offre` | Un VSL complet, de l'entrevue au montage |

Tu peux aussi juste lui parler normalement : « Monte la vidéo que je viens de mettre, rythme plus rapide, pas de musique. »

## Ton dossier après la configuration
```
Montage vidéo/
├── 01-Rushs/        ← tes vidéos brutes
├── 02-Marque/       ← ton logo, tes réglages (kit.json) et ce que Claude a appris
├── 03-Musique/      ← musique libre de droits
├── 04-Exports/      ← vidéos finales, prêtes à publier
├── 05-Scripts/      ← scripts, hooks, résultats de tes vidéos
├── 06-Travail/      ← fichiers temporaires
├── 07-B-roll/       ← tes clips et photos à mettre par-dessus ta voix
├── CLAUDE.md        ← la mémoire de ton projet
└── MODE-D-EMPLOI.md
```

Dans `02-Marque/`, `REGLES-MONTAGE.md` garde tes règles, `RECETTE.md` les commandes qui ont marché et `ENTRAINEMENT.md` ton niveau. Les mises à jour du plugin n'y touchent jamais.

## Les skills inclus
- **demarrage** : le questionnaire en 9 blocs, puis la configuration guidée.
- **montage-video** : le montage de A à Z, avec un script Python testé (silences et hésitations à ton rythme, recadrage 9:16, B-roll plein écran ou écran divisé, zooms, musique qui baisse quand tu parles, sous-titres karaoké à tes couleurs).
- **script-video** : 2 structures à tester (YAP Triangle de @iamaayushswamy, Hook / Corps en 3 étapes / CTA), les 7 hooks, les 3 règles d'un bon hook et la checklist.
- **pubs-en-lot** : 50 hooks sur les 5 niveaux de conscience × 3-5 corps × 1-3 CTA, tournage en une session, assemblage automatique, lancement par vagues.
- **vsl-hormozi** : la vidéo de vente en 12 sections (appel à la cible, douleur, déclic, plan, offre, preuves, FAQ, objections, prix, garantie, prochaine étape).

## Aller plus loin
Quand la base roule, demande à Claude d'ajouter des animations (Remotion ou [HyperFrames](https://github.com/heygen-com/hyperframes)) ou des effets sonores. Ce que tu valides va dans tes règles.

## Mettre à jour
```
/plugin marketplace update studio-video-claude
/plugin update studio-video@studio-video-claude
```
Déjà installé avant la version 1.1 ? Après la mise à jour, tape `/demarrage` : Claude te pose seulement les nouvelles questions (coupes, B-roll, musique).

---

Fait par Nicolas Aubin. Inspiré des méthodes d'Alex Hormozi et de la technique YAP de @iamaayushswamy. Ce projet n'est affilié à aucun des deux.
