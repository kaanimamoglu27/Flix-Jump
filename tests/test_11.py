#!/usr/bin/env python3
"""Paty 1.1: personality test, share cards, first-start language, purchase screen, rating window. Real Chrome, real touches.
Usage: python3 tests/test_11.py [out_dir]   (same needs as regression.py)"""
import base64, json, pathlib, re, sys
sys.argv, OUT = [sys.argv[0]], pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '/tmp/paty11')
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import regression as R
from regression import Game, save, pet, ok, sync_playwright
OUT.mkdir(parents=True, exist_ok=True)
LANGS = ['tr', 'en', 'ar', 'fr', 'de', 'es']
DEV = {'se': (320, 568), 'mid': (375, 667), 'big': (393, 852)}
FIT = """(sel)=>{const b=document.querySelector(sel+' .box'),r=b.getBoundingClientRect(),bad=[];
  if(r.left<0||r.right>innerWidth+1||r.top<0||r.bottom>innerHeight+1)bad.push('box outside screen');
  if(b.scrollWidth>b.clientWidth+1)bad.push('sideways scroll');
  b.querySelectorAll('button').forEach(e=>{if(!e.offsetParent)return;const q=document.createRange();q.selectNodeContents(e);const t=q.getBoundingClientRect(),k=e.getBoundingClientRect();if(t.left<k.left-1||t.right>k.right+1||t.top<k.top-2||t.bottom>k.bottom+2)bad.push('cut: '+e.textContent);});return bad;}"""


def games(g):
    g.tap('#bKick'); g.w(150)


def answer(g, seq):
    for a in seq: g.tap('[data-ta="%d"]' % a); g.w(300)


def native(b, sv, lang=None, share='ok', prices=None):
    ex = """window.__sent=[];window.__rev=0;window.FlixAds={showInterstitial:()=>{window.__inter=(window.__inter||0)+1;return Promise.resolve();},setAdsRemoved(){}};
    const PR=%s;window.FlixNative={price:id=>PR[id]?'$'+PR[id]:null,amount:id=>PR[id]||0,buy:async id=>{window.__flixGrant(id,'t'+Date.now());return true;},flush(){},haptic(){},review(){window.__rev++;},
      share:async o=>{window.__sent.push({t:o.text,n:o.name,l:o.data.length});return %s;}};""" % (json.dumps(prices or {}), {'ok': 'true', 'cancel': "'cancelled'", 'fail': 'false'}[share])
    return Game(b, sv, native=True, lang=lang, extra=ex)


def t_lang(b):
    for loc, langs, want in [('de-DE', ['de-DE', 'en'], 'de'), ('ar-SA', ['ar-SA'], 'ar'), ('it-IT', ['it-IT', 'en'], 'tr'), ('tr-TR', ['tr-TR', 'en'], 'tr'), ('en-US', ['en-US'], 'en'), ('de-DE', ['de-DE', 'tr'], 'tr')]:
        g = Game(b, extra="Object.defineProperty(navigator,'languages',{get:()=>%s});" % json.dumps(langs))
        got = g.ev("()=>document.documentElement.lang"); ok(got == want, 'first start with %s opens in %s (got %s)' % (langs, want, got))
        if want == 'de': g.page.screenshot(path=str(OUT / 'ilk-acilis-de.png'))
        g.ctx.close()
    g = Game(b, save([pet('cat', 'Boncuk')]), extra="Object.defineProperty(navigator,'languages',{get:()=>['de-DE']});")
    ok(g.ev("()=>document.documentElement.lang") == 'tr', 'a player with a save and no saved language stays in Turkish'); g.ctx.close()


def t_flow(b):
    g = Game(b, save([pet('cat', 'Boncuk')], level=3)); g.start(); c0 = g.S('S.coins')
    games(g); g.page.screenshot(path=str(OUT / 'oyunlar.png'))
    g.tap('[data-game=test]'); g.w(200); g.page.screenshot(path=str(OUT / 'soru-tr.png'))
    answer(g, [1, 0]); g.tap('[data-ts=back]'); g.w(100)
    ok(g.ev("()=>document.querySelectorAll('.tsbar i.on').length") == 2, 'Geri goes one question back'); answer(g, [0, 0, 0, 0, 3]); g.w(300)
    ok(g.S('S.test.r') == 'dog', 'dog-like answers give the dog (got %s)' % g.S('S.test.r'))
    ok(g.S('S.coins') == c0 + 30, 'first finish pays 30 coins'); g.page.screenshot(path=str(OUT / 'sonuc-tr.png'))
    with g.page.expect_download() as d: g.tap('[data-ts=send]')
    ok(d.value.suggested_filename == 'paty-kart.png', 'web: the card is downloaded')
    g.w(300); g.tap('[data-ts=again]'); g.w(300); answer(g, [2, 2, 2, 1, 1, 2]); g.w(200)
    ok(g.S('S.test.r') == 'hamster' and g.S('S.coins') == c0 + 30, 'second time: new result, no second reward')
    g.tap('[data-ts=goal]'); g.w(300); ok(g.ev("()=>document.getElementById('mAdopt').classList.contains('open')"), 'the result leads to the shelter')
    g.page.reload(); g.w(400); g.start(); games(g); g.tap('[data-game=test]'); g.w(200)
    ok(g.ev("()=>!!document.querySelector('.tscard')"), 'the card is still there after a restart'); g.close('flow')


def t_mash(b):
    g = Game(b, save([pet('cat', 'Boncuk')], level=3)); g.start(); games(g); g.tap('[data-game=test]'); g.w(200)
    for _ in range(6): g.tap('[data-ta="1"]')
    n = g.ev("()=>document.querySelectorAll('.tsbar i.on').length"); ok(n and n < 7, 'fast double taps do not run through the questions (%s)' % n)
    g.ev("()=>{const S=__paty.S;S.test='broken';}"); g.tap('#mTest [data-close]'); games(g); ok(True, 'a broken test save does not crash'); g.close('mash')


def t_langs(b):
    for l in LANGS:
        for dn, dv in DEV.items():
            g = Game(b, save([pet('fennec', 'Boncuk', breed='Fennek tilkisi (Çöl)', trait='merakli', coat={'B': '#e8c27a', 'S': '#fff2d9', 'A': '#ffb3a7'})], level=12, gems=5), lang=l, dev=dv); g.start()
            games(g); bad = g.ev(FIT, '#mGames'); g.tap('[data-game=test]'); g.w(120); bad += g.ev(FIT, '#mTest')
            for i, a in enumerate([1, 0, 0, 3, 3, 3]): g.tap('[data-ta="%d"]' % a); g.w(280); bad += g.ev(FIT, '#mTest')
            ok(not bad, '%s %s: test and result fit %s' % (l, dn, bad[:4]))
            if dn != 'mid': g.page.screenshot(path=str(OUT / ('sonuc-%s-%s.png' % (l, dn))))
            if dn == 'big':
                (OUT / ('kart-%s.png' % l)).write_bytes(base64.b64decode(g.ev("()=>document.querySelector('.tscard').src").split(',')[1]))
            g.tap('#mTest [data-close]'); g.w(100); g.ev("()=>document.querySelectorAll('.modal.open').forEach(m=>m.classList.remove('open'))"); g.w(150); g.tap('#panel [data-x=opts]'); g.w(600)
            g.tap('[data-po=card]'); g.w(250); bad = g.ev(FIT, '#mTest'); ok(not bad and g.ev("()=>document.querySelectorAll('#mTest [data-ts]').length") == 1, '%s %s: pet card fits %s' % (l, dn, bad[:4]))
            if dn == 'big': (OUT / ('dost-%s.png' % l)).write_bytes(base64.b64decode(g.ev("()=>document.querySelector('.tscard').src").split(',')[1]))
            miss = g.ev("()=>[...__paty.MISS]"); ok(l == 'tr' or not miss, '%s %s: nothing untranslated %s' % (l, dn, miss[:4])); g.close('%s %s' % (l, dn))


def t_iap(b):
    usd = {'paty_coins_500': .99, 'paty_coins_1200': 1.99, 'paty_coins_3000': 3.99, 'paty_gems_50': .99, 'paty_gems_120': 1.99, 'paty_gems_300': 3.99, 'paty_noads': 1.99}
    for l in LANGS:
        g = native(b, save([pet('cat', 'Boncuk')], level=12, gems=5), lang=l, prices=usd); g.start()
        g.ev("()=>document.getElementById('bShop').click()"); g.w(150); g.tap('#shTabs [data-stab=friends]'); g.w(100); g.tap('[data-buy=exotic]'); g.w(200)
        g.tap('[data-kind=fennec]'); g.w(150); g.tap('[data-ad=next]'); g.w(150); g.tap('[data-ad=done]'); g.w(250)
        ok(g.ev("()=>document.getElementById('mIap').classList.contains('open')"), l + ': too few gems opens the packs, nothing is charged')
        t = g.ev("()=>document.getElementById('iapBody').innerText"); nums = [int(x) for x in re.findall(r'[0-9]+', t)]; ok(any(nums[0] + x == 60 for x in nums[1:]), l + ': says how many gems are missing')
        tags = g.ev("()=>[...document.querySelectorAll('#iapBody .rar')].map(e=>e.textContent)"); ok(sum('15' in x for x in tags) == 2 and not any('20' in x for x in tags), l + ': bonus follows the real store price %s' % tags)
        ok(not g.ev(FIT, '#mIap'), l + ': purchase screen fits'); g.page.screenshot(path=str(OUT / ('satin-alma-%s.png' % l))); g.ctx.close()
    g = native(b, save([pet('cat', 'Boncuk')], level=12, gems=5)); g.start(); g.ev("()=>document.getElementById('bSet').click()"); g.w(100); g.tap('[data-s=noads]'); g.w(150)
    tags = g.ev("()=>[...document.querySelectorAll('#iapBody .rar')].length"); ok(tags == 0, 'no store price yet: no bonus claim'); g.ctx.close()


def t_share(b):
    for mode in ('ok', 'cancel', 'fail'):
        g = native(b, save([pet('cat', 'Boncuk')], level=3, test={'r': 'owl', 'paid': 1}), share=mode); g.start(); games(g); g.tap('[data-game=test]'); g.w(200); g.tap('[data-ts=send]'); g.w(300)
        s = g.ev("()=>window.__sent"); ok(len(s) == 1 and s[0]['l'] > 20000 and 'flixgamestudios.com/indir/paty/' in s[0]['t'], mode + ': one picture and the link go to the share sheet: ' + s[0]['t'])
        toast = g.ev("()=>document.getElementById('toast').classList.contains('on')&&document.getElementById('toast').textContent"); toast = toast if toast and 'Paylaşım' in toast else ''; ok(bool(toast) == (mode == 'fail'), mode + ': message only when it failed (%s)' % toast)
        ok(g.ev("()=>!document.querySelector('[data-ts=send]').disabled"), mode + ': the button works again'); g.ctx.close()


def t_review(b):
    day = "(()=>{const d=new Date();return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate();})()"
    for name, rev, happy, want in [('2 days', {'days': 1, 'd': 'x', 'n': 0, 'at': 0}, 100, 0), ('3rd day', {'days': 2, 'd': 'x', 'n': 0, 'at': 0}, 100, 1), ('3rd day, unhappy pet too', {'days': 2, 'd': 'x', 'n': 0, 'at': 0}, 5, 1),
                                   ('asked 10 days ago', {'days': 9, 'd': 'x', 'n': 1, 'at': R.NOW - 10 * 24 * R.H}, 100, 0), ('asked 3 times', {'days': 99, 'd': 'x', 'n': 3, 'at': 0}, 100, 0)]:
        g = native(b, save([pet('cat', 'Boncuk', happy=happy)], level=3, rev=rev)); g.start(); games(g); g.tap('[data-game=kick]'); g.w(200); g.canvas_tap('kick', 80, 60); g.w(2500); g.tap('#mKick [data-close]'); g.w(200)
        n = g.ev("()=>window.__rev"); ok(n == want, 'rating window, %s: %d (want %d)' % (name, n, want)); g.ctx.close()


def t_invite(b):
    g = Game(b, save([pet('cat', 'Boncuk')], level=2, test={})); g.start(); L = g.all_lines(6); ok(any('sen bir dost olsaydın' in x for x in L), 'Flix asks once: %s' % L[-1:])
    g.page.screenshot(path=str(OUT / 'flix-soruyor.png')); g.page.reload(); g.w(300); g.start(); L = g.all_lines(3); ok(not any('sen bir dost olsaydın' in x for x in L), 'and never again'); g.close('invite')


if __name__ == '__main__':
    with sync_playwright() as p:
        b = p.chromium.launch(channel='chrome')
        for t in [t_lang, t_flow, t_mash, t_langs, t_iap, t_share, t_review, t_invite]:
            try: t(b)
            except Exception as e: import traceback; ok(False, '%s crashed: %s' % (t.__name__, traceback.format_exc()[-500:]))
        b.close()
    bad = [m for c, m in R.RESULTS if not c]; print('\n%d checks, %d failed' % (len(R.RESULTS), len(bad)), *bad, sep='\n'); sys.exit(1 if bad else 0)
