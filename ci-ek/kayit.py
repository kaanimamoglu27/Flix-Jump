import sys, json, pathlib
sys.path.insert(0,'tests')
import regression as R
from playwright.sync_api import sync_playwright
out=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox']); print('chromium', b.version)
    for f in ('index.html','eski/index.html'):
        url=pathlib.Path(f).resolve().as_uri()
        for mode in ('init','elle'):
            c={'ok':0,'reseed':0,'lost':0}; ex=[]
            for i in range(60):
                ctx=b.new_context(viewport={'width':393,'height':852}); sv=json.dumps(R.save([R.pet('cat','Boncuk')],level=5,coins=100)); logs=[]
                if mode=='init': ctx.add_init_script("if(!sessionStorage.getItem('seeded')){localStorage.setItem('paty_save_v1',%s);sessionStorage.setItem('seeded','1');console.log('SEED');}"%json.dumps(sv))
                pg=ctx.new_page(); pg.on('console',lambda m:logs.append(m.text) if m.text=='SEED' else None); pg.goto(url); pg.wait_for_timeout(300)
                if mode=='elle': pg.evaluate("s=>{localStorage.setItem('paty_save_v1',s)}",sv); pg.wait_for_timeout(1500); pg.reload(); pg.wait_for_timeout(300)
                pg.click('#bStart'); pg.wait_for_timeout(300); n=len(logs)
                pg.evaluate("v=>{__paty.S.coins=v;__paty.save()}",5000+i); inb=pg.evaluate("()=>JSON.parse(localStorage.getItem('paty_save_v1')).coins")
                pg.reload(); pg.wait_for_function("()=>window.__paty&&window.__paty.S"); pg.wait_for_timeout(200)
                a=pg.evaluate("()=>__paty.S.coins"); good=a>=5000
                k='ok' if good else ('reseed' if len(logs)>n else 'lost'); c[k]+=1
                if not good: ex.append((i,inb,a,len(logs)-n))
                ctx.close()
            print(f,mode,c,ex[:6],flush=True)
    b.close()
