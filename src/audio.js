// ---- Flix Jump: a slip jig, three hops to the bar (nine-eight, 3+3+3). Steel pans climb, a jaw harp is the spring, bongos are the feet; the bosses bring their own bones ----
const JUMP_KIT = (() => {
  const ins = ({make, norm, modal, sin, exp, TAU, SR, rnd, lp, reson, osc, table, sawH, drop, burst, add}) => ({
    pan: [(f) => norm(make(1.1, (t) => { let s = sin(TAU * f * t + .5 * exp(-t * 22) * sin(TAU * f * 2 * t)); s += .55 * sin(TAU * f * 2.004 * t) * exp(-t * 2) * (1 - exp(-t * 60)) + .22 * sin(TAU * f * 3.01 * t) * exp(-t * 5) + .12 * sin(TAU * f * 4.17 * t) * exp(-t * 14); return s * exp(-t * 4.6) * Math.min(1, t * 450); })), [58, 66, 74, 82]],
    jaw: [(f) => { const o = osc(table(sawH(30))), r = reson(), q = reson(); return norm(make(.62, (t) => { const u = t / .62, w = 520 + 1700 * Math.pow(sin(Math.PI * Math.min(1, u * 1.25)), 2), x = o(f); return (r(x, w, 9) + .35 * q(x, w * 2.1, 10) + .25 * x * exp(-t * 25)) * Math.min(1, t * 300) * exp(-t * 4.4); })); }, [41, 48]],
    rub: [(f) => { let p = 0; const l = lp(.3); return norm(make(.42, (t) => { p += f * (1 + .09 * exp(-t * 26) + .012 * sin(TAU * 13 * t) * exp(-t * 6)) / SR; return l(sin(TAU * p) + .4 * sin(TAU * 2 * p) * exp(-t * 9) + .2 * sin(TAU * 3 * p) * exp(-t * 18)) * exp(-t * 7) * Math.min(1, t * 260); })); }, [36, 44, 52]],
    bong: [() => add(SR * .2, [drop(.18, 420, 345, 50, 22, .25), 1], [burst(.03, 2100, 1.5, 110), .3])], bong2: [() => add(SR * .26, [drop(.24, 300, 232, 44, 16, .25), 1], [burst(.03, 1500, 1.5, 110), .3])],
    cork: [() => drop(.07, 380, 900, 55, 34, .12)], husk: [() => { let l = 0; return norm(make(.08, (t) => { const x = rnd() * (rnd() > .2 ? 1 : .2), y = x - l * .6; l = x; return y * Math.pow(sin(Math.PI * t / .08), 2); })); }],
    tin: [(f) => { const r = reson(); let p = 0; return norm(make(.55, (t) => { p += f * (1 + .12 * (t < .028 ? 1 : 0) + .007 * sin(TAU * 6.3 * t) * Math.min(1, t * 5)) / SR; return (sin(TAU * p) + .2 * sin(TAU * 2 * p) + .09 * sin(TAU * 4 * p) + .16 * r(rnd(), f * 1.5, 5)) * Math.min(1, t * 90) * Math.pow(1 - t / .55, .6); })); }, [70, 78, 86]],
    bone: [(f) => modal(f, .4, [[1, 1, 17], [2.92, .6, 30], [5.8, .3, 52], [9.4, .12, 80]], .7), [56, 66, 76, 86]],
    tusk: [(f) => { const o = osc(table(sawH(18))), o2 = osc(table(sawH(18))); let a = 0, b = 0; return norm(make(1, (t) => { const c = .03 + .17 * Math.min(1, t * 9) * exp(-t * 3); a += (o(f * (1 - .05 * exp(-t * 18))) + .8 * o2(f * 1.009) - a) * c; b += (a - b) * c; return Math.tanh(2.2 * b) * Math.min(1, t * 34) * Math.pow(1 - t, .8); })); }, [36, 43]],
  });
  const N = '', acc = 'x.....', feet = (v) => [{i: 'bong', v: .24 * v, pan: -.3, p: ['x...o.x...o.x.o.o.', 'x...o.x.o.o.x...o.']}, {i: 'bong2', v: .28 * v, pan: -.1, p: ['..o.....o.....o.x.', '..o.....o...x...x.']}, {i: 'husk', v: .14 * v, pan: .35, p: ['x.oox.x.oox.x.oox.']}];
  return {ins, sig: [0, 4, 7, 12, 14, 19], sigT: [0, 1, 2, 3, 3.6, 4.2], home: 'menu', songs: {
    // menu: the FLIX hops on the spot, a pan hums to itself
    menu: {g: 1.5, bpm: 132, root: 65, scale: 'mix', beat: 18, acc, bars: 8, ch: [0, 0, 6, 6, 3, 3, 0, 0], t: [...feet(.7), {i: 'rub', v: .36, c: 1, o: -24, p: ['0.........4.0.....', '0.........2.4.....']}, {i: 'pan', v: .11, c: 1, k: [2, 4], pan: .25, rv: .3, o: -12, p: ['....x.....x.....x.']},
      {i: 'pan', i2: 'tin', v: .2, rv: .45, p: ['4...2.0.....2...4.', '7.....4...........', '6...4.1.....4...6.', '8.....6...........', '7...5.3.....5...7.', 'a.....9...7.......', '7...4.2...1.0.....', '0.................']}]},
    // climb: every phrase starts a step above the last one; the tin whistle joins once the climb is well under way
    climb: {g: 1.75, bpm: 158, root: 65, scale: 'mix', beat: 18, acc, push: .1, bars: 8, ch: [0, 0, 3, 3, 6, 6, 4, 0], t: [...feet(1), {i: 'jaw', v: .15, p: ['0...........0.....', '0.....0...........']}, {i: 'rub', v: .4, c: 1, o: -24, p: ['0.....4...0.4.....', '0.....4...2.1.....']},
      {i: 'pan', v: .13, c: 1, pan: .3, rv: .2, p: ['0.2.4.2.4.7.4.2.4.', '0.2.4.7.4.2.4.2.0.']}, {i: 'pan', v: .23, rv: .3, o: 12, pan: -.15, p: ['0...1.2...4.2.....', '4...2.0...........', '3...4.5...7.5.....', '7...5.3...........', '6...7.8...a.8.....', 'a...8.6...........', '8.7.6.4...1.......', '0.....4.....7.....']},
      {i: 'tin', v: .13, rv: .4, l: .5, o: 12, pan: .2, p: [N, '......7.8.9.7.....', N, '......a.9.8.7.....', N, '......b.a.8.6.....', '4.....6.....8.....', '7.................']}]},
    // endless: above the clouds, a third higher and lighter: pans in echo, no jaw harp, long tin notes
    endless: {g: 1.75, bpm: 146, root: 68, scale: 'lyd', beat: 18, acc, push: .16, bars: 8, ch: [0, 1, 0, 1, 5, 4, 1, 0], t: [{i: 'husk', v: .14, pan: .35, p: ['x.o.o.x.o.o.x.o.o.']}, {i: 'bong', v: .2, pan: -.3, l: .25, p: ['x.....x...o.....o.', '......x...o.x.....']}, {i: 'rub', v: .38, c: 1, o: -36, p: ['0...........4.....', '0.....4.....7.....']},
      {i: 'pan', v: .2, c: 1, rv: .5, pan: -.3, p: ['0.....4.....8.....', '0.....4.....9.....']}, {i: 'pan', v: .12, c: 1, rv: .5, pan: .35, p: ['..0.....4.....8...', '..0.....4.....9...']}, {i: 'tin', v: .15, rv: .6, p: ['b.........9...8...', '8.................', '9.........8...7...', '6.................', 'c.........b...9...', 'b.....9.....8.....', '8...6...4.........', '7.................']}]},
    // boss: the same three hops on bones, a tusk horn answers from below
    boss: {g: 1.05, bpm: 172, root: 53, scale: 'har', beat: 18, acc, push: .08, bars: 8, ch: [0, 0, 5, 4, 0, 0, 1, 4], t: [...feet(1.25), {i: 'tusk', v: .3, c: 1, o: -12, p: ['0.....0.....0.....', '0...........1.....']}, {i: 'jaw', v: .2, p: ['0...........0...0.']}, {i: 'bone', v: .2, c: 1, pan: .3, o: 12, p: ['0.4.7.0.4.7.0.4.7.', '7.4.0.7.4.0.4.2.1.']},
      {i: 'bone', v: .3, rv: .2, o: 24, p: ['4...4.4...2.0.....', '1...0.6...........', '5...5.5...4.2.....', '4.................', '7...7.7...6.4.....', '8...7.4...........', '5.4.3.1...3.......', '4.....6.....4.....']}]},
  }};
})();
// The game calls Sfx.xxx(); every effect is played by the instruments above, in tune with the music.
window.Sfx = (() => {
  const SES = FlixSes(Object.assign({musicVol: .5, busy: () => typeof state !== 'undefined' && state === 'play', fx: ['cork', 'bong', 'bong2', 'pan', 'tin', 'bone', 'jaw', 'coin', 'boing', 'thud', 'swish', 'air', 'crack', 'glass', 'crowd']}, JUMP_KIT));
  if (window.FlixAds) SES.wrapAds(window.FlixAds);
  for (const ev of ['pointerdown', 'pointerup', 'touchend', 'click', 'keydown']) document.addEventListener(ev, () => { if (SES.stats().state !== 'running') SES.unlock(); }, {capture: true, passive: true});
  const h = SES.hit, d = SES.deg, run = (i, list, gap, v, o) => list.forEach((n, k) => h(i, d(n, o === undefined ? 1 : o), {v, t: k * gap, rv: .25}));
  return {
    ses: SES, init() { SES.unlock(); }, setMuted(m) { SES.setSound(!m); }, setMusic(on) { SES.setMusic(on); }, song(n) { SES.play(n); }, level(x) { SES.level(x); },
    jump() { h('bong', 60, {v: .2, rate: 1.1, j: .12}); h('cork', 60, {v: .2, j: .16}); },
    spring() { h('boing', 60, {v: .4}); h('jaw', 48, {v: .34, bend: 1.9}); run('pan', [0, 2, 4], .06, .2); },
    coin(n) { h('pan', d((n || 0) % 8, 1), {v: .2, len: .18}); h('coin', 60, {v: .07}); },
    shoot() { h('cork', 60, {v: .26, rate: 1.5, j: .1}); h('swish', 60, {v: .12, rate: 1.7}); },
    click() { h('cork', 60, {v: .3}); }, deny() { h('bong2', 60, {v: .34, rate: .8}); h('bong2', 60, {v: .34, rate: .68, t: .11}); },
    crumble() { h('crack', 60, {v: .34, rate: 1.1, j: .1}); }, cloud() { h('air', 60, {v: .34, rate: 1.2, j: .1}); },
    stomp() { h('thud', 60, {v: .42}); h('bone', d(2, 2), {v: .36, j: .04}); h('bone', d(0, 2), {v: .3, t: .06}); },
    power() { h('swish', 60, {v: .3, rate: .8}); run('pan', [0, 1, 2, 3, 4], .05, .24); }, shield() { h('glass', d(2, 1), {v: .26, rv: .4}); h('glass', d(4, 1), {v: .2, t: .05, rv: .4}); },
    hit() { SES.duck(.8, .25); h('thud', 60, {v: .6}); h('jaw', 48, {v: .5, bend: .4}); run('bone', [4, 3, 1, 0], .07, .28); }, fall() { SES.duck(1, .25); h('tin', 78, {v: .3, bend: .3, rate: .6}); h('thud', 60, {v: .5, t: .95}); },
    over() { SES.level(0); SES.sig('pan', {v: .24, flip: 1, gap: .12}); }, best() { SES.duck(1, .35); SES.sig('pan', {v: .34}); SES.sig('tin', {v: .16, t: .02}); h('crowd', 60, {v: .22, t: .2}); },
    zone() { h('swish', 60, {v: .26, rate: .7}); run('tin', [0, 2, 4], .1, .2, 2); }, unlock() { run('pan', [2, 4, 6, 8], .07, .26); h('coin', 60, {v: .14, t: .28}); }, boss() { SES.play('boss'); h('thud', 60, {v: .6}); h('tusk', 41, {v: .5}); },
  };
})();
