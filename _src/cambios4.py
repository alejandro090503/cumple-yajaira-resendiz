import io, re
p='index.html'; s=io.open(p,encoding='utf-8').read()
def rep(a,b):
    global s; assert s.count(a)==1,a[:70]; s=s.replace(a,b)
# adornos difuminados: marca qué archivo es para animarlo según su tipo
rep("      c.style.setProperty('--w', 'clamp('", "      c.setAttribute('data-f', o.f);\n      c.style.setProperty('--w', 'clamp('")
# pista: solo la bola, sin haces ni manchas
s=re.sub(r'    <i class="ksb-haz l"></i>.*?\n(    <b class="ksb-spot"[^\n]*\n)+', '    <i class="ksb-halo"></i>\n', s, flags=re.S)
assert 'ksb-spot" style' not in s
# destellos de lente estilo tarjetas de Kiara sobre la bola de la pista
rep("  document.querySelectorAll('.sec-title,.kdc-title,.kgal-title,.ksb-title,.krsvp-title,.hero-name').forEach(",
"""  document.querySelectorAll('.ksb-bola').forEach(function(o){
    if (o.querySelector('.kx-float')) return;
    var c = document.createElement('div');
    c.className = 'kx-float ksb-flares';
    o.appendChild(c);
    [['28%', '24%', 1.15, 0], ['70%', '18%', 1.35, 0], ['46%', '56%', .9, 1], ['78%', '62%', 1, 1], ['22%', '70%', .8, 1], ['54%', '34%', .7, 1]]
      .forEach(function(p){ flare(c, p[0], p[1], p[2], !!p[3]); });
  });
  document.querySelectorAll('.sec-title,.kdc-title,.kgal-title,.ksb-title,.krsvp-title,.hero-name').forEach(""")
css='''
/* ===== adornos difuminados con movimiento ===== */
@keyframes ornSuave{0%{transform:translate3d(0,0,0) rotate(0deg)}50%{transform:translate3d(6px,-12px,0) rotate(3deg)}100%{transform:translate3d(-4px,4px,0) rotate(-2deg)}}
@keyframes globoSube{0%{transform:translate3d(0,70px,0) rotate(-2deg);opacity:0}12%{opacity:1}50%{transform:translate3d(10px,-40px,0) rotate(2deg)}88%{opacity:1}100%{transform:translate3d(-6px,-160px,0) rotate(-1deg);opacity:0}}
html body .atm-on .atm-orn.is-soft img{animation:ornSuave 9s ease-in-out infinite alternate}
html body .atm-on .atm-orn.is-soft[data-f^="globo"] img{animation:globoSube 16s linear infinite}
html body .atm-on .atm-orn.is-soft[data-f="globo-estrella"] img{animation-duration:19s;animation-delay:-6s}
html body .atm-on .atm-orn.is-soft[data-f^="estrell"] img{animation-duration:7s}
@media (prefers-reduced-motion:reduce){html body .atm-orn.is-soft img{animation:none!important}}
/* ===== Lluvia de sobres: noche de pista, solo la bola brilla ===== */
html body #k-sobres{background:radial-gradient(120% 70% at 50% 14%,#3A2A6E 0%,#1C1433 46%,#0F0B1C 100%)!important;color:#EDE8FA;padding-top:90px;padding-bottom:110px}
html body #k-sobres::before,html body #k-sobres::after{content:"";position:absolute;left:0;right:0;height:90px;z-index:2;pointer-events:none}
html body #k-sobres::before{top:0;background:linear-gradient(#F6F4F9,rgba(246,244,249,0))}
html body #k-sobres::after{bottom:0;background:linear-gradient(rgba(246,244,249,0),#F6F4F9)}
html body #k-sobres .atm-layer{display:none!important}
html body #k-sobres .ksb-eyebrow{color:#C9B8FF!important}
html body #k-sobres .ksb-hint{color:#D9CCFF!important}
.ksb-cordon{height:96px!important;background:linear-gradient(rgba(201,203,214,0),#C9CBD6 40%,#E9EAF0)!important}
.ksb-bola{top:92px!important;width:128px!important;margin-left:-64px!important;z-index:3!important}
.ksb-bola .kdb-decor{box-shadow:0 0 34px 6px rgba(183,148,246,.45),0 0 90px 24px rgba(138,92,246,.22)!important}
.ksb-halo{position:absolute;left:50%;top:156px;width:420px;height:420px;margin:-210px 0 0 -210px;border-radius:50%;z-index:1;
  background:radial-gradient(circle,rgba(197,184,255,.34) 0%,rgba(138,92,246,.16) 34%,rgba(138,92,246,0) 66%);
  animation:ksbHalo 5.5s ease-in-out infinite alternate}
@keyframes ksbHalo{0%{transform:scale(.9);opacity:.75}100%{transform:scale(1.08);opacity:1}}
.ksb-flares{position:absolute;inset:0;z-index:4;pointer-events:none}
html body #k-sobres .ksb-stage{padding-top:200px!important}
@media (prefers-reduced-motion:reduce){.ksb-halo{animation:none!important}}
'''
i=s.rfind('</style>',0,s.find('</head>')); s=s[:i]+css+s[i:]
io.open(p,'w',encoding='utf-8').write(s); print('ok')
