# Hero por capas: copia la composición de la referencia con un PNG por elemento.
import io, re
p = 'index.html'; s = io.open(p, encoding='utf-8').read()

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:60], s.count(a)); s = s.replace(a, b)

L = lambda cls, f, extra='': '<img class="hy-l %s" src="./assets/%s.webp" alt="" decoding="async" onerror="this.remove()"%s>' % (cls, f, extra)
col = '''<div class="hy-col" aria-hidden="false">
      <div class="hy-l hy-disco hy-d1"><img src="./assets/disco-a.webp" alt="" onerror="this.parentNode.remove()"></div>
      <div class="hy-l hy-disco hy-d2"><img src="./assets/disco-b.webp" alt="" onerror="this.parentNode.remove()"></div>
      ''' + '\n      '.join([
        L('hy-srosa', 'estrella-rosa'), L('hy-labios', 'labios'), L('hy-sg1', 'estrella-glitter'),
        L('hy-camara', 'camara-retro'), L('hy-splata1', 'estrellitas-plata'), L('hy-perrito', 'globo-perrito'),
        L('hy-slila', 'estrellitas-lila'), L('hy-splata2', 'estrellitas-plata'),
      ]) + '''
      <div class="hy-l hy-29"><img src="./assets/numero-29.webp" alt="" onerror="this.parentNode.classList.add('sin-img');this.remove()"><span>29</span></div>
      <h2 class="hy-l hy-lema yr-ransom" aria-label="The last twenties"><b>T</b><b>h</b><b>E</b> <b>L</b><b>a</b><b>s</b><b>T</b><br><b>T</b><b>W</b><b>E</b><b>N</b><b>T</b><b>i</b><b>E</b><b>s</b></h2>
      ''' + '\n      '.join([
        L('hy-sub', 'subrayado-pincel'), L('hy-doodle', 'destello-doodle'),
        L('hy-ge1', 'globo-estrella'), L('hy-ge2', 'globo-estrella'),
        L('hy-parche1', 'estrella-parche-1'), L('hy-parche2', 'estrella-parche-2'), L('hy-sg2', 'estrella-glitter'),
        L('hy-globos', 'globos-lila'),
      ]) + '''
      <div class="hy-l hy-foto"><img src="./assets/foto-portada.webp" alt="Yajis" decoding="async"></div>
      ''' + L('hy-gorro', 'gorro-fiesta') + '''
    </div>'''
rep('<div class="hero-bg"><i class="hero-drift"></i></div>', col)
rep('      <div class="hy-foto hc-line"><img src="./assets/foto-portada.webp" alt="Yajis" decoding="async"></div>\n', '')
rep("gsap.to('.hero-bg', { y: -70,", "gsap.to('.hy-col', { y: -40,")

css = r'''
/* ===== HERO POR CAPAS (réplica de la referencia, un PNG por elemento) ===== */
html body .hero-content{margin-top:6px!important;display:block!important;text-align:center}
html body .hy-texto{padding:0}
.hy-col{position:relative;z-index:3;width:100%;aspect-ratio:1144/1600;overflow:hidden;
  background:url('./assets/papel.webp') 50% 0/cover;
  -webkit-mask-image:linear-gradient(#000 92%,transparent);mask-image:linear-gradient(#000 92%,transparent)}
.hy-l{position:absolute;display:block;height:auto;margin:0;transform:rotate(var(--r,0deg))}
.hy-disco{border-radius:50%}
.hy-disco img,.hy-disco canvas{display:block;width:100%;height:auto;aspect-ratio:1}
.hy-disco .kdb-decor{box-shadow:0 0 22px 2px rgba(163,145,255,.25)}
.hy-d1{width:30%;left:-4%;top:-4%}
.hy-d2{width:30%;left:73%;top:-11%}
.hy-srosa{width:8%;left:34%;top:4.5%;--r:-10deg}
.hy-labios{width:14%;left:44%;top:9.5%;--r:-6deg}
.hy-sg1{width:15%;left:63%;top:9%;--r:12deg}
.hy-camara{width:21%;left:78%;top:4%;--r:7deg}
.hy-splata1{width:11%;left:88%;top:22%}
.hy-perrito{width:13%;left:89%;top:25%;--r:-8deg}
.hy-slila{width:20%;left:-1%;top:27%}
.hy-splata2{width:12%;left:2%;top:44%;--r:20deg}
.hy-29{width:78%;left:12%;top:14%;z-index:2}
.hy-29 img{display:block;width:100%;height:auto;filter:drop-shadow(0 14px 18px rgba(75,47,168,.3))}
.hy-29 span{display:none}
.hy-29.sin-img span{display:block;text-align:center;font:900 clamp(150px,52vw,240px)/.95 'Arial Rounded MT Bold','Nunito','Varela Round',var(--sans);letter-spacing:-.04em;
  background:linear-gradient(160deg,#E9DEFF 0%,#B794F6 22%,#8A5CF6 48%,#6A3FE0 70%,#C9B4FF 100%);-webkit-background-clip:text;background-clip:text;color:transparent;
  -webkit-text-stroke:1px rgba(255,255,255,.5);filter:drop-shadow(0 10px 14px rgba(75,47,168,.35))}
html body .hy-lema{left:6%;right:4%;top:47%;z-index:3;font-size:clamp(26px,8.4vw,38px);line-height:1.15;--r:-4deg}
.hy-sub{width:30%;left:44%;top:69.5%}
.hy-doodle{width:8%;left:82%;top:66%}
.hy-ge1{width:25%;left:-8%;top:61%;--r:-14deg}
.hy-ge2{width:15%;left:89%;top:69%;--r:16deg}
.hy-parche1{width:14%;left:49%;top:74%;--r:-8deg}
.hy-parche2{width:13%;left:59%;top:85%;--r:10deg}
.hy-sg2{width:10%;left:73%;top:74.5%;--r:-14deg}
.hy-globos{width:24%;left:80%;top:80%}
html body .hy-foto{left:-1%;top:68.5%;width:50%;aspect-ratio:1.08;padding:0;border:7px solid #8A5CF6;border-radius:4px 40px 4px 4px;
  background:#fff;box-shadow:0 14px 26px -12px rgba(75,47,168,.45);transform:none;z-index:4;overflow:hidden}
.hy-foto img{display:block;width:100%;height:100%;object-fit:cover;filter:grayscale(1) contrast(1.08)}
.hy-gorro{width:13%;left:8%;top:63.5%;z-index:5;--r:-8deg}
'''
i = s.rfind('</style>', 0, s.find('</head>'))
s = s[:i] + css + s[i:]

# bolas disco del hero y de las secciones giran como en Kiara
rep("var orns = [].filter.call(document.querySelectorAll('.atm-orn.is-sharp'), function(o){",
    "var orns = [].filter.call(document.querySelectorAll('.atm-orn.is-sharp, .hy-disco'), function(o){")
rep("  }).filter(function(o, i){ return i % 2 === 0; });\n  if (!orns.length) return;\n  var S = 176,",
    "  });\n  if (!orns.length) return;\n  var S = 176,")
io.open(p, 'w', encoding='utf-8').write(s); print('ok')
