# -*- coding: utf-8 -*-
"""Pages « Confidentialité » et « Mentions légales » (anglais, français, arabe)."""
import markdown

UPDATED = {'en': 'Last updated: 18 December 2026', 'fr': 'Dernière mise à jour : 18 décembre 2026', 'ar': 'آخر تحديث: 18 ديسمبر 2026'}

PATHS = {
    'privacy': {'en': 'privacy/', 'fr': 'fr/confidentialite/', 'ar': 'ar/privacy/'},
    'legal': {'en': 'legal-notice/', 'fr': 'fr/mentions-legales/', 'ar': 'ar/legal-notice/'},
}

META = {
 'privacy': {
  'en': ('Privacy Policy | ABS VIP Consulting', 'How ABS VIP Consulting collects, uses and protects the personal information you share with us, and how to exercise your rights.', 'Privacy policy'),
  'fr': ('Politique de confidentialité | ABS VIP Consulting', 'Comment ABS VIP Consulting collecte, utilise et protège les informations personnelles que vous nous confiez, et comment exercer vos droits.', 'Politique de confidentialité'),
  'ar': ('سياسة الخصوصية | ABS VIP Consulting', 'كيف تجمع ABS VIP Consulting المعلومات الشخصية التي تشاركونها معنا وتستخدمها وتحميها، وكيف تمارسون حقوقكم.', 'سياسة الخصوصية'),
 },
 'legal': {
  'en': ('Legal Notice | ABS VIP Consulting', 'Publisher, hosting, intellectual property and terms of use of the ABS VIP Consulting website.', 'Legal notice'),
  'fr': ('Mentions légales | ABS VIP Consulting', 'Éditeur, hébergement, propriété intellectuelle et conditions d’utilisation du site ABS VIP Consulting.', 'Mentions légales'),
  'ar': ('الإشعار القانوني | ABS VIP Consulting', 'الناشر والاستضافة والملكية الفكرية وشروط استخدام موقع ABS VIP Consulting.', 'الإشعار القانوني'),
 },
}

TEXT = {
 'privacy': {
  'en': """
Discretion is at the heart of what we do. This policy explains what personal information we receive through this website and our direct channels, why we use it and how you can control it.

## Who we are

ABS VIP Consulting is a private concierge and lifestyle management service based in Manchester, United Kingdom. For any question about your personal information, write to [info@absvipconsulting.com](mailto:info@absvipconsulting.com).

## What we collect

- **When you send a request:** the services you need, dates and places, your name, your email address, your phone number if you give it, and your message.
- **When you contact us directly** by WhatsApp, phone or email: the information you choose to share.
- **When you use a service:** the details needed to organise it, for example passenger names and passport details for a flight, or the guests attending an event.

We do not ask for more than a request requires.

## Why we use it

- To reply to your request and prepare a proposal.
- To organise the services you ask for and keep you informed.
- To manage our relationship with you, including a membership.
- To meet our legal obligations.

We use your information because it is needed to take steps at your request before a contract and to perform that contract, because of our legitimate interest in replying to enquiries, or because you have agreed to it.

## Who we share it with

Only with the people needed to deliver a service you have requested, for example an aircraft operator, a hotel, a chauffeur, a security provider or an event venue, and only the details each of them needs. If our contact form sends your request by email through a form-processing service, that service handles it on our behalf. Messages sent by WhatsApp are also subject to WhatsApp's own terms.

We never sell your information and never share it for advertising.

## How long we keep it

As long as needed to handle your request and our relationship with you, then for the period required by law. You can ask us to delete it at any time, subject to our legal obligations.

## Cookies and browser storage

This website does not use advertising or audience measurement cookies. For the duration of your visit only, your browser remembers whether the introduction has already been shown. Fonts are loaded from Google Fonts, which receives your IP address to deliver them. The website is hosted by GitHub, which keeps technical logs.

## Your rights

You can ask to access, correct or delete your information, to restrict or object to its use, and to receive it in a portable format. Write to [info@absvipconsulting.com](mailto:info@absvipconsulting.com). If you are not satisfied with our answer, you can contact the Information Commissioner's Office (ICO) in the United Kingdom, or the data protection authority of your country, such as the CNIL in France.
""",
  'fr': """
La discrétion est au cœur de notre métier. Cette politique explique quelles informations personnelles nous recevons par ce site et nos canaux directs, pourquoi nous les utilisons et comment vous pouvez les maîtriser.

## Qui sommes-nous

ABS VIP Consulting est une conciergerie privée et un service de lifestyle management basés à Manchester, au Royaume-Uni. Pour toute question sur vos informations personnelles, écrivez à [info@absvipconsulting.com](mailto:info@absvipconsulting.com).

## Ce que nous recueillons

- **Quand vous envoyez une demande :** les services souhaités, les dates et lieux, votre nom, votre adresse e-mail, votre téléphone si vous le donnez, et votre message.
- **Quand vous nous contactez directement** par WhatsApp, téléphone ou e-mail : les informations que vous choisissez de partager.
- **Quand vous utilisez un service :** les éléments nécessaires pour l’organiser, par exemple le nom et le passeport des passagers d’un vol, ou les invités d’un événement.

Nous ne demandons jamais plus que ce qu’une demande exige.

## Pourquoi nous les utilisons

- Pour répondre à votre demande et préparer une proposition.
- Pour organiser les services demandés et vous tenir informé.
- Pour gérer notre relation, y compris une adhésion.
- Pour respecter nos obligations légales.

Nous utilisons vos informations parce qu’elles sont nécessaires aux mesures prises à votre demande avant un contrat et à son exécution, au titre de notre intérêt légitime à répondre aux demandes, ou parce que vous y avez consenti.

## Avec qui nous les partageons

Uniquement avec les personnes nécessaires à un service que vous avez demandé, par exemple un opérateur aérien, un hôtel, un chauffeur, un prestataire de sécurité ou le lieu d’un événement, et seulement les éléments dont chacun a besoin. Si notre formulaire transmet votre demande par e-mail via un service d’envoi de formulaires, ce service la traite pour notre compte. Les messages envoyés par WhatsApp relèvent aussi des conditions de WhatsApp.

Nous ne vendons jamais vos informations et ne les partageons jamais à des fins publicitaires.

## Combien de temps nous les gardons

Le temps nécessaire pour traiter votre demande et notre relation, puis pendant la durée imposée par la loi. Vous pouvez demander leur suppression à tout moment, sous réserve de nos obligations légales.

## Cookies et stockage dans le navigateur

Ce site n’utilise aucun cookie publicitaire ni de mesure d’audience. Pendant votre visite uniquement, votre navigateur retient si l’introduction a déjà été vue. Les polices de caractères sont chargées depuis Google Fonts, qui reçoit votre adresse IP pour les fournir. Le site est hébergé par GitHub, qui conserve des journaux techniques.

## Vos droits

Vous pouvez demander l’accès à vos informations, leur rectification ou leur suppression, limiter leur utilisation ou vous y opposer, et les recevoir dans un format portable. Écrivez à [info@absvipconsulting.com](mailto:info@absvipconsulting.com). Si notre réponse ne vous satisfait pas, vous pouvez saisir l’Information Commissioner’s Office (ICO) au Royaume-Uni, ou l’autorité de votre pays, comme la CNIL en France.
""",
  'ar': """
التكتم في صميم عملنا. توضح هذه السياسة المعلومات الشخصية التي نتلقاها عبر هذا الموقع وقنواتنا المباشرة، ولماذا نستخدمها، وكيف يمكنكم التحكم بها.

## من نحن

ABS VIP Consulting خدمة كونسيرج خاصة وإدارة لنمط الحياة مقرها مانشستر في المملكة المتحدة. لأي سؤال حول معلوماتكم الشخصية، راسلونا على [info@absvipconsulting.com](mailto:info@absvipconsulting.com).

## ما الذي نجمعه

- **عند إرسال طلب:** الخدمات المطلوبة، التواريخ والأماكن، اسمكم، بريدكم الإلكتروني، رقم هاتفكم إن قدمتموه، ورسالتكم.
- **عند التواصل معنا مباشرة** عبر واتساب أو الهاتف أو البريد الإلكتروني: المعلومات التي تختارون مشاركتها.
- **عند استخدام خدمة:** التفاصيل اللازمة لتنظيمها، مثل أسماء الركاب وبيانات جوازات سفرهم لرحلة جوية، أو الضيوف المدعوين إلى فعالية.

لا نطلب أبدًا أكثر مما يتطلبه الطلب.

## لماذا نستخدمها

- للرد على طلبكم وإعداد عرض.
- لتنظيم الخدمات التي تطلبونها وإبقائكم على اطلاع.
- لإدارة علاقتنا معكم، بما في ذلك العضوية.
- للوفاء بالتزاماتنا القانونية.

نستخدم معلوماتكم لأنها ضرورية للخطوات المتخذة بطلب منكم قبل العقد ولتنفيذه، أو لمصلحتنا المشروعة في الرد على الاستفسارات، أو لأنكم وافقتم على ذلك.

## مع من نشاركها

فقط مع الأشخاص الضروريين لتقديم خدمة طلبتموها، مثل مشغّل طائرة أو فندق أو سائق أو مزوّد أمن أو مكان فعالية، وفقط التفاصيل التي يحتاجها كل منهم. وإذا أرسل نموذج التواصل طلبكم بالبريد الإلكتروني عبر خدمة لمعالجة النماذج، فإن هذه الخدمة تعالجه نيابة عنا. كما تخضع الرسائل المرسلة عبر واتساب لشروط واتساب.

لا نبيع معلوماتكم أبدًا ولا نشاركها لأغراض إعلانية.

## مدة الاحتفاظ بها

طالما كان ذلك ضروريًا لمعالجة طلبكم وعلاقتنا معكم، ثم للمدة التي يفرضها القانون. يمكنكم طلب حذفها في أي وقت، مع مراعاة التزاماتنا القانونية.

## ملفات تعريف الارتباط والتخزين في المتصفح

لا يستخدم هذا الموقع ملفات تعريف ارتباط إعلانية أو لقياس الجمهور. خلال زيارتكم فقط، يتذكر متصفحكم ما إذا كانت المقدمة قد عُرضت. تُحمَّل الخطوط من Google Fonts التي تتلقى عنوان IP الخاص بكم لتقديمها. والموقع مستضاف لدى GitHub التي تحتفظ بسجلات تقنية.

## حقوقكم

يمكنكم طلب الاطلاع على معلوماتكم أو تصحيحها أو حذفها، أو تقييد استخدامها أو الاعتراض عليه، أو الحصول عليها بصيغة قابلة للنقل. راسلونا على [info@absvipconsulting.com](mailto:info@absvipconsulting.com). وإذا لم يرضكم ردّنا، يمكنكم التواصل مع مكتب مفوض المعلومات (ICO) في المملكة المتحدة أو مع سلطة حماية البيانات في بلدكم.
""",
 },
 'legal': {
  'en': """
## Publisher

This website is published by **ABS VIP Consulting**, a private concierge and lifestyle management service based in Manchester, United Kingdom. Company registered in England and Wales, company number 12366158.

- Email: [info@absvipconsulting.com](mailto:info@absvipconsulting.com)
- Phone (UK): +44 7 490 900 900
- Phone (France): +33 6 79 90 90 90
- Publication director: Abdoulaye, founder

## Hosting

GitHub Pages, provided by GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, United States.

## Intellectual property

The texts, images, logo and design of this website belong to ABS VIP Consulting. They may not be reproduced, in whole or in part, without written permission.

Names of clubs, competitions, events and brands mentioned on this website belong to their respective owners. Their mention is for information only and does not imply any partnership or endorsement, unless stated otherwise.

## Information and liability

The information on this website is general and may change. Services are subject to availability and to the conditions of the partners who provide them, and are confirmed in writing for each request. Articles in the Journal are for information only and do not replace professional legal, tax or security advice.

## Personal information

How we handle personal information is explained in our [privacy policy](privacy/).
""",
  'fr': """
## Éditeur

Ce site est édité par **ABS VIP Consulting**, conciergerie privée et service de lifestyle management basés à Manchester, au Royaume-Uni. Société immatriculée en Angleterre et au Pays de Galles sous le numéro 12366158.

- E-mail : [info@absvipconsulting.com](mailto:info@absvipconsulting.com)
- Téléphone (Royaume-Uni) : +44 7 490 900 900
- Téléphone (France) : +33 6 79 90 90 90
- Directeur de la publication : Abdoulaye, fondateur

## Hébergement

GitHub Pages, service de GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.

## Propriété intellectuelle

Les textes, images, logo et la conception de ce site appartiennent à ABS VIP Consulting. Toute reproduction, totale ou partielle, est interdite sans autorisation écrite.

Les noms de clubs, compétitions, événements et marques cités sur ce site appartiennent à leurs propriétaires respectifs. Leur mention est purement informative et n’implique aucun partenariat ni soutien, sauf mention contraire.

## Informations et responsabilité

Les informations de ce site sont générales et peuvent évoluer. Les services dépendent des disponibilités et des conditions des partenaires qui les fournissent, et sont confirmés par écrit pour chaque demande. Les articles du Journal sont fournis à titre informatif et ne remplacent pas un conseil juridique, fiscal ou de sécurité.

## Informations personnelles

Le traitement de vos informations personnelles est expliqué dans notre [politique de confidentialité](fr/confidentialite/).
""",
  'ar': """
## الناشر

ينشر هذا الموقع **ABS VIP Consulting**، خدمة كونسيرج خاصة وإدارة لنمط الحياة مقرها مانشستر في المملكة المتحدة. شركة مسجّلة في إنجلترا وويلز تحت الرقم 12366158.

- البريد الإلكتروني: [info@absvipconsulting.com](mailto:info@absvipconsulting.com)
- الهاتف (المملكة المتحدة): ‎+44 7 490 900 900
- الهاتف (فرنسا): ‎+33 6 79 90 90 90
- مدير النشر: عبدولاي، المؤسس

## الاستضافة

GitHub Pages، خدمة تقدمها GitHub, Inc.، ‏88 Colin P. Kelly Jr. Street، سان فرانسيسكو، كاليفورنيا 94107، الولايات المتحدة.

## الملكية الفكرية

النصوص والصور والشعار وتصميم هذا الموقع ملك لـ ABS VIP Consulting. يُمنع نسخها كليًا أو جزئيًا دون إذن خطي.

أسماء الأندية والمسابقات والفعاليات والعلامات التجارية المذكورة في هذا الموقع ملك لأصحابها. ذكرها لأغراض إعلامية فقط ولا يعني أي شراكة أو تأييد ما لم يُذكر خلاف ذلك.

## المعلومات والمسؤولية

المعلومات الواردة في هذا الموقع عامة وقد تتغير. تخضع الخدمات للتوافر ولشروط الشركاء الذين يقدمونها، وتُؤكَّد كتابيًا لكل طلب. مقالات المجلة لأغراض إعلامية فقط ولا تغني عن الاستشارة القانونية أو الضريبية أو الأمنية.

## المعلومات الشخصية

نوضح كيفية تعاملنا مع المعلومات الشخصية في [سياسة الخصوصية](ar/privacy/).
""",
 },
}

def page_html(kind, l, home_label, home_url):
    title = META[kind][l][2]
    body = markdown.markdown(TEXT[kind][l].strip(), extensions=['extra', 'sane_lists'])
    return f'''
  <header class="phead">
    <div class="wrap narrow">
      <nav class="crumbs" aria-label="{home_label}"><a href="{home_url}">{home_label}</a></nav>
      <h1>{title}</h1>
      <p class="meta">{UPDATED[l]}</p>
    </div>
  </header>
  <div class="wrap narrow post-b legal-b">{body}</div>'''

def build_all(G):
    for kind in ('privacy', 'legal'):
        for l in G.C.LANGS:
            p = PATHS[kind][l]
            G.build(None, l, custom={
                'path': p, 'title': META[kind][l][0], 'desc': META[kind][l][1],
                'html': page_html(kind, l, G.tr(l, 'bc.home'), G.url('accueil', l)) + '<div style="height:clamp(60px,8vw,110px)"></div>',
                'og': 'img/og/home.jpg', 'type': 'website', 'alts': PATHS[kind], 'noendcta': True,
                'ld': [G.crumbs_ld([(G.tr(l, 'bc.home'), G.url('accueil', l)), (META[kind][l][2], p)])]})
