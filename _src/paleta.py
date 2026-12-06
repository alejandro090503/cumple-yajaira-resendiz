import re
F='C:/Users/aleja/cumple-yajaira-resendiz/index.html'
s=open(F,encoding='utf-8').read()
i=s.index('<style>'); j=s.rindex('</style>')
# Sobre de regalos: papel claro antes del mapa global
s=s.replace('<stop offset="0%" stop-color="#F7E7CE"/><stop offset="100%" stop-color="#FFF6F8"/>','<stop offset="0%" stop-color="#EFEBFF"/><stop offset="100%" stop-color="#FFFFFF"/>')
s=s.replace('<stop offset="0%" stop-color="#F7E7CE"/><stop offset="100%" stop-color="#F7E7CE"/>','<stop offset="0%" stop-color="#E4DCFF"/><stop offset="100%" stop-color="#F4F1FF"/>')
s=s.replace('font-size="27" fill="#FFF6F8">Y<','font-size="27" fill="#FFFFFF">Y<')
M={'#000000':'#F6F4F9','#000':'#F6F4F9','#140810':'#FFFFFF','#fff6f8':'#1E1828','#f7e7ce':'#4E36B0','#f4a4c0':'#6549D1',
 '#e63b7a':'#8A5CF6','#8e2453':'#5B3FC4','#b76e79':'#A7A9B8','#ebcfd6':'#B9BCCB','#fffbea':'#FFFFFF','#b98a96':'#8E90A0',
 '#fff8fa':'#FFFFFF','#ffedf3':'#EEE9FF','#e9d3da':'#4A4058','#f0dde3':'#4A4058','#f3e5e9':'#4A4058','#e7d5db':'#4A4058',
 '#f3d6e0':'#4A4058','#f4c6d6':'#5B3FC4','#e9c6d2':'#5B3FC4','#f7c9d8':'#8A5CF6'}
def hx(m):
    k=m.group(0).lower(); return M.get(k,m.group(0))
R={(230,59,122):'138,92,246',(244,164,192):'163,145,255',(142,36,83):'91,63,196',(70,20,40):'60,40,110',(38,14,27):'255,255,255'}
def rg(m):
    p=[x.strip() for x in m.group(1).split(',')]
    t=tuple(int(float(x)) for x in p[:3])
    if t in R: return 'rgba(%s,%s)'%(R[t],p[3])
    if t[0]==255 and t!=(255,255,255) and t[1]>=200: return 'rgba(197,190,255,%s)'%p[3]
    return m.group(0)
def mapear(t):
    t=re.sub(r'#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b(?![0-9a-fA-F])',hx,t)
    t=re.sub(r'rgba\(([0-9 ,.]+)\)',rg,t)
    return t
# CSS + atributos/SVG del body; el JS solo en literales de color
s=mapear(s)
s=s.replace("--foil:linear-gradient(100deg,#8E90A0 0%,#B9BCCB 27%,#FFFFFF 50%,#B9BCCB 73%,#8E90A0 100%)",
 "--foil:linear-gradient(100deg,#4B2FA8 0%,#8A5CF6 27%,#B9A6FF 50%,#8A5CF6 73%,#4B2FA8 100%)")
OV=r'''
/* ══ YAJIS · papel blanco + lila/plata (al final, gana) ══ */
html body{--ink:#1E1828;--champagne:#4E36B0;--rose:#6549D1}
html,body{background:#F6F4F9 url(assets/papel.webp) 0 0/512px repeat!important}
html body .wrap{background:transparent}
html body *{text-shadow:none!important}
html body .ink-bg,html body .atm-beam,html body .atm-floor{display:none!important}
html body .atm-orn.is-soft{filter:blur(3px)!important}
/* títulos: cromo lila como el globo del 29 */
html body .sec-title .foil-text,html body .kdc-title,html body .kgal-title,html body .ksb-title,html body .krsvp-title,html body .hero-name .foil-text,html body #s-pie .foil-text,html body .kalb-title,html body .s-loc-t{
  background-image:linear-gradient(104deg,transparent 41%,rgba(255,255,255,.9) 50%,transparent 59%),
   linear-gradient(178deg,#B9A6FF 4%,#8A5CF6 30%,#4B2FA8 47%,#2E1C78 53%,#9C7BFF 64%,#D9CFFF 80%,#6E4FD8 98%)!important;
  background-size:260% 100%,100% 100%!important;-webkit-background-clip:text!important;background-clip:text!important;
  -webkit-text-fill-color:transparent!important;filter:drop-shadow(0 1px 0 rgba(255,255,255,.9)) drop-shadow(0 4px 10px rgba(91,63,196,.22))!important}
html body .s-cd-n{background:linear-gradient(178deg,#B9A6FF 6%,#8A5CF6 32%,#4B2FA8 48%,#2E1C78 54%,#9C7BFF 66%,#6E4FD8 98%);
  -webkit-background-clip:text;background-clip:text;filter:drop-shadow(0 3px 8px rgba(91,63,196,.2))!important}
/* tarjetas: papel blanco con filo plateado */
html body .s-card,html body .krsvp-box,html body .krsvp-gracias{
  background:linear-gradient(160deg,#FFFFFF,#F7F4FF)!important;
  box-shadow:0 22px 44px -20px rgba(75,47,168,.35),0 6px 16px -8px rgba(30,24,40,.18),inset 0 1px 0 #fff!important}
html body .kx-rim{background:linear-gradient(138deg,#fff 0%,#D8D9E2 8%,#A7A9B8 22%,rgba(163,145,255,.55) 45%,#C0C0C0 70%,#ECEBF2 92%,#fff 100%)!important}
html body .kx-rim i{background:conic-gradient(from 0deg,transparent 0deg,transparent 150deg,rgba(163,145,255,.35) 166deg,#fff 179deg,transparent 184deg,transparent 330deg,rgba(163,145,255,.3) 348deg,#fff 359deg,transparent 360deg)!important}
html body .kx-halo{background:radial-gradient(150px 90px at 8% 0,rgba(197,204,255,.45),transparent 72%),radial-gradient(130px 80px at 90% 100%,rgba(163,145,255,.25),transparent 72%)!important}
html body .kx-line{border-color:rgba(138,92,246,.18)!important}
html body .s-btn,html body .kalb-btn,html body .krsvp-submit{background:linear-gradient(100deg,#6E4FD8,#8A5CF6 50%,#6E4FD8)!important;color:#fff!important;border-color:transparent!important}
html body .s-card a,html body #s-calendario a{box-shadow:0 0 0 1px rgba(192,192,192,.8),0 10px 24px -8px rgba(91,63,196,.45),inset 0 1px 0 rgba(255,255,255,.4)!important}
html body .krsvp-toggle-btn,html body .krsvp-mini,html body .krsvp-input,html body .krsvp :where(input,select,textarea){background:#fff!important;color:#1E1828!important;border-color:#A7A9B8!important}
html body .krsvp-toggle-btn.is-on{background:#6E4FD8!important;color:#fff!important;border-color:#6E4FD8!important}
html body .eyebrow,html body .kdc-label,html body .kgal-label,html body .krsvp-label,html body .kalb-label,html body .ksb-eyebrow{color:#5B3FC4!important}
html body .s-msg,html body .kdc-note,html body .kalb-text,html body .krsvp-note,html body .ksb-open-desc,html body .kgal-hint,html body .s-loc-d,html body .s-pie-c{color:#2A2236!important}
html body .s-msg-fin{color:#5B3FC4!important}
/* menú y portada */
html body #menu-btn{background:rgba(255,255,255,.78)!important;border-color:#A7A9B8!important;color:#1E1828!important;box-shadow:0 6px 20px rgba(75,47,168,.22)!important}
html body #menu-panel{background:#F6F4F9 url(assets/papel.webp) 0 0/512px repeat!important}
html body #menu-list a{color:#1E1828!important}
html body #portada{background:#F6F4F9 url(assets/papel.webp) 0 0/512px repeat!important}
html body #portada::before{background:radial-gradient(60% 34% at 50% 100%,rgba(163,145,255,.35),transparent 72%),radial-gradient(52% 40% at 50% 46%,rgba(197,204,255,.45),transparent 74%)!important}
html body .pt-seal{background:radial-gradient(circle at 36% 30%,#fff,#EEE9FF 70%)!important;border:1px solid #A7A9B8!important;
  box-shadow:0 0 0 6px #F6F4F9,0 0 0 7px rgba(167,169,184,.8),0 14px 40px rgba(91,63,196,.28)!important}
html body .pt-btn{background:linear-gradient(100deg,#6E4FD8,#8A5CF6 50%,#6E4FD8)!important;color:#fff!important;box-shadow:0 8px 24px rgba(91,63,196,.35)!important}
.pt-estrella1{width:34%;right:-6%;top:6%;transform:rotate(14deg)}
.pt-estrella2{width:26%;left:2%;bottom:14%;transform:rotate(-18deg)}
html body .pt-pluma1,html body .pt-pluma2,html body .pt-pluma3,html body .pt-flor{display:none}
/* letras recortadas "ransom note" */
.yr-ransom{display:block;text-align:center;line-height:1.5;letter-spacing:0;text-transform:none;margin:0 auto}
.yr-ransom b{display:inline-block;margin:2px 1px;padding:.02em .16em .06em;font-weight:700;line-height:1;vertical-align:middle;
  box-shadow:1px 2px 0 rgba(30,24,40,.18);transform:rotate(var(--r,0deg)) translateY(var(--y,0))}
.yr-ransom b:nth-child(4n+1){background:#141018;color:#fff;font-family:var(--display);--r:-4deg}
.yr-ransom b:nth-child(4n+2){background:#fff;color:#141018;font-family:'Bodoni Moda',serif;border:1px solid #D9D7E0;--r:3deg;--y:2px;font-style:italic}
.yr-ransom b:nth-child(4n+3){background:#C9C9D1;color:#141018;font-family:var(--sans);--r:-2deg;--y:-2px;text-transform:uppercase}
.yr-ransom b:nth-child(4n){background:#fff;color:#141018;font-family:var(--serif);border:1px solid #141018;--r:5deg}
.yr-ransom b:nth-child(7n){background:#8A5CF6;color:#fff}
.pt-tag.yr-ransom{font-size:24px;color:#141018}
.yr-lema{font-size:clamp(28px,8.6vw,36px);margin-bottom:6px}
/* hero editorial */
html body #hero{display:block!important;min-height:auto;padding:0 0 96px;background:transparent!important}
html body .hero-bg{position:relative!important;inset:auto!important;display:block;width:100%;aspect-ratio:900/818;z-index:1;
  -webkit-mask-image:radial-gradient(120% 100% at 50% 34%,#000 62%,transparent 98%);mask-image:radial-gradient(120% 100% at 50% 34%,#000 62%,transparent 98%)}
html body .hero-drift{background:url('./assets/portada-collage.webp') 50% 0/cover no-repeat!important;animation:yDrift 20s ease-in-out infinite alternate!important;transform-origin:50% 40%}
@keyframes yDrift{0%{transform:translate3d(-1.2%,-.8%,0) scale(1.02)}100%{transform:translate3d(1.2%,1%,0) scale(1.07)}}
html body .hero-glows{mix-blend-mode:multiply!important;z-index:0}
html body .hg::before{background:radial-gradient(circle,rgba(163,145,255,.32),rgba(163,145,255,0) 68%)!important}
html body .hg2::before,html body .hg4::before{background:radial-gradient(circle,rgba(197,204,255,.5),rgba(197,204,255,0) 68%)!important}
html body .hero-sweep{mix-blend-mode:normal!important;z-index:2}
html body .hero-sweep i{background:linear-gradient(100deg,transparent,rgba(255,255,255,.55) 50%,transparent)!important}
html body .hero-dust b{background:#8A5CF6!important;box-shadow:0 0 6px rgba(163,145,255,.9)}
html body .hero-dust b:nth-child(3n){background:#B9BCCB!important}
html body .hero-content{position:relative;z-index:6;padding:0 22px!important;margin-top:-14%;display:flex;align-items:flex-end;gap:14px;text-align:left}
.hy-foto{flex:0 0 46%;aspect-ratio:4/5;padding:7px;background:#fff;border:3px solid #8A5CF6;border-radius:6px;
  box-shadow:0 18px 34px -14px rgba(75,47,168,.45);transform:rotate(-3.5deg)}
.hy-foto img{display:block;width:100%;height:100%;object-fit:cover;filter:grayscale(1) contrast(1.05);border-radius:2px}
.hy-texto{flex:1;min-width:0;padding-bottom:6px;text-align:center}
html body .hero-xv{color:#5B3FC4!important;font-size:15px;letter-spacing:.24em;text-indent:.24em}
html body .hero-name{font-size:clamp(36px,11vw,46px)}
html body .hero-content .spark-rule{width:100%;margin:6px auto 4px}
html body .hero-date{color:#1E1828!important;font-size:15px;letter-spacing:.1em}
html body .hero-city{color:#4A4058!important;font-size:15px;letter-spacing:.1em}
html body .hero-hint{bottom:30px;color:#5B3FC4!important}
html body .hero-hint i{border-color:#8A5CF6!important}
/* dress code: sombrero */
.yr-hat{grid-template-columns:1fr!important;max-width:260px!important}
.yr-hat .kdc-fig-stage{height:230px!important}
.yr-hat .kdc-fig-stage.is-vacio{border:1.5px dashed #A7A9B8;border-radius:14px;background:rgba(255,255,255,.6)}
.yr-hat .kdc-fig-stage.is-vacio::after{content:'Sombrero vaquero lila';position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:var(--serif);font-style:italic;font-size:20px;color:#6549D1}
html body .kdc-fig-label{color:#4E36B0!important}
html body .kdc-fig-sub{color:#2A2236!important}
/* vinilo / bola disco: plata */
html body .kdb-feather{filter:hue-rotate(95deg) saturate(.7)}
html body .spark-rule{filter:drop-shadow(0 0 5px rgba(163,145,255,.8))}
html body .spark-rule::after{background:#8A5CF6}
html body .spark-rule::before{background:linear-gradient(90deg,transparent,#A7A9B8 50%,transparent)}
@media (prefers-reduced-motion:reduce){html body .hero-drift{animation:none!important}}
'''
k=s.rindex('</style>'); s=s[:k]+OV+s[k:]
open(F,'w',encoding='utf-8').write(s); print('paleta ok')
