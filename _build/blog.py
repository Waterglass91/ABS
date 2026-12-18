# -*- coding: utf-8 -*-
"""Le Journal d'ABS VIP Consulting (anglais seulement) : articles écrits en Markdown dans journal/*.md."""
import datetime, glob, html, os, re
import markdown

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'journal')
INDEX = 'journal/'
NEED = {'relocation': 'move', 'jet': 'jet', 'chauffeur': 'car', 'hotels': 'hotel', 'voyages': 'trip', 'protection': 'sec', 'vip': 'vip', 'member': 'member'}

def h(s):
    return html.escape(s, quote=True)

def load():
    posts = []
    for f in sorted(glob.glob(os.path.join(SRC, '*.md'))):
        raw = open(f).read()
        m = re.match(r'---\n(.*?)\n---\n(.*)', raw, re.S)
        meta = dict(line.split(':', 1) for line in m.group(1).strip().split('\n'))
        meta = {k.strip(): v.strip() for k, v in meta.items()}
        if meta.get('draft') == 'yes':
            continue
        body = m.group(2).strip()
        words = len(re.findall(r'\w+', body))
        # questions fréquentes : « ## Frequently asked questions » puis une « ### question » par entrée
        faq = []
        fm = re.search(r'^## Frequently asked questions\s*\n(.*?)(?=^## |\Z)', body, re.S | re.M)
        if fm:
            for q, a in re.findall(r'^### (.+?)\n(.*?)(?=^### |\Z)', fm.group(1), re.S | re.M):
                faq.append((q.strip(), re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', ' '.join(a.split()))))
        posts.append({
            'slug': meta['slug'], 'title': meta['title'], 'desc': meta['desc'], 'kicker': meta['kicker'],
            'date': meta['date'], 'image': meta['image'], 'seo': meta.get('seo', meta['title']),
            'services': [x.strip() for x in meta.get('services', '').split(',') if x.strip()],
            'html': markdown.markdown(body, extensions=['extra', 'sane_lists']),
            'minutes': max(3, round(words / 220)), 'path': INDEX + meta['slug'] + '/', 'order': int(meta.get('order', 99)),
            'alt': meta.get('alt', ''), 'keyword': meta.get('keyword', ''), 'faq': faq, 'cta': meta.get('cta', 'Make a request'),
            **{f'{f}_{x}': meta[f'{f}_{x}'] for f in ('title', 'desc', 'kicker') for x in ('fr', 'ar') if f'{f}_{x}' in meta},
        })
    posts.sort(key=lambda p: (p['order'], p['slug']))
    return posts

def nice_date(d):
    return datetime.date.fromisoformat(d).strftime('%-d %B %Y')

def card(p, eager=False):
    lazy = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'''<li class="jcard rv">
      <a class="im" href="{p['path']}" tabindex="-1" aria-hidden="true"><img src="img/{p['image']}-m.webp" alt="{h(p['alt'])}" {lazy} decoding="async"></a>
      <span class="kicker">{h(p['kicker'])}</span>
      <h2 class="h3"><a href="{p['path']}">{h(p['title'])}</a></h2>
      <p>{h(p['desc'])}</p>
      <span class="meta">{nice_date(p['date'])} · {p['minutes']} min read</span>
    </li>'''

def build_all(G):
    posts = G.POSTS
    SITE = G.C.SITE
    org = {'@id': SITE + '/#org', '@type': 'Organization', 'name': 'ABS VIP Consulting'}
    # page d'accueil du Journal
    lst = ''.join(card(p, n < 2) for n, p in enumerate(posts))
    idx_html = f'''
  <header class="phead">
    <div class="wrap">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="./">Home</a></nav>
      <h1>The Journal</h1>
      <p class="lede">Practical notes from our coordinators on private travel, security, hospitality and life on the move, for clients who value their time.</p>
    </div>
  </header>
  <div class="wrap"><ul class="jgrid">{lst}</ul></div>'''
    G.build(None, 'en', custom={
        'path': INDEX, 'title': 'The Journal | Private Travel, Security & Lifestyle Notes | ABS VIP',
        'desc': 'Practical notes from ABS VIP Consulting on private jets, chauffeurs, close protection, VIP events and luxury travel from Manchester, London, Paris, Dubai and Miami.',
        'html': idx_html, 'og': 'img/og/home.jpg', 'type': 'website',
        'ld': [{'@type': 'Blog', 'name': 'The Journal by ABS VIP Consulting', 'url': SITE + '/' + INDEX, 'inLanguage': 'en', 'publisher': org,
                'blogPost': [{'@type': 'BlogPosting', 'headline': p['title'], 'url': SITE + '/' + p['path'], 'datePublished': p['date']} for p in posts]},
               G.crumbs_ld([('Home', './'), ('The Journal', INDEX)])]})
    # chaque article
    for p in posts:
        need = NEED.get(p['services'][0], 'other') if p['services'] else 'other'
        more = ''.join(card(q) for q in posts if q is not p)[:]
        related_svc = ''.join(f'<a href="{G.url(None, "en", k)}">{h(G.stext("en", k)["title"])}</a>' for k in p['services'] if k in G.SVC_BY_K)
        art = f'''
  <article class="post">
    <header class="phead post-h">
      <div class="wrap narrow">
        <nav class="crumbs" aria-label="Breadcrumb"><a href="./">Home</a><span aria-hidden="true">/</span><a href="{INDEX}">The Journal</a></nav>
        <span class="kicker">{h(p['kicker'])}</span>
        <h1>{h(p['title'])}</h1>
        <p class="lede">{h(p['desc'])}</p>
        <p class="meta">ABS VIP Consulting · <time datetime="{p['date']}">{nice_date(p['date'])}</time> · {p['minutes']} min read</p>
      </div>
    </header>
    <figure class="post-im wrap"><img src="img/{p['image']}.webp" srcset="img/{p['image']}-m.webp 960w, img/{p['image']}.webp 1672w" sizes="(max-width:1100px) 94vw, 1100px" alt="{h(p['alt'])}" fetchpriority="high" decoding="async"></figure>
    <div class="wrap narrow post-b">{p['html']}</div>
    <aside class="wrap narrow post-cta">
      <p class="h3">Planning something similar?</p>
      <p>Tell us what you need, where and when. One coordinator takes it from there.</p>
      <div class="ctas"><a class="btn btn-gold" href="#contact" data-need="{need}">{h(p['cta'])}</a><a class="btn btn-line" data-wa href="https://wa.me/447490900900" target="_blank" rel="noopener">WhatsApp</a></div>
      {f'<nav class="index">{related_svc}</nav>' if related_svc else ''}
    </aside>
  </article>
  <section class="band alt"><div class="wrap"><div class="sh rv"><h2>More from the Journal</h2></div><ul class="jgrid">{more}</ul></div></section>'''
        G.build(None, 'en', custom={
            'path': p['path'], 'title': p['seo'] + ' | ABS VIP', 'desc': p['desc'], 'html': art,
            'og': f'img/og/{p["image"]}.jpg', 'type': 'article',
            'ld': [{'@type': 'BlogPosting', 'headline': p['title'], 'description': p['desc'], 'datePublished': p['date'], 'dateModified': p['date'],
                    'inLanguage': 'en', 'image': f'{SITE}/img/og/{p["image"]}.jpg', 'keywords': p['keyword'], 'url': SITE + '/' + p['path'],
                    'mainEntityOfPage': SITE + '/' + p['path'], 'author': org, 'publisher': org},
                   G.crumbs_ld([('Home', './'), ('The Journal', INDEX), (p['title'], p['path'])])]
                  + ([{'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in p['faq']]}] if p['faq'] else [])})
