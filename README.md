# ABS VIP Consulting

Site vitrine en français, anglais et arabe, adapté aux téléphones, tablettes et ordinateurs.

**Site public : https://waterglass91.github.io/ABS/**

## Pages

Chaque page a sa propre adresse, dans chaque langue, avec ses textes écrits dans la page (lisibles par Google) :

| Page | Anglais | Français | Arabe |
|---|---|---|---|
| Bureau (accueil) | `/` | `/fr/` | `/ar/` |
| Services | `/services/` | `/fr/services/` | `/ar/services/` |
| Un service | `/services/private-jets/`, `chauffeur/`, `hotels/`, `travel/`, `close-protection/`, `vip-events/` | `/fr/services/jets-prives/`, `chauffeur-prive/`, `hotels/`, `voyages/`, `protection-rapprochee/`, `evenements-vip/` | comme l'anglais, sous `/ar/` |
| Adhésion | `/membership/` | `/fr/adhesion/` | `/ar/membership/` |
| La maison | `/about/` | `/fr/la-maison/` | `/ar/about/` |
| Contact | `/contact/` | `/fr/contact/` | `/ar/contact/` |
| Installation des footballeurs | `/services/footballer-relocation/` | `/fr/services/installation-footballeurs/` | `/ar/services/footballer-relocation/` |
| Confidentialité | `/privacy/` | `/fr/confidentialite/` | `/ar/privacy/` |
| Mentions légales | `/legal-notice/` | `/fr/mentions-legales/` | `/ar/legal-notice/` |
| Journal (blog, anglais) | `/journal/` et un dossier par article | | |

Les anciennes adresses en `#` (`#services-jet`, `#maison`…) renvoient vers les nouvelles pages.

- **Intro** : le médaillon ABS apparaît en pivotant sur fond noir, un reflet doré le traverse, « VIP Consulting » s'affiche, puis le médaillon vient se poser sur la carte, dans l'étui du bureau. Jouée à l'ouverture du site (une fois par visite).
- **Accueil = le bureau** : il remplit toute la fenêtre, sans défilement, et le site s'ouvre toujours dessus. Toute la navigation passe par les objets : passeport (jets), clé (chauffeur), carte-clé (hôtels), carte marine (voyages), oreillette (protection), billets (événements), carte dans l'étui (adhésion), couvercle de l'étui (la maison), carnet (contact). Sur les autres pages, un bouton « Retour au bureau » dans l'en-tête. En haut : « Exclusive lifestyle management · Worldwide private assistance », le slogan et « Discretion | Excellence | Wellness ». En bas à droite, posées sur le bois : « Basés à Manchester » et Manchester · London · Paris · Dubai · Miami. L'image couvre tout l'écran, sans bandeau.
- **Services** : la liste des six services (chacun a sa page détaillée : texte, « ce que nous organisons », articles du Journal liés, autres services), puis shopping, art et investissements.
- **Journal** : articles en anglais sur les jets privés, la protection rapprochée, les jours de match VIP, le métier de lifestyle manager et l'installation à Manchester. À faire valider par Abdoulaye.
- **Adhésion** : trois formules (Access 1 200 £ par an, Signature 249 £ par mois, Black Card 499 £ par mois ; annuel prépayé avec deux mois offerts), comparatif, carte Black Card que l'on fait tourner, privilèges, cercle familial (Black Card). Une formule choisie pré-remplit le formulaire de contact.
- **La maison** : manifeste, « Basés à Manchester » et les villes (London, Paris, Dubai, Miami), valeurs (Discretion, Excellence, Wellness), pourquoi ABS, fondateur (Abdoulaye), engagements, méthode, partenaires.
- **Langues** : anglais par défaut, puis français et arabe. Le sélecteur EN · FR · عربي ouvre la même page dans l'autre langue.
- **Contact** : formulaire de premier contact (besoin, date et lieu, coordonnées), WhatsApp et téléphone.

Contact français sur la version française ; contact britannique sur les versions anglaise et arabe.

## Référencement (SEO)

- Titre et description propres à chaque page et à chaque langue.
- Adresse de référence (`canonical`) et liens entre les trois langues (`hreflang`).
- Aperçus pour WhatsApp, Instagram, Facebook (`og:`), une image par service dans `img/og/`.
- Données structurées pour Google (entreprise basée à Manchester, services, fil d'Ariane, articles).
- `sitemap.xml` (plan du site) et `robots.txt`.
- Adresse définitive prévue : **https://www.absvipconsulting.com** (à changer dans `_build/content.py` si le domaine change).

## Fichiers

- Les pages sont **générées** : ne pas modifier les `index.html` à la main.
- `_build/` : le générateur (`gen.py`), les titres et descriptions SEO (`content.py`), le Journal (`blog.py` et les articles en Markdown dans `journal/`), les sources du site (`site/index.src.html`, `style.css`, `i18n.js`, `app.js`, intro).
- `style.css`, `i18n.js`, `app.js`, `img/` : fichiers communs à toutes les pages.

### Ajouter un article au Journal

Créer un fichier dans `_build/journal/` sur le modèle des articles existants (titre, adresse, date, image, services liés), puis relancer le générateur. L'article apparaît dans le Journal, dans le plan du site et sur les pages des services liés.

### Mots-clés du Journal

Chaque article vise une recherche principale (dans le titre Google, le titre de la page, l'introduction, les intertitres et la FAQ) :

| Article | Mot-clé principal | Recherches associées |
|---|---|---|
| Private jet charter from Manchester | private jet charter Manchester | private jet hire, private jet cost, empty legs, Manchester to Nice / Ibiza / Dubai |
| Close protection in London, Paris and Dubai | close protection London | bodyguard London, close protection Dubai / Paris, SIA licence |
| VIP football hospitality | VIP football hospitality | Premier League / Champions League hospitality, private box, matchday Manchester |
| What does a lifestyle manager do? | lifestyle manager | luxury concierge service, private concierge, concierge membership UK |
| Relocating to Manchester as a footballer | footballer relocation Manchester | where footballers live in Manchester, Hale, Alderley Edge, Wilmslow, luxury rentals |

Chaque article se termine par une FAQ (données structurées FAQPage) et renvoie vers les pages services correspondantes.

## Publication

GitHub Pages publie la racine de la branche `main`. Le fichier `.nojekyll` permet de servir les fichiers directement.

## Formulaire

**Pour activer l'envoi :** créer une clé gratuite sur web3forms.com avec l'adresse qui doit recevoir les demandes, la coller dans `FORM_KEY` (`_build/content.py`) et relancer le générateur. Sans clé, ou si l'envoi échoue, le formulaire ne prétend jamais avoir envoyé : il propose d'envoyer la demande, déjà rédigée, par WhatsApp ou par e-mail.


Le formulaire vérifie les champs et affiche une confirmation, mais n’envoie pas encore de message. Il doit être relié à un service d’envoi ou au back-office pour recevoir les demandes.


- Bouton « Retour au bureau » en bas de chaque page (au-dessus du pied de page) : sur iPhone, quand on a fait défiler la page, Safari réduit sa barre et le premier appui en haut de l'écran sert à la rouvrir, ce qui empêchait le bouton de l'en-tête de répondre.
- Retour au bureau reconstruit : plus aucun verrouillage du défilement (cause de l'écran noir sur iPhone) ; les boutons « Retour au bureau », le logo et le bouton du bas rechargent proprement le site directement sur le bureau, sans rejouer l'intro, en gardant la langue ; le geste retour passe par le chemin rapide avec un contrôle qui recharge une seule fois si le bureau n'est pas bien affiché.
- Brochures PDF de présentation (FR et EN) retirées du site : section « Nos brochures » de La maison supprimée, fichiers du dossier documents/ effacés.
- Nouvelle photo d'Abdoulaye (jet privé) dans La maison : img/abdoulaye-jet.webp, recadrée sur lui en format portrait sur ordinateur, entière sur téléphone.
- Passage en vraies pages pour le référencement : une adresse par page et par langue (35 pages), une page par service, titres et descriptions Google, plan du site, données structurées, aperçus de partage, et le Journal (blog en anglais, 5 premiers articles à faire valider par Abdoulaye). Le bureau, le zoom, l'intro et le design ne changent pas.
- Articles du Journal réécrits autour d'un mot-clé chacun (titres, intertitres, FAQ, liens vers les services, 1 050 à 1 450 mots), descriptions des photos pour Google.
- Recommandations de l'audit SEO du 18/12/2026 : accueil avec titre « Luxury concierge & lifestyle management in Manchester » (3 langues) et titre Google « Luxury Concierge in Manchester », lien Journal dans l'en-tête, intro avec bouton « Passer », langue de l'adresse prioritaire (plus de redirection), paragraphe « À Manchester » sur les 6 services, page « Installation des footballeurs à Manchester » et choix « Installation » dans le formulaire, résumés du Journal traduits (FR/AR), pages Confidentialité et Mentions légales, données Organization au lieu de ProfessionalService, formulaire honnête (envoi réel avec clé Web3Forms, sinon WhatsApp / e-mail pré-remplis).
- Formulaire de contact branché sur Web3Forms (clé dans `_build/content.py`) : les demandes arrivent par e-mail ; WhatsApp / e-mail pré-remplis en secours si l'envoi échoue. Site en ligne sur https://www.absvipconsulting.com (domaine Squarespace, GitHub Pages, fichier CNAME conservé par le générateur).
