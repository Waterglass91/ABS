/* Intro : le médaillon apparaît en pivotant, un reflet le traverse, puis le rideau se lève sur le site (à chaque ouverture) */
(function(){
  const root = document.getElementById('i0'); if (!root) return;
  /* l'intro se joue à l'ouverture du site ; en revenant au bureau pendant la visite, le bureau apparaît directement */
  let skip = false; try { skip = sessionStorage.getItem('absIntro') === '1'; sessionStorage.setItem('absIntro', '1'); } catch(e){}
  if (skip){ root.remove(); document.documentElement.classList.remove('i0-on'); if (window.__deskReady) window.__deskReady(); return; }
  const medal = root.querySelector('.i0-medal'), wm = root.querySelector('.i0-wm'), inner = root.querySelector('.i0-inner'), img = medal.querySelector('img');
  let done = false;
  function finish(){
    if (done) return; done = true;
    document.documentElement.classList.remove('i0-on');
    root.remove();
  }
  function reveal(){ if (typeof window.__siteIntro === 'function') window.__siteIntro(true); }
  /* intro facultative : un appui sur « Passer » (ou Échap) ouvre directement le bureau */
  const skipBtn = document.getElementById('i0-skip');
  const lab = {fr:'Passer', ar:'تخطٍّ'}[document.documentElement.lang]; if (lab && skipBtn) skipBtn.textContent = lab;
  function skipNow(){
    if (done) return;
    root.getAnimations({subtree:true}).forEach(x => x.cancel());
    root.style.transition = 'opacity .35s ease'; root.style.opacity = 0;
    reveal(); if (window.__deskReady) window.__deskReady();
    setTimeout(finish, 360);
  }
  if (skipBtn) skipBtn.addEventListener('click', skipNow);
  addEventListener('keydown', e => { if (e.key === 'Escape') skipNow(); });
  function run(){
    if (matchMedia('(prefers-reduced-motion: reduce)').matches || !root.animate){
      medal.style.opacity = 1; medal.style.transform = 'none'; wm.style.opacity = 1; wm.style.letterSpacing = '.5em';
      setTimeout(() => { reveal(); if (window.__deskReady) window.__deskReady(); finish(); }, 1200); return;
    }
    const expo = 'cubic-bezier(.16,1,.3,1)';
    medal.animate([{opacity:0, transform:'scale(.85) rotate(-25deg)'},{opacity:1, transform:'scale(1) rotate(0deg)'}], {duration:1400, easing:expo, fill:'forwards'});
    setTimeout(() => medal.classList.add('shine'), 500);
    wm.animate([{opacity:0, letterSpacing:'.2em'},{opacity:1, letterSpacing:'.5em'}], {duration:1200, delay:450, easing:'cubic-bezier(.33,1,.68,1)', fill:'forwards'});
    const target = document.getElementById('deskmed');
    const onDesk = target && target.offsetParent && scrollY < 40;
    if (onDesk){
      /* sortie : le médaillon recule et vient se poser sur la carte, dans l'étui du bureau */
      setTimeout(() => {
        wm.animate([{opacity:1},{opacity:0}], {duration:400, fill:'forwards'});
        const a = medal.getBoundingClientRect(), b = target.getBoundingClientRect();
        const sx = b.width / a.width, sy = b.height / a.height;
        const dx = (b.left + b.width/2) - (a.left + a.width/2), dy = (b.top + b.height/2) - (a.top + a.height/2);
        medal.getAnimations().forEach(x => { x.commitStyles && x.commitStyles(); x.cancel(); });
        medal.style.opacity = 1; medal.style.transform = 'none';
        medal.animate([{transform:'none'},{transform:`translate(${dx}px,${dy}px) scale(${sx},${sy})`}], {duration:1500, easing:'cubic-bezier(.7,0,.2,1)', fill:'forwards'});
        root.animate([{backgroundColor:'rgba(10,10,10,1)'},{backgroundColor:'rgba(10,10,10,0)'}], {duration:1100, delay:350, easing:'ease-in-out', fill:'forwards'});
        setTimeout(reveal, 900);
        medal.animate([{opacity:1},{opacity:0}], {duration:450, delay:1450, fill:'forwards'}).onfinish = () => { if (window.__deskReady) window.__deskReady(); finish(); };
      }, 1750);
    } else {
      /* sortie : le contenu monte et s'efface, puis le rideau se lève */
      inner.animate([{opacity:1, transform:'none'},{opacity:0, transform:'translateY(-20px)'}], {duration:500, delay:1700, easing:'cubic-bezier(.32,0,.67,0)', fill:'forwards'});
      const curtain = root.animate([{clipPath:'inset(0 0 0 0)'},{clipPath:'inset(0 0 100% 0)'}], {duration:1100, delay:2150, easing:'cubic-bezier(.87,0,.13,1)', fill:'forwards'});
      setTimeout(reveal, 2600);
      curtain.onfinish = () => { if (window.__deskReady) window.__deskReady(); finish(); };
    }
    setTimeout(() => { reveal(); if (window.__deskReady) window.__deskReady(); finish(); }, 7000);
  }
  const deskImg = document.querySelector('.deskimg');
  const dec = el => el && el.decode ? el.decode().catch(()=>{}) : Promise.resolve();
  const ready = Promise.all([dec(img), dec(deskImg)]);
  Promise.race([ready, new Promise(r => setTimeout(r, 3000))]).then(() => requestAnimationFrame(run));
})();
