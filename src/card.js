// ---------- card for a friend (1.4.0): 1080x1350, drawn in the theme and costume the player is using, from the run that just ended.
// Endless: the score. A level: how far up its tower the hero really got; the finish flag stands at 100 %. Nothing is given for sharing.
const pctUp=()=>LV.alt?Math.max(0,Math.min(99,Math.floor(alt/LV.alt*100))):0;
const canCard=()=>state==='over'&&(mode==='endless'?score()>=100:mode==='level'&&(lastWon||pctUp()>=30));
function drawCard(){
  const W=1080,H=1350,u=W/GW,c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d'),C=TH.C,ink='#0b2a5c',paper='#f7f0dd',pix=!!TH.pix,P=!!(TH.font==='PS');
  const fam=(P?'PS':TH.font==='Cinzel'?'Cinzel':'Lucky')+",'PingFang SC','Noto Sans SC','Noto Sans CJK SC',sans-serif",ui="Baloo,'PingFang SC','Noto Sans SC','Noto Sans CJK SC',sans-serif";
  const mono=TH.id==='onebit'||TH.id==='gameboy',col=mono?paper:'#ffc20e',edge=TH.id==='gameboy'?'#0f380f':TH.id==='onebit'?'#141018':ink,red=mono?edge:'#e22511';
  const fit=(t0,f,size,max,wt)=>{do{x.font=(wt||(save.lang==='zh'?'900':''))+' '+size+'px '+f;size-=2;}while(x.measureText(t0).width>max&&size>16);return size+2;};
  const put=(t0,px,py,size,max,cl,al)=>{const s=fit(t0,fam,P?size*.72:size,max);x.textAlign=al||'left';x.lineJoin='round';x.lineWidth=s*.24;x.strokeStyle=edge;x.strokeText(t0,px,py+s*.05);x.strokeText(t0,px,py);x.fillStyle=cl;x.fillText(t0,px,py);return s;};
  const box=(bx,by,w,h,r)=>{x.beginPath();x.moveTo(bx+r,by);x.arcTo(bx+w,by,bx+w,by+h,r);x.arcTo(bx+w,by+h,bx,by+h,r);x.arcTo(bx,by+h,bx,by,r);x.arcTo(bx,by,bx+w,by,r);x.closePath();};
  const spr=(s,px,py,sc,o)=>{x.save();x.translate(px,py);if(o&&o.a!=null)x.globalAlpha=o.a;if(o&&o.rot)x.rotate(o.rot);if(o&&o.flip)x.scale(-1,1);x.drawImage(s.c,-s.ox*sc,-s.oy*sc,s.w*sc,s.h*sc);x.restore();};
  x.imageSmoothingEnabled=!pix;if(!pix)x.imageSmoothingQuality='high';
  // the level's own sky and skyline
  const sh=TH.sky.height*W/TH.sky.width;x.drawImage(TH.sky,0,Math.min(0,H-230-sh)*.6,W,sh);if(sh<H)x.drawImage(TH.sky,0,0,W,H);
  if(TH.city)x.drawImage(TH.city,0,1130-TH.cityH*u,W,TH.cityH*u);
  // the tower: platforms up to the hero are solid, the way still to go is faint
  const end=mode==='endless',top=end?-120:330,bot=1010,p=end?1:lastWon?1:pctUp()/100,hy=end?500:lastWon?top:Math.max(top+300,bot-(bot-top)*p), /* kept clear of the flag */X=i=>[838,700,900,760,930,730][i%6],step=end?170:136;
  const st=[];for(let y=bot,i=0;y>=(end?-60:top+70);y-=step,i++)st.push([X(i),y]);
  const below=st.filter(q=>q[1]>hy+60),hx=lastWon&&!end?800:below.length?(below[below.length-1][0]+820)/2:820,trail=below.concat([[hx,hy+40]]);
  x.setLineDash([4,24]);x.lineCap='round';x.lineWidth=11;x.strokeStyle=mono?edge:'rgba(255,255,255,.9)';x.beginPath();trail.forEach((q,i)=>{if(!i)return x.moveTo(q[0],q[1]-24);const a=trail[i-1];x.quadraticCurveTo((a[0]+q[0])/2,Math.min(a[1],q[1])-110,q[0],q[1]-24);});x.stroke();x.setLineDash([]);
  if(!end){const g=TH.getPlat('move',96);spr(g,662,top+64,u*1.02);spr(TH.spr.goal,905,top+62,u*.95,{a:1});}
  st.forEach((q,i)=>spr(TH.getPlat(i%4===3?'ice':'n',72),q[0]-36*u*.9,q[1],u*.9,{a:q[1]>hy+60?1:.5}));
  if(end||hy>top+380){const e=TH.spr.bat;spr(e,985,Math.max(260,hy-190),u*.7,{a:.95});}
  const big=Object.assign(Object.create(TH),{k:pix?TH.k:4,hero:{}});spr(heroSprite(big,save.skin,'up'),hx,hy-(lastWon&&!end?50:30),u*1.3);
  // what happened
  const li=Math.max(0,LANGS.indexOf(save.lang)),up=s=>s.toLocaleUpperCase(save.lang),kick=end?up(t('endless')):up(t('level'))+' '+LV.n+' · '+up(lvName(LV.n));
  x.save();x.translate(56,64);x.rotate(-.025);const ks=fit(kick,ui,46,lastWon&&!end?590:800,'800'),kw=x.measureText(kick).width+56;x.fillStyle=red;box(0,0,kw,84,20);x.fill();x.lineWidth=8;x.strokeStyle=edge;x.stroke();x.fillStyle=paper;x.textAlign='left';x.fillText(kick,28,42+ks*.34);x.restore();
  const sc=score();let y=372;
  if(end){put(String(sc),52,y,250,560,col);put(up(t('score')),58,y+92,80,480,'#fff');if(sc>0&&sc>=save.bestEndless)put(t('newBest'),58,y+178,64,480,mono?paper:'#ff8a5a');}
  else if(lastWon){put(t('cardTop'),52,y-16,170,600,col);put(up(t('score'))+' '+sc,58,y+78,76,480,'#fff');}
  else{put(pctUp()+'%',52,y,270,560,col);put(t('cardUp'),58,y+92,80,500,'#fff');}
  // the hero dares the friend
  const dare=t(end?'dareEnd':lastWon?'dareWin':'dareLose'),lines=[];x.font='800 50px '+ui;{let cur='';const words=save.lang==='zh'?dare.split(''):dare.split(' '),j=save.lang==='zh'?'':' ';for(const w of words){const n=cur?cur+j+w:w;if(x.measureText(n).width>430&&cur){lines.push(cur);cur=w;}else cur=n;}lines.push(cur);}
  const bw=Math.max(...lines.map(l=>x.measureText(l).width))+72,bh=lines.length*60+50,bx=56,by=lastWon&&!end?640:Math.min(860,Math.max(660,hy-30)),ty=by+bh/2;x.fillStyle=paper;x.strokeStyle=edge;x.lineWidth=9;x.lineJoin='round';box(bx,by,bw,bh,34);x.stroke();
  x.beginPath();x.moveTo(bx+bw-6,ty-24);x.lineTo(bx+bw+46,ty+(hy<by?-34:6));x.lineTo(bx+bw-6,ty+24);x.stroke();x.fill();box(bx,by,bw,bh,34);x.fill();x.fillStyle=ink;x.textAlign='left';lines.forEach((l,i)=>x.fillText(l,bx+36,by+72+i*60));
  if(TH.over)x.drawImage(TH.over,0,0,W,H);
  // paper strip: name of the game and where it is
  x.fillStyle=edge;x.fillRect(0,1118,W,12);x.fillStyle=paper;x.fillRect(0,1130,W,220);
  const L=$('#menuLogo');let lx=56;x.imageSmoothingEnabled=true;if(L&&L.naturalWidth){const lh=150,lw=lh*L.naturalWidth/L.naturalHeight;x.drawImage(L,lx,1164,lw,lh);lx+=lw+28;}
  x.textAlign='left';x.font="86px Lucky,sans-serif";x.lineJoin='round';x.lineWidth=16;x.strokeStyle=ink;x.strokeText('JUMP',lx,1238);x.fillStyle='#ffc20e';x.fillText('JUMP',lx,1238);
  x.fillStyle=ink;fit(t('cardStores'),ui,38,W-56-lx,'800');x.fillText(t('cardStores'),lx,1300);
  if(window.FlixGun)FlixGun.seal(x,966,1238,88);
  return c;
}
function shareB(){const b=$('#shareB');b.hidden=!canCard();b.disabled=false;b.querySelector('span').textContent=t('dare');}
async function shareCard(){
  if(leaving||!canCard())return;leaving=true;const b=$('#shareB');b.disabled=true;b.querySelector('span').textContent=t('cardWait'); // leaving: no other button (and no ad) while the share sheet is open
  try{
    await new Promise(r=>setTimeout(r,30));
    const end=mode==='endless',tx=t(end?'txEnd':lastWon?'txWin':'txLose',{s:score(),p:pctUp(),n:LV.n,l:end?'':lvName(LV.n)});
    const r=window.FlixShare?await FlixShare.send(drawCard(),{game:'jump',title:'Flix Jump',text:tx}):'failed';
    if(r==='failed')note(t('cardFail'));else if(r==='saved')note(t('cardSaved'));
  }catch(e){console.warn('card',e);note(t('cardFail'));}
  leaving=false;shareB();
}
$('#shareB').onclick=shareCard;
