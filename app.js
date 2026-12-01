/* ABS VIP Consulting — navigation par pages, langues, services, voyage, formulaire, carte 3D */
(function(){
const $ = (s, c = document) => c.querySelector(s);
const $$ = (s, c = document) => [...c.querySelectorAll(s)];
const root = document.documentElement;
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
const touch = matchMedia('(pointer: coarse)').matches;
let lang = root.lang || 'fr';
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

/* ---------- Horloges ---------- */
const CITIES = [['c.london','Europe/London'],['c.paris','Europe/Paris'],['c.ny','America/New_York'],['c.dubai','Asia/Dubai']];
function clocks(){
  const box = $('.clocks'); if (!box) return;
  const f = tz => new Intl.DateTimeFormat('fr-FR', {hour:'2-digit', minute:'2-digit', timeZone:tz}).format(new Date());
  box.innerHTML = `<p>${t('h.clocks')}</p>` + CITIES.map(([k,tz]) => `<div class="clock"><small>${t(k)}</small><b dir="ltr">${f(tz)}</b></div>`).join('');
}
setInterval(clocks, 30000);

/* ---------- Services ---------- */
const srcset = n => `<img src="img/${n}.webp" srcset="img/${n}-m.webp 960w, img/${n}.webp 1672w" sizes="(max-width:900px) 94vw, 50vw" alt="" loading="lazy" decoding="async">`;
function services(){
  const S = SERVICES[lang], U = UI[lang];
  $('#home-cards').innerHTML = MAIN.map(([i, img], n) => `
    <li><a class="card rv" href="#services-${SLUG[n]}"><div class="im">${srcset(img)}</div>
      <div class="tx"><h3>${esc(S[i].title)}</h3><p>${S[i].short}</p><span class="link">${esc(U.more)}</span></div></a></li>`).join('');
  $('#svc-index').innerHTML = MAIN.map(([i], n) => `<a href="#services-${SLUG[n]}">${esc(S[i].title)}</a>`).join('')
    + `<a href="#services-composer">${t('co.title')}</a><a href="#services-autres">${t('o.title')}</a>`;
  $('#svc-list').innerHTML = MAIN.map(([i, img, need], n) => `
    <article class="svc" id="services-${SLUG[n]}" data-anchor="services-${SLUG[n]}">
      <div class="im rv">${srcset(img)}</div>
      <div class="rv"><h2>${esc(S[i].title)}</h2>${S[i].long.map(p => `<p>${p}</p>`).join('')}
        <div class="ctas"><a class="btn btn-gold" href="#contact" data-need="${need}">${t('sv.ask')}</a>${SLUG[n] === 'voyages' ? `<a class="btn btn-line" href="#services-composer">${t('sv.composeLink')}</a>` : ''}</div></div>
    </article>`).join('');
  $('#others').innerHTML = OTHER.map(([i, need]) => `<li class="rv"><h3>${esc(S[i].title)}</h3><p>${S[i].long[0]}</p><a class="link" href="#contact" data-need="${need}">${t('sv.ask')}</a></li>`).join('');
}

/* ---------- Composez votre voyage ---------- */
const trip = { d:0, envies:new Set(), nights:7, pax:2, mode:'jet' };
function composer(){
  const D = DESTS[lang], L = UI[lang], E = ENVIES[lang];
  const keys = Object.keys(E);
  if (!trip.envies.size || ![...trip.envies].every(k => keys.includes(k))) trip.envies = new Set([keys[1]]);
  $('#dests').innerHTML = D.map((d, i) => `<button type="button" class="dest" role="radio" aria-checked="${i === trip.d}" data-i="${i}"><img src="${d.img}" alt="" loading="lazy"><span><strong>${esc(d.name)}</strong><small>${esc(d.vol)}</small></span></button>`).join('');
  $('#envies').innerHTML = keys.map(k => `<button type="button" class="chip" aria-pressed="${trip.envies.has(k)}">${esc(k)}</button>`).join('');
  const d = D[trip.d], jet = trip.mode === 'jet';
  $('#c-nights').textContent = L.nights(trip.nights); $('#c-pax').textContent = trip.pax; $('#c-range').value = trip.nights;
  $$('.seg button').forEach(b => b.setAttribute('aria-checked', String(b.dataset.mode === trip.mode)));
  const img = $('#c-img'); if (img.getAttribute('src') !== d.img){ img.src = d.img; img.style.objectPosition = d.pos || '50% 50%'; }
  $('#c-name').textContent = d.name; $('#c-sub').textContent = d.sub;
  $('#m-n').textContent = L.nights(trip.nights); $('#m-p').textContent = trip.pax; $('#m-f').textContent = jet ? L.jet : L.firstShort;
  const lc = s => L.lcFirst ? s.charAt(0).toLowerCase() + s.slice(1) : s;
  const apt = jet ? d.apt : (d.aptFirst || d.apt), tr = jet ? d.transfer : (d.transferFirst || d.transfer);
  const rows = [{k:L.day(1), t: jet ? L.tJet : L.tFirst, x: L.dep(jet ? L.fromJet : L.fromFirst, apt, tr, lc(d.stay))}];
  const exps = [{t:L.sig, x:d.signature}, ...[...trip.envies].map(e => ({t:e, x:E[e]}))];
  const middle = trip.nights - 1, used = Math.min(exps.length, middle);
  for (let i=0;i<used;i++) rows.push({k:L.day(i+2), ...exps[i]});
  const rest = middle - used;
  if (rest > 0) rows.push({k: rest === 1 ? L.day(used+2) : L.days(used+2, trip.nights), t:L.restT, x:L.restX});
  rows.push({k:L.day(trip.nights+1), t:L.backT, x: jet ? L.backJet : L.backFirst});
  $('#c-list').innerHTML = rows.map(r => `<li><span class="k">${r.k}</span><span><span class="t">${esc(r.t)}</span><span class="x">${r.x}</span></span></li>`).join('');
}
$('#dests').addEventListener('click', e => { const b = e.target.closest('.dest'); if (b){ trip.d = +b.dataset.i; composer(); } });
$('#envies').addEventListener('click', e => { const b = e.target.closest('.chip'); if (!b) return; const k = b.textContent;
  if (trip.envies.has(k)){ if (trip.envies.size > 1) trip.envies.delete(k); } else trip.envies.add(k); composer(); });
$('#c-range').addEventListener('input', e => { trip.nights = +e.target.value; composer(); });
$$('.stepper button').forEach(b => b.addEventListener('click', () => { trip.pax = Math.max(1, Math.min(12, trip.pax + +b.dataset.d)); composer(); }));
$$('.seg button').forEach(b => b.addEventListener('click', () => { trip.mode = b.dataset.mode; composer(); }));
$('#c-cta').addEventListener('click', () => {
  const D = DESTS[lang], L = UI[lang];
  needs = new Set(['trip']);
  presetMsg = L.msg(D[trip.d].name, [...trip.envies].join(', '), trip.nights, trip.pax, trip.mode === 'jet' ? L.jetLow : L.firstLow);
  $('#f-place').value = D[trip.d].name;
});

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
});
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
function route(){
  let h = decodeURIComponent(location.hash.slice(1));
  if (['fr','en','ar'].includes(h)){ setLang(h); h = 'accueil'; history.replaceState(null, '', '#accueil'); }
  let page = h.split('-')[0]; if (!PAGES.includes(page)) page = 'accueil';
  if (page !== current){
    $$('.page').forEach(p => p.classList.toggle('on', p.dataset.page === page));
    current = page;
    if (!h.includes('-')) scrollTo(0, 0);
  } else if (!h.includes('-')) scrollTo({top:0, behavior: reduced ? 'auto' : 'smooth'});
  $$('[data-route]').forEach(a => { if (a.dataset.route === page) a.setAttribute('aria-current','page'); else a.removeAttribute('aria-current'); });
  if (h.includes('-')){ const el = document.querySelector(`[data-anchor="${CSS.escape(h)}"]`); if (el) requestAnimationFrame(() => el.scrollIntoView({behavior:'auto'})); }
  if (page === 'contact'){ needChips(); if (presetMsg && !$('#f-msg').value) $('#f-msg').value = presetMsg; }
  menu(false);
  reveals($(`.page[data-page="${page}"]`));
  cardViewer(page === 'adhesion');
  solid();
}
addEventListener('hashchange', route);
document.addEventListener('click', e => { const a = e.target.closest('a[href^="#"]'); if (a && a.getAttribute('href') === location.hash){ e.preventDefault(); route(); } });

/* ---------- En-tête et menu ---------- */
const hdr = $('#hdr');
function solid(){ hdr.classList.toggle('solid', scrollY > 30 || current !== 'accueil'); }
addEventListener('scroll', solid, {passive:true});
const burger = $('.burger');
function menu(open){ root.classList.toggle('menu-open', open); burger.setAttribute('aria-expanded', String(open)); burger.setAttribute('aria-label', t(open ? 'n.close' : 'n.open')); document.body.style.overflow = open ? 'hidden' : ''; }
burger.addEventListener('click', () => menu(!root.classList.contains('menu-open')));
addEventListener('keydown', e => { if (e.key === 'Escape') menu(false); });

/* ---------- Carte de membre en 3D (page Adhésion) ---------- */
let viewer = null;
function cardViewer(on){
  if (!on){ if (viewer) viewer.pause(); return; }
  if (viewer){ viewer.play(); return; }
  if (!window.THREE || typeof buildCard !== 'function'){ setTimeout(() => current === 'adhesion' && cardViewer(true), 400); return; }
  viewer = makeViewer($('#card-stage'));
}
function makeViewer(stage){
  const fallback = () => { stage.innerHTML = '<div class="fallback"><img src="img/carte.webp" alt=""></div>'; return {play(){}, pause(){}}; };
  let renderer;
  try { renderer = new THREE.WebGLRenderer({antialias:true, alpha:true}); } catch(e){ return fallback(); }
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.outputEncoding = THREE.sRGBEncoding; renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.physicallyCorrectLights = true;
  stage.appendChild(renderer.domElement);
  const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(28, 1, 0.01, 20);
  const env = new THREE.Scene();
  env.add(new THREE.Mesh(new THREE.BoxGeometry(12,12,12), new THREE.MeshBasicMaterial({color:0x070605, side:THREE.BackSide})));
  const panel = (w,h,x,y,z,col,k) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w,h), new THREE.MeshBasicMaterial({color:new THREE.Color(col).multiplyScalar(k), side:THREE.DoubleSide})); m.position.set(x,y,z); m.lookAt(0,0,0); env.add(m); };
  panel(5,2,-1,4.5,2,0xfff1dc,4.5); panel(.7,5,-5,.5,1.5,0xffd9a8,3.6); panel(.5,5,5,0,-1,0xe6ecf5,2.2); panel(4,1.4,0,-.5,5.5,0xfff0d8,2.2);
  const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(env, .02).texture; pm.dispose();
  const sweep = new THREE.PointLight(0xffe6c0, 3.2, 4, 2); scene.add(sweep);
  let card = null, rotY = -0.35, rotX = 0.08, tY = -0.35, tX = 0.08, drag = null, moved = 0, running = true, last = 0, idle = 0;
  const logo = new Image(); logo.src = 'img/medal.webp';
  const fonts = document.fonts && document.fonts.load ? Promise.all([document.fonts.load('400 40px Jost'), document.fonts.load('500 40px "Bodoni Moda"')]).catch(()=>{}) : Promise.resolve();
  Promise.all([logo.decode ? logo.decode() : Promise.resolve(), fonts]).then(() => { buildCard(logo, renderer, 2048, g => { card = g; scene.add(card); }); }).catch(() => { renderer.dispose(); stage.innerHTML = ''; fallback(); });
  function size(){
    const w = stage.clientWidth, h = stage.clientHeight; if (!w || !h) return;
    renderer.setSize(w, h, false); cam.aspect = w / h;
    const fit = Math.max(0.5 / (2*Math.tan(14*Math.PI/180)), (CARD_W*1.18) / (2*Math.tan(14*Math.PI/180)*cam.aspect));
    cam.position.set(0, 0, fit); cam.updateProjectionMatrix();
  }
  const ro = new ResizeObserver(size); ro.observe(stage); size();
  stage.addEventListener('pointerdown', e => { drag = {x:e.clientX, y:e.clientY, ty:tY, tx:tX}; moved = 0; stage.setPointerCapture(e.pointerId); });
  stage.addEventListener('pointermove', e => { if (!drag) return; const dx = e.clientX - drag.x, dy = e.clientY - drag.y; moved = Math.max(moved, Math.hypot(dx, dy));
    tY = drag.ty + dx * 0.012 * (root.dir === 'rtl' ? 1 : 1); tX = Math.max(-0.6, Math.min(0.6, drag.tx + dy * 0.006)); idle = 0; });
  const up = () => { if (drag && moved < 6) tY = Math.round((tY) / Math.PI) * Math.PI + Math.PI; drag = null; idle = 0; };
  stage.addEventListener('pointerup', up); stage.addEventListener('pointercancel', up);
  stage.tabIndex = 0; stage.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' '){ e.preventDefault(); tY += Math.PI; } });
  function loop(ts){
    if (!running) return;
    const dt = Math.min(0.05, (ts - last) / 1000 || 0.016); last = ts; idle += dt;
    if (!drag && !reduced && idle > 2.5) tY += dt * 0.25;
    rotY += (tY - rotY) * 0.08; rotX += (tX - rotX) * 0.08;
    if (card){ card.rotation.set(rotX, rotY, 0); card.position.y = reduced ? 0 : Math.sin(ts/1300) * 0.008; }
    sweep.position.set(Math.cos(ts/1600) * 0.9, 0.4 + Math.sin(ts/2100) * 0.25, 0.8);
    renderer.render(scene, cam);
    requestAnimationFrame(loop);
  }
  requestAnimationFrame(loop);
  return { play(){ if (!running){ running = true; requestAnimationFrame(loop); } }, pause(){ running = false; } };
}

/* ---------- Rendu complet (au chargement et à chaque changement de langue) ---------- */
function render(){ applyTexts(); clocks(); services(); composer(); needChips(); reveals(document); }
render();
route();

/* l'intro 3D rend la main ici */
window.__siteIntro = () => { hdr.style.opacity = 0; requestAnimationFrame(() => { hdr.style.transition = 'opacity .9s ease'; hdr.style.opacity = 1; }); };
})();
