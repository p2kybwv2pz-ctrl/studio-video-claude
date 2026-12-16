# Le questionnaire du studio

9 blocs. Chaque réponse devient un réglage ou une règle que le montage applique.

## Comment le poser
- **Un bloc à la fois**, puis attendre la réponse. Dire où on est rendu : « Bloc 3 sur 9 : coupes et silences ».
- Avec des cartes à choix (Claude Code : `AskUserQuestion`, 4 questions max par carte), les utiliser. Sinon, questions numérotées avec choix a, b, c : la personne répond « 1a 2c 3b ».
- Le premier choix de chaque liste est le choix suggéré. Le dire.
- « Je sais pas », « choisis pour moi » ou pas de réponse : prendre le choix suggéré, le dire en une ligne et continuer.
- Ne jamais redemander ce que la personne a déjà dit, ou ce qu'un fichier du dossier répond.
- Parler la langue de la personne, sans mot technique non expliqué.
- Après chaque bloc, sauver les réponses tout de suite (dans `02-Marque/kit.json` si on a accès au dossier) : la personne peut s'arrêter et reprendre plus tard.
- Pressé ? Version express : blocs 1, 3, 5 et 6, le reste avec les choix suggérés.

---

## Bloc 1 — Toi et ta marque
1. Ton nom ou le nom de ta marque, et ton @ sur les réseaux ? → `nom`, `handle`
2. Tu parles de quoi, et à qui ? Qu'est-ce que cette personne-là veut le plus ? → `sujet`, `cible`
3. As-tu un logo et des couleurs ? (a) Oui, je te les donne (logo PNG transparent, codes de couleur) (b) J'ai un logo, trouve mes couleurs dedans (c) Non, propose-moi 3 palettes → `logo`, `couleurs`
4. Ton ton : (a) énergique (b) calme et posé (c) drôle (d) expert (e) motivant → `ton`

## Bloc 2 — Tes vidéos
1. Tu publies où : Instagram, TikTok, YouTube Shorts, Facebook, LinkedIn ? → `plateformes`
2. Tu filmes comment : (a) face caméra, au trépied (b) en marchant ou à la main (c) écran d'ordi (d) un mélange. Es-tu toujours au centre de l'image ? → `montage.tournage`, `montage.cadrage`
3. Longueur visée : (a) 30-45 s (b) 15-30 s (c) 45-90 s (d) la longueur qu'il faut → `montage.duree_cible`
4. Tu parles quelle langue, et tu veux des sous-titres en quelles langues ? → `langue_parlee`, `langues`
5. Nomme 1 à 3 vidéos ou créateurs dont tu aimes le montage. Qu'est-ce que tu aimes dedans : le rythme, les sous-titres, les images ? → `references`

## Bloc 3 — Les coupes et les silences
1. Ton rythme. C'est le réglage qui change le plus une vidéo : → `montage.silence_max`, `montage.marge`

   | Choix | Ça donne | silence_max | marge |
   |---|---|---|---|
   | (a) Serré *(suggéré)* | Style Hormozi, presque pas de pause | 0.35 | 0.08 |
   | (b) Très serré | Aucun temps mort, ça déboule | 0.25 | 0.05 |
   | (c) Naturel | On garde les respirations | 0.6 | 0.10 |
   | (d) Posé | On garde les pauses voulues, pour l'émotion | 0.9 | 0.15 |

2. Les « euh » et les « hum » : (a) coupe tout (b) laisse-les, ça fait naturel → `montage.couper_hesitations`
3. Tes tics de langage (« genre », « tsé », « en fait »…) : lesquels enlever ? (Seulement quand la phrase se tient encore sans le mot.) → `montage.tics_a_couper`
4. Quand tu recommences une phrase : (a) garde la dernière prise (b) garde la meilleure, à ton jugement (c) montre-moi les deux → `montage.reprises`
5. Zooms sur les phrases fortes : (a) légers (b) marqués (c) aucun → `montage.zooms`
6. Entre deux coupes : (a) coupe franche (b) transition douce de temps en temps → `montage.transitions`

## Bloc 4 — Les sous-titres
1. Style : (a) Hormozi : gros, majuscules, 1 à 3 mots, mot en cours en couleur (b) Minimal : petit, casse normale, 4-5 mots (c) Énergique : 1-2 mots qui rebondissent (d) Aucun sous-titre → `sous_titres`
2. Police : (a) propose-moi 3 polices qui vont avec ma marque (b) j'ai déjà la mienne → `police_titres`, `sous_titres.police`
3. Position : (a) sous le visage (b) au centre (c) plus bas → `sous_titres.position_hauteur` (0.62, 0.5, 0.72)
4. Des mots à toujours mettre en couleur (nom de produit, chiffres) ? → `sous_titres.mots_cles`
5. Un titre à l'écran dans les 3 premières secondes ? (a) oui (b) non → `accroche_ecran`

## Bloc 5 — Le B-roll
(Le B-roll, c'est les images qu'on met par-dessus ta voix.)
1. Combien : (a) un peu : 1 ou 2 moments clés (b) moyen : une image aux 8-10 secondes (c) beaucoup : une image aux 3-5 secondes (d) aucun → `broll.quantite`
2. Ça vient d'où : (a) mes clips et mes photos, dans le dossier `07-B-roll` (b) banques gratuites comme Pexels ou Pixabay (c) captures d'écran (d) images générées par IA. Plusieurs choix possibles. → `broll.sources`
3. Affichage : (a) plein écran (b) écran divisé, toi en bas (c) les deux, selon le moment → `broll.affichage`
4. Qu'est-ce qu'on doit voir souvent : ton produit, ton équipe, tes chantiers, ton écran ? → `broll.a_montrer`
5. Qu'est-ce qu'on ne doit jamais voir : visages de clients, prix, style « banque d'images » ? → `broll.a_eviter`
6. Des animations (schémas, chiffres) quand tu expliques quelque chose de compliqué ? (a) oui, quand ça aide (b) non → `broll.animations`

## Bloc 6 — La musique
1. De la musique dans tes vidéos ? (a) oui, discrète, loin sous ta voix (b) oui, plus présente (c) non → `musique.active`, `musique.volume` (0.08, 0.16). « Non » : passer au bloc 7.
2. L'ambiance : (a) énergique (b) calme (c) inspirante (d) à toi de choisir selon la vidéo → `musique.ambiance`
3. Le genre : rap instrumental, électro, lo-fi, rock, cinématique… Nomme aussi 2 ou 3 chansons ou artistes que tu aimes. (Ça me dit quel style chercher. Je ne mets jamais la vraie chanson dans ta vidéo, à cause des droits d'auteur.) → `musique.genre`, `musique.inspirations`
4. Paroles : (a) instrumental seulement, ta voix reste claire (b) des paroles, ça me va → `musique.paroles`
5. Quelle piste d'une vidéo à l'autre : (a) 3 à 5 pistes en rotation (b) toujours la même, comme une signature (c) une différente chaque fois → `musique.rotation`
6. Ajoutes-tu des sons tendance directement dans TikTok ou Instagram ? (a) non (b) oui, donne-moi aussi une version sans musique → `musique.version_sans_musique`
7. D'où viennent tes pistes : (a) dis-moi où en trouver des gratuites (b) j'en ai, je les mets dans `03-Musique` (c) j'ai un abonnement (Epidemic Sound, Artlist…) → `musique.source`

## Bloc 7 — La voix et les effets
1. Nettoyer ta voix (bruit de fond, volume égal) ? (a) oui (b) non → `son.nettoyer_voix`
2. Effets sonores (whoosh, pop) : (a) aucun (b) quelques-uns, sur les moments forts → `son.effets`

## Bloc 8 — Le début, la fin et la publication
1. Ton logo : (a) à la fin seulement (b) petit, en haut, tout le long (c) jamais → `logo_affichage`
2. À la fin, tu veux que la personne fasse quoi : t'écrire en DM, s'abonner, aller sur ton site, t'appeler ? → `cta.texte`
3. Comment on te joint : @, site, numéro, WhatsApp ? → `cta.contact`
4. Mots ou formulations à ne jamais utiliser ? → `mots_interdits`
5. Je t'écris la description et les hashtags avec chaque vidéo ? (a) oui (b) non → `description_auto`

## Bloc 9 — Comment on travaille ensemble
1. Pendant l'apprentissage, je te montre quoi avant d'exporter ? (a) tout : les coupes, les images et le style (b) seulement un résumé en 5 lignes (c) rien, montre-moi la vidéo finie → `validation`
2. As-tu une vidéo déjà montée dont tu es fier ? Donne-la-moi : j'apprends plus vite avec un exemple qu'avec 10 réponses. → `references`

---

## Le kit complet (`02-Marque/kit.json`)
Garder exactement ces noms : le script de montage les lit.
```json
{
  "version": 2,
  "nom": "", "handle": "", "sujet": "", "cible": "", "ton": "energique",
  "plateformes": ["instagram"],
  "langue_parlee": "fr", "langues": ["fr"],
  "references": [],
  "mots_interdits": [],
  "logo": "02-Marque/logo.png",
  "logo_affichage": "fin",
  "couleurs": {"principale": "#000000", "accent": "#FFD400", "fond": "#FFFFFF"},
  "police_titres": "Montserrat ExtraBold",
  "accroche_ecran": true,
  "montage": {
    "tournage": "face_camera", "cadrage": "centre",
    "duree_cible": [30, 45],
    "silence_max": 0.35, "marge": 0.08,
    "couper_hesitations": true, "tics_a_couper": [],
    "reprises": "derniere",
    "zooms": "legers",
    "transitions": "franches"
  },
  "sous_titres": {
    "actifs": true,
    "police": "Montserrat ExtraBold", "taille": 80,
    "couleur_texte": "#FFFFFF", "couleur_accent": "#FFD400",
    "couleur_contour": "#000000", "epaisseur_contour": 6,
    "mots_max": 3, "majuscules": true,
    "position_hauteur": 0.62, "animation_pop": true, "mots_cles": []
  },
  "broll": {
    "quantite": "un_peu",
    "sources": ["mes_clips"],
    "affichage": "plein_ecran",
    "a_montrer": [], "a_eviter": [],
    "animations": true
  },
  "son": {"nettoyer_voix": true, "effets": "aucun"},
  "musique": {
    "active": true, "volume": 0.08,
    "ambiance": "energique", "genre": "", "inspirations": [],
    "paroles": false,
    "rotation": "rotation",
    "version_sans_musique": false,
    "source": "gratuite"
  },
  "cta": {"texte": "Écris-moi en DM", "contact": ""},
  "description_auto": true,
  "validation": "tout"
}
```
Valeurs possibles : `cadrage` centre, gauche, droite, variable ; `reprises` derniere, meilleure, demander ; `zooms` legers (1.08), marques (1.15), aucun ; `broll.quantite` aucun, un_peu, moyen, beaucoup ; `broll.sources` mes_clips, banques, captures, ia ; `broll.affichage` plein_ecran, ecran_divise, les_deux ; `musique.ambiance` energique, calme, inspirante, selon_la_video ; `musique.rotation` rotation, signature, differente ; `musique.source` gratuite, mes_pistes, abonnement ; `logo_affichage` fin, toujours, jamais ; `validation` tout, resume, rien.
