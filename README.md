# ABS VIP Consulting

Site vitrine en français, anglais et arabe, adapté aux téléphones, tablettes et ordinateurs.

**Site public : https://waterglass91.github.io/ABS/**

## Pages

Le site fonctionne en plusieurs pages, sans rechargement (adresse `#accueil`, `#services`, `#adhesion`, `#maison`, `#contact`).

- **Intro** : la carte de membre ABS en 3D dans une cabine de jet privé, jouée à chaque ouverture (bouton « Entrer », ou passage automatique).
- **Accueil** : accroche, horloges Londres, Paris, New York, Dubaï, services, adhésion, partenaires réguliers.
- **Services** : six services détaillés, module « Composez votre voyage », shopping, art et investissements.
- **Adhésion** : carte en 3D, tarif unique de 4 999 £ par an, avantages, cercle familial direct.
- **La maison** : manifeste, valeurs, fondateur, brochures 2025.
- **Contact** : formulaire de premier contact (besoin, date et lieu, coordonnées), WhatsApp et téléphone.

Contact français sur la version française ; contact britannique sur les versions anglaise et arabe.

## Fichiers

- `index.html` : structure des pages et intro.
- `style.css` : mise en forme (titres en Bodoni Moda, texte en Jost).
- `i18n.js` : tous les textes en trois langues.
- `app.js` : navigation, langues, services, voyage, formulaire, carte 3D.
- `card.js`, `intro.js` : carte de membre en 3D et intro (Three.js).
- `img/` : photos et éléments graphiques ; `documents/` : brochures PDF.

## Publication

GitHub Pages publie la racine de la branche `main`. Le fichier `.nojekyll` permet de servir les fichiers directement.

## Formulaire

Le formulaire vérifie les champs et affiche une confirmation, mais n’envoie pas encore de message. Il doit être relié à un service d’envoi ou au back-office pour recevoir les demandes.
