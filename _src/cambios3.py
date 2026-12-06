import io
p='index.html'; s=io.open(p,encoding='utf-8').read()
def rep(a,b):
    global s; assert s.count(a)==1,a[:70]; s=s.replace(a,b)
# 1) sin foto en el hero
rep('      <div class="hy-l hy-foto"><img src="./assets/foto-portada.webp" alt="Yajis" decoding="async"></div>\n','')
# 2) pista VIP en la lluvia de sobres: bola colgante + haces + reflejos, sin lluvia
rep('  <div class="ksb-stage">','''  <div class="ksb-pista" aria-hidden="true">
    <i class="ksb-cordon"></i>
    <div class="hy-disco ksb-bola"><img src="./assets/disco-a.webp" alt="" onerror="this.parentNode.remove()"></div>
    <i class="ksb-haz l"></i><i class="ksb-haz r"></i>
    <b class="ksb-spot" style="--x:12%;--y:22%;--d:-1s"></b><b class="ksb-spot" style="--x:78%;--y:30%;--d:-3s"></b>
    <b class="ksb-spot" style="--x:30%;--y:62%;--d:-5s"></b><b class="ksb-spot" style="--x:66%;--y:74%;--d:-2s"></b>
    <b class="ksb-spot" style="--x:88%;--y:56%;--d:-4s"></b><b class="ksb-spot" style="--x:8%;--y:84%;--d:-6s"></b>
  </div>
  <div class="ksb-stage">''')
rep('  var MAX_ALIVE = 22;','  var MAX_ALIVE = 0;   /* sin lluvia: ahora es pista VIP con bola disco */')
css='''
/* ===== hero sin foto, nombre protagonista ===== */
html body .hero-content{margin-top:-15%!important;position:relative;z-index:7}
html body .hero-name{font-size:clamp(78px,25vw,112px)!important;line-height:1!important;margin:0 0 4px}
html body .hero-name .foil-text{filter:drop-shadow(0 10px 16px rgba(75,47,168,.28))}
.hy-gorro{left:12%!important;top:70%!important;width:15%!important}
.hy-ge1{top:64%!important}
/* PNG del hero levitando */
@keyframes hyFlota{0%,100%{transform:translate3d(0,0,0) rotate(var(--r,0deg))}50%{transform:translate3d(0,var(--fy,-9px),0) rotate(calc(var(--r,0deg) + var(--fr,3deg)))}}
.hy-l:not(.hy-lema):not(.hy-disco){animation:hyFlota var(--ft,6s) ease-in-out infinite;animation-delay:var(--fd,0s);will-change:transform}
.hy-29{--ft:7s;--fy:-7px;--fr:1deg}
.hy-labios{--ft:5.2s;--fd:-1s}.hy-camara{--ft:6.4s;--fd:-2s;--fr:-3deg}.hy-srosa{--ft:4.6s;--fd:-.5s;--fr:12deg}
.hy-sg1{--ft:5.6s;--fd:-3s;--fr:-10deg}.hy-sg2{--ft:4.8s;--fd:-1.5s;--fr:10deg}.hy-perrito{--ft:6.8s;--fd:-2.5s;--fy:-12px}
.hy-slila{--ft:7.4s;--fd:-4s}.hy-splata1{--ft:5s;--fd:-2s}.hy-splata2{--ft:6s;--fd:-3.5s}
.hy-ge1{--ft:6.2s;--fd:-1s;--fy:-14px;--fr:-5deg}.hy-ge2{--ft:5.4s;--fd:-2.2s;--fy:-12px;--fr:6deg}
.hy-globos{--ft:7.8s;--fd:-3s;--fy:-16px;--fr:2deg}.hy-gorro{--ft:5.8s;--fd:-1.2s;--fr:-6deg}
.hy-parche1{--ft:6.6s;--fd:-2.8s;--fr:8deg}.hy-parche2{--ft:5.2s;--fd:-.8s;--fr:-8deg}
.hy-sub,.hy-doodle{--fy:-4px;--fr:0deg;--ft:4.4s}
@media (prefers-reduced-motion:reduce){.hy-l{animation:none!important}}
/* ===== Lluvia de sobres -> pista VIP ===== */
#k-sobres{overflow:hidden}
.ksb-pista{position:absolute;inset:0;z-index:1;pointer-events:none}
.ksb-cordon{position:absolute;left:50%;top:0;width:1.5px;height:44px;margin-left:-.75px;background:linear-gradient(#C9CBD6,#8E90A0)}
.ksb-bola{position:absolute;left:50%;top:40px;width:96px;margin-left:-48px;z-index:2;border-radius:50%}
.ksb-bola img,.ksb-bola canvas{display:block;width:100%;height:auto;aspect-ratio:1}
.ksb-haz{position:absolute;top:86px;left:50%;width:56%;height:140%;transform-origin:0 0;
  background:linear-gradient(180deg,rgba(138,92,246,.26),rgba(183,148,246,.08) 55%,transparent 85%);
  clip-path:polygon(0 0,38% 100%,100% 100%);filter:blur(6px);mix-blend-mode:multiply}
.ksb-haz.l{animation:ksbHazL 7s ease-in-out infinite alternate}
.ksb-haz.r{animation:ksbHazR 8.5s ease-in-out infinite alternate}
@keyframes ksbHazL{0%{transform:rotate(18deg)}100%{transform:rotate(62deg)}}
@keyframes ksbHazR{0%{transform:rotate(-8deg) scaleX(-1)}100%{transform:rotate(-56deg) scaleX(-1)}}
.ksb-spot{position:absolute;left:var(--x);top:var(--y);width:34px;height:34px;border-radius:50%;
  background:radial-gradient(circle,rgba(255,255,255,.95) 0 18%,rgba(183,148,246,.55) 40%,rgba(183,148,246,0) 70%);
  animation:ksbSpot 6s ease-in-out infinite;animation-delay:var(--d)}
@keyframes ksbSpot{0%,100%{transform:translate(0,0) scale(.6);opacity:.2}35%{opacity:.95}50%{transform:translate(46px,-22px) scale(1.15);opacity:.8}75%{transform:translate(-30px,18px) scale(.8);opacity:.45}}
html body #k-sobres .ksb-stage{padding-top:150px}
@media (prefers-reduced-motion:reduce){.ksb-haz,.ksb-spot{animation:none!important}}
'''
i=s.rfind('</style>',0,s.find('</head>')); s=s[:i]+css+s[i:]
io.open(p,'w',encoding='utf-8').write(s); print('ok')
