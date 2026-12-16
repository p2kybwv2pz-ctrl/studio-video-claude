---
name: pubs-en-lot
description: La fabrique de pubs à la Hormozi — 50 hooks × 3-5 corps × 1-3 CTA = 150 à 750 pubs tournées en une session, puis assemblées automatiquement et lancées par vagues. À utiliser dès que la personne parle de pubs, d'ads, de créatifs ou de tourner en lot.
---

# Pubs en lot — la fabrique 150-750

Une pub = **Hook + Corps + CTA**. On écrit chaque morceau à part, puis on les combine.
**50 hooks × 3-5 corps × 1-3 CTA = 150 à 750 pubs**, filmées en une seule session.
Pourquoi : les algorithmes publicitaires (Meta, TikTok) récompensent la variété des créatifs. Plus de créatifs vraiment différents = plus de chances de trouver la bonne personne.

Avant de commencer : lire `02-Marque/KIT-DE-MARQUE.md` et `05-Scripts/RESULTATS.md` s'il existe. Le style du skill `script-video` s'applique à tout (positif, peu de mots, pas de fausse urgence, mots interdits du kit).

## Étape 0 — Fiche de départ (5 lignes, en haut du livrable)
1. **Objectif** : vendre une offre, ou bâtir l'audience (abonnés, DMs, recrutement). Une pub = un seul objectif.
2. **Destination du CTA** : page de vente, formulaire, calculatrice, DM avec mot-clé, abonnement.
3. **Cible** : celle du kit, ou celle que la personne donne.
4. **Offre et garantie en vigueur** : les demander ou les prendre dans un document à jour, jamais de mémoire. Pas d'offre = pas de promesse.
5. **Plateforme et territoire** : Meta, TikTok, YouTube ; zone géographique.
Si une ligne manque, proposer la plus logique en une ligne et continuer.

## Étape 1 — 50 hooks
Le hook = les 3 premières secondes : les mots dits ET l'image. C'est la plus grosse partie du résultat.

**5 sources** (noter la source de chaque hook) :
1. Hooks gagnants de ses pubs passées
2. Hooks de son contenu organique qui a le mieux marché
3. Hooks gagnants des pubs des autres
4. Hooks gagnants du contenu organique des autres
5. Bibliothèques de pubs : Meta Ad Library, TikTok Creative Center (ouvrir dans le navigateur si possible, sinon demander des captures)
Sans historique, les sources 3 à 5 font le gros du travail. Prendre la structure d'un hook, jamais ses mots exacts.

**5 niveaux de conscience** (Eugene Schwartz). Répartir ~10 hooks par niveau pour viser large, ou concentrer sur 1-2 niveaux si la cible est précise :
| Niveau | Où en est la personne | Le hook parle de… |
|---|---|---|
| 1. Inconscient | Ne sait pas qu'elle a le problème | une scène, une découverte, une curiosité |
| 2. Conscient du problème | Sent le problème | le problème, dans ses mots à elle |
| 3. Conscient des solutions | Sait que des solutions existent | la meilleure façon de régler ça |
| 4. Conscient du produit | Connaît l'offre ou une offre semblable | ce qui rend l'offre différente, la preuve |
| 5. Le plus conscient | Prêt, il manque la raison d'agir | l'offre, la garantie, l'action |

**Règles** : chaque hook passe les 3 règles et la checklist du skill `script-video`. **Variété réelle, pas cosmétique** : varier l'angle, le niveau de conscience et l'**image des 3 premières secondes** (lieu, plan, objet en main, texte à l'écran), pas juste un mot — les algorithmes regroupent les pubs presque pareilles.

**Format** : tableau — ID (H01-H50) | Hook (mots dits) | Image des 3 premières secondes | Niveau | Type (7 hooks) | Source (1-5).

## Étape 2 — 3 à 5 corps
Le corps éduque sur l'offre, la solution, le problème. Un corps par format, idéalement 5 formats :
1. **Démonstration** — montrer que ça marche (écran, produit, avant/après).
2. **Témoignage** — un client raconte (vrais clients, vrais chiffres seulement).
3. **Éducatif** — enseigner comment ça marche.
4. **Histoire** — un récit vécu.
5. **Sans visage** — B-roll + texte à l'écran + voix off.
**Règles** : 20 à 45 s chacun. Chaque corps doit marcher après N'IMPORTE quel hook et avant n'importe quel CTA : ouvrir sur une phrase-pont neutre, jamais « comme je disais ». Ne promettre que ce qui est dans l'offre.

## Étape 3 — 1 à 3 CTA
Chaque CTA coche les 5 éléments :
1. **Quoi faire** — une seule action.
2. **Comment** — où cliquer, quoi écrire.
3. **Ce qu'on obtient** — le résultat concret.
4. **Pourquoi maintenant** — une raison réelle et positive (délai de livraison, bonus réel). Jamais de fausse urgence.
5. **Inversion du risque** — la garantie en vigueur.
Afficher à l'écran le moyen de contact du kit.

## Étape 4 — Tourner et monter
**Tournage, une seule session** :
1. Corps d'abord (les plus longs, quand l'énergie est là), puis CTA, puis hooks par décor.
2. Même tenue et même éclairage pour corps et CTA (ils se collent). Hooks dans 3-4 décors différents.
3. Deux prises minimum par hook. Une seconde de silence avant et après chaque prise.
4. Vertical 9:16, le hook visuel dès la première image.

**Nommer les fichiers** dans `01-Rushs/pubs/` : `H01`…`H50`, `M1-demo`, `M2-temoignage`…, `C1`…`C3`.

**Assembler** :
1. Monter et sous-titrer chaque morceau UNE fois avec le skill `montage-video`, mêmes réglages d'encodage pour tous (même résolution, fps, codec, fréquence audio), sans musique.
2. Coller les combinaisons sans ré-encoder (`ffmpeg -f concat -safe 0 -i liste.txt -c copy`) : 750 pubs se font vite. Musique voulue : l'ajouter après le collage avec `montage.py son --musique`, pour qu'elle ne coupe pas entre les morceaux.
3. Nommer chaque pub par sa combinaison : `H07-M2-C1.mp4` dans `04-Exports/pubs/`. Ce nom sert à savoir quel morceau gagne.

## Étape 5 — Lancer et apprendre
1. **Par vagues.** 1re vague : 10-20 pubs (10 hooks variés × 1-2 corps × 1 CTA). Le reste attend en inventaire. Le nombre de pubs actives suit le budget.
2. Une campagne, un ensemble large (ciblage géographique seulement) : le créatif fait le ciblage.
3. Lire dans l'ordre : taux de hook (vues de 3 s ÷ impressions), rétention, clics, puis **coût par lead ou par vente** (le chiffre qui compte).
4. Couper les perdants. Vague suivante : 70 % de variations des 5 meilleurs hooks, 20 % de permutations (mêmes mots + autre image, ou l'inverse), 10 % de nouveaux.
5. Noter chaque gagnant (ID, niveau, format, chiffres) dans `05-Scripts/RESULTATS.md` : c'est la source nº 1 des prochains hooks.

## Angles morts à régler avant de lancer
- **Compte publicitaire** actif et en règle sur la plateforme visée.
- **Budget** : 750 pubs ne servent à rien sans budget pour les tester. Donner une estimation du budget de la 1re vague, marquée comme estimation.
- **Destination** prête (page, formulaire, DM) et testée.

## Format de sortie
1. Fiche de départ.
2. Un schéma de la fabrique : hooks × corps × CTA = total, avec un exemple concret.
3. Tableau des 50 hooks.
4. Les 3-5 corps, minutés.
5. Les 1-3 CTA, 5 éléments cochés.
6. Liste de tournage dans l'ordre, avec les noms de fichiers.
7. La 1re vague (IDs) et les chiffres à surveiller.
8. Une ligne d'angle mort, avec comment le régler et son coût.
Si la personne demande seulement une partie (ex. « 50 hooks »), livrer cette partie avec la fiche de départ.

## Organique + CTA
Une vidéo organique qui performe devient une pub en lui ajoutant un CTA. Ses hooks gagnants nourrissent la source nº 2.
