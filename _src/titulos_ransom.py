# Títulos de sección en letras recortadas (como "The last twenties").
import io, re
p = 'index.html'; s = io.open(p, encoding='utf-8').read()
def letras(t):
    out, k = [], 0
    pals = t.split(' ')
    for w_i, w in enumerate(pals):
        if w_i: out.append('<br>' if len(t) > 11 else ' ')
        for ch in w:
            c = ch.upper() if (k % 3 == 0 or ch.lower() == 'e') else ch.lower()
            out.append('<b>%s</b>' % c); k += 1
    return ''.join(out)
n = 0
def r(m):
    global n; n += 1
    t = m.group(2).strip()
    return '<h2 class="yr-ransom yr-tit %s" aria-label="%s">%s</h2>' % (m.group(1), t, letras(t))
s = re.sub(r'<h2 class="(sec-title|kdc-title|kgal-title|ksb-title|krsvp-title|kalb-title)[^"]*"(?: data-words)?>([^<]+)</h2>', r, s)
css = '''
/* títulos de sección en letras recortadas */
html body h2.yr-tit{font-size:clamp(24px,7.4vw,32px)!important;line-height:1.2!important;margin:0 auto 14px!important;
  background:none!important;-webkit-text-fill-color:initial!important;color:#141018!important;text-shadow:none!important;letter-spacing:0!important;transform:rotate(-2deg)}
html body h2.yr-tit b{-webkit-text-fill-color:currentColor}
'''
i = s.rfind('</style>', 0, s.find('</head>')); s = s[:i] + css + s[i:]
io.open(p, 'w', encoding='utf-8').write(s); print('títulos', n)
