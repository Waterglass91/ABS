/* ABS VIP Consulting — navigation par pages, langues, services, formulaire, carte de membre */
(function(){
const $ = (s, c = document) => c.querySelector(s);
const $$ = (s, c = document) => [...c.querySelectorAll(s)];
const root = document.documentElement;
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
const touch = matchMedia('(pointer: coarse)').matches;
let lang = root.lang || 'en';
const t = k => (I18N[lang] && I18N[lang][k]) || I18N.fr[k] || '';
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

const SLUG = ['jet','chauffeur','hotels','voyages','protection','vip'];
const NEEDS = ['jet','car','hotel','trip','sec','vip','shop','art','inv','member','other'];
let needs = new Set();
let presetMsg = '';

/* ---------- Langue ---------- */
function applyTexts(){
  $$('[data-t]').forEach(el => { const v = t(el.dataset.t); if (v) el.innerHTML = v; });
  $$('[data-ta]').forEach(el => { const [a, k] = el.dataset.ta.split(':'); const v = t(k); if (v) el.setAttribute(a, v.replace(/<[^>]+>/g,'')); });
  $$('.lang button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.lang === lang)));
  document.title = t('meta');
  /* contact français en français, contact britannique en anglais et en arabe */
  const ph = lang === 'fr' ? {tel:'+33679909090', txt:'+33 6 79 90 90 90', wa:'33679909090'} : {tel:'+447490900900', txt:'+44 7 490 900 900', wa:'447490900900'};
  if (window.__cardLang) window.__cardLang(lang);
  $$('[data-phone]').forEach(el => { el.href = 'tel:' + ph.tel; el.setAttribute('aria-label', t('ph.call') + ' ' + ph.txt); const s = el.querySelector('span'); if (s) s.textContent = ph.txt; });
  $$('[data-wa]').forEach(el => { el.href = 'https://wa.me/' + ph.wa; });
  $$('[data-brochure]').forEach(el => { el.href = `documents/abs-vip-consulting-${lang === 'fr' ? 'fr' : 'en'}-2025.pdf`; });
}
function setLang(l){
  if (!['fr','en','ar'].includes(l)) return;
  lang = l; root.lang = l; root.dir = l === 'ar' ? 'rtl' : 'ltr';
  try { localStorage.setItem('abs-lang', l); } catch(e){}
  if (l === 'ar' && !$('#ar-fonts')){
    const k = document.createElement('link'); k.id = 'ar-fonts'; k.rel = 'stylesheet';
    k.href = 'https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=IBM+Plex+Sans+Arabic:wght@400;500&display=swap'; document.head.appendChild(k);
  }
  render();
}
$$('.lang button').forEach(b => b.addEventListener('click', () => setLang(b.dataset.lang)));

/* ---------- Services ---------- */
const srcset = n => `<img src="img/${n}.webp" srcset="img/${n}-m.webp 960w, img/${n}.webp 1672w" sizes="(max-width:900px) 94vw, 50vw" alt="" loading="lazy" decoding="async">`;
function services(){
  const S = SERVICES[lang], U = UI[lang];
  $('#svc-index').innerHTML = MAIN.map(([i], n) => `<a href="#services-${SLUG[n]}">${esc(S[i].title)}</a>`).join('')
    + `<a href="#services-autres">${t('o.title')}</a>`;
  $('#svc-list').innerHTML = MAIN.map(([i, img, need], n) => `
    <article class="svc" id="services-${SLUG[n]}" data-anchor="services-${SLUG[n]}">
      <div class="im rv">${srcset(img)}</div>
      <div class="rv"><span class="n" aria-hidden="true">0${n+1}</span><h2>${esc(S[i].title)}</h2>${S[i].long.map(p => `<p>${p}</p>`).join('')}
        <div class="ctas"><a class="btn btn-gold" href="#contact" data-need="${need}">${t('sv.ask')}</a></div></div>
    </article>`).join('');
  $('#others').innerHTML = OTHER.map(([i, need]) => `<li class="rv"><h3>${esc(S[i].title)}</h3><p>${S[i].long[0]}</p><a class="link" href="#contact" data-need="${need}">${t('sv.ask')}</a></li>`).join('');
}

/* ---------- Formulaire de premier contact ---------- */
function needChips(){
  $('#memnote').hidden = !needs.has('member');
  $('#needs').innerHTML = NEEDS.map(k => `<button type="button" class="chip" data-k="${k}" aria-pressed="${needs.has(k)}">${esc(t('need.' + k))}</button>`).join('');
}
$('#needs').addEventListener('click', e => { const b = e.target.closest('.chip'); if (!b) return; const k = b.dataset.k;
  needs.has(k) ? needs.delete(k) : needs.add(k); b.setAttribute('aria-pressed', String(needs.has(k))); $('#g-need').classList.remove('bad'); $('#memnote').hidden = !needs.has('member'); });
document.addEventListener('click', e => {
  const a = e.target.closest('[data-need]'); if (!a) return;
  needs = new Set([a.dataset.need]); presetMsg = '';
  /* une formule choisie pré-remplit le message, s'il est encore vide */
  if (a.dataset.tier){ presetMsg = t('tier.msg').replace('{t}', a.dataset.tier); const m = $('#f-msg'); if (m && !m.dataset.touched) m.value = ''; }
});
$('#f-msg').addEventListener('input', e => { e.target.dataset.touched = '1'; });
$('#f-flex').addEventListener('change', e => { $('#f-date').disabled = e.target.checked; if (e.target.checked) $('#g-date').classList.remove('bad'); });
$('#form').addEventListener('submit', e => {
  e.preventDefault();
  const bad = [];
  const mark = (id, cond) => { $(id).classList.toggle('bad', !cond); if (!cond) bad.push(id); };
  mark('#g-need', needs.size > 0);
  mark('#g-date', $('#f-flex').checked || !!$('#f-date').value);
  mark('#g-place', $('#f-place').value.trim().length > 1);
  mark('#g-name', $('#f-name').value.trim().length > 1);
  mark('#g-mail', /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test($('#f-mail').value.trim()));
  mark('#g-consent', $('#f-consent').checked);
  if (bad.length){ const el = $(bad[0]); el.scrollIntoView({behavior: reduced ? 'auto' : 'smooth', block:'center'}); const f = $('input, button', el); if (f) f.focus({preventScroll:true}); return; }
  /* prototype : la demande n'est pas encore envoyée à un serveur */
  $('#form').classList.add('sent');
  $('.ok', $('#form')).scrollIntoView({behavior: reduced ? 'auto' : 'smooth', block:'center'});
});
$('#again').addEventListener('click', () => { $('#form').reset(); needs = new Set(); presetMsg = ''; needChips(); $('#f-date').disabled = false; $('#form').classList.remove('sent'); });

/* ---------- Apparitions au défilement ---------- */
const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting){ en.target.classList.add('in'); io.unobserve(en.target); } }), {rootMargin:'0px 0px -8% 0px'}) : null;
function reveals(scope){ $$('.rv', scope).forEach(el => { if (reduced || !io) el.classList.add('in'); else if (!el.classList.contains('in')) io.observe(el); }); }

/* ---------- Pages ---------- */
const PAGES = ['accueil','services','adhesion','maison','contact'];
let current = '';
let first = true;
function route(){
  let h = decodeURIComponent(location.hash.slice(1));
  /* à l'ouverture du site, on arrive toujours sur le bureau */
  if (first){ first = false; if (!['fr','en','ar'].includes(h)){ h = 'accueil'; if (location.hash !== '#accueil') history.replaceState(null, '', '#accueil'); } }
  if (['fr','en','ar'].includes(h)){ setLang(h); h = 'accueil'; history.replaceState(null, '', '#accueil'); }
  let page = h.split('-')[0]; if (!PAGES.includes(page)) page = 'accueil';
  if (page !== current){
    /* on remonte en haut tant que l'ancienne page est encore affichée et libre de défiler */
    if (page === 'accueil') top0();
    $$('.page').forEach(p => p.classList.toggle('on', p.dataset.page === page));
    current = page;
    if (page === 'accueil') toDesk(!!current);
    else root.classList.remove('deskmode');
    if (!h.includes('-')) scrollTo(0, 0);
  } else if (!h.includes('-')) scrollTo({top:0, behavior: reduced ? 'auto' : 'smooth'});
  $$('[data-route]').forEach(a => { if (a.dataset.route === page) a.setAttribute('aria-current','page'); else a.removeAttribute('aria-current'); });
  if (h.includes('-')){ const el = document.querySelector(`[data-anchor="${CSS.escape(h)}"]`); if (el) requestAnimationFrame(() => el.scrollIntoView({behavior:'auto'})); }
  if (page === 'contact'){ needChips(); if (presetMsg && !$('#f-msg').value) $('#f-msg').value = presetMsg; }
  reveals($(`.page[data-page="${page}"]`));
  solid();
}
/* ---------- Retour au bureau ----------
   Le bureau est fixé plein écran et la page n'a plus rien à faire défiler : aucun verrouillage du défilement
   (c'est lui qui coinçait l'iPhone sur un écran noir). Les boutons « Retour au bureau » rechargent proprement le site
   directement sur le bureau, sans l'intro ; le geste retour du téléphone passe par le chemin rapide, avec un contrôle. */
function top0(){ try { scrollTo({top:0, left:0, behavior:'instant'}); } catch(e){ scrollTo(0, 0); } }
function deskOk(){
  const d = $('#desk'); if (!d || current !== 'accueil') return true;
  const r = d.getBoundingClientRect();
  return r.height > innerHeight * .8 && Math.abs(r.top) < 4 && !(scrollY > 2);
}
function hardDesk(){
  try { sessionStorage.setItem('absDesk', '1'); } catch(e){}
  try { history.replaceState(null, '', location.pathname + location.search + '#accueil'); } catch(e){}
  location.reload();
}
function goDesk(){
  let v = document.querySelector('.veil');
  if (!v){ v = document.createElement('div'); v.className = 'veil'; document.body.appendChild(v); }
  v.getAnimations && v.getAnimations().forEach(x => x.cancel());
  v.style.transition = 'opacity .25s ease'; v.style.opacity = '1';
  setTimeout(hardDesk, 260);
}
function toDesk(fromPage){
  root.classList.add('deskmode'); top0();
  if (window.__deskReset) window.__deskReset();
  if (!fromPage) return;
  /* contrôle : si le bureau n'est pas bien affiché, on recharge une seule fois, proprement */
  const check = () => {
    if (current !== 'accueil') return; top0();
    if (deskOk()) return;
    let last = 0; try { last = +sessionStorage.getItem('absDeskRetry') || 0; sessionStorage.setItem('absDeskRetry', Date.now()); } catch(e){ return; }
    if (Date.now() - last > 15000) hardDesk();
  };
  setTimeout(check, 450); setTimeout(check, 1200);
}
/* tout lien vers le bureau depuis une page intérieure (en-tête, logo, bas de page) */
document.addEventListener('click', e => {
  const a = e.target.closest('a[href="#accueil"]');
  if (!a || current === 'accueil' || e.metaKey || e.ctrlKey) return;
  e.preventDefault(); goDesk();
}, true);
addEventListener('hashchange', route);
/* retour depuis une autre application (WhatsApp, mail…) : jamais de voile ni de zoom figé */
addEventListener('pageshow', e => { if (e.persisted && current === 'accueil') toDesk(true); });
document.addEventListener('click', e => { const a = e.target.closest('a[href^="#"]'); if (a && a.getAttribute('href') === location.hash){ e.preventDefault(); route(); } });

/* ---------- En-tête et menu ---------- */
const hdr = $('#hdr');
const mbar = $('#mbar');
function solid(){
  hdr.classList.toggle('solid', current !== 'accueil');
  if (mbar) mbar.classList.toggle('show', current !== 'accueil');
  const bd = $('#backdesk'); if (bd) bd.classList.toggle('show', current !== 'accueil');
}
addEventListener('scroll', solid, {passive:true});

/* ---------- Rendu complet (au chargement et à chaque changement de langue) ---------- */
function render(){ applyTexts(); services(); needChips(); reveals(document); }
render();
route();

/* l'intro 3D rend la main ici */
window.__siteIntro = () => { hdr.style.opacity = 0; requestAnimationFrame(() => { hdr.style.transition = 'opacity .9s ease'; hdr.style.opacity = 1; }); };
/* ---------- Le bureau : chaque objet ouvre un service ---------- */
(function(){
  const desk = $('#desk'); if (!desk) return;
  const box = $('#deskbox'), spots = $('#spots'), med = $('#deskmed'), img = $('.deskimg', desk);
  /* [centre x, centre y, largeur, hauteur, étiquette x, étiquette y, alignement] en % de l'image */
  const ITEMS = [
    {k:'house',   href:'#maison',              L:[55.6,36.1,20.3,35.1, 56.5,34,'c'],   P:[31,42,36,18, 34,46,'c']},
    {k:'jet',     href:'#services-jet',        L:[19.3,37.9,13.2,30.3, 19.3,55,'c'],   P:[12.4,27.4,23.7,16.4, 13,24,'c']},
    {k:'trip',    href:'#services-voyages',    L:[80.6,25.4,27.8,20.4, 80.6,13,'c'],   P:[83.8,27.2,32.4,17.9, 97,37.8,'r']},
    {k:'member',  href:'#adhesion',            L:[40.7,42.9,22.4,30.6, 40.7,61,'c'],   P:[51.1,51.9,37.9,28.3, 46,57.6,'c']},
    {k:'car',     href:'#services-chauffeur',  L:[7.3,56.1,9.4,33, 2.5,36.5,'l'],        P:[11.2,54.3,17.1,15.8, 3,64,'l']},
    {k:'sec',     href:'#services-protection', L:[81.6,47.3,24.2,17, 81.6,58.5,'c'],   P:[87.1,49,20.5,21.5, 97,61.5,'r']},
    {k:'hotel',   href:'#services-hotels',     L:[15.8,76.5,13.2,21.3, 15.8,90.5,'c'], P:[15.7,71.6,20.3,9.5, 3,78.6,'l']},
    {k:'vip',     href:'#services-vip',        L:[80.4,72.8,31.7,25.5, 71,88.5,'c'],   P:[79.9,69.4,40.3,15.6, 97,79,'r']},
    {k:'contact', href:'#contact',             L:[45.2,79.9,31.5,35.8, 37.5,71,'c'],   P:[48.5,88.8,53.1,20.9, 36,86,'c']}
  ];
  const MED = {L:[40.86,39.67,3.69,5.07], P:[52.93,47.37,7.27,4.06]};
  /* zone à garder visible (objets et étiquettes), en % de l'image */
  const SAFE = {L:[2,10,97.5,93], P:[6,19,98,89]}, AR = {L:1672/941, P:941/1672};
  spots.innerHTML = ITEMS.map(it => `<a class="spot" href="${it.href}" data-k="${it.k}"><span class="tag"><i></i><span data-t="dk.${it.k}">${t('dk.' + it.k)}</span></span></a>`).join('');
  const mq = matchMedia('(max-aspect-ratio: 4/5), (max-width: 760px)');
  /* le bureau remplit toute la fenêtre, sans jamais couper un objet */
  /* le bureau couvre toute la fenêtre, comme une photo plein cadre */
  try { history.scrollRestoration = 'manual'; } catch(e){}
  function fit(){
    const key = mq.matches ? 'P' : 'L', ar = AR[key];
    const [x0, y0, x1, y1] = SAFE[key].map(v => v / 100);
    const vw = desk.clientWidth, vh = desk.clientHeight;
    const head = $('.deskhead', desk), hd = head ? head.offsetTop + head.offsetHeight + 10 : 0;
    const hdr = 64;                                   /* hauteur de l'en-tête */
    let iw = Math.max(vw, vh * ar);
    /* si les étiquettes ne tiennent pas en hauteur (téléphone couché), on réduit un peu l'image */
    /* (jamais plus étroite que l'écran : pas de bandes noires, même téléphone couché) */
    if (iw / ar * (y1 - y0) > vh - hdr - 8) iw = Math.max(Math.min(iw, (vh - hdr - 8) / (y1 - y0) * ar), vw);
    const ih = iw / ar;
    const clampX = v => iw >= vw ? Math.min(0, Math.max(vw - iw, v)) : (vw - iw) / 2;
    const clampY = v => ih >= vh ? Math.min(0, Math.max(vh - ih, v)) : vh - ih;
    const left = clampX(vw/2 - iw * (x0 + x1) / 2);
    /* les objets sous le titre si possible ; sinon, toutes les étiquettes visibles d'abord */
    const wantTop = hd - ih * y0, wantBottom = vh - ih * y1;
    const top = clampY(wantTop + ih * y1 <= vh ? wantTop : Math.max(wantBottom, hdr + 8 - ih * y0));
    Object.assign(box.style, {width:`${iw}px`, height:`${ih}px`, left:`${left}px`, top:`${top}px`});
    keepTags();
  }
  /* aucune étiquette ne sort de l'écran, même si l'objet est un peu coupé */
  function keepTags(){
    const d = desk.getBoundingClientRect();
    $$('.tag', spots).forEach(tag => {
      tag.style.marginLeft = '0px'; tag.style.marginTop = '0px';
      const r = tag.getBoundingClientRect(), m = 10;
      let dx = 0;
      if (r.left < d.left + m) dx = d.left + m - r.left;
      else if (r.right > d.right - m) dx = d.right - m - r.right;
      tag.style.marginLeft = dx + 'px';
      /* et en hauteur : ni sous l'en-tête, ni sous le bas de l'écran */
      const off = desk.classList.contains('ready') ? 0 : 8;   /* avant l'apparition, l'étiquette est 8 px plus bas */
      const hb = $('#hdr') ? $('#hdr').getBoundingClientRect().bottom : 64;
      const top = Math.max(d.top + 66, hb + 4), bot = d.bottom - 8, rt = r.top - off, rb = r.bottom - off;
      tag.style.marginTop = (rt < top ? top - rt : rb > bot ? bot - rb : 0) + 'px';
    });
  }
  function layout(){
    const P = mq.matches, key = P ? 'P' : 'L';
    desk.classList.toggle('is-p', P);
    $$('.spot', spots).forEach((a, n) => {
      const [cx, cy, w, h, lx, ly, al] = ITEMS[n][key];
      Object.assign(a.style, {left:`${cx - w/2}%`, top:`${cy - h/2}%`, width:`${w}%`, height:`${h}%`});
      const tag = a.firstElementChild;
      tag.style.left = `${(lx - (cx - w/2)) / w * 100}%`; tag.style.top = `${(ly - (cy - h/2)) / h * 100}%`;
      tag.style.setProperty('--tx', al === 'l' ? '0%' : al === 'r' ? '-100%' : '-50%');
      a.dataset.c = `${cx},${cy},${w},${h}`;
    });
    const [mx, my, mw, mh] = MED[key];
    Object.assign(med.style, {left:`${mx - mw/2}%`, top:`${my - mh/2}%`, width:`${mw}%`, height:`${mh}%`});
    fit();
  }
  layout(); mq.addEventListener('change', layout);
  addEventListener('resize', fit);
  /* lumière sur l'objet survolé */
  const light = a => {
    const [cx, cy, w, h] = a.dataset.c.split(',').map(Number);
    desk.style.setProperty('--hx', cx + '%'); desk.style.setProperty('--hy', cy + '%');
    desk.style.setProperty('--hw', (w * .85 + 4) + '%'); desk.style.setProperty('--hh', (h * .85 + 4) + '%');
    desk.classList.add('focus'); a.classList.add('on');
  };
  const unlight = a => { desk.classList.remove('focus'); a.classList.remove('on'); };
  $$('.spot', spots).forEach(a => {
    a.addEventListener('mouseenter', () => light(a)); a.addEventListener('mouseleave', () => unlight(a));
    a.addEventListener('focus', () => light(a)); a.addEventListener('blur', () => unlight(a));
    a.addEventListener('click', e => {
      if (e.metaKey || e.ctrlKey) return;
      e.preventDefault();
      const target = pick(e.clientX, e.clientY) || a;
      if (reduced){ location.hash = target.getAttribute('href'); return; }
      zoomTo(target);
    });
  });
  /* quel objet est vraiment visé : d'abord une étiquette sous le doigt, sinon la plus petite zone qui contient le point */
  function pick(x, y){
    if (!x && !y) return null;
    const all = $$('.spot', spots);
    const inside = r => x >= r.left && x <= r.right && y >= r.top && y <= r.bottom;
    const byTag = all.find(s => inside(s.firstElementChild.getBoundingClientRect()));
    if (byTag) return byTag;
    const hits = all.filter(s => inside(s.getBoundingClientRect()));
    hits.sort((p, q) => { const a = p.getBoundingClientRect(), b = q.getBoundingClientRect(); return a.width * a.height - b.width * b.height; });
    return hits[0] || null;
  }
  /* on plonge vers l'objet, puis la page du service s'ouvre */
  let veil, busy = false, guard = 0;
  /* remet le bureau à zéro : zoom annulé, voile retiré, plus aucun clic bloqué */
  function reset(){
    clearTimeout(guard); busy = false;
    box.getAnimations().forEach(x => x.cancel()); box.style.transformOrigin = '';
    desk.classList.remove('zooming', 'focus'); $$('.spot.on', spots).forEach(x => x.classList.remove('on'));
    if (veil){ veil.getAnimations().forEach(x => x.cancel()); veil.style.opacity = '0'; }
  }
  window.__deskReset = () => { if (!busy) reset(); };
  function zoomTo(a){
    if (busy) return; busy = true;
    clearTimeout(guard); guard = setTimeout(reset, 2600);   /* filet de sécurité : jamais bloqué plus de 2,6 s */
    light(a);
    const r = a.getBoundingClientRect(), b = box.getBoundingClientRect(), d = desk.getBoundingClientRect();
    const px = r.left + r.width/2, py = r.top + r.height/2;
    const s = Math.min(3, Math.max(1.8, Math.min(d.width / r.width, d.height / r.height) * .55));
    /* on vise le centre de l'objet, mais l'image agrandie couvre toujours tout l'écran : jamais de bord noir */
    const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));
    const tx = clamp(d.left + d.width/2 - b.left - s * (px - b.left), d.right - b.left - s * b.width, d.left - b.left);
    const ty = clamp(d.top + d.height/2 - b.top - s * (py - b.top), d.bottom - b.top - s * b.height, d.top - b.top);
    box.style.transformOrigin = '0 0'; desk.classList.add('zooming');
    box.animate([{transform:'none'},{transform:`translate(${tx}px,${ty}px) scale(${s})`}], {duration:1000, easing:'cubic-bezier(.65,0,.35,1)', fill:'forwards'});
    if (!veil){ veil = document.createElement('div'); veil.className = 'veil'; document.body.appendChild(veil); }
    veil.animate([{opacity:0},{opacity:1}], {duration:420, delay:700, easing:'ease-in', fill:'forwards'})
      .onfinish = () => {
        location.hash = a.getAttribute('href');
        requestAnimationFrame(() => requestAnimationFrame(() => {
          veil.animate([{opacity:1},{opacity:0}], {duration:520, easing:'ease-out', fill:'forwards'});
          box.getAnimations().forEach(x => x.cancel()); desk.classList.remove('zooming'); unlight(a); clearTimeout(guard); busy = false;
        }));
      };
  }
  desk.addEventListener('touchmove', e => { if (root.classList.contains('deskmode')) e.preventDefault(); }, {passive:false});
  /* après l'intro : les étiquettes apparaissent */
  window.__deskReady = () => desk.classList.add('ready');
  if (!document.getElementById('i0')) desk.classList.add('ready');
})();
})();

/* ---------- Carte de membre : on la fait tourner ---------- */
(function(){
  const card = document.getElementById('mcard'); if (!card) return;
  const hint = document.getElementById('mhint'), stage = card.closest('.mstage');
  /* guilloché : vagues fines gravées, comme un cadran de haute horlogerie */
  let d = '';
  for (let k = -6; k < 64; k++){
    const y0 = k * 9.2; let p = `M -10 ${y0.toFixed(1)}`;
    for (let x = 0; x <= 880; x += 22){ const y = y0 + Math.sin(x/74 + k*.19)*15 + Math.sin(x/31 - k*.07)*3.2; p += ` L ${x} ${y.toFixed(1)}`; }
    d += `<path d="${p}"/>`;
  }
  card.querySelector('.mguil').innerHTML = `<g fill="none" stroke="#d8cca8" stroke-opacity=".16" stroke-width=".7">${d}</g><g fill="none" stroke="#000" stroke-opacity=".5" stroke-width=".7" transform="translate(0 1)">${d}</g>`;
  let flipped = false;
  const doFlip = () => { flipped = !flipped; card.style.setProperty('--flip', flipped ? '180deg' : '0deg'); card.setAttribute('aria-pressed', flipped); hint.setAttribute('aria-pressed', flipped); };
  let dragged = false;
  card.addEventListener('click', () => { if (dragged){ dragged = false; return; } doFlip(); }); hint.addEventListener('click', doFlip);
  /* téléphone : on incline la carte du doigt, un simple toucher la retourne */
  let sx = 0, sy = 0, down = false;
  card.addEventListener('pointerdown', e => { if (e.pointerType === 'mouse') return; down = true; dragged = false; sx = e.clientX; sy = e.clientY; });
  card.addEventListener('pointermove', e => {
    if (!down) return;
    const dx = e.clientX - sx, dy = e.clientY - sy;
    if (!dragged && Math.abs(dx) < 8) return;
    dragged = true;
    const r = card.getBoundingClientRect();
    const ry = Math.max(-28, Math.min(28, dx / r.width * 60)), rx = Math.max(-14, Math.min(14, -dy / r.height * 30));
    card.classList.add('is-tracking');
    card.style.setProperty('--ry', ry + 'deg'); card.style.setProperty('--rx', rx + 'deg');
    card.style.setProperty('--mx', (50 + ry * 1.6) + '%'); card.style.setProperty('--my', (50 - rx * 2.4) + '%');
  });
  const release = () => { if (!down) return; down = false; card.classList.remove('is-tracking'); ['--rx','--ry','--mx','--my'].forEach(p => card.style.removeProperty(p)); setTimeout(() => { dragged = false; }, 350); };
  card.addEventListener('pointerup', release); card.addEventListener('pointercancel', release);
  card.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' '){ e.preventDefault(); doFlip(); } });
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!reduced && matchMedia('(hover:hover) and (pointer:fine)').matches){
    stage.addEventListener('mousemove', e => {
      const r = card.getBoundingClientRect();
      const x = Math.min(1, Math.max(0, (e.clientX - r.left) / r.width)), y = Math.min(1, Math.max(0, (e.clientY - r.top) / r.height));
      card.classList.add('is-tracking');
      card.style.setProperty('--ry', `${(x - .5) * 22}deg`); card.style.setProperty('--rx', `${(.5 - y) * 16}deg`);
      card.style.setProperty('--mx', `${x * 100}%`); card.style.setProperty('--my', `${y * 100}%`);
    });
    stage.addEventListener('mouseleave', () => { card.classList.remove('is-tracking'); ['--rx','--ry','--mx','--my'].forEach(p => card.style.removeProperty(p)); });
  }
  window.__cardLang = l => {
    const T = {fr:['Retourner la carte','Votre nom','Assistance 24/7','E-mail','Carte de membre ABS VIP Consulting, cliquez pour la retourner'],
               en:['Turn the card over','Your name','24/7 assistance','Email','ABS VIP Consulting membership card, click to turn it over'],
               ar:['اقلبوا البطاقة','Your name','24/7 assistance','Email','بطاقة عضوية ABS VIP Consulting، انقروا لقلبها']}[l] || null;
    if (!T) return;
    hint.textContent = T[0]; card.setAttribute('aria-label', T[4]);
    document.getElementById('mc-name').textContent = T[1];
    document.getElementById('mc-avail').textContent = T[2];
    document.getElementById('mc-mail').textContent = T[3];
    document.getElementById('mc-phone').textContent = l === 'fr' ? '+33 6 79 90 90 90' : '+44 7 490 900 900';
  };
  window.__cardLang(document.documentElement.lang || 'fr');
})();

