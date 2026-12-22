# -*- coding: utf-8 -*-
"""Génère le site ABS VIP Consulting en vraies pages (une adresse par page et par langue).

    python3 gen.py            -> dist/       (à publier)
    python3 gen.py test       -> dist-test/  (polices locales, pour les essais)
"""
import copy, hashlib, html, json, os, re, shutil, subprocess, sys
from bs4 import BeautifulSoup, NavigableString
sys.path.insert(0, os.path.dirname(__file__))
import content as C

HERE = os.path.dirname(os.path.abspath(__file__))
S = os.path.join(HERE, 'site')
TEST = len(sys.argv) > 1 and sys.argv[1] == 'test'
OUT = os.path.join(HERE, 'dist-test' if TEST else 'dist')

# ---------- données des textes (i18n.js) ----------
dump = subprocess.run(['node', '-e', """
const fs=require('fs'),vm=require('vm');const c={};vm.createContext(c);
vm.runInContext(fs.readFileSync(process.argv[1],'utf8')+';this.__o={I18N,SERVICES,MAIN,OTHER}',c);
process.stdout.write(JSON.stringify(c.__o));""", os.path.join(S, 'i18n.js')], capture_output=True, text=True, check=True).stdout
D = json.loads(dump)
I18N, SV, MAIN, OTHER = D['I18N'], D['SERVICES'], D['MAIN'], D['OTHER']
for k, v in C.UI.items():
    for l in C.LANGS: I18N[l][k] = v[l]

def tr(l, k):
    return I18N[l].get(k) or I18N['fr'].get(k) or ''

def strip(s):
    return re.sub(r'<[^>]+>', '', s)

def h(s):
    return html.escape(s, quote=True)

# ---------- fichiers communs ----------
def vhash(f):
    return hashlib.sha1(open(os.path.join(S, f), 'rb').read()).hexdigest()[:8]
V = {f: vhash(f) for f in ('style.css', 'i18n.js', 'app.js')}
SRC = open(os.path.join(S, 'index.src.html')).read()
INTRO_CSS = open(os.path.join(S, 'intro0.css')).read()
INTRO_HTML = open(os.path.join(S, 'intro0.html')).read()
INTRO_JS = open(os.path.join(S, 'intro0.js')).read()
FONTS_AR = 'https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=IBM+Plex+Sans+Arabic:wght@400;500&display=swap'
LOCALE = {'en': 'en_GB', 'fr': 'fr_FR', 'ar': 'ar_AE'}
SOCIAL = ['https://www.instagram.com/absvipconsulting/', 'https://facebook.com/AbsVipConsulting/',
          'https://www.tiktok.com/@absvipconsulting', 'https://www.youtube.com/channel/UCLRfExOGpiOmGDnj7E2m4eQ']
SVC_BY_K = {s['k']: s for s in C.SERVICES}

# objets du bureau -> page qu'ils ouvrent (même ordre que ITEMS dans app.js)
DESK = [('house', 'maison', None), ('jet', None, 'jet'), ('trip', None, 'voyages'), ('member', 'adhesion', None),
        ('car', None, 'chauffeur'), ('sec', None, 'protection'), ('hotel', None, 'hotels'), ('vip', None, 'vip'),
        ('contact', 'contact', None)]

def url(page, l, svc=None):
    p = C.path(page, l, SVC_BY_K[svc] if svc else None)
    return p if p else './'

def absu(p):
    return C.SITE + '/' + ('' if p == './' else p)

def depth(p):
    return 0 if p in ('', './') else p.strip('/').count('/') + 1

ORG = {
    '@type': 'Organization', '@id': C.SITE + '/#org', 'name': 'ABS VIP Consulting',
    'url': C.SITE + '/', 'logo': C.SITE + '/img/logo-512.png', 'image': C.SITE + '/img/og/home.jpg',
    'description': 'Exclusive lifestyle management and worldwide private assistance, based in Manchester.',
    'slogan': 'You ask, we orchestrate.', 'email': 'info@absvipconsulting.com',
    'telephone': '+44 7490 900900',
    'contactPoint': [{'@type': 'ContactPoint', 'telephone': '+44 7490 900900', 'contactType': 'customer service', 'areaServed': 'GB', 'availableLanguage': ['English', 'French', 'Arabic']},
                     {'@type': 'ContactPoint', 'telephone': '+33 6 79 90 90 90', 'contactType': 'customer service', 'areaServed': 'FR', 'availableLanguage': ['French', 'English']}],
    'address': {'@type': 'PostalAddress', 'addressLocality': 'Manchester', 'addressCountry': 'GB'},
    'areaServed': ['Manchester', 'London', 'Paris', 'Dubai', 'Miami', 'Worldwide'],
    'knowsAbout': ['Luxury concierge', 'Lifestyle management', 'Private jet charter', 'Private chauffeur', 'Close protection', 'VIP hospitality', 'Footballer relocation'],
    'founder': {'@type': 'Person', 'name': 'Abdoulaye'},
    'sameAs': SOCIAL,
}

def jsonld(objs):
    return '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': objs}, ensure_ascii=False) + '</script>'

def crumbs_ld(items):
    return {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': absu(u)} for i, (n, u) in enumerate(items)]}

# ---------- construction d'une page ----------
ALL = []   # (chemin, {lang: chemin}) pour le plan du site
POSTS = []  # articles du Journal (blog.py)

def build(page, l, svc=None, custom=None):
    """custom = dict(path, title, desc, html, ld, og, type) pour les pages du Journal (anglais seulement)."""
    key = svc or page
    p = custom['path'] if custom else url(page, l, svc)
    base = '../' * depth(p) or './'
    soup = BeautifulSoup(SRC, 'html.parser')
    htmlel = soup.html
    htmlel['lang'] = l; htmlel['dir'] = 'rtl' if l == 'ar' else 'ltr'
    if page == 'accueil': htmlel['class'] = htmlel.get('class', []) + ['deskmode']
    head = soup.head
    # langue choisie avant : script d'origine inutile (chaque page a sa langue)
    for sc in head.find_all('script'): sc.decompose()
    title, desc = (custom['title'], custom['desc']) if custom else C.META[key][l]
    head.title.string = title
    head.find('meta', attrs={'name': 'description'})['content'] = desc
    alts = custom.get('alts') if custom else {x: url(page, x, svc) for x in C.LANGS}
    # <base> doit précéder tout lien relatif (feuille de style comprise)
    head.find('meta', attrs={'charset': True}).insert_after(BeautifulSoup(f'<base href="{base}">', 'html.parser'))
    extra = [f'<link rel="canonical" href="{absu(p)}">']
    if alts:
        extra += [f'<link rel="alternate" hreflang="{x}" href="{absu(alts[x])}">' for x in C.LANGS]
        extra += [f'<link rel="alternate" hreflang="x-default" href="{absu(alts["en"])}">']
    og = custom['og'] if custom else f'img/og/{SVC_BY_K[svc]["img"] if svc else "home"}.jpg'
    extra += [f'<meta property="og:type" content="{custom["type"] if custom else "website"}">', f'<meta property="og:site_name" content="ABS VIP Consulting">',
              f'<meta property="og:title" content="{h(title)}">', f'<meta property="og:description" content="{h(desc)}">',
              f'<meta property="og:url" content="{absu(p)}">', f'<meta property="og:image" content="{C.SITE}/{og}">',
              f'<meta property="og:image:width" content="1200">', f'<meta property="og:image:height" content="630">',
              f'<meta property="og:locale" content="{LOCALE[l]}">', '<meta name="twitter:card" content="summary_large_image">',
              '<link rel="icon" type="image/png" sizes="48x48" href="img/favicon-48.png">',
              '<link rel="apple-touch-icon" href="img/apple-touch-icon.png">', '<meta name="theme-color" content="#0b0907">']
    if l == 'ar': extra.append(f'<link rel="stylesheet" href="{FONTS_AR}">')
    if page == 'contact' and C.FORM_KEY: extra.append(f'<meta name="abs-form" content="{h(C.FORM_KEY)}">')
    # données structurées
    home_n = tr(l, 'bc.home')
    if custom:
        ld = custom['ld']
    elif page == 'accueil':
        ld = [ORG, {'@type': 'WebSite', '@id': C.SITE + '/#site', 'url': C.SITE + '/', 'name': 'ABS VIP Consulting', 'inLanguage': l, 'publisher': {'@id': C.SITE + '/#org'}}]
    elif svc:
        st = stext(l, svc)
        ld = [{'@type': 'Service', 'name': st['title'], 'description': desc, 'url': absu(p), 'provider': {'@id': C.SITE + '/#org', '@type': 'Organization', 'name': 'ABS VIP Consulting'},
               'areaServed': ORG['areaServed']},
              crumbs_ld([(home_n, url('accueil', l)), (tr(l, 'm.services'), url('services', l)), (st['title'], p)])]
    else:
        ld = [crumbs_ld([(home_n, url('accueil', l)), (strip(title.split('|')[0]).strip(), p)])]
    extra.append(jsonld(ld))
    # page d'accueil : intro une fois par visite, ancienne adresse en « # », langue préférée
    if page == 'accueil':
        cfg = {}
        if l == 'en':
            cfg['old'] = {'accueil': './', 'services': url('services', 'en'), 'adhesion': url('adhesion', 'en'), 'maison': url('maison', 'en'),
                          'contact': url('contact', 'en'), 'services-autres': url('services', 'en') + '#services-autres', 'fr': url('accueil', 'fr'), 'ar': url('accueil', 'ar')}
            for s in C.SERVICES: cfg['old']['services-' + s['k']] = url(None, 'en', s['k'])
        # la langue de l'adresse prime : aucune redirection selon une préférence enregistrée
        extra.append('<script>window.ABS=' + json.dumps(cfg) + ';try{if(sessionStorage.getItem("absIntro")==="1")document.documentElement.classList.add("i0-skip")}catch(e){}</script>')
        extra.append('<style>html.i0-skip #i0{display:none}</style>')
    for tag in extra:
        head.append(BeautifulSoup(tag, 'html.parser'))
    # styles de l'intro
    for st in head.find_all('style'):
        if '/*INTROCSS*/' in (st.string or ''):
            if page == 'accueil': st.string = INTRO_CSS
            else: st.decompose()
    # feuilles et scripts avec empreinte
    for ln in soup.find_all('link', href='style.css'): ln['href'] = 'style.css?v=' + V['style.css']
    for sc in soup.find_all('script', src=True):
        if sc['src'] in V: sc['src'] += '?v=' + V[sc['src']]

    body = soup.body
    body['data-page'] = 'journal' if custom else 'service' if svc else page
    main = body.main
    pages = {sec['data-page']: sec for sec in main.find_all('section', class_='page', recursive=False)}
    endcta = copy.copy(pages['services'].find('section', class_='endcta'))
    target = pages['services'] if (svc or custom) else pages[page]
    for k, sec in pages.items():
        if sec is not target: sec.decompose()
    target['class'] = target.get('class', []) + ['on']

    if page == 'accueil':
        nav = target.find(id='spots')
        for k, pg, sv in DESK:
            nav.append(BeautifulSoup(f'<a class="spot" href="{url(pg, l, sv)}" data-k="{k}"><span class="tag"><i></i><span>{tr(l, "dk." + k)}</span></span></a>', 'html.parser'))
    if page == 'services' and not svc:
        render_services(soup, target, l)
    if svc:
        render_service(soup, target, l, svc, endcta)
    if custom:
        target.clear(); target.append(BeautifulSoup(custom['html'], 'html.parser'))
        if not custom.get('noendcta'): target.append(endcta)

    # textes
    for el in soup.find_all(attrs={'data-t': True}):
        v = tr(l, el['data-t'])
        if v:
            el.clear(); el.append(BeautifulSoup(v, 'html.parser'))
        del el['data-t']
    for el in soup.find_all(attrs={'data-ta': True}):
        a, k = el['data-ta'].split(':')
        v = tr(l, k)
        if v: el[a] = strip(v)
        del el['data-ta']

    # sélecteur de langue : de vrais liens vers la même page dans l'autre langue
    lang_div = soup.find('div', class_='lang')
    lang_div.clear()
    for x, lab in (('en', 'EN'), ('fr', 'FR'), ('ar', 'عربي')):
        a = soup.new_tag('a', href=alts[x] if alts else (p if x == l else url('accueil', x)), hreflang=x, lang=x)
        a.string = lab
        if x == l: a['aria-current'] = 'true'
        lang_div.append(a)

    # liens internes
    for a in soup.find_all('a', href=True):
        hr = a['href']
        if hr == '#accueil': a['href'] = url('accueil', l)
        elif hr == '#':   # lien « Politique de confidentialité » de la case de consentement
            import legal
            a['href'] = legal.PATHS['privacy'][l]
        elif hr in ('#privacy', '#legal'):
            import legal
            a['href'] = legal.PATHS[hr[1:]][l]
        elif hr == '#contact' or a.has_attr('data-need'):
            q = ''
            if a.has_attr('data-need'):
                q = '?need=' + a['data-need'] + ('&tier=' + a['data-tier'].replace(' ', '+') if a.has_attr('data-tier') else '')
            a['href'] = url('contact', l) + q
        elif hr.startswith('#'):
            a['href'] = p + hr if p != './' else hr
    # téléphones et WhatsApp selon la langue (avant même le JavaScript)
    ph = ('+33679909090', '+33 6 79 90 90 90', '33679909090') if l == 'fr' else ('+447490900900', '+44 7 490 900 900', '447490900900')
    for el in soup.find_all(attrs={'data-phone': True}):
        el['href'] = 'tel:' + ph[0]
        sp = el.find('span')
        if sp: sp.string = ph[1]
    for el in soup.find_all(attrs={'data-wa': True}): el['href'] = 'https://wa.me/' + ph[2]

    # pied de page : colonne « Découvrir » (liens internes)
    fgrid = soup.find('div', class_='fgrid')
    if fgrid:
        cols = fgrid.find_all('div', class_='col')
        links = [(tr(l, 'm.services'), url('services', l)), (tr(l, 'm.membership'), url('adhesion', l)),
                 (tr(l, 'm.about'), url('maison', l)), (tr(l, 'm.contact'), url('contact', l)), (tr(l, 'ft.journal'), 'journal/')]
        col = BeautifulSoup('<div class="col"><h4>' + h(tr(l, 'ft.site')) + '</h4>' + ''.join(f'<a href="{u}">{h(n)}</a>' for n, u in links) + '</div>', 'html.parser')
        cols[0].insert_before(col)

    # intro : seulement sur l'accueil
    out = str(soup)
    if page == 'accueil':
        out = out.replace('<!--INTROHTML-->', INTRO_HTML).replace('<!--INTROSCRIPTS-->', '<script>\n' + INTRO_JS + '</script>')
    else:
        out = out.replace('<!--INTROHTML-->', '').replace('<!--INTROSCRIPTS-->', '')
    write(p, out)
    ALL.append((p, alts))
    return p

def img_tag(n, eager=False, alt=''):
    lazy = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    return f'<img src="img/{n}.webp" srcset="img/{n}-m.webp 960w, img/{n}.webp 1672w" sizes="(max-width:900px) 94vw, 50vw" alt="{h(alt)}" {lazy}>'

def stext(l, k):
    """Titre, accroche et paragraphes d'un service (i18n.js pour les six services, content.py pour l'installation)."""
    if k == 'relocation':
        R = C.RELO
        return {'title': R['title'][l], 'short': R['short'][l], 'long': R['long'][l]}
    n = [s['k'] for s in C.SERVICES].index(k)
    return SV[l][MAIN[n][0]]

def render_services(soup, sec, l):
    S_ = SV[l]
    idx = sec.find(id='svc-index'); lst = sec.find(id='svc-list'); oth = sec.find(id='others')
    idx.append(BeautifulSoup(''.join(f'<a href="{url(None, l, s["k"])}">{h(stext(l, s["k"])["title"])}</a>' for s in C.SERVICES)
                             + f'<a href="{url("services", l)}#services-autres">{h(tr(l, "o.title"))}</a>', 'html.parser'))
    cards = ''
    for n, s in enumerate(C.SERVICES):
        t_ = stext(l, s['k']); u = url(None, l, s['k'])
        cards += f"""<article class="svc" id="services-{s['k']}">
      <a class="im rv" href="{u}" tabindex="-1" aria-hidden="true">{img_tag(s['img'], alt=C.ALT[s['k']][l])}</a>
      <div class="rv"><span class="n" aria-hidden="true">0{n+1}</span><h2><a href="{u}">{h(t_['title'])}</a></h2><p>{t_['long'][0]}</p>
        <div class="ctas"><a class="btn btn-line" href="{u}">{h(tr(l, 'sv.more'))}</a><a class="btn btn-gold" href="#contact" data-need="{s['need']}">{h(tr(l, 'sv.ask'))}</a></div></div>
    </article>"""
    lst.append(BeautifulSoup(cards, 'html.parser'))
    oth.append(BeautifulSoup(''.join(f'<li class="rv"><h3>{h(S_[i]["title"])}</h3><p>{S_[i]["long"][0]}</p><a class="link" href="#contact" data-need="{need}">{h(tr(l, "sv.ask"))}</a></li>' for i, need in OTHER), 'html.parser'))

def render_service(soup, sec, l, k, endcta):
    s = SVC_BY_K[k]; sv = stext(l, k); relo = k == 'relocation'
    sec.clear()
    others = ''.join(f'<li class="rv"><h3><a href="{url(None, l, o["k"])}">{h(stext(l, o["k"])["title"])}</a></h3><p>{stext(l, o["k"])["short"]}</p><a class="link" href="{url(None, l, o["k"])}">{h(tr(l, "sv.more"))}</a></li>'
                     for o in C.SERVICES if o['k'] != k)
    ticks = ''.join(f'<li>{h(x)}</li>' for x in (C.RELO['ticks'][l] if relo else C.EXTRA[k][l]))
    local = '' if relo else f'<h2 class="h3">{h(C.MANC_T[l])}</h2><p>{h(C.MANC[k][l])}</p>'
    ask = h(C.RELO['cta'][l]) if relo else h(tr(l, 'sv.ask'))
    member = f'<a class="btn btn-line" href="{url("adhesion", l)}">{h(C.RELO["member"][l])}</a>' if relo else ''
    steps = ''
    if relo:
        steps = f"""<section class="band alt"><div class="wrap"><div class="sh rv"><h2>{h(C.RELO['steps_t'][l])}</h2></div>
      <ol class="msteps">{''.join(f'<li class="rv"><b>0{i+1}</b><h3>{h(t_)}</h3><p>{h(d_)}</p></li>' for i, (t_, d_) in enumerate(C.RELO['steps'][l]))}</ol>
      <div class="terms rv"><h3>{h(C.RELO['terms_t'][l])}</h3><p>{h(C.RELO['terms'][l])}</p>
        <div class="ctas"><a class="btn btn-gold" href="#contact" data-need="move">{ask}</a>{member}</div></div></div></section>"""
    sec.append(BeautifulSoup(f"""
  <header class="phead">
    <div class="wrap">
      <nav class="crumbs" aria-label="{h(tr(l, 'bc.home'))}"><a href="{url('accueil', l)}">{h(tr(l, 'bc.home'))}</a><span aria-hidden="true">/</span><a href="{url('services', l)}">{h(tr(l, 'm.services'))}</a></nav>
      <h1>{h(sv['title'])}</h1>
      <p class="lede">{sv['short']}</p>
    </div>
  </header>
  <div class="wrap"><article class="svc solo">
    <div class="im">{img_tag(s['img'], eager=True, alt=C.ALT[k][l])}</div>
    <div>{''.join(f'<p>{x}</p>' for x in sv['long'])}
      {local}
      <h2 class="h3">{h(C.EXTRA_T[l])}</h2>
      <ul class="ticks">{ticks}</ul>
      <div class="ctas"><a class="btn btn-gold" href="#contact" data-need="{s['need']}">{ask}</a><a class="btn btn-line" data-wa href="https://wa.me/447490900900" target="_blank" rel="noopener">WhatsApp</a></div>
    </div>
  </article></div>
  {steps}
  {related(l, k)}
  <section class="band alt">
    <div class="wrap">
      <div class="sh rv"><h2>{h(tr(l, 'sv.others'))}</h2></div>
      <ul class="others">{others}</ul>
    </div>
  </section>""", 'html.parser'))
    sec.append(endcta)

def related(l, k):
    posts = [q for q in POSTS if k in q['services']][:3]
    if not posts: return ''
    note = '' if l == 'en' else ' <span class="enl">EN</span>'
    T = lambda q, f: q.get(f + '_' + l) or q[f]   # résumé traduit si disponible, l'article reste en anglais
    cards = ''.join(f'<li class="rv"><span class="kicker">{h(T(q, "kicker"))}</span><h3><a href="{q["path"]}" hreflang="en">{h(T(q, "title"))}</a>{note}</h3><p>{h(T(q, "desc"))}</p><a class="link" href="{q["path"]}" hreflang="en">{h(tr(l, "bl.read"))}</a></li>' for q in posts)
    return f'<section class="band"><div class="wrap"><div class="sh rv"><h2>{h(tr(l, "bl.related"))}</h2></div><ul class="others jl">{cards}</ul></div></section>'

def write(p, text):
    d = os.path.join(OUT, '' if p == './' else p)
    os.makedirs(d, exist_ok=True)
    if TEST: text = text.replace('</head>', TEST_FONTS + '</head>')
    open(os.path.join(d, 'index.html'), 'w').write(text)

TEST_FONTS = re.search(r"ff='''(.*?)'''", open(os.path.join(HERE, 'build.py')).read(), re.S).group(1) if TEST else ''

# ---------- tout générer ----------
def main():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    import blog
    POSTS[:] = blog.load()
    for l in C.LANGS:
        for page in ('accueil', 'services', 'adhesion', 'maison', 'contact'):
            build(page, l)
        for s in C.SERVICES:
            build(None, l, s['k'])
    blog.build_all(sys.modules[__name__])
    import legal
    legal.build_all(sys.modules[__name__])
    # fichiers communs
    for f in ('style.css', 'i18n.js', 'app.js'):
        shutil.copy(os.path.join(S, f), OUT)
    shutil.copytree(os.path.join(HERE, 'assets', 'img'), os.path.join(OUT, 'img'))
    for n in KEEP_IMG:
        shutil.copy(os.path.join(S, 'img', n), os.path.join(OUT, 'img', n))
    sitemap(); robots(); notfound()
    open(os.path.join(OUT, '.nojekyll'), 'w').write('')
    # nom de domaine du site (GitHub Pages) : à garder dans chaque mise à jour
    if not TEST: open(os.path.join(OUT, 'CNAME'), 'w').write(C.SITE.split('://')[1] + '\n')
    if TEST and not os.path.exists(os.path.join(OUT, 'node_modules')):
        os.symlink('/home/claude/src/node_modules', os.path.join(OUT, 'node_modules'))
    print('pages', len(ALL))

KEEP_IMG = ['abdoulaye-jet.webp', 'bureau-l-s.webp', 'bureau-l.webp', 'bureau-m.webp', 'bureau-p-s.webp', 'bureau-p.webp', 'bureau.webp',
            'cartes-m.webp', 'cartes.webp', 'chauffeur-m.webp', 'chauffeur.webp', 'jet-m.webp', 'jet.webp', 'medal.webp',
            'protection-m.webp', 'protection.webp', 'stade-m.webp', 'stade.webp', 'villa-m.webp', 'villa.webp', 'yacht-m.webp', 'yacht.webp']

def sitemap():
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for p, alts in ALL:
        out.append(f'<url><loc>{absu(p)}</loc>')
        if alts:
            for x, u in alts.items():
                out.append(f'<xhtml:link rel="alternate" hreflang="{x}" href="{absu(u)}"/>')
            out.append(f'<xhtml:link rel="alternate" hreflang="x-default" href="{absu(alts["en"])}"/>')
        out.append('</url>')
    out.append('</urlset>')
    open(os.path.join(OUT, 'sitemap.xml'), 'w').write('\n'.join(out))

def robots():
    open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nDisallow: /_build/\n\nSitemap: {C.SITE}/sitemap.xml\n')

def notfound():
    open(os.path.join(OUT, '404.html'), 'w').write('''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>Page not found | ABS VIP Consulting</title>
<style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#0b0907;color:#f3ede2;font:16px/1.6 Georgia,serif;text-align:center}a{color:#cfb88c;letter-spacing:.18em;text-transform:uppercase;font:600 12px/1 sans-serif;text-decoration:none;border:1px solid #cfb88c;padding:18px 26px;display:inline-block;margin-top:26px}</style></head>
<body><div><p style="font-size:34px;margin:0">This page does not exist.</p><p style="opacity:.7">Cette page n’existe pas.</p><a id="home" href="/">Back to the desk</a></div>
<script>/* le site peut être servi depuis /ABS/ (aperçu GitHub) ou depuis la racine du domaine */
var b=location.pathname.indexOf('/ABS/')===0?'/ABS/':'/';document.getElementById('home').href=b;</script></body></html>''')

if __name__ == '__main__':
    main()
