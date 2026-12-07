# ABS VIP Consulting

Site vitrine en français, anglais et arabe, adapté aux téléphones, tablettes et ordinateurs.

**Site public : https://waterglass91.github.io/ABS/**

## Pages

Le site fonctionne en plusieurs pages, sans rechargement (adresse `#accueil`, `#services`, `#adhesion`, `#maison`, `#contact`).

- **Intro** : le médaillon ABS apparaît en pivotant sur fond noir, un reflet doré le traverse, « VIP Consulting » s'affiche, puis le médaillon vient se poser sur la carte, dans l'étui du bureau. Jouée à chaque ouverture.
- **Accueil = le bureau** : il remplit toute la fenêtre, sans défilement, et le site s'ouvre toujours dessus. Toute la navigation passe par les objets : passeport (jets), clé (chauffeur), carte-clé (hôtels), carte marine (voyages), oreillette (protection), billets (événements), carte dans l'étui (adhésion), couvercle de l'étui (la maison), carnet (contact). Sur les autres pages, un bouton « Retour au bureau » dans l'en-tête. En haut : « Exclusive lifestyle management · Worldwide private assistance », le slogan et « Discretion | Excellence | Wellness ». En bas à droite, posées sur le bois : « Basés à Manchester » et Manchester · London · Paris · Dubai · Miami. L'image couvre tout l'écran, sans bandeau.
- **Services** : six services détaillés, puis shopping, art et investissements.
- **Adhésion** : trois formules (Access 1 200 £ par an, Signature 249 £ par mois, Black Card 499 £ par mois ; annuel prépayé avec deux mois offerts), comparatif, carte Black Card que l'on fait tourner, privilèges, cercle familial (Black Card). Une formule choisie pré-remplit le formulaire de contact.
- **La maison** : manifeste, « Basés à Manchester » et les villes (London, Paris, Dubai, Miami), valeurs (Discretion, Excellence, Wellness), pourquoi ABS, fondateur (Abdoulaye), engagements, méthode, partenaires.
- **Langues** : anglais par défaut, puis français et arabe (sélecteur EN · FR · عربي).
- **Contact** : formulaire de premier contact (besoin, date et lieu, coordonnées), WhatsApp et téléphone.

Contact français sur la version française ; contact britannique sur les versions anglaise et arabe.

## Fichiers

- `index.html` : structure des pages et intro (CSS et script de l'intro intégrés).
- `style.css` : mise en forme (style palace : titres en EB Garamond, texte en Manrope).
- `i18n.js` : tous les textes en trois langues.
- `app.js` : navigation, langues, services, formulaire, carte de membre.
- `img/bureau-*.webp` : le bureau (paysage pour ordinateur, portrait pour téléphone).
- `img/cartes*.webp` : les trois cartes de membre (Access, Signature, Black Card).
- `img/` : photos et éléments graphiques.

## Publication

GitHub Pages publie la racine de la branche `main`. Le fichier `.nojekyll` permet de servir les fichiers directement.

## Formulaire

Le formulaire vérifie les champs et affiche une confirmation, mais n’envoie pas encore de message. Il doit être relié à un service d’envoi ou au back-office pour recevoir les demandes.

- Retour au bureau fiabilisé : la page remonte en haut avant de bloquer le défilement (iPhone), le bureau est fixé plein écran et se remet à zéro (zoom, voile) à chaque retour ; filet de sécurité si un zoom ne se termine pas.
- Téléphone couché : plus de bandes noires sur les côtés, étiquettes plus petites et toujours visibles sous l'en-tête.
- Bouton « Retour au bureau » en bas de chaque page (au-dessus du pied de page) : sur iPhone, quand on a fait défiler la page, Safari réduit sa barre et le premier appui en haut de l'écran sert à la rouvrir, ce qui empêchait le bouton de l'en-tête de répondre.
- Retour au bureau reconstruit : plus aucun verrouillage du défilement (cause de l'écran noir sur iPhone) ; les boutons « Retour au bureau », le logo et le bouton du bas rechargent proprement le site directement sur le bureau, sans rejouer l'intro, en gardant la langue ; le geste retour passe par le chemin rapide avec un contrôle qui recharge une seule fois si le bureau n'est pas bien affiché.
- Brochures PDF de présentation (FR et EN) retirées du site : section « Nos brochures » de La maison supprimée, fichiers du dossier documents/ effacés.
- Nouvelle photo d'Abdoulaye (jet privé) dans La maison : img/abdoulaye-jet.webp, recadrée sur lui en format portrait sur ordinateur, entière sur téléphone.
