(function(){
const root = document.getElementById('i3');
if (!root) return;
const LANG = (document.documentElement.lang || 'fr').slice(0,2);
const TXT = {
  fr:{enter:'Entrer', sound:'Son', motion:'Mouvement', loading:'Embarquement…', hintMouse:'Bougez la souris pour regarder autour de la carte.', hintTouch:'Touchez « Mouvement » puis inclinez le téléphone.',
      motionOn:'Inclinez le téléphone pour regarder autour de la carte.', motionNA:'Capteurs indisponibles ici : ils fonctionnent une fois le site en ligne.', motionDenied:'Accès aux mouvements refusé.', noSound:'Le son n’est pas disponible dans ce navigateur.'},
  en:{enter:'Enter', sound:'Sound', motion:'Motion', loading:'Now boarding…', hintMouse:'Move your mouse to look around the card.', hintTouch:'Tap “Motion”, then tilt your phone.',
      motionOn:'Tilt your phone to look around the card.', motionNA:'Motion sensors are unavailable here; they work once the site is online.', motionDenied:'Motion access was declined.', noSound:'Sound is not available in this browser.'},
  ar:{enter:'دخول', sound:'الصوت', motion:'الحركة', loading:'جارٍ الصعود إلى الطائرة…', hintMouse:'حرّكوا الفأرة للنظر حول البطاقة.', hintTouch:'المسوا «الحركة» ثم أميلوا الهاتف.',
      motionOn:'أميلوا الهاتف للنظر حول البطاقة.', motionNA:'المستشعرات غير متاحة هنا، وتعمل بعد نشر الموقع.', motionDenied:'تم رفض الوصول إلى الحركة.', noSound:'الصوت غير متاح في هذا المتصفح.'}
};
const T = TXT[LANG] || TXT.fr;
const setTxt = (id, v) => { const el = document.getElementById(id); if (el) el.textContent = v; };
setTxt('i3-enter-t', T.enter); setTxt('i3-sound-t', T.sound); setTxt('i3-motion', T.motion); setTxt('i3-loader', T.loading);

function bail(){
  try { root.remove(); } catch(e){}
  document.documentElement.classList.remove('i3-on');
  if (typeof window.__siteIntro === 'function') window.__siteIntro(false);
}
if (!window.THREE) { bail(); return; }

const canvas = document.getElementById('i3-canvas');
const statusEl = document.getElementById('i3-status');
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
const touch = matchMedia('(pointer: coarse)').matches;
function say(txt){ statusEl.textContent = txt; statusEl.style.opacity = 1; }

/* Unités : hauteur de l'écran = 1, écran = plan z = 0, la cabine est derrière (z < 0) */
const H = 0.5, EZ0 = 1.6, ASPECT = 1672/941;
let OVERSCAN = 1.25;
const D_NEAR = 0.45, D_FAR = 3.6, D_OUT = 9;
const CROP = {u0:440/1672, uw:1232/1672, vh:520/941};
let W = 0.5, Hs = 1, Ws = 1, FX = 0.5;
const FY = 0.45;  /* cadrage un peu remonté pour garder la lune */

let renderer;
try { renderer = new THREE.WebGLRenderer({canvas, antialias:true, powerPreference:'high-performance'}); }
catch (err) { bail(); return; }
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.outputEncoding = THREE.sRGBEncoding;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.05;
renderer.physicallyCorrectLights = true;

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x060504);
const camera = new THREE.PerspectiveCamera(50, 1, 0.01, 80);
const img = id => document.getElementById('i3-' + id);
const texFrom = (el, srgb) => { const t = new THREE.Texture(el); t.needsUpdate = true; t.anisotropy = 8; if (srgb) t.encoding = THREE.sRGBEncoding; return t; };

function layout(){
  /* en portrait la photo est déjà très recadrée : on évite de l'agrandir davantage */
  OVERSCAN = (W/H < 1.1) ? 1.06 : 1.25;
  Hs = Math.max(2*H, 2*W/ASPECT) * OVERSCAN; Ws = Hs * ASPECT;
  /* en portrait, on centre le plateau et la carte */
  FX = (W/H < 1.1) ? 0.555 : 0.5;
}
function toWorld(u, v, D, out){ const k = (EZ0 + D) / EZ0; return out.set((u - FX) * Ws * k, (FY - v) * Hs * k, -D); }

let DW = 0, DH = 0, depthArr = null;
function readDepth(){
  const el = img('depth'), c = document.createElement('canvas'); c.width = DW = el.naturalWidth; c.height = DH = el.naturalHeight;
  const g = c.getContext('2d'); g.drawImage(el, 0, 0); const p = g.getImageData(0,0,DW,DH).data;
  depthArr = new Float32Array(DW*DH); for (let i=0;i<DW*DH;i++) depthArr[i] = p[i*4]/255;
}
function depthAt(u, v){
  const x = Math.min(DW-1.001, Math.max(0, u*(DW-1))), y = Math.min(DH-1.001, Math.max(0, v*(DH-1)));
  const x0 = x|0, y0 = y|0, fx = x-x0, fy = y-y0, i = y0*DW+x0;
  const n = (depthArr[i]*(1-fx)+depthArr[i+1]*fx)*(1-fy) + (depthArr[i+DW]*(1-fx)+depthArr[i+DW+1]*fx)*fy;
  return 1 / (n*(1/D_NEAR - 1/D_FAR) + 1/D_FAR);
}

const NOISE = `
float hash(vec2 p){ return fract(sin(dot(p, vec2(127.1,311.7))) * 43758.5453); }
float vnoise(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.0-2.0*f);
  return mix(mix(hash(i),hash(i+vec2(1,0)),f.x), mix(hash(i+vec2(0,1)),hash(i+vec2(1,1)),f.x), f.y); }
float fbm(vec2 p){ float a=0.5, s=0.0; for(int i=0;i<5;i++){ s+=a*vnoise(p); p*=2.03; a*=0.5; } return s; }
vec3 toLinear(vec3 c){ return pow(c, vec3(2.2)); }
`;

/* ---------- La cabine (photo en relief) ---------- */
const GX = touch ? 120 : 200, GY = touch ? 68 : 112;
const roomGeo = new THREE.PlaneGeometry(1, 1, GX, GY);
const roomMat = new THREE.ShaderMaterial({
  uniforms:{ tPhoto:{value:null}, tMask:{value:null}, uCand:{value:0}, uFade:{value:1} },
  vertexShader:`varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }`,
  fragmentShader: NOISE + `
    uniform sampler2D tPhoto, tMask; uniform float uCand, uFade; varying vec2 vUv;
    void main(){
      vec4 m = texture2D(tMask, vUv);
      if (m.a > 0.5) discard;                       /* les hublots laissent voir le ciel */
      vec3 c = texture2D(tPhoto, vUv).rgb;
      c *= 1.0 + m.r * 0.3 * uCand;                  /* la bougie vacille */
      gl_FragColor = vec4(toLinear(c) * (1.0 - uFade), 1.0);
    }`
});
const room = new THREE.Mesh(roomGeo, roomMat); scene.add(room);
/* le décor est un fond : il ne masque jamais la carte (évite qu'elle se mélange à la table) */
roomMat.depthWrite = false; room.renderOrder = -2;

/* ---------- Le ciel : nuages qui défilent, étoiles qui scintillent ---------- */
const outGeo = new THREE.PlaneGeometry(1, 1, 8, 8);
const outMat = new THREE.ShaderMaterial({
  uniforms:{ tOut:{value:null}, uTime:{value:0}, uFade:{value:1} },
  vertexShader:`varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }`,
  fragmentShader: NOISE + `
    uniform sampler2D tOut; uniform float uTime, uFade; varying vec2 vUv;
    void main(){
      vec2 uv = vUv;
      float clouds = 1.0 - smoothstep(0.5, 0.58, uv.y);    /* sous l'horizon */
      vec2 q = vec2(uv.x*4.0 + uTime*0.05, uv.y*7.0);
      uv += vec2(fbm(q) - 0.5, (fbm(q + 3.1) - 0.5)*0.4) * 0.012 * clouds;
      uv.x += uTime * 0.0045 * clouds;                   /* l'avion avance */
      vec3 c = texture2D(tOut, clamp(uv, 0.001, 0.999)).rgb;
      float shade = fbm(vec2(vUv.x*3.0 + uTime*0.06, vUv.y*9.0));
      c *= 1.0 - 0.22 * clouds * smoothstep(0.45, 0.8, shade);
      float lum = dot(c, vec3(0.3,0.55,0.15));
      vec2 moon = vec2((1405.0-440.0)/1232.0, 1.0 - 101.0/520.0);
      float away = smoothstep(0.05, 0.08, distance(vUv*vec2(1.0,0.42), moon*vec2(1.0,0.42)));
      float star = smoothstep(0.25, 0.5, lum) * (1.0 - clouds) * away;
      c *= 1.0 + star * 0.9 * sin(uTime*3.0 + vUv.x*300.0 + vUv.y*170.0);
      gl_FragColor = vec4(toLinear(c) * (1.0 - uFade), 1.0);
    }`
});
const outside = new THREE.Mesh(outGeo, outMat); scene.add(outside);
outMat.depthWrite = false; outside.renderOrder = -3;

const tmpV = new THREE.Vector3();
function placeLayers(){
  const p = roomGeo.attributes.position, uv = roomGeo.attributes.uv;
  for (let i=0;i<p.count;i++){ const u = uv.getX(i), v = 1 - uv.getY(i); toWorld(u, v, depthAt(u, v), tmpV); p.setXYZ(i, tmpV.x, tmpV.y, tmpV.z); }
  p.needsUpdate = true; roomGeo.computeBoundingSphere();
  const op = outGeo.attributes.position, ouv = outGeo.attributes.uv;
  for (let i=0;i<op.count;i++){
    const a = ouv.getX(i), b = 1 - ouv.getY(i), u = 0.2 + a*0.95, v = -0.3 + b*0.95;
    toWorld(u, v, D_OUT, tmpV); op.setXYZ(i, tmpV.x, tmpV.y, tmpV.z);
    ouv.setXY(i, (u - CROP.u0)/CROP.uw, 1 - v/CROP.vh);
  }
  op.needsUpdate = true; ouv.needsUpdate = true; outGeo.computeBoundingSphere();
}

/* ---------- Bulles de champagne dans la flûte ---------- */
function spriteTex(stops){
  const c = document.createElement('canvas'); c.width = c.height = 64;
  const g = c.getContext('2d'), gr = g.createRadialGradient(32,32,0,32,32,32);
  stops.forEach(([o,col]) => gr.addColorStop(o,col)); g.fillStyle = gr; g.fillRect(0,0,64,64);
  return new THREE.CanvasTexture(c);
}
const BUB = 34;
const bub = Array.from({length:BUB}, () => ({u:0, v:0, s:0, ph:0}));
function resetBubble(b, anywhere){ b.v = anywhere ? 0.46 + Math.random()*0.38 : 0.84 + Math.random()*0.02; b.u = 0.045 + (Math.random()-0.5)*0.05; b.s = 0.05 + Math.random()*0.06; b.ph = Math.random()*6.28; }
bub.forEach(b => resetBubble(b, true));
const bubGeo = new THREE.BufferGeometry(); bubGeo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(BUB*3),3));
const bubbles = new THREE.Points(bubGeo, new THREE.PointsMaterial({map:spriteTex([[0,'rgba(255,250,225,1)'],[0.35,'rgba(255,240,200,.6)'],[1,'rgba(255,235,190,0)']]), size:0.006, transparent:true, opacity:0, depthWrite:false, blending:THREE.AdditiveBlending}));
scene.add(bubbles);

/* ---------- Lumières : LED dorées, clair de lune, reflet qui balaie la carte ---------- */
const ledKey = new THREE.PointLight(0xffc27a, 4.5, 5, 2); ledKey.position.set(-0.35, 0.75, 0.25); scene.add(ledKey);
const ledSide = new THREE.PointLight(0xffb867, 1.0, 5, 2); ledSide.position.set(0.9, 0.45, -0.4); scene.add(ledSide);
const moonLight = new THREE.DirectionalLight(0xbfd0ee, 0.9); moonLight.position.set(1.2, 0.8, -1.2); scene.add(moonLight);
const sweep = new THREE.PointLight(0xfff0d8, 3.2, 3, 2); scene.add(sweep);
scene.add(new THREE.AmbientLight(0xffe2c0, 0.05));

function makeEnv(photoTex){
  const env = new THREE.Scene();
  const sph = new THREE.Mesh(new THREE.SphereGeometry(6, 64, 32), new THREE.MeshBasicMaterial({map:photoTex, side:THREE.BackSide}));
  sph.rotation.y = Math.PI * 0.5; env.add(sph);
  const panel = (w,h,x,y,z,col,k) => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w,h), new THREE.MeshBasicMaterial({color:new THREE.Color(col).multiplyScalar(k), side:THREE.DoubleSide}));
    m.position.set(x,y,z); m.lookAt(0,0,0); env.add(m);
  };
  panel(6,0.35, 0,4.6,0.5, 0xffc887, 4.0);    /* bandeau LED du plafond */
  panel(0.3,4, -4.8,1.2,1.0, 0xffbf7a, 2.0);  /* LED latérale */
  panel(1.6,1.2, 4.6,1.0,-1.6, 0xcfdcf3, 1.6); /* hublot et lune */
  panel(3.4,1.2, 0,-0.4,5.4, 0xfff0dd, 1.5);    /* réflecteur face */
  const pm = new THREE.PMREMGenerator(renderer);
  const t = pm.fromScene(env, 0.02).texture; pm.dispose(); return t;
}

/* la carte (card.js) est chargée avant ce script */

/* ---------- Ombre douce de la carte sur le sous-main ---------- */
function shadowTex(){
  const c = document.createElement('canvas'); c.width = 256; c.height = 192; const g = c.getContext('2d');
  g.filter = 'blur(14px)'; g.fillStyle = 'rgba(0,0,0,1)'; g.fillRect(44,40,168,112);
  return new THREE.CanvasTexture(c);
}
const shadow = new THREE.Mesh(new THREE.PlaneGeometry(CARD_W*1.45, CARD_H*1.6), new THREE.MeshBasicMaterial({map:shadowTex(), transparent:true, opacity:0, depthWrite:false, polygonOffset:true, polygonOffsetFactor:-2}));
shadow.renderOrder = -1; shadow.material.depthTest = false;
scene.add(shadow);

/* ---------- Rendu ---------- */
const rt = new THREE.WebGLMultisampleRenderTarget(1, 1, {type:THREE.HalfFloatType}); rt.samples = 4;
const composer = new THREE.EffectComposer(renderer, rt);
/* avec une cible de rendu fournie, le composer travaille par défaut en 1x : on l'aligne sur la densité de l'écran */
composer.setPixelRatio(renderer.getPixelRatio());
composer.addPass(new THREE.RenderPass(scene, camera));
const bloom = new THREE.UnrealBloomPass(new THREE.Vector2(1,1), 0.5, 0.5, 0.78);
composer.addPass(bloom);
composer.addPass(new THREE.ShaderPass(THREE.GammaCorrectionShader));

/* ---------- Chorégraphie de la carte ---------- */
let card = null, cardScale = 1;
const restPos = new THREE.Vector3(), restQ = new THREE.Quaternion(), hoverPos = new THREE.Vector3(), hoverQ = new THREE.Quaternion(), padN = new THREE.Vector3();
function computeRest(){
  /* la carte repose à plat sur le sous-main : orientation fixée (la profondeur estimée de la photo est trop approximative pour s'y fier) */
  const c = toWorld(0.556, 0.69, depthAt(0.556, 0.69), new THREE.Vector3());
  restQ.setFromEuler(new THREE.Euler(-1.2, 0.02, 0.035));
  padN.set(0, 0, 1).applyQuaternion(restQ);
  restPos.copy(c).addScaledVector(padN, 0.02);
  shadow.quaternion.copy(restQ); shadow.position.copy(restPos).addScaledVector(padN, -0.012);
  hoverPos.set(0, 0.0, 0.12);
  hoverQ.setFromEuler(new THREE.Euler(-0.05, 0.22, 0.015));
}

let ready = false, exiting = false, handed = false, dead = false, exitT0 = 0, exitFrom = null, t0 = 0, lastT = 0;
const EXIT_DUR = reduced ? 0.5 : 1.7, AUTO_ENTER = 11.5;
function resize(){
  const w = innerWidth, h = innerHeight;
  renderer.setSize(w, h, false); composer.setSize(w, h);
  W = H * (w / h); layout();
  cardScale = Math.min(1, (2*W*0.78)/CARD_W);
  if (ready){ placeLayers(); computeRest(); shadow.scale.setScalar(cardScale); }
}
addEventListener('resize', resize);

/* ---------- Regard : souris, gyroscope ---------- */
const eye = {x:0, y:0, z:EZ0}, target = {x:0, y:0, z:EZ0};
let mode = 'mouse', lastInput = -1e9;
addEventListener('pointermove', e=>{
  if (mode !== 'mouse') return;
  target.x = (e.clientX / innerWidth - 0.5) * 2 * W * 0.4;
  target.y = -(e.clientY / innerHeight - 0.5) * 2 * H * 0.35;
  lastInput = performance.now();
});
let base = null;
function onOrient(e){
  if (e.beta == null || exiting) return;
  if (!base) base = {b:e.beta, g:e.gamma};
  const gx = Math.max(-1, Math.min(1, (e.gamma - base.g)/28)), gy = Math.max(-1, Math.min(1, (e.beta - base.b)/28));
  target.x = gx * W * 0.9; target.y = -gy * H * 0.6; lastInput = performance.now();
}
const btnMotion = document.getElementById('i3-motion');
if (touch && 'DeviceOrientationEvent' in window){
  btnMotion.hidden = false;
  btnMotion.addEventListener('click', async ()=>{
    try {
      if (typeof DeviceOrientationEvent.requestPermission === 'function'){
        if (await DeviceOrientationEvent.requestPermission() !== 'granted') throw new Error('refus');
      }
      addEventListener('deviceorientation', onOrient); mode = 'motion'; base = null;
      btnMotion.setAttribute('aria-pressed','true'); say(T.motionOn);
      setTimeout(()=>{ if (performance.now() - lastInput > 1500) say(T.motionNA); }, 2500);
    } catch (err) { say(T.motionDenied); }
  });
}
function updateCamera(){
  const lim = Math.min(0.4, 0.55*W);
  const ex = Math.max(-lim, Math.min(lim, eye.x)), ey = Math.max(-(W/H < 1.1 ? 0.04 : 0.24), Math.min(W/H < 1.1 ? 0.04 : 0.24, eye.y)), ez = eye.z;
  const near = 0.01, k = near / ez;
  camera.position.set(ex, ey, ez); camera.quaternion.set(0,0,0,1);
  camera.projectionMatrix.makePerspective((-W - ex)*k, (W - ex)*k, (H - ey)*k, (-H - ey)*k, near, 80);
  camera.projectionMatrixInverse.copy(camera.projectionMatrix).invert();
}

/* ---------- Ambiance sonore : cabine, carillon, souffle (tout est synthétisé) ---------- */
let audio = null, soundOn = true;
function startAudio(){
  const ctx = new (window.AudioContext || window.webkitAudioContext)();
  const master = ctx.createGain(); master.gain.value = 0.0001; master.connect(ctx.destination);
  const nb = (secs, brown) => { const b = ctx.createBuffer(1, ctx.sampleRate*secs, ctx.sampleRate), d = b.getChannelData(0); let l = 0;
    for (let i=0;i<d.length;i++){ const w = Math.random()*2-1; if (brown){ l = (l + 0.02*w)/1.02; d[i] = l*3.5; } else d[i] = w; } return b; };
  const drone = ctx.createBufferSource(); drone.buffer = nb(5, true); drone.loop = true;
  const lp = ctx.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 170;
  const dg = ctx.createGain(); dg.gain.value = 0.55; drone.connect(lp).connect(dg).connect(master); drone.start();
  const lfo = ctx.createOscillator(), lfoG = ctx.createGain(); lfo.frequency.value = 0.07; lfoG.gain.value = 35; lfo.connect(lfoG).connect(lp.frequency); lfo.start();
  const white = nb(2, false);
  const air = ctx.createBufferSource(); air.buffer = white; air.loop = true;
  const bp = ctx.createBiquadFilter(); bp.type = 'bandpass'; bp.frequency.value = 900; bp.Q.value = 0.5;
  const ag = ctx.createGain(); ag.gain.value = 0.018; air.connect(bp).connect(ag).connect(master); air.start();
  const api = {
    ctx,
    up(){ const n = ctx.currentTime; master.gain.cancelScheduledValues(n); master.gain.setTargetAtTime(soundOn ? 0.9 : 0.0001, n, 0.6); },
    volume(v){ const n = ctx.currentTime; master.gain.cancelScheduledValues(n); master.gain.setTargetAtTime(Math.max(0.0001, v), n, 0.25); },
    chime(base, amp){
      if (ctx.state !== 'running') return; const n = ctx.currentTime;
      [1, 2.01, 3.02, 4.2].forEach((h, i) => {
        const o = ctx.createOscillator(), g = ctx.createGain(); o.type = 'sine'; o.frequency.value = base*h;
        g.gain.setValueAtTime(0, n); g.gain.linearRampToValueAtTime(amp/(i+1.4), n + 0.01); g.gain.exponentialRampToValueAtTime(0.0001, n + 2.8 - i*0.4);
        o.connect(g).connect(master); o.start(n); o.stop(n + 3);
      });
    },
    whoosh(from, to, dur, amp){
      if (ctx.state !== 'running') return; const n = ctx.currentTime;
      const s = ctx.createBufferSource(); s.buffer = white; const f = ctx.createBiquadFilter(); f.type = 'bandpass'; f.Q.value = 1.2;
      f.frequency.setValueAtTime(from, n); f.frequency.exponentialRampToValueAtTime(to, n + dur);
      const g = ctx.createGain(); g.gain.setValueAtTime(0.0001, n); g.gain.exponentialRampToValueAtTime(amp, n + dur*0.45); g.gain.exponentialRampToValueAtTime(0.0001, n + dur);
      s.connect(f).connect(g).connect(master); s.start(n); s.stop(n + dur + 0.05);
    },
    stop(secs){ const n = ctx.currentTime; master.gain.cancelScheduledValues(n); master.gain.setTargetAtTime(0.0001, n, secs/3); setTimeout(()=>{ try { ctx.close(); } catch(e){} }, secs*1000 + 300); }
  };
  api.up();
  return api;
}
try { audio = startAudio(); } catch (err) { audio = null; }
const unlock = () => { if (audio && audio.ctx.state !== 'running') audio.ctx.resume().then(()=>audio && audio.up()).catch(()=>{}); };
['pointerdown','keydown','touchend'].forEach(ev => document.addEventListener(ev, unlock, true));
const btnSound = document.getElementById('i3-sound');
btnSound.addEventListener('click', ()=>{
  soundOn = !soundOn; btnSound.setAttribute('aria-pressed', String(soundOn));
  if (!audio){ try { audio = startAudio(); } catch (err) { say(T.noSound); return; } }
  if (soundOn){ audio.ctx.resume().catch(()=>{}); audio.volume(0.9); } else audio.volume(0);
});

/* ---------- Entrer : la carte vient vers vous, on traverse le médaillon ---------- */
function enter(){
  if (exiting || !ready || !card) return;
  exiting = true; mode = 'exit'; target.x = 0; target.y = 0;
  if (audio){ audio.whoosh(300, 2400, 1.2, 0.22); audio.chime(523.25, 0.08); const a = audio; setTimeout(()=>a.stop(1.2), 700); audio = null; }
  exitFrom = {pos:card.position.clone(), q:card.quaternion.clone(), s:card.scale.x};
  exitT0 = clock.getElapsedTime();
  root.classList.add('i3-leaving');
}
document.getElementById('i3-enter').addEventListener('click', enter);
function handOff(){
  document.documentElement.classList.remove('i3-on');
  if (typeof window.__siteIntro === 'function') window.__siteIntro(true);
  root.classList.add('i3-out');
  setTimeout(()=>{ dead = true; try { renderer.dispose(); renderer.forceContextLoss(); } catch(e){} root.remove(); }, 1000);
}

/* ---------- Boucle ---------- */
const clock = new THREE.Clock();
const ease = x => x<.5 ? 4*x*x*x : 1-Math.pow(-2*x+2,3)/2;
const smooth = (a,b,x) => { x = Math.min(1, Math.max(0, (x-a)/(b-a))); return x*x*(3-2*x); };
let candS = 0, chimed = false, whooshed = false;
const qTmp = new THREE.Quaternion(), qFlip = new THREE.Quaternion(), qFace = new THREE.Quaternion(), yAxis = new THREE.Vector3(0,1,0);
function frame(){
  if (dead) return;
  const t = clock.getElapsedTime() - t0, dt = Math.min(0.05, Math.max(0.001, t - lastT)); lastT = t;
  if (mode === 'mouse' && performance.now() - lastInput > 2500 && !reduced){
    target.x = Math.sin(t*0.35) * W * 0.3; target.y = Math.sin(t*0.23) * H * 0.16;
  }
  const s = mode === 'exit' ? 0.12 : 0.06;
  eye.x += (target.x-eye.x)*s; eye.y += (target.y-eye.y)*s;

  const fadeIn = reduced ? 0 : 1 - smooth(0.0, 1.4, t);
  roomMat.uniforms.uFade.value = fadeIn; outMat.uniforms.uFade.value = fadeIn;
  outMat.uniforms.uTime.value = reduced ? 0 : t;
  candS += ((reduced ? 0 : Math.sin(t*5.3)*0.5 + (Math.random()-0.5)*0.7) - candS) * 0.2;
  roomMat.uniforms.uCand.value = candS;
  bubbles.material.opacity = 0.9 * (1 - fadeIn);

  /* la carte : posée, se soulève, fait un tour, flotte */
  const lift = reduced ? 1 : ease(smooth(1.3, 3.5, t));
  const flipP = reduced ? 0 : ease(smooth(4.1, 6.7, t));
  card.position.lerpVectors(restPos, hoverPos, lift);
  card.position.addScaledVector(padN, Math.sin(lift*Math.PI)*0.06);
  qTmp.copy(restQ).slerp(hoverQ, lift);
  qFlip.setFromAxisAngle(yAxis, flipP * Math.PI * 2);
  qTmp.multiply(qFlip);
  if (!reduced){
    const fl = smooth(3.0, 4.5, t);
    qFace.setFromEuler(new THREE.Euler(Math.sin(t*0.6)*0.05*fl, Math.sin(t*0.45)*0.16*fl, 0)); qTmp.multiply(qFace);
    card.position.y += Math.sin(t*0.9)*0.008*fl;
  }
  card.quaternion.copy(qTmp);
  card.scale.setScalar(cardScale * (1 + 0.0*lift));
  shadow.material.opacity = 0.85 * (1 - lift) * (1 - fadeIn);
  sweep.position.set(Math.cos(t*0.7)*0.8, 0.3 + Math.sin(t*0.5)*0.25, 0.7);
  if (audio && !chimed && t > 1.4){ chimed = true; audio.chime(659.25, 0.09); }
  if (audio && !whooshed && t > 4.15){ whooshed = true; audio.whoosh(500, 1800, 1.4, 0.12); }

  /* bulles */
  const bp = bubGeo.attributes.position;
  bub.forEach((b,i)=>{
    if (!reduced){ b.v -= b.s * dt * 0.35; b.u += Math.sin(t*4 + b.ph) * dt * 0.0015; if (b.v < 0.45) resetBubble(b, false); }
    toWorld(b.u, b.v, depthAt(b.u, b.v) - 0.01, tmpV); bp.setXYZ(i, tmpV.x, tmpV.y, tmpV.z);
  });
  bp.needsUpdate = true;

  if (!exiting && !reduced && t > AUTO_ENTER && performance.now() - lastInput > 1500) enter();
  if (exiting){
    const p = Math.min(1, (clock.getElapsedTime() - exitT0) / EXIT_DUR), e = ease(p);
    const medY = -CARD_H*(0.5-0.368) * exitFrom.s;
    const goal = new THREE.Vector3(0, medY, EZ0 - 0.22);
    card.position.lerpVectors(exitFrom.pos, goal, e);
    card.quaternion.copy(exitFrom.q).slerp(new THREE.Quaternion(), Math.min(1, e*1.3));
    card.scale.setScalar(exitFrom.s);
    const f = smooth(0.25, 0.85, p);
    roomMat.uniforms.uFade.value = f; outMat.uniforms.uFade.value = f; bubbles.material.opacity = 0.9*(1-f);
    root.style.setProperty('--i3-black', smooth(0.62, 1, p).toFixed(3));
    if (p >= 1 && !handed){ handed = true; handOff(); }
  }
  updateCamera();
  composer.render();
  requestAnimationFrame(frame);
}

/* ---------- Démarrage ---------- */
const mv = getComputedStyle(document.documentElement).getPropertyValue('--medal');
const mm = mv && mv.match(/url\(\s*["']?([^"')]+)["']?\s*\)/);
if (mm) img('logo').src = mm[1];
const imgs = ['logo','photo','outside','masks','depth'].map(img);
const giveUp = setTimeout(()=>{ if (!ready) bail(); }, 20000);
const fontsReady = (document.fonts && document.fonts.load) ? Promise.all([document.fonts.load('400 40px Jost'), document.fonts.load('500 40px "Bodoni Moda"')]).catch(()=>{}) : Promise.resolve();
Promise.all(imgs.map(el => el.decode ? el.decode() : Promise.resolve()).concat([fontsReady])).then(()=>{
  readDepth();
  roomMat.uniforms.tPhoto.value = texFrom(img('photo'), false);
  roomMat.uniforms.tMask.value = texFrom(img('masks'), false);
  const outTex = texFrom(img('outside'), false); outTex.wrapS = outTex.wrapT = THREE.ClampToEdgeWrapping; outMat.uniforms.tOut.value = outTex;
  scene.environment = makeEnv(texFrom(img('photo'), true));
  buildCard(img('logo'), renderer, 2048, g => {
    clearTimeout(giveUp);
    card = g; scene.add(card);
    ready = true; resize();
    root.classList.add('i3-ready');
    say(touch ? T.hintTouch : T.hintMouse);
    setTimeout(()=>{ statusEl.style.opacity = 0; }, 6000);
    t0 = clock.getElapsedTime();
    frame();
  });
}).catch(()=>{ clearTimeout(giveUp); bail(); });
})();
