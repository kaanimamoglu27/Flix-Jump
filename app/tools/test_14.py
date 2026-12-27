#!/usr/bin/env python3
"""Flix Jump 1.4: card for a friend, result screen, first start language, shop with and without store products. Real Chrome, real touches.
Usage (from the repo root, after src/build.py and app/tools/build_www.py): python3 app/tools/test_14.py [out_dir]"""
import base64, functools, http.server, json, pathlib, sys, threading, traceback
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parents[2]; OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '/tmp/jump14'); OUT.mkdir(parents=True, exist_ok=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=str(ROOT))); threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = 'http://127.0.0.1:%d/' % srv.server_port
DEV = {'se': (320, 568), 'mid': (375, 667), 'big': (393, 852), 'max': (430, 932)}
passed, failed = 0, []
def ok(c, name):
    global passed
    if c: passed += 1; print('ok  ', name)
    else: failed.append(name); print('FAIL', name)
SKU = {'jump_tuy_100': 19.99, 'jump_tuy_300': 49.99, 'jump_tuy_800': 99.99, 'jump_tuy_2000': 199.99, 'jump_coin_5000': 29.99, 'jump_themes_all': 349.99, 'jump_noads': 79.99, 'skin_golge': 59.99, 'jump_theme_clay': 49.99, 'jump_theme_gameboy': 69.99, 'jump_theme_orig': 59.99}
def mock(platform='ios', products=None, share='ok'):
    """The phone's side only: the game's own ads.js, native-bridge.js, flix-share.js and flix-review.js run unchanged."""
    return """(()=>{const PR=%s,ST={files:[],shares:[],review:0};window.__ST=ST;const L=()=>({remove(){}});
      const LS={};ST.inter=0;ST.gate=0;const AD=new Proxy({addListener:(n,f)=>{(LS[n]=LS[n]||[]).push(f);return Promise.resolve({remove(){}});},
        showInterstitial:async()=>{ST.inter++;ST.gate=!!document.getElementById('flixAdGate');setTimeout(()=>(LS.interstitialAdDismissed||[]).forEach(f=>f()),300);},
        requestConsentInfo:async()=>({status:'NOT_REQUIRED',canRequestAds:true}),trackingAuthorizationStatus:async()=>({status:'denied'})},{get:(t,k)=>k==='then'?undefined:t[k]||(async()=>({}))});
      window.Capacitor={isNativePlatform:()=>true,getPlatform:()=>'%s',Plugins:{AdMob:AD,
        Filesystem:{writeFile:async o=>{ST.files.push({path:o.path,dir:o.directory,data:o.data});return {uri:'file:///cache/'+o.path};}},
        Share:{share:async o=>{ST.shares.push(o);const m='%s';if(m==='cancel')throw new Error('Share canceled');if(m==='fail')throw new Error('No activity');return {};}},
        InAppReview:{requestReview:async()=>{ST.review++;}},Haptics:{impact:async()=>{}},StatusBar:{hide:async()=>{}}}};
      const fmt=n=>'₺'+n.toFixed(2).replace('.',',');const ch={approved(){return ch},pending(){return ch},verified(){return ch},productUpdated(f){ST.upd=f;return ch},receiptUpdated(){return ch}};
      window.CdvPurchase={ProductType:{CONSUMABLE:'c',NON_CONSUMABLE:'n'},Platform:{APPLE_APPSTORE:'a',GOOGLE_PLAY:'g'},store:{register(){},when:()=>ch,error(){},initialize(){setTimeout(()=>ST.upd&&ST.upd(),300);},localReceipts:[],restorePurchases:async()=>undefined,
        get:id=>PR[id]?{pricing:{price:fmt(PR[id]),priceMicros:Math.round(PR[id]*1e6)},getOffer:()=>({order:async()=>({code:1})})}:undefined}};
      addEventListener('load',()=>document.dispatchEvent(new Event('deviceready')));})();""" % (json.dumps(products or {}), platform, share)
class Game:
    def __init__(s, b, dev='big', native=None, save=None, url='app/www/index.html', locale='tr-TR'):
        w, h = DEV[dev]; s.ctx = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2 if dev == 'se' else 1.5, has_touch=True, is_mobile=True, locale=locale, accept_downloads=True, user_agent='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 Chrome/130 Mobile' if native and "'android'" in native else None)
        s.page = s.ctx.new_page(); s.errs = []; s.page.on('pageerror', lambda e: s.errs.append(str(e)[:300]))
        if native: s.page.add_init_script(native)
        if save: s.page.add_init_script("if(!localStorage.flixJump1)localStorage.flixJump1=%s" % json.dumps(json.dumps(save)))
        if save: s.page.add_init_script("if(!localStorage.flix_gun_v1){const d=new Date();localStorage.flix_gun_v1=JSON.stringify({old:1,st:{},rounds:5,last:Date.now(),day:d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()})}")  # today's gift is taken: its window is tested in the season tour
        s.page.goto(BASE + url); s.cdp = s.ctx.new_cdp_session(s.page); s.w(3200)
    def w(s, ms): s.page.wait_for_timeout(ms)
    def ev(s, js, *a): return s.page.evaluate(js, *a)
    def shot(s, n): s.page.screenshot(path=str(OUT / (n + '.png')))
    def touch(s, t, x=None, y=None): s.cdp.send('Input.dispatchTouchEvent', {'type': t, 'touchPoints': [] if x is None else [{'x': x, 'y': y, 'id': 1}]})
    def tap(s, sel):
        r = s.ev("q=>{const e=document.querySelector(q);if(!e||e.hidden)return null;const b=e.getBoundingClientRect(),x=b.x+b.width/2,y=b.y+b.height/2,t=document.elementFromPoint(x,y);return {x,y,hit:!!t&&(e===t||e.contains(t))};}", sel)
        if not r or not r['hit']: raise AssertionError('cannot tap ' + sel + ' ' + str(r))
        s.touch('touchStart', r['x'], r['y']); s.w(40); s.touch('touchEnd'); s.w(60)
    def close(s, name): ok(not s.errs, name + ': no page errors ' + str(s.errs[:2])); s.ctx.close()
    def climb(s, stop):
        """Steers with the game's own left / right keys until stop (a JS expression) is true, then lets the hero fall."""
        s.ev("""stop=>{const f=new Function('return '+stop);let tg=null;const wr=(a,b)=>{let d=a-b;if(d>GW/2)d-=GW;if(d<-GW/2)d+=GW;return d;};window.__iv=setInterval(()=>{keys.l=keys.r=false;if(state!=='play')return;if(f()){clearInterval(window.__iv);window.__drop=setInterval(()=>{if(state==='play'){plats=plats.filter(p=>p.type==='goal');PL.shield=0;PL.wing=0;}else clearInterval(window.__drop);},30);return;}
          const feet=PL.y+PL.r;let b=null,bs=-1e9;for(const q of plats){if(q.broken||q.gone>0||q.type==='glass'||q.off)continue;const dx=Math.abs(wr(q.x+q.w/2,PL.x));let k=false;if(PL.vy<0){const ap=feet-PL.vy*PL.vy/(2*GRAV);if(q.y>ap+14&&q.y<feet+40){const t=(-PL.vy/GRAV)+Math.sqrt(2*Math.max(1,q.y-ap)/GRAV);k=dx<6*t+q.w/2-10;}}else if(q.y>=feet-4&&q.y<camY+GH-10){k=dx<6*Math.sqrt(2*(q.y-feet+1)/GRAV)+q.w/2-10;}if(k&&-q.y>bs){bs=-q.y;b=q;}}
          if(b){const d=wr(b.x+b.w/2,PL.x);if(d>7)keys.r=true;else if(d<-7)keys.l=true;}if(ens.some(e=>!e.dead&&e.y<PL.y&&PL.y-e.y<260))shoot();},16);}""", stop)
        for _ in range(900):
            if s.ev("()=>state") == 'over': break
            s.w(100)
        s.w(1300); return s.ev("()=>({state,mode,n:LV.n,won:lastWon,score:score(),pct:mode==='level'?pctUp():null,alt:Math.round(alt)})")
    def win(s, n):   # the finish itself is set by hand, everything after it is the game's own
        s.ev("n=>{save.open=n;save.done=n-1;save.tuy=0;startLevel(n);}", n); s.w(400); s.ev("()=>{alt=LV.alt;bonus=335;winLevel();}"); s.w(3600)
FIT = """()=>{const bad=[],B=e=>e.getBoundingClientRect(),card=document.querySelector('#over .card'),c=B(card),sh=document.getElementById('shareB');if(c.top<0||c.bottom>innerHeight||c.left<0||c.right>innerWidth)bad.push('card outside the screen '+Math.round(c.top)+'..'+Math.round(c.bottom));
  card.querySelectorAll('button').forEach(b=>{if(b.offsetParent&&(b.scrollWidth>b.clientWidth+2||b.scrollHeight>b.clientHeight+3))bad.push('cut: '+b.textContent);});if(sh.hidden)bad.push('no share button');
  const t=['adB','mainB','againB','oMenuB'].map(i=>document.getElementById(i)).filter(e=>e.offsetParent).map(e=>B(e).top);if(Math.min(...t)-B(sh).bottom<60)bad.push('share near an ad button '+(Math.min(...t)-B(sh).bottom));return bad;}"""
LANGS = ['tr', 'en', 'es', 'zh', 'fr', 'de', 'ar']
BASE_SAVE = {'how': True, 'ctl': 'drag', 'muted': True, 'music': False, 'done': 8, 'open': 9, 'tuy': 40, 'coins': 900, 'runs': 5, 'skins': ['kraliyet', 'ninja', 'dj', 'noel', 'kral'], 'themes': ['water', 'cel', 'nes', 'dark', 'onebit', 'clay']}
WORD = {'tr': 'Arkadaşına meydan oku', 'en': 'Challenge a friend', 'es': 'Reta a un amigo', 'zh': '向好友发起挑战', 'fr': 'Défie un ami', 'de': 'Freunde herausfordern', 'ar': 'تحدَّ صديقًا'}
def t_first(b):
    for loc, want in (('tr-TR', 'tr'), ('en-US', 'en'), ('es-MX', 'es'), ('zh-CN', 'zh'), ('de-DE', 'de'), ('ar-SA', 'ar'), ('pt-BR', 'en')):
        g = Game(b, 'se' if want in ('tr', 'es', 'de') else 'max', locale=loc); ok(g.ev("()=>save.lang") == want, 'first start on a %s phone is in %s' % (loc, want)); g.shot('acilis-' + loc)
        g.tap('#playB'); g.w(500); ok(g.ev("()=>!document.getElementById('how').hidden"), loc + ': PLAY shows how to play first'); g.shot('nasil-' + loc); g.tap('#howOk'); g.w(900); ok(g.ev("()=>state") == 'play', loc + ': then the first level'); g.shot('oyun-' + loc); g.close('first ' + loc)
def t_card(b):
    runs = [('se', 'tr', 'endless', 'water', 'kraliyet', "alt>4200"), ('big', 'en', 'level', 'cel', 'dj', "alt>LV.alt*.55"), ('max', 'es', 'endless', 'nes', 'ninja', "alt>3000"), ('mid', 'zh', 'level', 'dark', 'kral', "alt>LV.alt*.4")]
    for dn, l, m, th, sk, stop in runs:
        g = Game(b, dn, mock(products=SKU), {**BASE_SAVE, 'lang': l, 'theme': th, 'skin': sk, 'bestEndless': 0 if l == 'tr' else 99999}); name = '%s-%s' % (l, m); r = None
        for _ in range(4):
            g.ev("m=>m==='endless'?goEndless():goLevel(1)", m); g.w(1200); r = g.climb(stop)
            if g.ev("()=>canCard()"): break
        ok(g.ev("()=>canCard()"), name + ': played to a result ' + str(r)); g.shot('sonuc-%s-%s' % (name, dn)); bad = g.ev(FIT); ok(not bad, name + ' ' + dn + ': result fits, share button clear of ad buttons %s' % bad)
        ok(g.ev("()=>document.querySelector('#shareB span').textContent") == WORD[l], name + ': button text'); g.tap('#shareB'); g.w(2500); st = g.ev("()=>({f:__ST.files.map(f=>[f.path,f.dir,f.data.length]),s:__ST.shares,i:__ST.inter,r:__ST.review})")
        ok(len(st['f']) == 1 and st['f'][0][:2] == ['flix-jump.png', 'CACHE'] and st['s'] and st['s'][0]['files'] == ['file:///cache/flix-jump.png'] and st['i'] == 0, name + ': picture goes to the share sheet, no ad ' + str(st)[:160])
        want = str(r['score'] if m == 'endless' else r['pct']); ok(st['s'] and want in st['s'][0]['text'] and st['s'][0]['text'].endswith('/indir/jump/'), name + ': text says the real result: ' + (st['s'][0]['text'] if st['s'] else '-'))
        if st['f']: (OUT / ('kart-%s.png' % name)).write_bytes(base64.b64decode(g.ev("()=>__ST.files[0].data")))
        ok(g.ev("()=>state==='over'&&!leaving&&!document.getElementById('shareB').disabled"), name + ': buttons work again'); g.close(name)
    for dn in ('se', 'max'):
        for l in LANGS:
            g = Game(b, dn, mock(products=SKU), {**BASE_SAVE, 'lang': l, 'skin': 'noel', 'theme': 'clay'}); g.win(14); ok(g.ev("()=>state==='over'&&lastWon"), l + ': level 14 result'); bad = g.ev(FIT); ok(not bad, '%s %s: win result fits %s' % (l, dn, bad)); g.shot('kazandi-%s-%s' % (l, dn))
            if dn == 'max': g.tap('#shareB'); g.w(2000); (OUT / ('kart-%s-win.png' % l)).write_bytes(base64.b64decode(g.ev("()=>__ST.files[0].data")))
            g.close('win %s %s' % (l, dn))
def t_modes(b):
    for m, want in (('cancel', False), ('fail', True)):
        g = Game(b, 'big', mock(products=SKU, share=m), {**BASE_SAVE, 'lang': 'tr'}); g.win(14); g.tap('#shareB'); g.w(1500); t = g.ev("()=>[...document.querySelectorAll('.note')].map(e=>e.textContent).join('|')"); ok(('Paylaşılamadı' in t) == want, 'share %s: message "%s"' % (m, t)); g.shot('paylas-' + m); g.close(m)
    g = Game(b, 'big', save={**BASE_SAVE, 'lang': 'tr'}, url='index.html'); g.win(14); g.ev("()=>{navigator.canShare=undefined}")
    with g.page.expect_download(timeout=20000) as d: g.tap('#shareB')
    ok(d.value.suggested_filename == 'flix-jump.png', 'web without a share window: the card is downloaded'); g.close('web')
    g = Game(b, 'big', mock(products=SKU), {**BASE_SAVE, 'lang': 'tr'}); g.ev("()=>{startLevel(3);}"); g.w(300); g.ev("()=>{alt=LV.alt*.1;die(true);}"); g.w(2600); ok(g.ev("()=>state==='over'&&document.getElementById('shareB').hidden"), 'no share button for a very short run'); g.close('short')
def t_lock(b):
    g = Game(b, 'big', mock(products=SKU), {**BASE_SAVE, 'lang': 'tr', 'runs': 5}); g.w(3000); g.ev("()=>{Ads.lastI=0;startLevel(3);}"); g.w(300)
    r = g.ev("""()=>new Promise(res=>{alt=LV.alt*.5;die(true);const t=setInterval(()=>{if(state==='over'&&!document.getElementById('over').hidden){clearInterval(t);const n=document.getElementById('againB');n.click();setTimeout(()=>{const a=[__ST.inter,state];setTimeout(()=>{n.click();n.click();n.click();setTimeout(()=>res(a.concat([__ST.inter,mode,LV.n])),4500);},1100);},200);}},20);})""")
    ok(r[:2] == [0, 'over'], 'result buttons ignore taps in the first second, no ad by itself %s' % r); ok(r[2:] == [1, 'level', 3], 'three fast taps on Tekrar: one ad, one restart %s' % r); g.close('lock')
def t_shop(b):
    for plat, prod, name in (('ios', SKU, 'ios'), ('android', {}, 'android-urunsuz')):
        for dn, l in (('se', 'tr'), ('max', 'en'), ('se', 'es'), ('max', 'zh')):
            g = Game(b, dn, mock(plat, prod), {**BASE_SAVE, 'lang': l}); g.tap('#shopB'); g.w(500); n = '%s-%s' % (name, l)
            for tab in ('skin', 'theme', 'pack'):
                g.tap('[data-tab=%s]' % tab); g.w(700)
                if tab == 'pack' and not prod: ok(g.ev("()=>shopGrid.innerText.includes(t('storeLoad'))"), n + ': says that prices are loading'); g.w(8300)
                g.shot('magaza-%s-%s' % (n, tab)); t = g.ev("()=>shopGrid.innerText"); k = g.ev("()=>[...document.querySelectorAll('#shopGrid .b-iap')].map(b=>b.textContent)")
                ok('…' not in ''.join(k) and all(k), '%s %s: every buy button has a price %s' % (n, tab, k[:7])); ok(bool(k) == bool(prod), '%s %s: money buttons only with store products' % (n, tab))
                if tab == 'pack':
                    b2 = g.ev("()=>[...document.querySelectorAll('#shopGrid .badge')].map(b=>b.textContent)"); ok(len(b2) == (3 if prod else 0) and (not prod or '20' in b2[0] and '60' in b2[1] and '100' in b2[2]), n + ': labels come from the prices %s' % b2)
                    ok(g.ev("()=>shopGrid.innerText.includes(t(%s))" % ("'oneTime'" if prod else "'storeOff'")) and g.ev("()=>!!document.getElementById('restoreB')"), n + ': explains the shop, restore is there')
                    g.ev("()=>document.getElementById('restoreB').scrollIntoView()"); g.w(150); g.shot('magaza-%s-alt' % n); g.tap('#restoreB'); g.w(500); ok(g.ev("()=>!document.getElementById('modal').hidden&&mB.textContent===t('restoreNone')"), n + ': restore answers truthfully')
            g.close('shop ' + n)
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome')
    for t in (t_first, t_shop, t_lock, t_card, t_modes):
        try: t(b)
        except Exception as e: failed.append(t.__name__ + ' crashed: ' + str(e)[:300]); traceback.print_exc(file=sys.stdout)
    b.close()
print('%d passed, %d failed' % (passed, len(failed))); [print(' -', f) for f in failed]; sys.exit(bool(failed))
