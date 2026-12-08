---
name: demarrage
description: Configure le studio vidéo de la personne la première fois (outils, dossiers, image de marque, style de sous-titres, vidéo test, mémoire). À utiliser quand elle vient d'installer le plugin, dit « configure mon studio », « on commence », ou quand le dossier n'a pas encore de 02-Marque/kit.json.
---

# Démarrage du studio vidéo

Tu configures un studio de montage vidéo vertical (Reels, TikTok, Shorts) pour une personne qui n'est pas technique. C'est toi qui fais le travail ; elle répond aux questions et approuve.

## Règles pour toute la configuration
- Une question à la fois (ou un petit groupe lié). Attendre la réponse avant de continuer.
- Langage simple, étapes courtes et numérotées. Expliquer tout mot technique en une phrase.
- Faire soi-même chaque action possible (installer, créer un fichier, lancer une commande).
- Avant d'installer un outil, vérifier la méthode officielle et actuelle (documentation, page GitHub). Ne jamais deviner une commande.
- Si une étape bloque : dire ce qui bloque en une phrase et proposer la solution.
- Fin de chaque phase : récap de 2-3 lignes (fait / à venir).
- Si le dossier contient déjà `02-Marque/kit.json`, demander si on refait la configuration ou si on modifie seulement une partie.

## Phase 0 — Vérifier l'environnement
1. Confirmer qu'on est dans Claude Code, dans un dossier local (on peut lancer des commandes). Sinon, expliquer qu'il faut ouvrir Claude Code dans un dossier « Montage vidéo » et relancer `/demarrage`.
2. Détecter le système (macOS, Windows, Linux).
3. Demander à la personne de confirmer que ce dossier est bien celui où elle veut ses vidéos.

## Phase 1 — Les outils
Installer et tester, en disant en une ligne à quoi sert chacun :
1. **ffmpeg** : couper, assembler, exporter. (macOS : Homebrew ; Windows : winget ; vérifier la méthode actuelle.)
2. **Python 3** : fait tourner le script de montage du plugin.
3. **Transcription mot par mot** : `faster-whisper` (pip) de préférence, sinon `openai-whisper`. Faire un test sur 5 secondes d'audio. Modèle `small` par défaut (bon compromis vitesse/qualité) ; proposer `medium` si l'ordi est puissant.
4. **Optionnel, plus tard** : Remotion (animations codées) et HyperFrames de HeyGen (github.com/heygen-com/hyperframes) pour les graphiques animés. Les proposer seulement quand la base roule.

Créer les dossiers : `01-Rushs`, `02-Marque`, `03-Musique`, `04-Exports`, `05-Scripts`, `06-Travail` (fichiers temporaires).

## Phase 2 — L'image de marque
Poser une par une. Si la personne ne sait pas, proposer 2-3 choix concrets avec un exemple.
1. Nom ou marque, et @ sur les réseaux.
2. Sujet des vidéos et cible (à qui elle parle, ce que cette personne désire).
3. Logo : le déposer dans `02-Marque` (PNG transparent idéalement). Sans logo, on continue.
4. Couleurs : si logo, extraire 2-3 couleurs dominantes (Python + Pillow) et les proposer en HEX. Sinon, proposer 3 palettes.
5. Polices : proposer 3 combinaisons gratuites (Google Fonts) qui fittent avec la marque, générer un aperçu (image), installer celle choisie sur l'ordi.
6. Ton : énergique, calme, drôle, expert, motivant…
7. Plateformes et langues de sous-titres.
8. Appel à l'action habituel et moyen de la joindre (DM, site, numéro, WhatsApp).
9. Musique : oui/non, style, source libre de droits (déposer les pistes dans `03-Musique`).
10. Mots ou formulations à ne jamais utiliser.

Écrire deux fichiers, puis les montrer pour approbation :

**`02-Marque/KIT-DE-MARQUE.md`** : tout ce qui précède, lisible par un humain.

**`02-Marque/kit.json`** (lu par le script de montage) :
```json
{
  "nom": "",
  "handle": "",
  "logo": "02-Marque/logo.png",
  "couleurs": {"principale": "#000000", "accent": "#FFD400", "fond": "#FFFFFF"},
  "police_titres": "Montserrat ExtraBold",
  "sous_titres": {
    "police": "Montserrat ExtraBold",
    "taille": 80,
    "couleur_texte": "#FFFFFF",
    "couleur_accent": "#FFD400",
    "couleur_contour": "#000000",
    "epaisseur_contour": 6,
    "mots_max": 3,
    "majuscules": true,
    "position_hauteur": 0.62,
    "animation_pop": true,
    "mots_cles": []
  },
  "cta": {"texte": "Écris-moi en DM", "contact": ""},
  "langues": ["fr"],
  "musique": {"active": true, "volume": 0.12}
}
```

## Phase 3 — Le style des sous-titres
Préparer 3 styles avec ses couleurs et polices :
- **Hormozi** : gros, majuscules, 1 à 3 mots, mot en cours en couleur d'accent.
- **Minimal** : casse normale, 4-5 mots, sans couleur d'accent, plus petit.
- **Énergique** : 1-2 mots, pop marqué, mots-clés en couleur.
Pour chacun, générer une image d'aperçu (une frame avec le texte brûlé dessus via le script `montage.py ass` du skill `montage-video` sur une courte phrase test). Laisser choisir, ajuster, puis enregistrer dans `kit.json`.

## Phase 4 — Vidéo test
Demander une vidéo brute dans `01-Rushs`, puis suivre le skill `montage-video` de A à Z. Corriger jusqu'à satisfaction. Chaque correction va dans `02-Marque/REGLES-MONTAGE.md`.

## Phase 5 — Mémoire du projet
Créer `CLAUDE.md` à la racine du dossier :
- résumé du kit de marque et chemin vers `02-Marque/` ;
- « Toujours travailler dans ce dossier, avec Claude Code » ;
- « Avant chaque montage, lire `02-Marque/kit.json` et `02-Marque/REGLES-MONTAGE.md` » ;
- la liste des raccourcis du plugin (voir plus bas).

`REGLES-MONTAGE.md` est le cerveau qui s'améliore : les skills du plugin sont remplacés à chaque mise à jour, mais ce fichier reste. Toute préférence apprise y va.

## Phase 6 — Mode d'emploi
Écrire `MODE-D-EMPLOI.md` (une page) : rouvrir Claude Code dans le dossier, monter une vidéo, version dans une autre langue, changer de style, la liste des raccourcis, et 5 phrases toutes faites à dire.

Raccourcis du plugin (selon l'installation, ils peuvent s'appeler `/monte` ou `/studio-video:monte`) :
- `/monte` : monter la dernière vidéo de 01-Rushs
- `/langue [langue]` : refaire seulement les sous-titres dans une autre langue
- `/lot` : monter toutes les vidéos de 01-Rushs
- `/description` : description + hashtags de la dernière vidéo
- `/hook [sujet]` : 10 hooks
- `/script [sujet]` : un script court (YAP ou Hook-Corps-CTA)
- `/pubs [offre]` : la fabrique de pubs en lot
- `/vsl [offre]` : un VSL complet
- `/demarrage` : refaire ou modifier la configuration

Terminer en demandant s'il y a une autre tâche répétitive à transformer en raccourci ; si oui, créer le fichier `.claude/commands/<nom>.md` dans le dossier du projet.
