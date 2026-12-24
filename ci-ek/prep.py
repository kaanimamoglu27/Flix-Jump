"""Test only: no ad script (no ad requests from CI); a seeded save; opens the test card and the real share sheet."""
import json, pathlib, sys
sys.path.insert(0,'tests')
p=pathlib.Path(sys.argv[1])/'index.html'; h=p.read_text(encoding='utf-8')
import re
h,n=re.subn(r'<script src="ads\.js"></script>','',h); assert n==1,n
import types; m=types.ModuleType('playwright.sync_api'); m.sync_playwright=None; sys.modules['playwright']=types.ModuleType('playwright'); sys.modules['playwright.sync_api']=m  # only save() and pet() are needed here
import regression as R
sv=R.save([R.pet('fennec','Boncuk',breed='Fennek tilkisi (Çöl)',trait='merakli',coat={'B':'#e8c27a','S':'#fff2d9','A':'#ffb3a7'})],level=12,test={'r':'owl','paid':1,'ask':1})
js="<script>localStorage.setItem('paty_lang','tr');localStorage.setItem('paty_save_v1',%s);const TC=(s,t)=>setTimeout(()=>{const e=document.querySelector(s);console.log('TEST '+s+' '+!!e);if(e)e.click();},t);TC('#bStart',9000);TC('#bKick',12000);TC('[data-game=test]',14000);TC('[data-ts=send]',18000);</script>" % json.dumps(json.dumps(sv)).replace('</','<\\/')
assert h.count('<head>')==1; p.write_text(h.replace('<head>','<head>'+js),encoding='utf-8')
