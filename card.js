/* ---------- Carte de membre ABS en 3D ----------
   Recto : métal noir tourné, guilloché, cadre et inscriptions incrustés d'or, médaillon en relief.
   Verso : métal vert nuit, damas gravé, bande filigrane argent, textes cuivre (repris du site).
   Tout est dessiné dans le navigateur : couleur, brillance, métal et relief (carte de normales). */
const CARD_W = 0.62, CARD_H = CARD_W * 54 / 85.6, CARD_T = 0.0075, CARD_R = CARD_W * 0.032;

function cardCanvas(w, h){ const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
function spacedText(g, txt, x, y, spacing, align){
  /* lettres espacées, centrées sur x (canvas ne gère pas partout letterSpacing) */
  const chars = [...txt], ws = chars.map(ch => g.measureText(ch).width);
  const total = ws.reduce((a,b)=>a+b,0) + spacing*(chars.length-1);
  let cx = align === 'left' ? x : x - total/2;
  chars.forEach((ch,i) => { g.fillText(ch, cx, y); cx += ws[i] + spacing; });
}
function roundRectPath(g, x, y, w, h, r){
  g.beginPath(); g.moveTo(x+r,y); g.arcTo(x+w,y,x+w,y+h,r); g.arcTo(x+w,y+h,x,y+h,r); g.arcTo(x,y+h,x,y,r); g.arcTo(x,y,x+w,y,r); g.closePath();
}
function blurField(src, S, H2, r){
  const tmp = new Float32Array(S*H2), out = new Float32Array(src);
  for (let pass=0; pass<2; pass++){
    for (let y=0;y<H2;y++){ let acc=0; const row=y*S;
      for (let x=-r;x<=r;x++) acc += out[row+Math.min(S-1,Math.max(0,x))];
      for (let x=0;x<S;x++){ tmp[row+x]=acc/(2*r+1); acc += out[row+Math.min(S-1,x+r+1)] - out[row+Math.max(0,x-r)]; } }
    for (let x=0;x<S;x++){ let acc=0;
      for (let y=-r;y<=r;y++) acc += tmp[Math.min(H2-1,Math.max(0,y))*S+x];
      for (let y=0;y<H2;y++){ out[y*S+x]=acc/(2*r+1); acc += tmp[Math.min(H2-1,y+r+1)*S+x] - tmp[Math.max(0,y-r)*S+x]; } }
  }
  return out;
}
function readChannel(canvas, ch){
  const d = canvas.getContext('2d').getImageData(0,0,canvas.width,canvas.height).data, n = canvas.width*canvas.height, a = new Float32Array(n);
  for (let i=0;i<n;i++) a[i] = d[i*4+ch]/255; return a;
}
function makeTex(canvasOrData, w, h, srgb, maxAniso){
  let t;
  if (canvasOrData instanceof HTMLCanvasElement){ t = new THREE.CanvasTexture(canvasOrData); }
  else { t = new THREE.DataTexture(canvasOrData, w, h, THREE.RGBAFormat); t.flipY = true; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; }
  t.anisotropy = maxAniso; if (srgb) t.encoding = THREE.sRGBEncoding; t.needsUpdate = true; return t;
}
/* relief → carte de normales */
function normalFromHeight(h, W2, H2, k){
  const out = new Uint8Array(W2*H2*4);
  for (let y=0;y<H2;y++) for (let x=0;x<W2;x++){
    const i = y*W2+x, o = i*4;
    const xl = h[y*W2+Math.max(0,x-1)], xr = h[y*W2+Math.min(W2-1,x+1)], yu = h[Math.max(0,y-1)*W2+x], yd = h[Math.min(H2-1,y+1)*W2+x];
    let nx = (xl-xr)*k, ny = (yd-yu)*k, nz = 1; const l = Math.hypot(nx,ny,nz);
    out[o] = (nx/l*0.5+0.5)*255; out[o+1] = (ny/l*0.5+0.5)*255; out[o+2] = (nz/l*0.5+0.5)*255; out[o+3] = 255;
  }
  return out;
}

function buildFront(logo, W2){
  const H2 = Math.round(W2*54/85.6), s = W2/856, cq = W2/100;
  /* calques dessinés : or (masque), gravures (masque), émail du médaillon */
  const gold = cardCanvas(W2,H2), gg = gold.getContext('2d');
  const eng = cardCanvas(W2,H2), ge = eng.getContext('2d');
  const med = cardCanvas(W2,H2), gm = med.getContext('2d');
  /* guilloché : vagues fines, comme le site, effacées autour du médaillon */
  ge.strokeStyle = '#fff'; ge.lineWidth = Math.max(1, 0.9*s);
  for (let k=-6;k<64;k++){
    const y0 = k*9.2; ge.beginPath();
    for (let x=-10;x<=880;x+=6){ const y = y0 + Math.sin(x/74 + k*.19)*15 + Math.sin(x/31 - k*.07)*3.2; x===-10 ? ge.moveTo(x*s,y*s) : ge.lineTo(x*s,y*s); }
    ge.stroke();
  }
  ge.globalCompositeOperation = 'destination-out';
  const mcx = W2*0.5, mcy = H2*0.368, mr = 12*cq;
  const gr = ge.createRadialGradient(0,0,0,0,0,1);
  gr.addColorStop(0,'rgba(0,0,0,1)'); gr.addColorStop(0.62,'rgba(0,0,0,1)'); gr.addColorStop(1,'rgba(0,0,0,0)');
  ge.save(); ge.translate(W2*0.5, H2*0.44); ge.scale(W2*0.34, H2*0.52); ge.fillStyle = gr; ge.beginPath(); ge.arc(0,0,1,0,Math.PI*2); ge.fill(); ge.restore();
  ge.globalCompositeOperation = 'source-over';
  /* cadre gravé incrusté d'or */
  gg.strokeStyle = '#fff'; gg.lineWidth = 0.3*cq;
  roundRectPath(gg, 3.3*cq, 3.3*cq, W2-6.6*cq, H2-6.6*cq, 1.6*cq); gg.stroke();
  /* inscriptions */
  gg.fillStyle = '#fff'; gg.textBaseline = 'middle';
  gg.font = `400 ${2.5*cq}px Jost, Futura, "Helvetica Neue", sans-serif`;
  spacedText(gg, 'VIP', W2/2 + 0.75*cq, H2*0.635, 1.5*cq);
  spacedText(gg, 'CONSULTING', W2/2 + 0.75*cq, H2*0.705, 1.5*cq);
  gg.font = `400 ${1.35*cq}px Jost, Futura, "Helvetica Neue", sans-serif`;
  spacedText(gg, 'LIFESTYLE COORDINATOR  ·  WORLDWIDE ASSISTANCE', W2/2, H2*0.80, 0.32*cq);
  /* médaillon : le vrai logo */
  gm.drawImage(logo, mcx - mr, mcy - mr, 2*mr, 2*mr);
  const disk = cardCanvas(W2,H2), gd = disk.getContext('2d'); gd.fillStyle = '#fff'; gd.beginPath(); gd.arc(mcx, mcy, mr*0.975, 0, Math.PI*2); gd.fill();

  const goldA = blurField(readChannel(gold,3), W2, H2, 1), engA = readChannel(eng,3);
  const medA = readChannel(med,3), medF = blurField(medA, W2, H2, 1), medS = blurField(medA, W2, H2, Math.round(W2/300)), diskA = blurField(readChannel(disk,3), W2, H2, 1);
  const n = W2*H2, h = new Float32Array(n), col = new Uint8Array(n*4), orm = new Uint8Array(n*4);
  for (let y=0;y<H2;y++) for (let x=0;x<W2;x++){
    const i = y*W2+x, o = i*4;
    /* métal tourné : fines stries circulaires autour du médaillon */
    const dist = Math.hypot(x-mcx, (y-mcy)*1.0);
    const ring = Math.sin(dist*0.9 + Math.sin(dist*0.031)*3.0) * 0.5 + 0.5;
    const conic = 0.5 + 0.5*Math.sin(Math.atan2(y-mcy, x-mcx)*6);
    let hv = 0.5 + ring*0.006;
    hv -= engA[i]*0.035;
    hv += goldA[i]*0.05;
    const inMed = diskA[i];
    const mt = Math.min(1, medF[i]*1.2);
    hv = hv*(1-inMed) + inMed*(0.5 + 0.03 + mt*0.07 + medS[i]*mt*0.03);
    h[i] = hv;
    /* couleurs : noir métal, or champagne, émail noir */
    const g = Math.max(goldA[i], inMed*mt);
    const enamel = inMed*(1-mt);
    let r = 20 + conic*10, gC = 19 + conic*9, b = 18 + conic*8;
    r = r*(1-g) + 236*g; gC = gC*(1-g) + 208*g; b = b*(1-g) + 152*g;
    r = r*(1-enamel) + 9*enamel; gC = gC*(1-enamel) + 9*enamel; b = b*(1-enamel) + 8*enamel;
    col[o]=r; col[o+1]=gC; col[o+2]=b; col[o+3]=255;
    const rough = 0.3*(1-g) + 0.2*g; const roughE = rough*(1-enamel) + 0.32*enamel;
    orm[o]=255; orm[o+1]=(roughE - engA[i]*0.12)*255; orm[o+2]=(1-enamel)*255; orm[o+3]=255;
  }
  return {col, orm, nrm: normalFromHeight(h, W2, H2, W2/70), W2, H2};
}

function buildBack(W2, done){
  /* le verso du site est un SVG : on le reprend tel quel, puis on en tire la gravure */
  const src = document.querySelector('.card-back svg');
  const H2 = Math.round(W2*54/85.6);
  const finish = (img) => {
    const c = cardCanvas(W2,H2), g = c.getContext('2d');
    if (img){ g.drawImage(img, 0, 0, W2, H2); }
    else {
      g.fillStyle = '#0d1615'; g.fillRect(0,0,W2,H2);
      g.strokeStyle = '#c9cccc'; g.lineWidth = W2*0.0035; roundRectPath(g, W2*0.023, W2*0.023, W2*0.954, H2-W2*0.046, W2*0.023); g.stroke();
      g.fillStyle = '#e0a57a'; g.textAlign = 'center'; g.textBaseline = 'middle';
      g.font = `italic ${W2*0.047}px "Cormorant Garamond", Garamond, serif`; g.fillText('Private member', W2/2, H2*0.28);
      g.font = `600 ${W2*0.03}px Jost, sans-serif`; g.fillText('Membership n° 9090-0001', W2/2, H2*0.38);
      g.font = `500 ${W2*0.024}px Jost, sans-serif`; g.fillText('info@absvipconsulting.com', W2/2, H2*0.72);
    }
    const d = g.getImageData(0,0,W2,H2).data, n = W2*H2;
    const lum = new Float32Array(n);
    for (let i=0;i<n;i++){ const r=d[i*4], gg=d[i*4+1], b=d[i*4+2]; lum[i] = Math.max(0, (0.3*r+0.55*gg+0.15*b)/255 - 0.075); }
    const lb = blurField(lum, W2, H2, 1);
    const h = new Float32Array(n), col = new Uint8Array(n*4), orm = new Uint8Array(n*4);
    for (let i=0;i<n;i++){
      const o=i*4, e = Math.min(1, lb[i]*2.2);
      h[i] = 0.5 - e*0.03 + (Math.sin(Math.floor(i/W2)*1.7)*0.5+0.5)*0.002;
      const r=d[o], gg=d[o+1], b=d[o+2];
      const warm = (r - b) > 25 ? 1 : 0;   /* cuivre */
      col[o]=Math.min(255, r*1.05); col[o+1]=Math.min(255, gg*1.05); col[o+2]=Math.min(255, b*1.05); col[o+3]=255;
      orm[o]=255; orm[o+1]=(0.38 - e*0.18)*255; orm[o+2]=(0.85 + 0.15*Math.max(warm, e))*255; orm[o+3]=255;
    }
    done({col, orm, nrm: normalFromHeight(h, W2, H2, W2/90), W2, H2});
  };
  if (!src) return finish(null);
  try {
    const clone = src.cloneNode(true);
    clone.setAttribute('xmlns','http://www.w3.org/2000/svg'); clone.setAttribute('width', W2); clone.setAttribute('height', H2);
    clone.querySelectorAll('text').forEach(t => {
      if (/Votre nom|Your name|اسمك/.test(t.textContent)) t.textContent = 'Private member';
    });
    const url = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(new XMLSerializer().serializeToString(clone));
    const im = new Image(); im.onload = () => finish(im); im.onerror = () => finish(null); im.src = url;
  } catch (err) { finish(null); }
}

function cardShape(){
  const s = new THREE.Shape(), w = CARD_W/2, h = CARD_H/2, r = CARD_R;
  s.moveTo(-w+r,-h); s.lineTo(w-r,-h); s.quadraticCurveTo(w,-h,w,-h+r); s.lineTo(w,h-r); s.quadraticCurveTo(w,h,w-r,h);
  s.lineTo(-w+r,h); s.quadraticCurveTo(-w,h,-w,h-r); s.lineTo(-w,-h+r); s.quadraticCurveTo(-w,-h,-w+r,-h);
  return s;
}
function faceGeo(){
  const g = new THREE.ShapeGeometry(cardShape(), 16), p = g.attributes.position, uv = g.attributes.uv;
  for (let i=0;i<p.count;i++) uv.setXY(i, p.getX(i)/CARD_W + 0.5, p.getY(i)/CARD_H + 0.5);
  return g;
}

function buildCard(logo, renderer, hiRes, onReady){
  const group = new THREE.Group();
  const aniso = renderer.capabilities.getMaxAnisotropy();
  const W2 = typeof hiRes === 'number' ? hiRes : (hiRes ? 2048 : 1280);
  const F = buildFront(logo, W2);
  const faceMat = (T, opts) => new THREE.MeshPhysicalMaterial(Object.assign({
    map: makeTex(T.col, T.W2, T.H2, true, aniso), roughnessMap: makeTex(T.orm, T.W2, T.H2, false, aniso), metalnessMap: null,
    normalMap: makeTex(T.nrm, T.W2, T.H2, false, aniso), roughness:1, metalness:1, envMapIntensity:1.9 }, opts));
  const fm = faceMat(F, {clearcoat:0.35, clearcoatRoughness:0.08});
  fm.metalnessMap = fm.roughnessMap;
  const FACE_Z = (CARD_T/2 + 0.0008)*0.92 + 0.0002;
  const front = new THREE.Mesh(faceGeo(), fm); front.position.z = FACE_Z; group.add(front);
  const edgeGeo = new THREE.ExtrudeGeometry(cardShape(), {depth:CARD_T, bevelEnabled:true, bevelThickness:0.0008, bevelSize:0.0008, bevelSegments:3, curveSegments:16});
  edgeGeo.translate(0,0,-CARD_T/2);
  const gold = new THREE.MeshPhysicalMaterial({color:new THREE.Color().setRGB(0.88,0.7,0.42), metalness:1, roughness:0.16, envMapIntensity:1.4, clearcoat:0.2});
  const edge = new THREE.Mesh(edgeGeo, [new THREE.MeshBasicMaterial({visible:false}), gold]);
  edge.scale.set(1,1,0.92); group.add(edge);
  buildBack(W2, B => {
    const bm = faceMat(B, {clearcoat:0.2, clearcoatRoughness:0.15}); bm.metalnessMap = bm.roughnessMap;
    const back = new THREE.Mesh(faceGeo(), bm); back.rotation.y = Math.PI; back.position.z = -FACE_Z; group.add(back);
    group.traverse(m => { if (m.isMesh) m.castShadow = true; });
    onReady && onReady(group);
  });
  return group;
}
