# -*- coding: utf-8 -*-
"""Contenu SEO du site ABS VIP Consulting : adresses, titres, descriptions, détails des services."""

# Adresse définitive du site (à changer ici si le nom de domaine change)
SITE = 'https://www.absvipconsulting.com'
LANGS = ['en', 'fr', 'ar']
PREFIX = {'en': '', 'fr': 'fr/', 'ar': 'ar/'}

# services : clé interne (ordre de MAIN dans i18n.js) -> image, besoin du formulaire, slugs par langue
SERVICES = [
    {'k': 'jet',        'img': 'jet',        'need': 'jet',   'slug': {'en': 'private-jets',     'fr': 'jets-prives',            'ar': 'private-jets'}},
    {'k': 'chauffeur',  'img': 'chauffeur',  'need': 'car',   'slug': {'en': 'chauffeur',        'fr': 'chauffeur-prive',        'ar': 'chauffeur'}},
    {'k': 'hotels',     'img': 'villa',      'need': 'hotel', 'slug': {'en': 'hotels',           'fr': 'hotels',                 'ar': 'hotels'}},
    {'k': 'voyages',    'img': 'yacht',      'need': 'trip',  'slug': {'en': 'travel',           'fr': 'voyages',                'ar': 'travel'}},
    {'k': 'protection', 'img': 'protection', 'need': 'sec',   'slug': {'en': 'close-protection', 'fr': 'protection-rapprochee',  'ar': 'close-protection'}},
    {'k': 'vip',        'img': 'stade',      'need': 'vip',   'slug': {'en': 'vip-events',       'fr': 'evenements-vip',         'ar': 'vip-events'}},
]

PAGES = {   # page -> slug par langue (sans le préfixe de langue)
    'accueil':  {'en': '', 'fr': '', 'ar': ''},
    'services': {'en': 'services/', 'fr': 'services/', 'ar': 'services/'},
    'adhesion': {'en': 'membership/', 'fr': 'adhesion/', 'ar': 'membership/'},
    'maison':   {'en': 'about/', 'fr': 'la-maison/', 'ar': 'about/'},
    'contact':  {'en': 'contact/', 'fr': 'contact/', 'ar': 'contact/'},
}

def path(page, lang, svc=None):
    """Adresse relative à la racine du site, ex. 'fr/services/jets-prives/'."""
    if svc is not None:
        return PREFIX[lang] + 'services/' + svc['slug'][lang] + '/'
    return PREFIX[lang] + PAGES[page][lang]

# ---------- titres et descriptions (Google, partages) ----------
META = {
 'accueil': {
  'en': ('ABS VIP Consulting | Luxury Concierge & Lifestyle Management, Manchester',
         'Exclusive lifestyle management and worldwide private assistance from Manchester: private jets, chauffeurs, hotels, travel, close protection and VIP access in London, Paris, Dubai and Miami.'),
  'fr': ('ABS VIP Consulting | Conciergerie de luxe et lifestyle management',
         'Conciergerie de luxe basée à Manchester : jets privés, chauffeurs, hôtels, voyages sur mesure, protection rapprochée et accès VIP à Londres, Paris, Dubaï, Miami et dans le monde entier.'),
  'ar': ('ABS VIP Consulting | خدمات كونسيرج فاخرة وإدارة نمط الحياة في مانشستر',
         'إدارة حصرية لنمط الحياة ومساعدة خاصة حول العالم انطلاقًا من مانشستر: طائرات خاصة، سائقون، فنادق، رحلات، حماية شخصية ودخول لكبار الشخصيات في لندن وباريس ودبي وميامي.'),
 },
 'services': {
  'en': ('Concierge Services: Private Jets, Chauffeurs, Hotels, Protection | ABS VIP',
         'Private jets, chauffeurs, exceptional hotels, bespoke travel, close protection and VIP access, handled by one dedicated coordinator. Manchester, London, Paris, Dubai, Miami.'),
  'fr': ('Services de conciergerie : jets privés, chauffeurs, hôtels, protection | ABS VIP',
         'Jets privés, chauffeurs, hôtels d’exception, voyages sur mesure, protection rapprochée et accès VIP, pris en charge par un seul coordinateur. Manchester, Londres, Paris, Dubaï, Miami.'),
  'ar': ('خدمات الكونسيرج: طائرات خاصة، سائقون، فنادق، حماية | ABS VIP',
         'طائرات خاصة، سائقون، فنادق استثنائية، رحلات حسب الطلب، حماية شخصية ودخول لكبار الشخصيات، يتولاها منسّق واحد مخصص لكم. مانشستر، لندن، باريس، دبي، ميامي.'),
 },
 'jet': {
  'en': ('Private Jet Charter from Manchester & London | ABS VIP Consulting',
         'Private jet charter and first-class flights arranged end to end: aircraft, timing, transfers and on-board details, from Manchester, London and every major airport.'),
  'fr': ('Location de jet privé depuis Manchester, Londres et Paris | ABS VIP',
         'Jet privé ou première classe, organisés de bout en bout : appareil, horaires, transferts et détails à bord, depuis Manchester, Londres, Paris et tous les grands aéroports.'),
  'ar': ('استئجار طائرة خاصة من مانشستر ولندن | ABS VIP Consulting',
         'استئجار طائرات خاصة ورحلات الدرجة الأولى بتنظيم كامل: الطائرة والمواعيد والتنقلات والتفاصيل على متن الطائرة، من مانشستر ولندن وكل المطارات الكبرى.'),
 },
 'chauffeur': {
  'en': ('Private Chauffeur Service in Manchester, London & Paris | ABS VIP',
         'Discreet private chauffeurs and luxury vehicles for airport transfers, matchdays, meetings and evenings out, in Manchester, London, Paris, Dubai and Miami.'),
  'fr': ('Chauffeur privé à Manchester, Londres et Paris | ABS VIP Consulting',
         'Chauffeurs privés discrets et véhicules haut de gamme pour vos transferts aéroport, jours de match, rendez-vous et soirées, à Manchester, Londres, Paris, Dubaï et Miami.'),
  'ar': ('سائق خاص في مانشستر ولندن وباريس | ABS VIP Consulting',
         'سائقون خاصون متكتمون وسيارات فاخرة للتنقل من المطار وأيام المباريات والاجتماعات والسهرات، في مانشستر ولندن وباريس ودبي وميامي.'),
 },
 'hotels': {
  'en': ('Luxury Hotels & Private Villas, Booked for You | ABS VIP Consulting',
         'The right suite, palace hotel or private villa, with every detail arranged before you arrive. Manchester, London, Paris, Dubai, Miami and worldwide.'),
  'fr': ('Hôtels de luxe et villas privées réservés pour vous | ABS VIP Consulting',
         'La bonne suite, le bon palace ou la villa privée idéale, avec chaque détail réglé avant votre arrivée. Manchester, Londres, Paris, Dubaï, Miami et partout dans le monde.'),
  'ar': ('فنادق فاخرة وفلل خاصة نحجزها لكم | ABS VIP Consulting',
         'الجناح المناسب أو فندق القصر أو الفيلا الخاصة، مع ترتيب كل التفاصيل قبل وصولكم. مانشستر، لندن، باريس، دبي، ميامي وحول العالم.'),
 },
 'voyages': {
  'en': ('Bespoke Luxury Travel & Yacht Holidays | ABS VIP Consulting',
         'Tailor-made trips planned around you: itineraries, yachts, villas, restaurants and experiences, coordinated by one point of contact from departure to return.'),
  'fr': ('Voyages de luxe sur mesure et croisières en yacht | ABS VIP Consulting',
         'Des voyages pensés pour vous : itinéraire, yacht, villa, restaurants et expériences, coordonnés par un seul interlocuteur du départ au retour.'),
  'ar': ('رحلات فاخرة حسب الطلب وعطلات على اليخوت | ABS VIP Consulting',
         'رحلات مصممة حولكم: مسارات، يخوت، فلل، مطاعم وتجارب، ينسقها شخص واحد من المغادرة حتى العودة.'),
 },
 'protection': {
  'en': ('Close Protection & Executive Security | ABS VIP Consulting',
         'Discreet close protection for high-profile clients, footballers and families, in Manchester, London, Paris, Dubai and on the move.'),
  'fr': ('Protection rapprochée et sécurité des personnalités | ABS VIP Consulting',
         'Protection rapprochée discrète pour personnalités, footballeurs et familles, à Manchester, Londres, Paris, Dubaï et pendant vos déplacements.'),
  'ar': ('الحماية الشخصية وأمن الشخصيات | ABS VIP Consulting',
         'حماية شخصية متكتمة للشخصيات العامة ولاعبي كرة القدم والعائلات، في مانشستر ولندن وباريس ودبي وأثناء التنقل.'),
 },
 'vip': {
  'en': ('VIP Event Access & Matchday Hospitality | ABS VIP Consulting',
         'Premium seats, hospitality, private tables and hard-to-get access to sporting events, concerts, fashion weeks and private parties.'),
  'fr': ('Accès VIP aux événements et hospitalités de match | ABS VIP Consulting',
         'Places premium, hospitalités, tables privées et accès difficiles à obtenir : événements sportifs, concerts, fashion weeks et soirées privées.'),
  'ar': ('دخول كبار الشخصيات إلى الفعاليات وضيافة المباريات | ABS VIP',
         'مقاعد مميزة، ضيافة، طاولات خاصة ودخول يصعب الحصول عليه إلى الفعاليات الرياضية والحفلات وأسابيع الموضة والحفلات الخاصة.'),
 },
 'adhesion': {
  'en': ('Concierge Membership: Access, Signature & Black Card | ABS VIP',
         'Three concierge memberships from £1,200 a year: Access, Signature and Black Card. A dedicated coordinator for your travel, lifestyle and family.'),
  'fr': ('Adhésion conciergerie : Access, Signature et Black Card | ABS VIP',
         'Trois adhésions à partir de 1 200 £ par an : Access, Signature et Black Card. Un coordinateur dédié pour vos voyages, votre quotidien et votre famille.'),
  'ar': ('عضوية الكونسيرج: Access وSignature وBlack Card | ABS VIP',
         'ثلاث عضويات تبدأ من 1,200 جنيه إسترليني سنويًا: Access وSignature وBlack Card. منسّق مخصص لسفركم ونمط حياتكم وعائلتكم.'),
 },
 'maison': {
  'en': ('About ABS VIP Consulting | Manchester-Based Private Concierge',
         'Founded by two childhood friends and led today by Abdoulaye, ABS VIP Consulting is a Manchester-based concierge built on discretion, excellence and wellness.'),
  'fr': ('La maison ABS VIP Consulting | Conciergerie privée basée à Manchester',
         'Fondée par deux amis d’enfance et dirigée aujourd’hui par Abdoulaye, ABS VIP Consulting est une conciergerie basée à Manchester : discrétion, excellence, bien-être.'),
  'ar': ('عن ABS VIP Consulting | كونسيرج خاص مقره مانشستر',
         'أسسها صديقا طفولة ويديرها اليوم عبدولاي، ABS VIP Consulting كونسيرج مقره مانشستر يقوم على التكتم والتميّز والرفاهية.'),
 },
 'contact': {
  'en': ('Contact ABS VIP Consulting | Concierge Requests, Day and Night',
         'Tell us what you need, where and when. Call +44 7490 900900, write on WhatsApp or send a request: a coordinator replies to you personally.'),
  'fr': ('Contacter ABS VIP Consulting | Vos demandes, de jour comme de nuit',
         'Dites-nous ce dont vous avez besoin, où et quand. Appelez le +33 6 79 90 90 90, écrivez sur WhatsApp ou envoyez une demande : un coordinateur vous répond personnellement.'),
  'ar': ('تواصلوا مع ABS VIP Consulting | طلباتكم ليلًا ونهارًا',
         'أخبرونا بما تحتاجونه وأين ومتى. اتصلوا على ‎+44 7490 900900 أو راسلونا عبر واتساب أو أرسلوا طلبًا: يرد عليكم منسّق شخصيًا.'),
 },
}

# ---------- détail de chaque service : « ce que nous organisons » ----------
EXTRA_T = {'en': 'What we arrange', 'fr': 'Ce que nous organisons', 'ar': 'ما ننظّمه لكم'}
EXTRA = {
 'jet': {
  'en': ['Private jets of every size, from light jets for short hops to long-range aircraft',
         'First and business class on scheduled flights when they suit you better',
         'Private terminals and fast-track at departure and arrival, where available',
         'Chauffeur transfers on both sides of the flight',
         'Catering, special requests and travel with family or staff'],
  'fr': ['Jets privés de toutes tailles, du jet léger pour les courts trajets au long-courrier',
         'Première et classe affaires sur vols réguliers quand c’est plus adapté',
         'Terminaux privés et accès coupe-file au départ et à l’arrivée, selon les aéroports',
         'Transferts avec chauffeur avant et après le vol',
         'Restauration à bord, demandes particulières, voyage en famille ou avec votre équipe'],
  'ar': ['طائرات خاصة بكل الأحجام، من الطائرات الخفيفة للرحلات القصيرة إلى الطائرات بعيدة المدى',
         'الدرجة الأولى ودرجة الأعمال على الرحلات المنتظمة عندما تكون أنسب لكم',
         'صالات خاصة ومسارات سريعة عند المغادرة والوصول، حيثما توفرت',
         'تنقل بسائق قبل الرحلة وبعدها',
         'الطعام على متن الطائرة والطلبات الخاصة والسفر مع العائلة أو الفريق'],
 },
 'chauffeur': {
  'en': ['Airport, station and stadium transfers',
         'A chauffeur by the hour, the day or the week',
         'Executive saloons, SUVs and people carriers',
         'Discreet drivers used to high-profile passengers',
         'Coordination with your flights, hotel and security team'],
  'fr': ['Transferts aéroport, gare et stade',
         'Un chauffeur à l’heure, à la journée ou à la semaine',
         'Berlines haut de gamme, SUV et vans',
         'Des chauffeurs discrets, habitués aux personnalités',
         'Coordination avec vos vols, votre hôtel et votre équipe de sécurité'],
  'ar': ['التنقل من وإلى المطارات والمحطات والملاعب',
         'سائق بالساعة أو باليوم أو بالأسبوع',
         'سيارات سيدان فاخرة وسيارات رياضية متعددة الاستخدامات وحافلات صغيرة',
         'سائقون متكتمون معتادون على الشخصيات العامة',
         'تنسيق مع رحلاتكم وفندقكم وفريق الحماية'],
 },
 'hotels': {
  'en': ['Palace hotels, suites and serviced residences',
         'Private villas and chalets, with staff on request',
         'Room preferences and arrival details arranged in advance',
         'Searching availability even at the busiest times of year',
         'Restaurant tables and spa bookings during your stay'],
  'fr': ['Palaces, suites et résidences avec services',
         'Villas et chalets privés, avec personnel sur demande',
         'Préférences de chambre et arrivée préparées à l’avance',
         'Recherche de disponibilités, même aux périodes les plus chargées',
         'Tables au restaurant et soins au spa pendant votre séjour'],
  'ar': ['فنادق القصور والأجنحة والشقق الفندقية',
         'فلل وشاليهات خاصة مع طاقم عند الطلب',
         'ترتيب تفضيلات الغرفة وتفاصيل الوصول مسبقًا',
         'البحث عن أماكن متاحة حتى في أكثر فترات السنة ازدحامًا',
         'حجز طاولات المطاعم وجلسات السبا خلال إقامتكم'],
 },
 'voyages': {
  'en': ['Itineraries built around your dates and your pace',
         'Yacht charters with crew',
         'Flights, villas, hotels and transfers in a single plan',
         'Restaurants, experiences and private visits',
         'One coordinator you can reach throughout the trip'],
  'fr': ['Un itinéraire construit autour de vos dates et de votre rythme',
         'Location de yacht avec équipage',
         'Vols, villas, hôtels et transferts réunis dans un seul plan',
         'Restaurants, expériences et visites privées',
         'Un coordinateur joignable pendant tout le voyage'],
  'ar': ['مسار مصمم حول مواعيدكم وإيقاعكم',
         'استئجار يخوت مع طاقمها',
         'الرحلات والفلل والفنادق والتنقلات في خطة واحدة',
         'مطاعم وتجارب وزيارات خاصة',
         'منسّق واحد يمكنكم التواصل معه طوال الرحلة'],
 },
 'protection': {
  'en': ['Close protection officers for individuals and families',
         'Security for travel, events and public appearances',
         'Secure transfers with experienced drivers',
         'Advance checks of venues and routes',
         'Coordination with your chauffeur, hotel and event teams'],
  'fr': ['Agents de protection rapprochée pour vous et votre famille',
         'Sécurité pendant vos déplacements, événements et apparitions publiques',
         'Transferts sécurisés avec des chauffeurs expérimentés',
         'Repérage des lieux et des itinéraires en amont',
         'Coordination avec votre chauffeur, votre hôtel et les équipes de l’événement'],
  'ar': ['عناصر حماية شخصية للأفراد والعائلات',
         'الأمن أثناء السفر والفعاليات والظهور العام',
         'تنقلات آمنة مع سائقين ذوي خبرة',
         'تفقّد مسبق للأماكن والمسارات',
         'تنسيق مع سائقكم وفندقكم وفرق تنظيم الفعاليات'],
 },
 'vip': {
  'en': ['Matchday hospitality and premium seats',
         'Concerts, award shows and fashion weeks',
         'Private tables at restaurants and clubs',
         'Grand Prix, tennis and major sporting events',
         'Private parties and invitations'],
  'fr': ['Hospitalités de match et places premium',
         'Concerts, cérémonies et fashion weeks',
         'Tables privées au restaurant et en club',
         'Grands Prix, tennis et grands événements sportifs',
         'Soirées et invitations privées'],
  'ar': ['ضيافة أيام المباريات ومقاعد مميزة',
         'الحفلات الموسيقية وحفلات الجوائز وأسابيع الموضة',
         'طاولات خاصة في المطاعم والنوادي',
         'سباقات الجائزة الكبرى والتنس والفعاليات الرياضية الكبرى',
         'الحفلات والدعوات الخاصة'],
 },
}

# ---------- petits textes ajoutés pour les nouvelles pages ----------
UI = {
 'sv.more':   {'en': 'Discover the service', 'fr': 'Découvrir le service', 'ar': 'اكتشفوا الخدمة'},
 'sv.others': {'en': 'Our other services', 'fr': 'Nos autres services', 'ar': 'خدماتنا الأخرى'},
 'bc.home':   {'en': 'Home', 'fr': 'Accueil', 'ar': 'الرئيسية'},
 'ft.journal':{'en': 'The Journal', 'fr': 'Le Journal (en anglais)', 'ar': 'المجلة (بالإنجليزية)'},
 'ft.site':   {'en': 'Explore', 'fr': 'Découvrir', 'ar': 'استكشفوا'},
 'bl.read':   {'en': 'Read the article', 'fr': 'Lire l’article', 'ar': 'اقرأوا المقال'},
 'bl.related':{'en': 'From the Journal', 'fr': 'Dans le Journal', 'ar': 'من المجلة'},
}

# ---------- description des photos (lue par Google et les lecteurs d'écran) ----------
ALT = {
 'jet':        {'en': 'Private jet ready for boarding at sunset, private jet charter by ABS VIP Consulting',
                'fr': 'Jet privé prêt à l’embarquement au coucher du soleil, location de jet privé par ABS VIP Consulting',
                'ar': 'طائرة خاصة جاهزة للصعود عند الغروب، استئجار طائرات خاصة مع ABS VIP Consulting'},
 'chauffeur':  {'en': 'Rear cabin of a chauffeur-driven luxury car at night, private chauffeur service',
                'fr': 'Habitacle arrière d’une voiture de luxe avec chauffeur, de nuit',
                'ar': 'المقصورة الخلفية لسيارة فاخرة بسائق خاص ليلًا'},
 'hotels':     {'en': 'Luxury private villa terrace with infinity pool overlooking the sea at night',
                'fr': 'Terrasse d’une villa privée de luxe avec piscine à débordement face à la mer, de nuit',
                'ar': 'شرفة فيلا خاصة فاخرة مع مسبح لا متناهٍ مطل على البحر ليلًا'},
 'voyages':    {'en': 'Dinner table on the deck of a luxury yacht at sunset, bespoke yacht holiday',
                'fr': 'Table dressée sur le pont d’un yacht de luxe au coucher du soleil',
                'ar': 'طاولة عشاء على سطح يخت فاخر عند الغروب'},
 'protection': {'en': 'Close protection officer waiting by a car outside a luxury hotel',
                'fr': 'Agent de protection rapprochée attendant près d’une voiture devant un hôtel de luxe',
                'ar': 'عنصر حماية شخصية ينتظر قرب سيارة أمام فندق فاخر'},
 'vip':        {'en': 'Football stadium at night seen from a private VIP hospitality box',
                'fr': 'Stade de football de nuit vu depuis une loge VIP',
                'ar': 'ملعب كرة قدم ليلًا من مقصورة كبار الشخصيات'},
}
