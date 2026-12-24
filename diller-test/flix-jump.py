SV = {'how': True, 'ctl': 'drag', 'muted': True, 'music': False, 'done': 13, 'open': 14, 'tuy': 40, 'coins': 900, 'runs': 5, 'skins': ['kraliyet', 'ninja', 'dj', 'noel'], 'themes': ['water', 'cel', 'nes', 'clay']}
def ilk(b, l, d):
    g = P(b, l, d); print('dil', l, g.ev("()=>[document.documentElement.lang,save.lang]")); g.scan('01-acilis'); g.tap('#playB'); g.scan('02-nasil'); g.tap('#howOk', 1.2); g.scan('03-oyun'); g.end()
def ekranlar(b, l, d):
    g = P(b, l, d, 'flixJump1', {**SV, 'lang': l}); g.scan('10-ana'); g.ev("()=>openSet('#menu')"); g.scan('11-ayar'); g.ev("()=>show('#menu')"); g.tap('#lvB'); g.scan('12-bolumler'); g.ev("()=>show('#menu')"); g.ev("()=>openShop()"); time.sleep(8.5)
    for t in ('skin', 'theme', 'pack'): g.tap('[data-tab=%s]' % t); g.scan('13-magaza-' + t)
    g.end()
def sonuc(b, l, d):
    g = P(b, l, d, 'flixJump1', {**SV, 'lang': l, 'skin': 'dj', 'theme': 'cel'}); g.ev("()=>startLevel(14)"); time.sleep(1); g.scan('20-oyun'); g.ev("()=>{alt=LV.alt;bonus=335;winLevel();}"); time.sleep(3.8); g.scan('21-kazandi')
    g.ev("()=>startLevel(10)"); time.sleep(.6); g.ev("()=>{alt=LV.alt*.7;die(true);}"); time.sleep(2.8); g.scan('22-kaybetti'); g.end()
STEPS = [ilk, ekranlar, sonuc]
