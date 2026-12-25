(()=>{
const $=i=>document.getElementById(i),q=new URLSearchParams(location.search).get('da')||'diretto';
// Su abrarobotics.com la pagina e' statica: luci e conteggi stanno sul servizio.
const EN=document.documentElement.lang==='en',R=EN?'../':'',L=(i,e)=>EN?e:i;
const ERR={'Troppe luci in pochi minuti. Riprova tra poco.':'Too many lights in a few minutes. Try again shortly.','Nella dedica non si possono mettere link.':'Messages cannot contain links.','Riprova.':'Please try again.','Qualcosa non ha funzionato. Riprova.':'Something went wrong. Please try again.'};
const testo=l=>EN&&l.en||l.dedica;
// luci senza dedica: un «Buon Natale» in una lingua diversa, a rotazione
const NATALE=['Buon Natale','Merry Christmas','Joyeux Noël','Frohe Weihnachten','Feliz Navidad','God jul','Feliz Natal','Vrolijk kerstfeest','メリークリスマス','Wesołych Świąt','Glædelig jul','Καλά Χριστούγεννα','Hyvää joulua','圣诞快乐','Crăciun fericit','Boldog karácsonyt','메리 크리스마스','Veselé Vánoce'];
const augurio=l=>NATALE[(l.i||0)%NATALE.length];
const API=/(^|\.)abrarobotics\.com$/.test(location.hostname)?'https://brain.gpitton.com/auguri-2026/':R;
const ev=e=>fetch(API+'api/evento',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({e,da:q}),keepalive:true}).catch(()=>{});
const una={};const ev1=e=>{if(!una[e]){una[e]=1;ev(e)}};ev1('visita');if(EN)ev1('visita_en');{const a=$('lingua');if(q!=='diretto')a.href+='?da='+encodeURIComponent(q)}
const calmo=matchMedia('(prefers-reduced-motion:reduce)').matches;
const v=$('v');$('via').onclick=()=>{$('via').hidden=true;v.controls=true;v.play().catch(()=>{});v.focus()};
v.onplay=()=>ev1('video_avviato');
// se la rete rallenta si vede un avviso; se resta fermo si ricarica dallo stesso punto (al massimo 4 volte)
{let fermo=0,ultimo=-1,giri=0;setInterval(()=>{const attivo=!v.paused&&!v.ended||v.error;if(!attivo||(v.currentTime!==ultimo&&!v.error)){fermo=0;ultimo=v.currentTime;$('attesa').hidden=true;return}fermo++;if($('via').hidden&&fermo>1)$('attesa').hidden=false;
 if((fermo>=8||v.error)&&giri<4){giri++;fermo=0;const t=v.currentTime;v.load();v.addEventListener('loadedmetadata',()=>{v.currentTime=t;v.play().catch(()=>{$('attesa').hidden=true})},{once:true})}},1000)}
v.ontimeupdate=()=>{if(v.currentTime>v.duration/2)ev1('video_meta')};v.onended=()=>{ev1('video_finito');if(mio()==null){v.controls=false;$('poi2').hidden=false;try{document.fullscreenElement?document.exitFullscreen():v.webkitDisplayingFullscreen&&v.webkitExitFullscreen()}catch{}
 // finito il video si va da soli al modulo, se la persona e' ancora li' e non sta gia' scorrendo
 const y=scrollY;setTimeout(()=>{const r=v.getBoundingClientRect();if(mio()==null&&v.ended&&Math.abs(scrollY-y)<60&&r.bottom>0&&r.top<innerHeight)alModulo()},1400)}};v.addEventListener('playing',()=>{$('poi2').hidden=true;v.controls=true});
const c=$('c'),x=c.getContext('2d'),sez=$('albero'),fr=n=>n-Math.floor(n),GA=2.399963,COL=['255,150,70','255,226,170','255,62,44'];
const alone=COL.map(k=>{const s=document.createElement('canvas');s.width=s.height=128;const g=s.getContext('2d'),r=g.createRadialGradient(64,64,0,64,64,64);r.addColorStop(0,'rgba(255,255,255,1)');r.addColorStop(.07,'rgba(255,250,240,1)');r.addColorStop(.13,`rgba(${k},.95)`);r.addColorStop(.32,`rgba(${k},.26)`);r.addColorStop(1,`rgba(${k},0)`);g.fillStyle=r;g.fillRect(0,0,128,128);return s});
const macchia=document.createElement('canvas');macchia.width=macchia.height=128;{const g=macchia.getContext('2d'),r=g.createRadialGradient(64,64,0,64,64,64);r.addColorStop(0,'rgba(255,255,255,.95)');r.addColorStop(.4,'rgba(255,255,255,.5)');r.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=r;g.fillRect(0,0,128,128)}
const img=s=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=no;i.src=s});
let G,F,P={},SP,AC,DR,W,H,D,B={},luci=[],scelta=null,volo=null,fin=null,num=[],fuochi=[],neve=[],vis=false,auto=true,ult=0,cam=-3,pan=0,panV=0,sporca=true;
const maschera=document.createElement('canvas'),lume=document.createElement('canvas');
async function formato(){const n=innerWidth<=820?'alto':'largo';if(F===n)return;F=n;P[n]??=Promise.all([img(R+n+'_spento.jpg'),img(R+n+'_acceso.jpg')]);const r=await P[n];if(F!==n)return;[SP,AC]=r;maschera.width=lume.width=SP.width/2;maschera.height=lume.height=SP.height/2;sporca=true;misura()}
function misura(){const r=c.getBoundingClientRect();W=r.width;H=r.height;D=Math.min(2,devicePixelRatio||1);c.width=W*D;c.height=H*D;if(!SP)return;
 // il fondale copre tutta la sezione; in largo resta ancorato a destra, dove c'e' l'albero
 const k=Math.max(W/SP.width,H/SP.height)*1.025,w=SP.width*k,h=SP.height*k;B={w,h,x:F==='largo'?(W-w)*.7:(W-w)/2,y:(H-h)*.42};
 const s=F==='alto'?70:170;neve=Array.from({length:s},()=>{const z=Math.random();return{x:Math.random()*W,y:Math.random()*H,z,r:.6+z*z*2.6,v:.25+z*1.1}});cifre()}
const NP=1500;function cifre(){const o=document.createElement('canvas');o.width=700;o.height=200;const g=o.getContext('2d');g.font='150px Michroma, sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText('2027',350,100,680);const a=g.getImageData(0,0,700,200).data,l=[];for(let y=0;y<200;y+=4)for(let z=0;z<700;z+=4)if(a[(y*700+z)*4+3]>128)l.push([z,y]);
 const w=Math.min(W*.88,1050),k=w/700;num=Array.from({length:NP},(_,i)=>{const p=l[Math.floor(fr(i*.618034)*l.length)]||[350,100];return[W/2+(p[0]-350)*k+(fr(i*.37)-.5)*3,H*.36+(p[1]-100)*k+(fr(i*.73)-.5)*3]})}
// sagoma dell'albero: u da -1 a 1 (sinistra-destra), v da 0 (stella) a 1 (rami bassi), uguale nei due formati
const LAR=[.03,.12,.26,.42,.56,.71,.87,.94,1],mezza=v=>{const k=Math.max(0,Math.min(7.999,v*8)),i=Math.floor(k);return(LAR[i]+(LAR[i+1]-LAR[i])*(k-i))*(F==='largo'?.147:.295)};
const base=()=>G[F].fondo??=Math.max(...G[F].luci.map(p=>p[1]));
const aPosto=(u,v)=>{const s=G[F].stella;return[s[0]+u*mezza(v),s[1]+v*(base()-s[1])]};
const daSchermo=(X,Y)=>{const s=G[F].stella,v=((Y-B.y)/B.h-s[1])/(base()-s[1]);return[((X-B.x-pan)/B.w-s[0])/mezza(v),v]};
const dentro=(X,Y,m=1)=>{const[u,v]=daSchermo(X,Y);return v>=.02&&v<=1&&Math.abs(u)<=m};
const posto=L=>{if(L.p)return aPosto(L.p[0],L.p[1]);const i=L.i,l=G[F].luci,p=l[i%l.length],g=Math.floor(i/l.length);return g?[p[0]+.004*Math.cos(g*2.4),p[1]+.006*Math.sin(g*2.4)]:p};
const schermo=p=>[B.x+pan+p[0]*B.w,B.y+p[1]*B.h];
const ease=t=>t<0?0:t>1?1:t*t*(3-2*t);
// ogni luce scopre attorno a se' la versione illuminata dello stesso fondale
function illumina(t){const m=maschera.getContext('2d'),w=maschera.width,h=maschera.height;m.globalCompositeOperation='source-over';m.clearRect(0,0,w,h);let vivi=false;const acc=luci.filter(l=>!l.arrivo||t>=l.arrivo).length;
 m.globalAlpha=Math.min(.85,.3+acc/220);m.fillStyle='#fff';m.fillRect(0,0,w,h);
 for(const l of luci){let f=1,e=1;if(l.arrivo){const u=t-l.arrivo;if(u<0)continue;f=ease(u/.5);e=1+2.6*Math.exp(-u*1.6);if(u<4)vivi=true}const p=posto(l),r=h*.088*e;m.globalAlpha=.62*f;m.drawImage(macchia,p[0]*w-r,p[1]*h-r,2*r,2*r)}
 const g=lume.getContext('2d');g.globalCompositeOperation='source-over';g.globalAlpha=1;g.clearRect(0,0,w,h);g.drawImage(maschera,0,0);g.globalCompositeOperation='source-in';g.drawImage(AC,0,0,w,h);sporca=vivi}
function drone(X,Y,k,t,carico,col,ang=0){const w=150*k,h=w*300/640;x.save();x.translate(X,Y+Math.sin(t*2.4)*3);x.rotate(Math.sin(t*1.9)*.045);if(carico){x.save();x.rotate(ang);x.strokeStyle='rgba(244,242,238,.75)';x.lineWidth=1.2;x.beginPath();x.moveTo(0,h*.12);x.lineTo(0,h*.62);x.stroke()}if(carico){x.globalCompositeOperation='lighter';const r=46*k;x.drawImage(alone[col],-r,h*.62-r,2*r,2*r);x.restore()}x.drawImage(DR,-w/2,-h/2,w,h);x.restore()}
// --- drone guidato a mano
let guida=null,via=null,tPrec=0,scossa=-9,fiocchi=[],provato=false;
const dita=matchMedia('(pointer:coarse)').matches;
const aiuto=s=>$('aiuto').textContent=s;
const suggerisci=()=>aiuto(provato||guida||volo||!luci.length?'':L('Tocca le luci: suonano e si leggono','Touch the lights: they play and they talk'));
const COME=dita?L('Trascina il drone sopra i rami e lascia','Drag the drone over the branches and let go'):L('Porta il drone sopra i rami e clicca per sganciare','Move the drone over the branches and click to drop');
const fili=k=>150*k*300/640*.62;
function parti(l){guida={l,x:-90,y:H*.3,vx:0,tx:W*(F==='alto'?.24:.45),ty:H*.24,ang:0,va:0,carico:true,mosso:ora()+1};mostra(null);sez.classList.add('guida');$('f').hidden=true;$('gu').hidden=false;$('tit').textContent=L("Portala sull'albero",'Take it to the tree');$('sotto').textContent=L('Guida tu il drone e sganciala dove vuoi. Se non tocchi niente, ci pensa lui.','Fly the drone and drop it wherever you like. If you do nothing, it flies itself.');aiuto(COME);c.tabIndex=0;c.focus({preventScroll:true});ev1('drone_guidato');vai()}
function autopilota(){const g=guida;if(!g||g.posa)return;g.solo=true;const p=schermo(aPosto((Math.random()-.5)*.9,.3+Math.random()*.4));g.tx=p[0];g.ty=p[1]-fili((F==='alto'?.8:Math.max(.75,W/1500))*1.12)-H*.07;aiuto(L('Ci pensa il drone','The drone takes it from here'))}
function finita(){guida=null;sez.classList.remove('guida');$('gu').hidden=true;c.tabIndex=-1;aiuto('')}
function scoppio(X,Y,n,k){for(let i=0;i<n;i++){const a=i*GA,z=(.3+Math.sqrt(fr(i*.7548+.13)))*H*.0062;fuochi.push({X,Y,a:Math.cos(a)*z,b:Math.sin(a)*z-1.5,n:1,k:k??i%3})}}
function sbuffo(X,Y,n){for(let i=0;i<n;i++)fiocchi.push({x:X+(Math.random()-.5)*70,y:Y+(Math.random()-.5)*34,a:(Math.random()-.5)*50,b:Math.random()*30-20,r:1+Math.random()*2.6,n:1});if(fiocchi.length>500)fiocchi.splice(0,fiocchi.length-500)}
async function atterra(X,Y){const g=guida,[u,v]=daSchermo(X,Y);g.cade=null;g.posa=[Math.max(-1,Math.min(1,u)),Math.max(0,Math.min(1,v))];
 try{const i=await invia(g.l,g.posa);const l={i:i.i,c:i.c,dedica:g.l.dedica,p:g.posa,arrivo:ora()};while(luci.length<i.i)luci.push({i:luci.length,c:0});luci.push(l);sporca=true;via={t:ora(),x:g.x,y:g.y};finita();sbuffo(X,Y,30);suono();consegnata(l)}
 catch(z){finita();errore(z)}}
function pilota(t,dt,kk){const g=guida,k=kk*1.12,f=fili(k),px=g.x;
 if(!g.solo&&!g.giu&&g.carico&&!g.lascia&&t-g.mosso>5)autopilota();
 if(g.solo&&g.carico&&!g.lascia&&Math.hypot(g.tx-g.x,g.ty-g.y)<14)g.lascia=t;
 g.x+=(g.tx-g.x)*(1-Math.exp(-dt*6));g.y+=(g.ty-g.y)*(1-Math.exp(-dt*6));const vx=(g.x-px)/Math.max(dt,.001);
 g.va+=(-g.ang*38-(vx-g.vx)*.0022/Math.max(dt,.008)*.35-g.va*2.6)*dt;g.ang=Math.max(-1,Math.min(1,g.ang+g.va*dt));g.vx=vx;
 if(g.lascia&&g.carico&&(t-g.lascia>.6||Math.hypot(g.tx-g.x,g.ty-g.y)<14)){g.carico=false;g.lascia=0;const X=g.x-Math.sin(g.ang)*f,Y=g.y+Math.cos(g.ang)*f;g.cade={x:X,y:Y,y0:Y,vx:Math.max(-260,Math.min(260,vx*.5)),vy:0};aiuto('')}
 drone(g.x,g.y,k,t,g.carico,g.l.c,g.ang);
 const o=g.cade;if(o){o.vy+=H*1.15*dt;o.x+=o.vx*dt;o.y+=o.vy*dt;luce(o.x,o.y,40*k,g.l.c);
  if(o.y-o.y0>H*.045&&dentro(o.x,o.y,.97))atterra(o.x,o.y);
  else if(o.y>B.y+B.h*(base()+.07)||o.x<-60||o.x>W+60){const X=Math.max(20,Math.min(W-20,o.x));g.cade=null;scoppio(X,o.y,90);sbuffo(X,o.y,40);botto();ev('consegna_fallita');g.torna=t+1.1;g.mosso=t+1.6;aiuto(L('Consegna da rivedere. Riprova.','That delivery needs work. Try again.'))}}
 if(g.torna&&t>g.torna){g.torna=0;g.carico=true;setTimeout(()=>{if(guida===g&&g.carico)aiuto(COME)},1600)}
 if(g.posa){const p=schermo(aPosto(...g.posa));luce(p[0],p[1],(30+6*Math.sin(t*9))*k,g.l.c)}}
function luce(X,Y,r,col){x.save();x.globalCompositeOperation='lighter';x.globalAlpha=1;x.drawImage(alone[col],X-r,Y-r,2*r,2*r);x.restore()}
const t0=performance.now(),ora=()=>(performance.now()-t0)/1000;
function giro(){if(!vis)return;requestAnimationFrame(giro);if(!SP||!DR)return;const t=ora();x.setTransform(D,0,0,D,0,0);x.globalAlpha=1;const dt=Math.min(.05,t-tPrec);tPrec=t;pan+=(panV-pan)*.06;const sc=calmo?0:Math.sin(t*26)*6*Math.exp(-(t-scossa)*3.2);
 if(sporca)illumina(t);x.drawImage(SP,B.x+pan,B.y,B.w,B.h);x.drawImage(lume,B.x+pan,B.y,B.w,B.h);
 let m=0;if(fin!=null){const u=t-fin;m=ease(u/1.5)*(1-ease((u-7.4)/1.6));if(u>7.2)sez.classList.remove('show');if(u>9){fin=null;cam=t-4}}
 if(m>0){x.globalAlpha=.62*m;x.fillStyle='#0c1015';x.fillRect(0,0,W,H);x.globalAlpha=1}
 x.globalCompositeOperation='lighter';const kk=F==='alto'?.8:Math.max(.75,W/1500);
 for(const l of luci){if(l.arrivo&&t<l.arrivo)continue;const p=schermo(posto(l));l.x=p[0]+sc*(1-posto(l)[1]);l.y=p[1];p[0]=l.x;let r=(21+3*Math.sin(t*1.7+l.i*2.1))*kk;if(l.arrivo)r*=1+4*Math.exp(-(t-l.arrivo)*1.8);if(l===scelta)r*=1.8;if(l.tocco)r*=1+1.5*Math.exp(-(t-l.tocco)*3);x.globalAlpha=(1-.8*m)*(.86+.14*Math.sin(t*2.3+l.i));x.drawImage(alone[l.c],p[0]-r,p[1]-r,2*r,2*r)}
 const s=schermo(G[F].stella),on=luci.length>=100;if(on){const r=(95+10*Math.sin(t*2))*kk;x.globalAlpha=1-m*.7;x.drawImage(alone[1],s[0]-r,s[1]-r,2*r,2*r)}
 // finale: le scintille lasciano i rami e scrivono 2027
 if(m>0&&luci.length){for(let i=0;i<NP;i++){const l=luci[i%luci.length],o=fr(i*.7548)*.55,k=ease(m*1.55-o),n=num[i];if(k<=0||l.x==null)continue;const a=(1-k)*k*4,X=l.x+(n[0]-l.x)*k+Math.sin(i*1.7+t*2)*26*a,Y=l.y+(n[1]-l.y)*k-70*a,r=(k>.98?4.6+1.4*Math.sin(t*5+i):6)*kk;x.globalAlpha=Math.min(1,k*2.2)*(.75+.25*Math.sin(t*4+i*3));x.drawImage(alone[i%7===0?2:i%3===0?0:1],X-r,Y-r,2*r,2*r)}}
 x.globalCompositeOperation='source-over';
 if(volo){const u=t-volo.t,l=volo.l,p=schermo(posto(l)),k=kk*1.12,T=calmo?.01:3.2,oy=150*k*300/640*.62;if(u<T){const e=ease(u/T),z=1.75-.75*e,Y0=p[1]-oy,X=(1-e)*(1-e)*-130+2*(1-e)*e*W*.34+e*e*p[0],Y=(1-e)*(1-e)*H*.5+2*(1-e)*e*H*-.02+e*e*Y0;drone(X,Y,k*z,t,true,l.c)}
  else{if(!volo.ok){volo.ok=1;l.arrivo=t;sporca=true;suono();consegnata(l)}const g=u-T;if(g<2.4&&!calmo)drone(p[0]+g*g*W*.13,p[1]-oy-g*g*H*.15,k,t,false,0);if(g>3.2){volo=null;finale()}}}
 if(guida)pilota(t,dt,kk);
 if(via){const g=t-via.t;if(g<2.4)drone(via.x+g*g*W*.13,via.y-g*g*H*.15,kk*1.12,t,false,0);if(g>3.2){via=null;finale()}}
 if(fin!=null&&!calmo){const u=t-fin;if(u>1.8&&u<6.6&&t-ult>.36){ult=t;const X=W*(.08+.84*Math.random()),Y=H*(.06+.5*Math.random()),k=Math.floor(Math.random()*3),q=.7+Math.random()*.6;for(let i=0;i<72;i++){const a=i*GA,z=(.35+Math.sqrt(fr(i*.7548+.13)))*H*.0062*q;fuochi.push({X,Y,a:Math.cos(a)*z,b:Math.sin(a)*z,n:1,k})}}}
 if(fuochi.length){x.globalCompositeOperation='lighter';for(const f of fuochi){const X=f.X,Y=f.Y;f.X+=f.a;f.Y+=f.b;f.a*=.965;f.b=f.b*.965+.035;f.n-=.0125;x.globalAlpha=Math.max(0,f.n);x.strokeStyle=`rgb(${COL[f.k]})`;x.lineWidth=1.8;x.beginPath();x.moveTo(X-f.a*3,Y-f.b*3);x.lineTo(f.X,f.Y);x.stroke()}fuochi=fuochi.filter(f=>f.n>0);x.globalCompositeOperation='source-over'}
 x.fillStyle='#F4F2EE';if(fiocchi.length){for(const f of fiocchi){f.b+=150*dt;f.a*=1-1.2*dt;f.x+=f.a*dt;f.y+=f.b*dt;f.n-=dt*.75;x.globalAlpha=Math.max(0,f.n)*.9;x.beginPath();x.arc(f.x,f.y,f.r,0,7);x.fill()}fiocchi=fiocchi.filter(f=>f.n>0)}
 for(const f of neve){if(!calmo){f.y+=f.v;f.x+=Math.sin(t*.7+f.z*20)*.35+.12;if(f.y>H+4){f.y=-4;f.x=Math.random()*W}if(f.x>W+4)f.x=-4}x.globalAlpha=.22+.4*f.z;x.beginPath();x.arc(f.x+pan*f.z*2,f.y,f.r,0,7);x.fill()}x.globalAlpha=1;
 if(!volo&&!guida&&!via&&fin==null){if(auto&&t-cam>5.5){cam=t;const l=luci.filter(l=>l!==scelta);if(l.length)mostra(l[Math.floor(Math.random()*l.length)])}
  if(scelta&&scelta.x!=null){const e=$('d'),w=e.offsetWidth,h=e.offsetHeight;let X=scelta.x+24,Y=scelta.y-h-14;if(X+w>W-12)X=scelta.x-w-24;e.style.transform=`translate(${Math.max(12,Math.min(W-w-12,X))}px,${Math.max(12,Math.min(H-h-12,Y))}px)`}}
}
function mostra(l){scelta=l;const e=$('d');if(l)e.textContent=testo(l)||(l.mia?L('La tua luce: ','Your light: '):'')+augurio(l);e.classList.toggle('si',!!l)}
const audio=()=>{try{au=au||new(window.AudioContext||window.webkitAudioContext)();au.resume()}catch{}};
// ogni luce e' una nota: piu' in alto sta, piu' e' acuta
const SCALA=[60,62,64,67,69,72,74,76,79,81,84,86,88];
function nota(l){const t=ora();if(l.tocco&&t-l.tocco<.35)return;l.tocco=t;if(!au||au.state!=='running')return;const s=G[F].stella[1],v=(posto(l)[1]-s)/(base()-s),m=SCALA[Math.max(0,Math.min(12,Math.round((1-v)*12)))];[1,2.76].forEach((r,i)=>{const o=au.createOscillator(),g=au.createGain(),q=au.currentTime;o.frequency.value=440*2**((m-69)/12)*r;g.gain.setValueAtTime(0,q);g.gain.linearRampToValueAtTime(i?.02:.09,q+.008);g.gain.exponentialRampToValueAtTime(.0001,q+1.3);o.connect(g).connect(au.destination);o.start(q);o.stop(q+1.4)})}
function botto(){if(!au)return;const q=au.currentTime,n=au.sampleRate*.7|0,b=au.createBuffer(1,n,au.sampleRate),d=b.getChannelData(0);for(let i=0;i<n;i++)d[i]=(Math.random()*2-1)*Math.exp(-i/n*7);const s=au.createBufferSource(),f=au.createBiquadFilter(),g=au.createGain();s.buffer=b;f.type='lowpass';f.frequency.value=420;g.gain.value=.5;s.connect(f).connect(g).connect(au.destination);s.start(q)}
let au;function suono(){if(!au)return;[[0,79],[.12,83],[.24,86],[.42,91]].forEach(([d,m])=>[1,2.76].forEach((r,i)=>{const o=au.createOscillator(),g=au.createGain(),t=au.currentTime+d;o.frequency.value=440*2**((m-69)/12)*r;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(i?.03:.12,t+.01);g.gain.exponentialRampToValueAtTime(.0001,t+1.8);o.connect(g).connect(au.destination);o.start(t);o.stop(t+1.9)}))}
function contatore(){const n=luci.length;$('n').textContent=n;$('nt').textContent=n<100?L(`${n===1?'luce accesa':'luci accese'}. A 100 si accende la stella.`,`${n===1?'light':'lights'} on the tree. At 100 the star comes on.`):L('luci accese','lights on the tree')}
function finale(){fuochi=[];cifre();fin=ora();mostra(null);sez.classList.add('show')}
function dopo(i,d){$('f').hidden=true;$('poi').hidden=false;$('tit').textContent=d||ricordo()?.dedica?L('La tua dedica è sull\'albero','Your message is on the tree'):L('La tua luce è accesa','Your light is on');$('sotto').textContent=L(`È la numero ${i+1} sull'albero. Consegna riuscita.${d?" La tua dedica è salvata: tu la vedi già, gli altri dopo un controllo.":''}`,`It is number ${i+1} on the tree. Delivery successful.${d?' Your message is saved: you can see it now, others will after a quick check.':''}`)}
async function invia(l,p){const r=await fetch(API+'api/luci',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({dedica:l.dedica,sito:l.sito,c:l.c,p,da:q})}),d=await r.json();if(!r.ok)throw new Error(d.errore);try{localStorage.setItem('auguri2026v',JSON.stringify({i:d.i,dedica:l.dedica}))}catch{}return d}
function errore(z){$('f').hidden=false;$('gu').hidden=true;$('tit').textContent=L('Lascia una dedica','Leave a message');$('err').textContent=z.message&&!/fetch|JSON|network/i.test(z.message)?(EN&&ERR[z.message]||z.message):L('La luce non è partita. Controlla la connessione e riprova.','Your light did not take off. Check your connection and try again.');$('err').scrollIntoView({block:'center',behavior:calmo?'auto':'smooth'})}
async function daSolo(l){try{const d=await invia(l);while(luci.length<d.i)luci.push({i:luci.length,c:0});const n={i:d.i,c:d.c,dedica:l.dedica,arrivo:1e9};luci.push(n);mostra(null);volo={t:ora(),l:n};vai()}catch(z){errore(z)}}
function consegnata(l){contatore();dopo(l.i,l.dedica);l.mia=1;mostra(l)}
// la propria luce resta su questo telefono; la vecchia numerazione (20) e' diventata la prima luce vera
try{if(localStorage.getItem('auguri2026')==='20'){localStorage.setItem('auguri2026v',JSON.stringify({i:0}));localStorage.removeItem('auguri2026')}}catch{}
const ricordo=()=>{try{const o=JSON.parse(localStorage.getItem('auguri2026v'));return o&&Number.isInteger(o.i)?o:null}catch{return null}},mio=()=>ricordo()?.i??null;
async function carica(){const r=await fetch(API+'api/luci');if(!r.ok)throw 0;const d=await r.json(),m=mio();luci=d.luci.map(l=>({...l,mia:l.i===m}));if(m!=null&&luci[m]&&!luci[m].dedica)luci[m].dedica=ricordo().dedica;sporca=true;contatore();if(m!=null&&luci[m])dopo(m,luci[m].dedica&&!d.luci[m].dedica)}
const vai=()=>{if(F==='alto')sez.scrollIntoView({behavior:calmo?'auto':'smooth'})};
$('f').onsubmit=e=>{e.preventDefault();if(guida||volo||!SP||!DR)return;const f=new FormData($('f')),l={dedica:String(f.get('dedica')).trim(),sito:f.get('sito'),c:+f.get('c')};$('err').textContent='';
 if(/https?:|www\.|[\w-]+\.(com|it|net|ru|io)\b/i.test(l.dedica)){const m='Nella dedica non si possono mettere link.';$('err').textContent=EN?ERR[m]:m;return}
 fin=null;sez.classList.remove('show');audio();document.activeElement?.blur();if(calmo)daSolo(l);else parti(l)};
// al modulo, non all'albero: sul telefono sta piu' in basso
const alModulo=scrivi=>{(F==='alto'?$('tit'):sez).scrollIntoView({behavior:calmo?'auto':'smooth',block:'start'});if(scrivi&&!$('f').hidden)$('f').dedica.focus({preventScroll:true})};
for(const b of [$('barra'),$('poi2'),document.querySelector('.giu')])b.onclick=e=>{e.preventDefault();alModulo(true)};
const frasi=[...$('pronte').children],segna=()=>frasi.forEach(b=>b.setAttribute('aria-pressed',b.textContent===$('f').dedica.value));
frasi.forEach(b=>b.onclick=()=>{$('f').dedica.value=$('f').dedica.value===b.textContent?'':b.textContent;segna()});$('f').dedica.oninput=segna;
const inVista=e=>{const r=e.getBoundingClientRect();return r.height>0&&r.top<innerHeight-40&&r.bottom>40};
setInterval(()=>$('barra').classList.toggle('giuso',!!(mio()!=null||$('f').hidden||guida||volo||via||fin!=null||(!v.paused&&!v.ended)||inVista($('f').dedica)||inVista($('fai'))||inVista(document.querySelector('.giu')))),300);
$('solo').onclick=()=>{if(guida?.carico&&!guida.solo){autopilota();vai()}};
$('mia').onclick=()=>{const l=luci[mio()];if(!l)return;auto=false;mostra(l);vai();setTimeout(()=>auto=true,7000)};
$('riv').onclick=()=>{finale();vai()};
$('passa').onclick=async()=>{const u=location.origin+location.pathname+'?da=condivisa';ev1('condiviso');if(navigator.share)navigator.share({title:L('Accendi una luce','Add a light'),url:u}).catch(()=>{});else try{await navigator.clipboard.writeText(u);$('passa').textContent=L('Link copiato','Link copied')}catch{$('passa').textContent=u}};
$('sito').onclick=()=>ev1('sito');
const punto=e=>{const r=c.getBoundingClientRect();return[e.clientX-r.left,e.clientY-r.top]};
const vicina=(X,Y,m)=>{let b=null;for(const l of luci){const d=Math.hypot(l.x-X,l.y-Y);if(d<m){m=d;b=l}}return b};
const mira=e=>{if(guida.solo)return;guida.mosso=ora();const[X,Y]=punto(e);guida.tx=Math.max(20,Math.min(W-20,X));guida.ty=Math.max(24,Math.min(H*.9,Y-(e.pointerType==='mouse'?0:80)))};
c.onpointerdown=e=>{if(guida){c.setPointerCapture(e.pointerId);mira(e);guida.giu=true}};
c.onpointermove=e=>{if(guida){if(e.pointerType==='mouse'||guida.giu)mira(e);return}if(volo||via||fin!=null)return;if(e.pointerType==='mouse'&&!calmo)panV=-(e.clientX/W-.5)*Math.min(26,B.w*.022);const l=vicina(...punto(e),e.pointerType==='mouse'?20:30);if(l&&l!==c.sotto){nota(l);cam=ora()+3;mostra(l)}c.sotto=l};
c.onpointerup=e=>{if(guida?.giu){guida.giu=false;mira(e);if(guida.carico&&!guida.solo)guida.lascia=ora()}};c.onpointercancel=()=>{if(guida)guida.giu=false};
c.onkeydown=e=>{if(!guida||guida.solo)return;guida.mosso=ora();const p=Math.max(22,W*.03),k={ArrowLeft:[-p,0],ArrowRight:[p,0],ArrowUp:[0,-p],ArrowDown:[0,p]}[e.key];if(k){guida.tx=Math.max(20,Math.min(W-20,guida.tx+k[0]));guida.ty=Math.max(24,Math.min(H*.9,guida.ty+k[1]));e.preventDefault()}else if((e.key===' '||e.key==='Enter')&&guida.carico){guida.lascia=ora();e.preventDefault()}};
c.onclick=e=>{if(guida||volo||via||fin!=null)return;audio();const[X,Y]=punto(e),b=vicina(X,Y,34),s=schermo(G[F].stella);cam=ora()+3;
 if(Math.hypot(X-s[0],Y-s[1])<40&&luci.length<100){const n=100-luci.length;mostra({x:s[0],y:s[1],dedica:L(n===1?'Manca una luce alla stella.':`Mancano ${n} luci alla stella.`,n===1?'One more light for the star.':`${n} more lights for the star.`)})}
 else if(b){nota(b);sbuffo(b.x,b.y,8);mostra(b);if(b.dedica)ev1('dedica_letta')}else{mostra(null);if(dentro(X,Y,1.1)){scossa=ora();sbuffo(X,Y,calmo?10:46);[...luci].sort((p,q)=>Math.hypot(p.x-X,p.y-Y)-Math.hypot(q.x-X,q.y-Y)).slice(0,4).forEach((l,i)=>setTimeout(()=>nota(l),i*90))}}
 if((b||dentro(X,Y,1.1))&&!provato){provato=true;suggerisci();ev1('albero_toccato')}};
new IntersectionObserver(e=>{const o=vis;vis=e[0].isIntersecting;if(vis){ev1('albero_visto');if(!o)requestAnimationFrame(giro)}}).observe(sez);
addEventListener('resize',()=>{misura();if(G)formato()});
(async()=>{try{[G,DR]=await Promise.all([fetch(R+'posizioni.json').then(r=>r.json()),img(R+'drone.png')]);await formato();await carica();suggerisci();document.fonts.load('150px Michroma').then(cifre).catch(()=>{})}catch{$('n').textContent='';$('nt').textContent=L("L'albero non si carica. Ricarica la pagina.",'The tree did not load. Please reload the page.')}})();
setInterval(()=>{if(vis&&!volo&&!guida&&!via&&fin==null&&!document.hidden)fetch(API+'api/luci').then(r=>r.json()).then(d=>{for(const l of d.luci){const o=luci[l.i];if(!o){const n={...l,arrivo:ora()};luci.push(n);sporca=true;cam=ora()+2;mostra(n);if(!l.dedica)$('d').textContent=L('Una luce nuova: ','A new light: ')+augurio(l)}else if(l.dedica)o.dedica=l.dedica}contatore()}).catch(()=>{})},20000);
})();
