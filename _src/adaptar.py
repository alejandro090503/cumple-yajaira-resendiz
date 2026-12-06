import re
F='C:/Users/aleja/cumple-yajaira-resendiz/index.html'
s=open(F,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(a[:60],c); s=s.replace(a,b)
def sub(p,b,flags=re.S):
    global s
    s,k=re.subn(p,b,s,count=1,flags=flags); assert k==1,p[:60]
URL='https://cumple-yajaira-resendiz.vercel.app'
# ── head
sub(r'<title>.*?</title>','<title>Yajis · The last twenties · 12 diciembre 2026</title>')
sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="The last twenties. Acompaña a Yajis a celebrar su cumpleaños el sábado 12 de diciembre de 2026 en Apaxco, Centro.">')
sub(r'<meta property="og:title" content="[^"]*">','<meta property="og:title" content="Yajis · The last twenties · 12 diciembre 2026">')
sub(r'<meta property="og:description" content="[^"]*">','<meta property="og:description" content="Despido mis veintes a lo grande. ¡Te espero!">')
s=s.replace('https://xv-kiara-nieto.vercel.app/og-image.jpg?v=sobre-k',URL+'/og-image.jpg?v=y1')
rep('<link rel="preload" as="image" href="./hero.webp">','<link rel="preload" as="image" href="./assets/portada-collage.webp">')
rep('<link rel="preload" as="image" href="./sobre.jpg">\n','')
s=s.replace('lang="es"','lang="es"')
# ── portada (sin sobre: no lo pidió)
sub(r'<!-- PORTADA interina.*?-->\n<div id="portada"','<!-- PORTADA: papel + collage (sin sobre; si se pide, SOBRE_IMAGEN / SOBRE_VIDEO) -->\n<div id="portada"')
sub(r'<div class="pt-art" aria-hidden="true">.*?</div>\s*<div class="pt-center">.*?</div>\n</div>',
'''<div class="pt-art" aria-hidden="true">
    <img class="pt-a pt-disco1" src="./assets/disco-a.webp" alt="" onerror="this.remove()">
    <img class="pt-a pt-disco2" src="./assets/disco-b.webp" alt="" onerror="this.remove()">
    <img class="pt-a pt-estrella1" src="./assets/estrella-glitter.webp" alt="" onerror="this.remove()">
    <img class="pt-a pt-estrella2" src="./assets/estrella-glitter.webp" alt="" onerror="this.remove()">
  </div>
  <div class="pt-center">
    <div class="pt-seal"><span class="pt-k foil-text">Y</span></div>
    <p class="pt-tag yr-ransom" aria-label="The last twenties"><b>T</b><b>h</b><b>e</b> <b>l</b><b>a</b><b>s</b><b>t</b><br><b>t</b><b>w</b><b>e</b><b>n</b><b>t</b><b>i</b><b>e</b><b>s</b></p>
    <span class="pt-btn">Toca para abrir</span>
  </div>
</div>''')
# ── hero: collage editorial (referencia) + foto con borde lila
sub(r'<section id="hero".*?</section>','''<section id="hero" aria-label="Portada" data-bot="#F6F4F9">
    <div class="hero-glows" aria-hidden="true">
      <span class="hg hg1"></span><span class="hg hg2"></span><span class="hg hg3"></span><span class="hg hg4"></span>
    </div>
    <div class="hero-bg"><i class="hero-drift"></i></div>
    <div class="hero-sweep" aria-hidden="true"><i></i></div>
    <div class="hero-dust" id="heroDust" aria-hidden="true"></div>
    <div class="hero-content" id="heroContent">
      <div class="hy-foto hc-line"><img src="./assets/foto-portada.webp" alt="Yajis" decoding="async"></div>
      <div class="hy-texto">
        <p class="hc-line hero-xv">Mi cumpleaños</p>
        <h1 class="hc-line hero-name"><span class="foil-text">Yajis</span></h1>
        <div class="hc-line spark-rule" aria-hidden="true"></div>
        <p class="hc-line hero-date">12 · Diciembre · 2026</p>
        <p class="hc-line hero-city">Apaxco, Centro</p>
      </div>
    </div>
    <div class="hero-hint" id="heroHint" aria-hidden="true"><span>Desliza</span><i></i></div>
  </section>''')
# ── mensaje
sub(r'<section id="s-mensaje".*?</section>','''<section id="s-mensaje" class="s-sec" aria-label="Mensaje de Yajis">
  <div class="sec-in s-center">
    <h2 class="yr-ransom yr-lema s-rv" aria-label="The last twenties"><b>T</b><b>h</b><b>e</b> <b>l</b><b>a</b><b>s</b><b>t</b><br><b>t</b><b>w</b><b>e</b><b>n</b><b>t</b><b>i</b><b>e</b><b>s</b></h2>
    <div class="spark-rule s-rv" aria-hidden="true"></div>
    <p class="s-msg s-rv">Despido mis veintes a lo grande: con brillo, música y la gente que más quiero.</p>
    <p class="s-msg-fin s-rv">¡Te espero para celebrar mis 29!</p>
  </div>
</section>''')
s=s.replace('11 · Diciembre · 2026','12 · Diciembre · 2026')
# ── ubicación
sub(r'<h3 class="s-loc-t foil-text">Recepción</h3>.*?</a>','''<h3 class="s-loc-t foil-text">La fiesta</h3>
          <p class="s-loc-n">Apaxco, Centro</p>
          <p class="s-loc-d">Apaxco, Estado de México</p>
          <p class="s-loc-h">7:00 pm</p>
          <a class="s-btn" href="https://www.google.com/maps/search/?api=1&amp;query=19.9723647,-99.1671266" target="_blank" rel="noopener">Ver ubicación</a>''')
# ── calendario
sub(r'href="https://calendar.google.com/calendar/render\?[^"]*"','href="https://calendar.google.com/calendar/render?action=TEMPLATE&amp;text=Cumplea%C3%B1os%20de%20Yajis%20%C2%B7%20The%20last%20twenties&amp;dates=20261213T010000Z/20261213T070000Z&amp;details=Fiesta%207%3A00%20pm%20en%20Apaxco%2C%20Centro&amp;location=19.9723647%2C-99.1671266"')
# ── quitar itinerario y familia (sin datos en el formulario)
sub(r'<!-- ITINERARIO -->.*?</section>\n','')
sub(r'<!-- FAMILIA -->.*?</section>\n','')
rep('      <li><a href="#s-itinerario">Itinerario</a></li>\n','')
rep('      <li><a href="#s-familia">Familia</a></li>\n','')
rep('      <li><a href="#k-rsvp">Confirmar asistencia</a></li>\n','      <li><a href="#k-rsvp">Confirmar asistencia</a></li>\n      <li><a href="#k-album">Álbum de fotos</a></li>\n')
# ── dress code: sombrero opcional (toque vaquero)
sub(r'<p class="kdc-label">Formal de etiqueta</p>','<p class="kdc-label">Toque vaquero</p>')
sub(r'<p class="kdc-note">.*?</p>','<p class="kdc-note">Sombrero (opcional)</p>')
sub(r'<div class="kdc-figures">.*?\n  </div>\n\n  <div class="kdc-avoid-block">.*?\n  </div>\n</section>','''<div class="kdc-figures yr-hat">
    <figure class="kdc-fig">
      <div class="kdc-fig-stage">
        <img class="kdc-fig-img" src="./assets/sombrero-lila.webp" alt="Sombrero vaquero lila con destellos plateados" decoding="async" onerror="this.closest('.kdc-fig-stage').classList.add('is-vacio');this.remove()">
      </div>
      <figcaption>
        <span class="kdc-fig-label">Sombrero</span>
        <span class="kdc-fig-sub">Opcional · detalles en lila y plata</span>
      </figcaption>
    </figure>
  </div>
</section>''')
# ── galería
rep("var GALERIA=['foto1.webp','foto2.webp','foto3.webp','foto4.webp'];","var GALERIA=['assets/foto1.webp','assets/foto2.webp','assets/foto3.webp','assets/foto4.webp'];")
s=s.replace("' de Kiara'","' de Yajis'")
# ── sobres: sello
sub(r'(<text x="30" y="39" text-anchor="middle" font-size="27" fill="#FFF6F8">)K(</text>)',r'\1Y\2')
# ── RSVP
rep("var URL_EVENTO = 'https://xv-kiara-nieto.vercel.app';","var URL_EVENTO = '"+URL+"';")
rep("var DEADLINE = new Date('2026-12-01T23:59:59.999-05:00');","var DEADLINE = new Date('2026-12-12T23:59:59.999-06:00');")
rep('Confirma antes del 1 de diciembre de 2026','Confirma a más tardar el 12 de diciembre de 2026')
rep('data-fecha="2026-12-11"','data-fecha="2026-12-12"')
rep("new Date('2026-12-11T19:00:00-05:00')","new Date('2026-12-12T19:00:00-06:00')")
# ── pie
rep('<p class="s-pie-n foil-text s-rv">Kiara</p>','<p class="s-pie-n foil-text s-rv">Yajis</p>')
# ── música (servida desde el repo)
sub(r'<audio id="bg-music" src="[^"]*"','<audio id="bg-music" src="./cancion.mp3"')
# ── sin sobre
rep("var SOBRE_IMAGEN = './sobre.jpg';","var SOBRE_IMAGEN = '';")
rep("var SOBRE_VIDEO = './sobre.mp4';","var SOBRE_VIDEO = '';")
# ── atmósfera: pocos adornos, grandes y desenfocados; confeti metálico
sub(r'var ESCENAS = \[.*?\n  \];','''var ESCENAS = [
    {s:'#s-mensaje', o:0, dx:1, dy:1, orn:[
      {f:'disco-a', a:'l', v:'t', w:240, x:-130, y:-70, soft:1, op:.34}]},
    {s:'#s-cuenta', o:0, dx:-1, dy:1, orn:[
      {f:'estrella-glitter', a:'r', v:'t', w:220, x:-110, y:-60, r:14, soft:1, op:.36}]},
    {s:'#s-ubicacion', o:0, dx:1, dy:-1, orn:[
      {f:'sombrero-lila', a:'l', v:'b', w:230, x:-120, y:-70, r:-12, soft:1, op:.3}]},
    {s:'#k-dresscode', o:0, dx:-1, dy:1, orn:[
      {f:'disco-b', a:'r', v:'t', w:230, x:-120, y:-80, soft:1, op:.3}]},
    {s:'#k-galeria', o:0, dx:-1, dy:1, orn:[
      {f:'globos-lila', a:'l', v:'t', w:240, x:-130, y:-70, soft:1, op:.3}]},
    {s:'#k-sobres', o:0, dx:1, dy:1, orn:[
      {f:'estrella-glitter', a:'l', v:'b', w:200, x:-104, y:-60, r:-16, soft:1, op:.32}]},
    {s:'#k-rsvp', o:0, dx:-1, dy:-1, orn:[
      {f:'disco-a', a:'r', v:'b', w:230, x:-122, y:-90, soft:1, op:.28}]},
    {s:'#s-pie', o:0, dx:1, dy:-1, orn:[
      {f:'globo-estrella', a:'r', v:'t', w:200, x:-100, y:-40, r:10, soft:1, op:.32}]}
  ];''')
rep("var FUENTES = ['part-pluma', 'part-petalo', 'part-pluma2'];","var FUENTES = ['part-conf-a', 'part-conf-b', 'part-conf-c'];")
s=s.replace("url(assets/pluma-aguja.webp)","url(assets/pluma-aguja.webp)")
open(F,'w',encoding='utf-8').write(s); print('contenido ok')
