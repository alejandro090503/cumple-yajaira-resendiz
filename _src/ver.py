import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image
SIL="HTMLMediaElement.prototype.play=function(){this.muted=true;this.pause();return Promise.resolve();};document.querySelectorAll('audio,video').forEach(m=>{m.muted=true;m.pause();});"
O='C:/Users/aleja/AppData/Local/Temp/claude/s/548477304336/scratchpad/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    pg=await b.new_page(viewport={'width':375,'height':812},device_scale_factor=1)
    errs=[];pg.on('console',lambda m: m.type=='error' and errs.append(m.text));pg.on('pageerror',lambda e: errs.append(str(e)))
    await pg.add_init_script(SIL)
    await pg.goto('http://127.0.0.1:8817/?noauto',wait_until='networkidle');await pg.evaluate(SIL)
    await pg.wait_for_timeout(800);await pg.screenshot(path=O+'portada.png')
    await pg.wait_for_timeout(500);print(await pg.evaluate('document.querySelector("#portada")?.className'));await pg.locator('#portada').click(force=True,timeout=5000);await pg.wait_for_timeout(2500);await pg.evaluate(SIL)
    H=await pg.evaluate('document.documentElement.scrollHeight')
    for y in range(0,H,500):
      await pg.evaluate(f'scrollTo(0,{y})');await pg.wait_for_timeout(250)
    await pg.evaluate('scrollTo(0,0)');await pg.wait_for_timeout(800)
    print(await pg.evaluate('({sw:document.documentElement.scrollWidth,iw:innerWidth,H:document.documentElement.scrollHeight})'))
    await pg.screenshot(path=O+'full.png',full_page=True)
    print('ERR',errs[:8])
    await b.close()
  im=Image.open(O+'full.png');w,h=im.size
  cols=4;ch=-(-h//cols);sheet=Image.new('RGB',(w*cols//2,ch//2),'white')
  for i in range(cols):
    part=im.crop((0,i*ch,w,min(h,(i+1)*ch))).resize((w//2,(min(h,(i+1)*ch)-i*ch)//2))
    sheet.paste(part,(i*w//2,0))
  sheet.save(O+'hoja.jpg',quality=70);print(sheet.size)
asyncio.run(main())
