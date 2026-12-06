import io
p='index.html'; s=io.open(p,encoding='utf-8').read()
def rep(a,b):
    global s; assert s.count(a)==1,a[:70]; s=s.replace(a,b)
# haces de luz que bajan de la bola (premium: suaves, con polvo brillante)
rep('    <i class="ksb-halo"></i>\n','''    <i class="ksb-halo"></i>
    <div class="ksb-rayos"><i class="r1"></i><i class="r2"></i><i class="r3"></i><i class="r4"></i><i class="r5"></i></div>
''')
# labios: boca abierta <-> beso, intermitente (el beso aparece cuando exista labios-beso.webp)
rep('<img class="hy-l hy-labios" src="./assets/labios.webp" alt="" decoding="async" onerror="this.remove()">',
    '<span class="hy-l hy-labios"><img class="lb-a" src="./assets/labios.webp" alt="" decoding="async" onerror="this.remove()"><img class="lb-b" src="./assets/labios-beso.webp" alt="" decoding="async" onerror="this.parentNode.classList.add(\'sin-beso\');this.remove()"></span>')
css='''
/* ===== haces de luz de la bola (pista VIP) ===== */
.ksb-rayos{position:absolute;left:50%;top:150px;width:0;height:0;z-index:2;pointer-events:none}
.ksb-rayos i{position:absolute;left:0;top:0;width:120px;height:min(115vh,860px);margin-left:-60px;transform-origin:50% 0;
  background:linear-gradient(180deg,rgba(236,228,255,.55) 0%,rgba(183,148,246,.26) 24%,rgba(138,92,246,.10) 58%,rgba(138,92,246,0) 92%);
  clip-path:polygon(46% 0,54% 0,100% 100%,0 100%);mix-blend-mode:screen;filter:blur(3px);opacity:.75;
  -webkit-mask-image:repeating-linear-gradient(180deg,#000 0 14px,rgba(0,0,0,.72) 22px,#000 34px);mask-image:repeating-linear-gradient(180deg,#000 0 14px,rgba(0,0,0,.72) 22px,#000 34px);
  animation:ksbRayo var(--t,9s) ease-in-out infinite alternate;animation-delay:var(--d,0s)}
.ksb-rayos i::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 0%,rgba(255,255,255,.5) 46%,transparent 54%) 0 0/100% 260%;
  animation:ksbBrillo 3.6s linear infinite;animation-delay:var(--d,0s)}
.ksb-rayos .r1{--a0:-52deg;--a1:-24deg;--t:8s}
.ksb-rayos .r2{--a0:-20deg;--a1:-40deg;--t:10s;--d:-3s;width:90px;margin-left:-45px}
.ksb-rayos .r3{--a0:-6deg;--a1:8deg;--t:7.5s;--d:-1.5s;width:140px;margin-left:-70px;opacity:.6}
.ksb-rayos .r4{--a0:22deg;--a1:44deg;--t:9.5s;--d:-4.5s;width:96px;margin-left:-48px}
.ksb-rayos .r5{--a0:50deg;--a1:26deg;--t:8.5s;--d:-2.2s}
@keyframes ksbRayo{0%{transform:rotate(var(--a0));opacity:.35}50%{opacity:.85}100%{transform:rotate(var(--a1));opacity:.5}}
@keyframes ksbBrillo{0%{background-position:0 120%}100%{background-position:0 -160%}}
html body .wrap>section#k-sobres{overflow:hidden!important}
@media (prefers-reduced-motion:reduce){.ksb-rayos i,.ksb-rayos i::after{animation:none!important}}
/* ===== labios: boca abierta / beso ===== */
.hy-labios img{display:block;width:100%;height:auto}
.hy-labios .lb-b{position:absolute;inset:0;margin:auto;opacity:0;animation:lbBeso 4.4s steps(1,end) infinite}
.hy-labios .lb-a{animation:lbAbierta 4.4s steps(1,end) infinite}
.hy-labios.sin-beso .lb-a{animation:none}
@keyframes lbBeso{0%,49%{opacity:0}50%,100%{opacity:1}}
@keyframes lbAbierta{0%,49%{opacity:1}50%,100%{opacity:0}}
'''
i=s.rfind('</style>',0,s.find('</head>')); s=s[:i]+css+s[i:]
io.open(p,'w',encoding='utf-8').write(s); print('ok')
# estrellas girando
s=io.open(p,encoding='utf-8').read()
css2='''
/* ===== estrellas que giran ===== */
@keyframes hyGiro{0%{transform:translate3d(0,0,0) rotate(var(--r,0deg))}50%{transform:translate3d(0,-8px,0) rotate(calc(var(--r,0deg) + 180deg))}100%{transform:translate3d(0,0,0) rotate(calc(var(--r,0deg) + 360deg))}}
html body .hy-srosa,html body .hy-sg1,html body .hy-sg2,html body .hy-parche1,html body .hy-parche2{animation:hyGiro var(--gt,14s) linear infinite!important}
html body .hy-sg1{--gt:12s}html body .hy-sg2{--gt:10s;animation-direction:reverse!important}
html body .hy-parche1{--gt:18s;animation-direction:reverse!important}html body .hy-parche2{--gt:16s}html body .hy-srosa{--gt:9s}
@keyframes ornGiro{0%{transform:translate3d(0,0,0) rotate(0deg)}50%{transform:translate3d(4px,-10px,0) rotate(180deg)}100%{transform:translate3d(0,0,0) rotate(360deg)}}
html body .atm-on .atm-orn.is-soft[data-f^="estrella"] img{animation:ornGiro 16s linear infinite!important}
@media (prefers-reduced-motion:reduce){html body .hy-l,html body .atm-orn img{animation:none!important}}
'''
i=s.rfind('</style>',0,s.find('</head>')); s=s[:i]+css2+s[i:]
io.open(p,'w',encoding='utf-8').write(s); print('estrellas ok')
