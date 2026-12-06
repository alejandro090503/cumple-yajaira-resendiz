import random, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
R='C:/Users/aleja/cumple-yajaira-resendiz/'
A=R+'assets/'
random.seed(7)
# papel blanco texturizado (tile)
N=512
im=Image.effect_noise((N,N),18).convert('L')
im=im.filter(ImageFilter.GaussianBlur(.6))
base=Image.new('RGB',(N,N),(247,245,250))
d=ImageDraw.Draw(base)
for _ in range(260):
    x,y=random.randrange(N),random.randrange(N);a=random.uniform(0,math.pi);l=random.randint(6,26)
    c=random.choice([(236,233,242),(255,255,255),(240,238,246)])
    d.line([(x,y),(x+l*math.cos(a),y+l*math.sin(a))],fill=c,width=1)
n=im.point(lambda v:int((v-128)*.22+128))
base=ImageChops.add(base,Image.merge('RGB',[n,n,n]),1,-128)
base.save(A+'papel.webp',quality=82)
# collage provisional: referencia sin la foto de la pareja
ref=Image.open('C:/Users/aleja/plan-efectos-semana/yajaira/refs/ref1.jpg').convert('RGB')
ref.crop((0,0,1144,1068)).resize((900,840),Image.LANCZOS).save(A+'portada-collage.webp',quality=84)
# placeholders de foto
try: F=ImageFont.truetype('C:/Windows/Fonts/georgiai.ttf',44); f2=ImageFont.truetype('C:/Windows/Fonts/georgia.ttf',30)
except: F=f2=ImageFont.load_default()
def ph(name,txt,sz=(800,1000)):
    w,h=sz;g=Image.new('RGB',sz)
    for yy in range(h):
        t=yy/h;g.paste((int(222-30*t),int(218-34*t),int(236-18*t)),(0,yy,w,yy+1))
    d=ImageDraw.Draw(g)
    d.text((w/2,h/2-24),txt,font=F,fill=(91,63,196),anchor='mm')
    d.text((w/2,h/2+34),'(foto pendiente)',font=f2,fill=(110,100,130),anchor='mm')
    g.save(A+name,quality=80)
ph('foto-portada.webp','Foto de Yajis')
for i in range(1,5): ph(f'foto{i}.webp',f'Foto {i}')
# confeti metálico fino
cols=[((138,92,246),(205,190,255)),((150,152,168),(245,245,250)),((163,145,255),(232,228,255))]
for k,(c1,c2) in zip('abc',cols):
    w,h=(60,120) if k!='c' else (90,90)
    p=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(p)
    if k=='c':
        pts=[(45+40*math.cos(math.pi/2+i*math.pi/5)*(1 if i%2==0 else .45),45-40*math.sin(math.pi/2+i*math.pi/5)*(1 if i%2==0 else .45)) for i in range(10)]
        d.polygon(pts,fill=c1+(255,))
    else:
        d.rectangle([8,6,w-8,h-6],fill=c1+(255,))
    hl=Image.new('RGBA',(w,h),(0,0,0,0));dh=ImageDraw.Draw(hl)
    dh.polygon([(0,h*.35),(w,h*.15),(w,h*.42),(0,h*.62)],fill=c2+(170,))
    p=Image.composite(Image.alpha_composite(p,hl),p,p.split()[3])
    p.save(A+f'part-conf-{k}.webp');p.resize((w*2,h*2)).filter(ImageFilter.GaussianBlur(5)).save(A+f'part-conf-{k}-blur.webp')
# QR del álbum
import qrcode
q=qrcode.QRCode(border=2,box_size=10);q.add_data('https://cumple-yajaira-resendiz.vercel.app/album');q.make()
q.make_image(fill_color=(46,30,96),back_color='white').convert('RGB').resize((420,420)).save(R+'qr-album.png')
# OG 1200x630
og=Image.open(A+'papel.webp').resize((1200,1200)).crop((0,0,1200,630))
c=ref.crop((0,60,1144,660)).resize((1200,630))
og=c
og.save(R+'og-image.jpg',quality=85)
print('ok')
