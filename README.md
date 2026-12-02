# ABS VIP Consulting

Site vitrine en français, anglais et arabe, adapté aux téléphones, tablettes et ordinateurs.

**Site public : https://waterglass91.github.io/ABS/**

## Pages

Le site fonctionne en plusieurs pages, sans rechargement (adresse `#accueil`, `#services`, `#adhesion`, `#maison`, `#contact`).

- **Intro** : le médaillon ABS apparaît en pivotant sur fond noir, un reflet doré le traverse, « VIP Consulting » s'affiche, puis le médaillon vient se poser sur la carte, dans l'étui du bureau. Jouée à chaque ouverture.
- **Accueil = le bureau** : il remplit toute la fenêtre, sans défilement, et le site s'ouvre toujours dessus. Toute la navigation passe par les objets : passeport (jets), clé (chauffeur), carte-clé (hôtels), carte marine (voyages), oreillette (protection), billets (événements), carte dans l'étui (adhésion), couvercle de l'étui (la maison), carnet (contact). Sur les autres pages, un bouton « Retour au bureau » dans l'en-tête.
- **Services** : six services détaillés, puis shopping, art et investissements.
- **Adhésion** : carte de membre que l’on fait tourner (survol à la souris ou doigt sur téléphone, clic ou toucher pour la retourner), tarif unique de 4 999 £ par an, avantages, cercle familial direct.
- **La maison** : manifeste, pourquoi ABS, fondateur (Abdoulaye), engagements, méthode, partenaires, brochures 2025.
- **Contact** : formulaire de premier contact (besoin, date et lieu, coordonnées), WhatsApp et téléphone.

Contact français sur la version française ; contact britannique sur les versions anglaise et arabe.

## Fichiers

- `index.html` : structure des pages et intro (CSS et script de l'intro intégrés).
- `style.css` : mise en forme (style palace : titres en EB Garamond, texte en Manrope).
- `i18n.js` : tous les textes en trois langues.
- `app.js` : navigation, langues, services, formulaire, carte de membre.
- `img/bureau-*.webp` : le bureau (paysage pour ordinateur, portrait pour téléphone).
- `img/carte*.webp` : carte de membre en haute définition (page Adhésion).
- `img/` : photos et éléments graphiques ; `documents/` : brochures PDF.

## Publication

GitHub Pages publie la racine de la branche `main`. Le fichier `.nojekyll` permet de servir les fichiers directement.

## Formulaire

Le formulaire vérifie les champs et affiche une confirmation, mais n’envoie pas encore de message. Il doit être relié à un service d’envoi ou au back-office pour recevoir les demandes.
