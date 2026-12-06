import io, re
p='index.html'; s=io.open(p,encoding='utf-8').read()
a=s.index('  var ESCENAS = ['); b=s.index('  ];',a)+4
nuevo='''  var ESCENAS = [
    {s:'#s-mensaje', o:0, dx:1, dy:1, orn:[
      {f:'disco-a', a:'l', v:'t', w:150, x:-72, y:-8},
      {f:'labios', a:'r', v:'t', w:170, x:-70, y:30, r:-10, soft:1, op:.32},
      {f:'estrellitas-lila', a:'r', v:'b', w:220, x:-110, y:-40, soft:1, op:.3}]},
    {s:'#s-cuenta', o:0, dx:-1, dy:1, orn:[
      {f:'estrella-glitter', a:'r', v:'t', w:220, x:-110, y:-60, r:14, soft:1, op:.36},
      {f:'camara-retro', a:'l', v:'b', w:210, x:-100, y:-50, r:-12, soft:1, op:.3}]},
    {s:'#s-ubicacion', o:0, dx:1, dy:-1, orn:[
      {f:'globo-estrella', a:'r', v:'t', w:200, x:-96, y:-40, r:12, soft:1, op:.34},
      {f:'sombrero-lila', a:'l', v:'b', w:230, x:-120, y:-70, r:-12, soft:1, op:.32}]},
    {s:'#k-dresscode', o:0, dx:-1, dy:1, orn:[
      {f:'disco-b', a:'r', v:'t', w:132, x:-66, y:-30},
      {f:'bota-vaquera', a:'l', v:'b', w:200, x:-96, y:-50, r:10, soft:1, op:.32},
      {f:'estrellitas-plata', a:'l', v:'t', w:170, x:-70, y:40, soft:1, op:.3}]},
    {s:'#k-galeria', o:0, dx:-1, dy:1, orn:[
      {f:'globos-lila', a:'l', v:'t', w:240, x:-130, y:-70, soft:1, op:.32},
      {f:'cinta-washi', a:'r', v:'b', w:220, x:-90, y:-30, r:-18, soft:1, op:.34}]},
    {s:'#k-sobres', o:0, dx:1, dy:1, orn:[
      {f:'estrella-parche-1', a:'l', v:'b', w:180, x:-80, y:-50, r:-16, soft:1, op:.34},
      {f:'gorro-fiesta', a:'r', v:'t', w:180, x:-80, y:-40, r:14, soft:1, op:.32}]},
    {s:'#k-rsvp', o:0, dx:-1, dy:-1, orn:[
      {f:'disco-a', a:'r', v:'b', w:158, x:-78, y:10},
      {f:'globo-perrito', a:'l', v:'t', w:190, x:-86, y:-30, r:-10, soft:1, op:.32},
      {f:'estrella-glitter', a:'l', v:'b', w:170, x:-80, y:-60, r:-18, soft:1, op:.3}]},
    {s:'#s-pie', o:0, dx:1, dy:-1, orn:[
      {f:'globo-estrella', a:'r', v:'t', w:200, x:-100, y:-40, r:10, soft:1, op:.32},
      {f:'estrella-parche-2', a:'l', v:'t', w:160, x:-70, y:10, r:12, soft:1, op:.3}]}
  ];'''
s=s[:a]+nuevo+s[b:]
io.open(p,'w',encoding='utf-8').write(s); print('ok')
