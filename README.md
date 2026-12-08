# Studio vidéo pour Claude Code

Transforme Claude Code en monteur vidéo personnel, à ton image de marque. Tu lui donnes une vidéo brute, il te sort un Reel / TikTok / Short prêt à publier : silences et « euh » coupés, format 9:16, sous-titres style Alex Hormozi dans tes couleurs, logo, appel à l'action, musique, description et versions dans d'autres langues.

En plus du montage : des scripts qui accrochent (YAP Triangle et Hook-Corps-CTA), la fabrique de pubs en lot à la Hormozi (150 à 750 pubs par tournage) et des VSL (vidéos de vente).

Et il s'améliore à chaque vidéo : chaque correction que tu lui donnes devient une règle qu'il applique la fois suivante.

---

## Ce qu'il te faut
- Un **ordinateur** (Mac ou Windows). Pas un cell.
- Un abonnement **Claude payant** qui inclut Claude Code (Pro ou Max).
- **Claude Code** installé : voir la [documentation officielle](https://docs.claude.com/en/docs/claude-code/overview). Tu peux l'utiliser dans l'app Claude pour ordinateur ou dans le Terminal.

## Installation (2 minutes)
1. Crée un dossier vide **« Montage vidéo »** sur ton ordi.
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
   Claude installe les outils (ffmpeg, transcription), te pose des questions sur ta marque (logo, couleurs, polices, ton, appel à l'action), te fait choisir ton style de sous-titres et monte une première vidéo test avec toi.

> Selon ta version de Claude Code, les raccourcis peuvent s'appeler `/demarrage` ou `/studio-video:demarrage`. Les deux marchent pareil.

## Les raccourcis
| Raccourci | Ce que ça fait |
|---|---|
| `/demarrage` | Configure ton studio (ou modifie ta marque) |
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
├── 02-Marque/       ← logo, kit.json, KIT-DE-MARQUE.md, REGLES-MONTAGE.md
├── 03-Musique/      ← musique libre de droits
├── 04-Exports/      ← vidéos finales, prêtes à publier
├── 05-Scripts/      ← scripts, hooks, résultats de tes vidéos
├── 06-Travail/      ← fichiers temporaires
├── CLAUDE.md        ← la mémoire de ton projet
└── MODE-D-EMPLOI.md
```

`02-Marque/REGLES-MONTAGE.md`, c'est le cerveau qui apprend. Les mises à jour du plugin ne le touchent jamais.

## Les skills inclus
- **demarrage** : configuration guidée, une question à la fois.
- **montage-video** : le montage de A à Z, avec un script Python testé (coupe des silences et des hésitations, recadrage 9:16, sous-titres karaoké style Hormozi aux couleurs du kit).
- **script-video** : 2 structures à tester (YAP Triangle de @iamaayushswamy, Hook / Corps en 3 étapes / CTA), les 7 hooks, les 3 règles d'un bon hook et la checklist.
- **pubs-en-lot** : 50 hooks sur les 5 niveaux de conscience × 3-5 corps × 1-3 CTA, tournage en une session, assemblage automatique, lancement par vagues.
- **vsl-hormozi** : la vidéo de vente en 12 sections (appel à la cible, douleur, déclic, plan, offre, preuves, FAQ, objections, prix, garantie, prochaine étape).

## Aller plus loin
Quand la base roule, demande à Claude d'ajouter des animations (Remotion ou [HyperFrames](https://github.com/heygen-com/hyperframes)), des zooms, du B-roll ou des effets sonores. Ce que tu valides va dans tes règles.

## Mettre à jour
```
/plugin marketplace update studio-video-claude
```

---

Fait par Nicolas Aubin. Inspiré des méthodes d'Alex Hormozi et de la technique YAP de @iamaayushswamy. Ce projet n'est affilié à aucun des deux.
