# Lluvia de sobres -> lluvia de pases VIP, bolas disco y estrellas (mismo motor, otros sprites).
import io
p='index.html'; s=io.open(p,encoding='utf-8').read()
a="  function makeNode(w){\n    var el = document.createElementNS('http://www.w3.org/2000/svg', 'svg');"
assert s.count(a)==1
b='''  /* Qué cae: solo los PNG que sí existen; si ninguno carga, quedan los sobres. */
  var SPR = [], SPR_N = 0;
  ['boleto-vip', 'bola-disco', 'estrella-glitter', 'boleto-vip', 'estrellitas-plata', 'globo-estrella', 'boleto-vip', 'estrella-parche-2']
    .forEach(function(f){
      var im = new Image();
      im.onload = function(){ SPR.push({ f: f, r: im.naturalHeight / im.naturalWidth }); };
      im.src = './assets/' + f + '.webp';
    });
  function makeNode(w){
    if (SPR.length){
      var sp = SPR[SPR_N++ % SPR.length], ww = w * (sp.f === 'boleto-vip' ? 2.1 : 1.5);
      var im = document.createElement('img');
      im.src = './assets/' + sp.f + '.webp'; im.alt = ''; im.decoding = 'async';
      im.className = 'ksb-rain-item';
      im.style.width = ww + 'px'; im.style.height = (ww * sp.r) + 'px';
      im.style.left = (Math.random() * 100) + '%';
      rain.appendChild(im);
      return im;
    }
    var el = document.createElementNS('http://www.w3.org/2000/svg', 'svg');'''
s=s.replace(a,b)
io.open(p,'w',encoding='utf-8').write(s); print('ok')
