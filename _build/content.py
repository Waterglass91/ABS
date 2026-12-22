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
  'en': ('Luxury Concierge in Manchester | ABS VIP Consulting',
         'Manchester-based private concierge for footballers, families and executives. Arrange travel, chauffeurs and VIP hospitality with one dedicated contact.'),
  'fr': ('Conciergerie de luxe à Manchester | ABS VIP Consulting',
         'Conciergerie privée basée à Manchester pour footballeurs, familles et dirigeants : voyages, chauffeurs et hospitalités VIP avec un seul interlocuteur dédié.'),
  'ar': ('كونسيرج فاخر في مانشستر | ABS VIP Consulting',
         'كونسيرج خاص مقره مانشستر للاعبي كرة القدم والعائلات ورجال الأعمال: السفر والسائقون وضيافة كبار الشخصيات مع منسّق واحد مخصص لكم.'),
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

# ---------- formulaire de contact ----------
# Clé Web3Forms (gratuite, sur web3forms.com, avec l'adresse qui doit recevoir les demandes).
# Vide : le formulaire propose d'envoyer la demande par WhatsApp ou par e-mail, déjà rédigée.
FORM_KEY = 'faff9be0-d9e9-422b-8236-8cb13bc99cc8'

# ---------- « À Manchester » : détail local de chaque service (avant le premier bouton) ----------
MANC_T = {'en': 'In Manchester', 'fr': 'À Manchester', 'ar': 'في مانشستر'}
MANC = {
 'jet': {
  'en': 'Most of our private flights leave from Manchester Airport, a short drive from Cheshire and the city centre. Tell us the route, the date, the number of passengers and the luggage: we compare suitable aircraft and come back with a clear proposal showing the aircraft, the flight time, any positioning and the airport fees. A chauffeur takes you to the airport at the right time and another meets you on arrival.',
  'fr': 'La plupart de nos vols privés partent de l’aéroport de Manchester, à quelques minutes du Cheshire et du centre-ville. Indiquez-nous le trajet, la date, le nombre de passagers et les bagages : nous comparons les appareils adaptés et revenons vers vous avec une proposition claire, qui détaille l’appareil, le temps de vol, l’éventuel positionnement et les frais d’aéroport. Un chauffeur vous conduit à l’aéroport au bon moment et un autre vous attend à l’arrivée.',
  'ar': 'تنطلق معظم رحلاتنا الخاصة من مطار مانشستر، على بعد مسافة قصيرة بالسيارة من تشيشير ووسط المدينة. أخبرونا بالمسار والتاريخ وعدد الركاب والأمتعة: نقارن الطائرات المناسبة ونعود إليكم بعرض واضح يبيّن الطائرة ومدة الرحلة وكلفة نقل الطائرة إن وُجدت ورسوم المطار. يوصلكم سائق إلى المطار في الوقت المناسب ويستقبلكم آخر عند الوصول.'},
 'chauffeur': {
  'en': 'At Manchester Airport, your chauffeur follows your flight and waits for you in the arrivals hall, or at the private aviation terminal if you fly privately. If the flight is delayed, the pick-up time moves with it: you have nothing to rearrange. The same driver can then stay with you for the day, between the training ground, meetings, school runs, shopping and dinner in town.',
  'fr': 'À l’aéroport de Manchester, votre chauffeur suit votre vol et vous attend dans le hall des arrivées, ou au terminal d’aviation privée si vous voyagez en jet. Si le vol a du retard, l’heure de prise en charge suit : vous n’avez rien à réorganiser. Le même chauffeur peut ensuite rester avec vous toute la journée, entre le centre d’entraînement, vos rendez-vous, l’école des enfants, le shopping et le dîner en ville.',
  'ar': 'في مطار مانشستر، يتابع سائقكم رحلتكم وينتظركم في صالة الوصول، أو في صالة الطيران الخاص إذا كنتم على متن طائرة خاصة. إذا تأخرت الرحلة يتغير موعد الاستقبال معها: لا شيء عليكم إعادة ترتيبه. ويمكن للسائق نفسه أن يبقى معكم طوال اليوم، بين مركز التدريب والاجتماعات والمدرسة والتسوق والعشاء في المدينة.'},
 'hotels': {
  'en': 'For families arriving in Manchester, we often start with a serviced apartment or a long-stay suite while you look for a permanent home: privacy, secure parking, space for the children and services on site such as housekeeping or a gym. For shorter visits, we choose the right hotel in the city centre or a quieter country house hotel in Cheshire.',
  'fr': 'Pour les familles qui arrivent à Manchester, nous commençons souvent par un appartement avec services ou une suite en long séjour, le temps de trouver un logement définitif : intimité, parking sécurisé, de la place pour les enfants et des services sur place comme le ménage ou une salle de sport. Pour un séjour plus court, nous choisissons le bon hôtel en centre-ville ou un manoir plus calme dans le Cheshire.',
  'ar': 'للعائلات التي تصل إلى مانشستر، نبدأ غالبًا بشقة فندقية أو جناح للإقامة الطويلة ريثما تجدون منزلًا دائمًا: خصوصية، موقف سيارات آمن، مساحة للأطفال وخدمات في المكان مثل التنظيف أو النادي الرياضي. وللزيارات القصيرة، نختار الفندق المناسب في وسط المدينة أو فندقًا ريفيًا أهدأ في تشيشير.'},
 'voyages': {
  'en': 'Many of our clients travel during the winter break or the summer off-season, often at short notice once the fixture list is confirmed. A typical trip leaves Manchester on a private or scheduled flight to Dubai, the Maldives or the Caribbean, with transfers, villa or hotel, restaurants and activities arranged before you land, and a return timed around the first training session.',
  'fr': 'Beaucoup de nos clients partent pendant la trêve hivernale ou l’intersaison d’été, souvent au dernier moment, une fois le calendrier des matchs connu. Un voyage type part de Manchester en jet privé ou en vol régulier vers Dubaï, les Maldives ou les Caraïbes, avec transferts, villa ou hôtel, restaurants et activités réservés avant l’atterrissage, et un retour calé sur la reprise de l’entraînement.',
  'ar': 'يسافر كثير من عملائنا خلال العطلة الشتوية أو فترة ما بين المواسم في الصيف، وغالبًا في اللحظة الأخيرة بعد تأكيد جدول المباريات. تنطلق الرحلة النموذجية من مانشستر على طائرة خاصة أو رحلة منتظمة إلى دبي أو جزر المالديف أو الكاريبي، مع التنقلات والفيلا أو الفندق والمطاعم والأنشطة المحجوزة قبل الهبوط، وعودة مضبوطة على موعد استئناف التدريب.'},
 'protection': {
  'en': 'For an arrival in Manchester, a signing, a public appearance or a busy matchday, we plan protection with licensed partners: who meets you at the airport, which entrance you use, where the car waits and who is responsible for each step. You keep a single contact, your coordinator, while licensed officers handle security on the ground.',
  'fr': 'Pour une arrivée à Manchester, une signature, une apparition publique ou un jour de match chargé, nous organisons la protection avec des partenaires agréés : qui vous accueille à l’aéroport, par quelle entrée vous passez, où attend la voiture et qui est responsable de chaque étape. Vous gardez un seul interlocuteur, votre coordinateur, tandis que des agents agréés assurent la sécurité sur le terrain.',
  'ar': 'عند الوصول إلى مانشستر أو توقيع عقد أو ظهور عام أو يوم مباراة مزدحم، ننظم الحماية مع شركاء مرخّصين: من يستقبلكم في المطار، وأي مدخل تستخدمون، وأين تنتظر السيارة، ومن المسؤول عن كل خطوة. يبقى لكم محاور واحد هو منسّقكم، بينما يتولى عناصر مرخّصون الأمن على الأرض.'},
 'vip': {
  'en': 'In Manchester, we arrange official hospitality for football at the city’s major stadiums, as well as concerts and big fight nights. Depending on the package, it can include a private box or a lounge, dining, premium seats and parking. We add the chauffeur and, after the event, the journey home, so that you never wait in the crowd.',
  'fr': 'À Manchester, nous organisons les hospitalités officielles dans les grands stades de football de la ville, ainsi que pour les concerts et les grandes soirées de boxe. Selon la formule, elles peuvent inclure une loge privée ou un salon, le repas, des places premium et le parking. Nous ajoutons le chauffeur et, après l’événement, le retour, pour que vous n’attendiez jamais dans la foule.',
  'ar': 'في مانشستر، ننظم الضيافة الرسمية في ملاعب كرة القدم الكبرى في المدينة، وكذلك الحفلات الموسيقية وأمسيات الملاكمة الكبرى. وبحسب الباقة، قد تشمل مقصورة خاصة أو صالة وعشاء ومقاعد مميزة وموقف سيارات. ونضيف السائق، وبعد الفعالية رحلة العودة، كي لا تنتظروا أبدًا وسط الحشود.'},
}

# ---------- page « installation des footballeurs à Manchester » (7e service) ----------
RELO = {
 'title': {'en': 'Footballer relocation to Manchester', 'fr': 'Installation des footballeurs à Manchester', 'ar': 'انتقال لاعبي كرة القدم إلى مانشستر'},
 'short': {'en': 'Your arrival in Manchester, organised around your training schedule.', 'fr': 'Votre arrivée à Manchester, organisée autour de vos entraînements.', 'ar': 'وصولكم إلى مانشستر، منظَّم حول مواعيد تدريباتكم.'},
 'long': {
  'en': ['Moving to Manchester for a new club? Tell us when you arrive, who is travelling and what your family needs in the first week. Your coordinator can arrange temporary accommodation, airport transfers, property viewings and school visits around your training schedule.',
         'One coordinator, speaking English or French, follows your family from the first night to the day you move into your new home, and stays available afterwards for everything else.'],
  'fr': ['Vous rejoignez un club à Manchester ? Dites-nous quand vous arrivez, qui voyage avec vous et ce dont votre famille a besoin la première semaine. Votre coordinateur organise le logement temporaire, les transferts depuis l’aéroport, les visites de maisons et d’écoles, autour de vos entraînements.',
         'Un seul coordinateur, francophone ou anglophone, accompagne votre famille de la première nuit jusqu’à l’emménagement dans votre nouvelle maison, et reste disponible ensuite pour tout le reste.'],
  'ar': ['هل تنتقلون إلى مانشستر للانضمام إلى نادٍ جديد؟ أخبرونا بموعد وصولكم ومن يرافقكم وما تحتاجه عائلتكم في الأسبوع الأول. ينظم منسّقكم السكن المؤقت والتنقل من المطار وزيارات المنازل والمدارس حول مواعيد تدريباتكم.',
         'منسّق واحد، يتحدث الإنجليزية أو الفرنسية، يرافق عائلتكم من الليلة الأولى حتى الانتقال إلى منزلكم الجديد، ويبقى متاحًا بعد ذلك لكل ما تحتاجونه.'],
 },
 'ticks': {
  'en': ['Temporary accommodation: serviced apartment, long-stay suite or rental', 'Airport arrival, chauffeur and cars for the first weeks',
         'Property search and viewings in Manchester and Cheshire, around training', 'School visits, childcare and family appointments',
         'Moving day, household staff and a security review of the new home'],
  'fr': ['Logement temporaire : appartement avec services, suite en long séjour ou location', 'Accueil à l’aéroport, chauffeur et voitures les premières semaines',
         'Recherche et visites de maisons à Manchester et dans le Cheshire, autour des entraînements', 'Visites d’écoles, garde d’enfants et rendez-vous de la famille',
         'Jour du déménagement, personnel de maison et audit de sécurité du nouveau logement'],
  'ar': ['سكن مؤقت: شقة فندقية أو جناح للإقامة الطويلة أو إيجار', 'الاستقبال في المطار والسائق والسيارات في الأسابيع الأولى',
         'البحث عن منزل وزيارته في مانشستر وتشيشير حول مواعيد التدريب', 'زيارات المدارس ورعاية الأطفال ومواعيد العائلة',
         'يوم الانتقال وطاقم المنزل ومراجعة أمن المنزل الجديد'],
 },
 'steps_t': {'en': 'How your move is organised', 'fr': 'Comment s’organise votre installation', 'ar': 'كيف ننظم انتقالكم'},
 'steps': {
  'en': [('Before you arrive', 'You share your dates, your family and your priorities. We prepare the temporary home, the airport arrival and the first days.'),
         ('The first week', 'Your chauffeur meets you at the airport. We help with the essentials: phone, first appointments and the places you will need nearby.'),
         ('Finding your home', 'We shortlist properties, arrange viewings around training and accompany you or your family to each one.'),
         ('Family life', 'School visits, childcare, doctors and the first family outings, so that everyone settles in, not only the player.'),
         ('Moving in', 'Moving day, household staff if you need them, and a security review of the new home.')],
  'fr': [('Avant votre arrivée', 'Vous nous indiquez vos dates, votre famille et vos priorités. Nous préparons le logement temporaire, l’arrivée à l’aéroport et les premiers jours.'),
         ('La première semaine', 'Votre chauffeur vous accueille à l’aéroport. Nous vous aidons pour l’essentiel : téléphone, premiers rendez-vous et adresses utiles à proximité.'),
         ('Trouver votre maison', 'Nous sélectionnons des biens, organisons les visites autour des entraînements et vous accompagnons, vous ou votre famille, à chacune.'),
         ('La vie de famille', 'Visites d’écoles, garde d’enfants, médecins et premières sorties en famille, pour que chacun s’installe, pas seulement le joueur.'),
         ('L’emménagement', 'Le jour du déménagement, le personnel de maison si vous en avez besoin, et un audit de sécurité du nouveau logement.')],
  'ar': [('قبل وصولكم', 'تخبروننا بمواعيدكم وعائلتكم وأولوياتكم. نجهّز السكن المؤقت والاستقبال في المطار والأيام الأولى.'),
         ('الأسبوع الأول', 'يستقبلكم سائقكم في المطار. نساعدكم في الأساسيات: الهاتف والمواعيد الأولى والأماكن التي تحتاجونها بالقرب منكم.'),
         ('العثور على منزلكم', 'نختار العقارات وننظم الزيارات حول مواعيد التدريب ونرافقكم أو نرافق عائلتكم في كل زيارة.'),
         ('حياة العائلة', 'زيارات المدارس ورعاية الأطفال والأطباء وأولى النزهات العائلية، كي يستقر الجميع وليس اللاعب وحده.'),
         ('الانتقال إلى المنزل', 'يوم الانتقال، وطاقم المنزل إن احتجتم إليه، ومراجعة أمن المنزل الجديد.')],
 },
 'terms_t': {'en': 'Timing and fees', 'fr': 'Délais et tarifs', 'ar': 'المواعيد والتكلفة'},
 'terms': {
  'en': 'Contact us as soon as the transfer is confirmed: the earlier we know, the more choice there is for temporary homes and school places. Each relocation is quoted after a first conversation, based on your dates and needs, before any commitment. Once you are settled, it can continue with a membership for ongoing support.',
  'fr': 'Contactez-nous dès que le transfert est confirmé : plus tôt nous le savons, plus le choix est large pour le logement temporaire et les places en école. Chaque installation fait l’objet d’un devis après un premier échange, selon vos dates et vos besoins, avant tout engagement. Une fois installé, l’accompagnement peut se poursuivre avec une adhésion.',
  'ar': 'تواصلوا معنا بمجرد تأكيد الانتقال: كلما عرفنا مبكرًا اتسع الخيار في السكن المؤقت والمقاعد المدرسية. لكل انتقال عرض سعر بعد محادثة أولى، بحسب مواعيدكم واحتياجاتكم، قبل أي التزام. وبعد استقراركم، يمكن أن تستمر المرافقة من خلال العضوية.'},
 'cta': {'en': 'Plan my move to Manchester', 'fr': 'Préparer mon arrivée à Manchester', 'ar': 'خطّطوا لانتقالي إلى مانشستر'},
 'member': {'en': 'Discover the memberships', 'fr': 'Découvrir les adhésions', 'ar': 'اكتشفوا العضويات'},
}
META['relocation'] = {
 'en': ('Footballer Relocation to Manchester | ABS VIP Consulting',
        'Moving to Manchester for a new club? Temporary home, airport arrival, property viewings, schools and security, organised around your training schedule.'),
 'fr': ('Installation des footballeurs à Manchester | ABS VIP Consulting',
        'Vous rejoignez un club à Manchester ? Logement temporaire, arrivée à l’aéroport, visites de maisons, écoles et sécurité, organisés autour de vos entraînements.'),
 'ar': ('انتقال لاعبي كرة القدم إلى مانشستر | ABS VIP Consulting',
        'تنتقلون إلى مانشستر للانضمام إلى نادٍ جديد؟ سكن مؤقت، استقبال في المطار، زيارة منازل، مدارس وأمن، كل ذلك حول مواعيد تدريباتكم.'),
}
ALT['relocation'] = {'en': 'Private office overlooking Manchester townhouses at night, planning a footballer’s relocation',
                     'fr': 'Bureau privé donnant sur des maisons de ville de Manchester, de nuit',
                     'ar': 'مكتب خاص يطل على منازل في مانشستر ليلًا'}
SERVICES.append({'k': 'relocation', 'img': 'bureau', 'need': 'move', 'slug': {'en': 'footballer-relocation', 'fr': 'installation-footballeurs', 'ar': 'footballer-relocation'}})
