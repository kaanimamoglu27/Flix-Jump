exec((HERE / "tur_gun.py").read_text(encoding="utf-8"))
KEY='flixJump1'; IDS=['yuk','bolum','tuy']; FIRST=300; BACK=400; DAYS=[50]; VAL="()=>save.coins"
OLD={'how':True,'ctl':'drag','muted':True,'music':False,'done':13,'open':14,'tuy':4,'coins':900,'runs':5,'skins':['kraliyet','dj'],'themes':['water','cel']}
def FIRSTDO(g): g.ev("()=>{save.how=true;save.ctl='drag';goLevel(1)}"); time.sleep(1.5); g.ev("()=>{alt=LV.alt*.55;altBase=0;window.__a=setInterval(()=>{if(state==='play'){alt=Math.max(alt,LV.alt*.55);updateBoss(true)}},50)}")
def MENU(g): g.ev("()=>{clearInterval(window.__a);toMenu()}")
def KART(g): g.ev("()=>{save.tuy=0;startLevel(14)}"); time.sleep(1); g.ev("()=>{alt=LV.alt;bonus=335;winLevel();}"); g.p.wait_for_function("state==='over'"); time.sleep(1.3); g.scan('20-kazandi'); g.tap('#shareB')
def yetmez(b,l,d): # too few feathers: what is missing + one tap to the packs
    g=P(b,l,d,KEY,{**OLD,'lang':l},S0%shift('2027-04-01')); g.ready(); time.sleep(1.5)
    while g.ev("()=>!!document.querySelector('.fgb')"): g.box(); time.sleep(1)
    g.ev("()=>{renderLevels();show('#lvls');tryUnlock(15,null)}"); time.sleep(.5); g.scan('14-yetmeyince'); g.tap('#mOk',1); g.scan('15-paketler'); assert g.ev("()=>!$('#shop').hidden&&shopTab==='pack'"); g.end()
STEPS=[yeni,donen,eski,donemler,kart,yetmez]
