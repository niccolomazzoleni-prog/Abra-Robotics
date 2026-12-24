(()=>{
const $=i=>document.getElementById(i),q=new URLSearchParams(location.search).get('da')||'diretto';
// Su abrarobotics.com la pagina e' statica: luci e conteggi stanno sul servizio.
const EN=document.documentElement.lang==='en',R=EN?'../':'',L=(i,e)=>EN?e:i;
const ERR={'Troppe luci in pochi minuti. Riprova tra poco.':'Too many lights in a few minutes. Try again shortly.','Nella dedica non si possono mettere link.':'Messages cannot contain links.','Riprova.':'Please try again.','Qualcosa non ha funzionato. Riprova.':'Something went wrong. Please try again.'};
const testo=l=>EN&&l.en||l.dedica;
const API=/(^|\.)abrarobotics\.com$/.test(location.hostname)?'https://brain.gpitton.com/auguri-2026/':R;
const ev=e=>fetch(API+'api/evento',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({e,da:q}),keepalive:true}).catch(()=>{});
const una={};const ev1=e=>{if(!una[e]){una[e]=1;ev(e)}};ev1('visita');if(EN)ev1('visita_en');{const a=$('lingua');if(q!=='diretto')a.href+='?da='+encodeURIComponent(q)}
const calmo=matchMedia('(prefers-reduced-motion:reduce)').matches;
const v=$('v');$('via').onclick=()=>{$('via').hidden=true;v.controls=true;v.play().catch(()=>{});v.focus()};
v.onplay=()=>ev1('video_avviato');v.ontimeupdate=()=>{if(v.currentTime>v.duration/2)ev1('video_meta')};v.onended=()=>ev1('video_finito');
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
const posto=i=>{const l=G[F].luci,p=l[i%l.length],g=Math.floor(i/l.length);return g?[p[0]+.004*Math.cos(g*2.4),p[1]+.006*Math.sin(g*2.4)]:p};
const schermo=p=>[B.x+pan+p[0]*B.w,B.y+p[1]*B.h];
const ease=t=>t<0?0:t>1?1:t*t*(3-2*t);
// ogni luce scopre attorno a se' la versione illuminata dello stesso fondale
function illumina(t){const m=maschera.getContext('2d'),w=maschera.width,h=maschera.height;m.globalCompositeOperation='source-over';m.clearRect(0,0,w,h);let vivi=false;const acc=luci.filter(l=>!l.arrivo||t>=l.arrivo).length;
 m.globalAlpha=Math.min(.85,.1+acc/170);m.fillStyle='#fff';m.fillRect(0,0,w,h);
 for(const l of luci){let f=1,e=1;if(l.arrivo){const u=t-l.arrivo;if(u<0)continue;f=ease(u/.5);e=1+2.6*Math.exp(-u*1.6);if(u<4)vivi=true}const p=posto(l.i),r=h*.088*e;m.globalAlpha=.62*f;m.drawImage(macchia,p[0]*w-r,p[1]*h-r,2*r,2*r)}
 const g=lume.getContext('2d');g.globalCompositeOperation='source-over';g.globalAlpha=1;g.clearRect(0,0,w,h);g.drawImage(maschera,0,0);g.globalCompositeOperation='source-in';g.drawImage(AC,0,0,w,h);sporca=vivi}
function drone(X,Y,k,t,carico,col){const w=150*k,h=w*300/640;x.save();x.translate(X,Y+Math.sin(t*2.4)*3);x.rotate(Math.sin(t*1.9)*.045);if(carico){x.strokeStyle='rgba(244,242,238,.75)';x.lineWidth=1.2;x.beginPath();x.moveTo(0,h*.12);x.lineTo(0,h*.62);x.stroke()}x.drawImage(DR,-w/2,-h/2,w,h);if(carico){x.globalCompositeOperation='lighter';const r=46*k;x.drawImage(alone[col],-r,h*.62-r,2*r,2*r)}x.restore()}
const t0=performance.now(),ora=()=>(performance.now()-t0)/1000;
function giro(){if(!vis)return;requestAnimationFrame(giro);if(!SP||!DR)return;const t=ora();x.setTransform(D,0,0,D,0,0);x.globalAlpha=1;pan+=(panV-pan)*.06;
 if(sporca)illumina(t);x.drawImage(SP,B.x+pan,B.y,B.w,B.h);x.drawImage(lume,B.x+pan,B.y,B.w,B.h);
 let m=0;if(fin!=null){const u=t-fin;m=ease(u/1.5)*(1-ease((u-7.4)/1.6));if(u>7.2)sez.classList.remove('show');if(u>9){fin=null;cam=t-4}}
 if(m>0){x.globalAlpha=.62*m;x.fillStyle='#0c1015';x.fillRect(0,0,W,H);x.globalAlpha=1}
 x.globalCompositeOperation='lighter';const kk=F==='alto'?.8:Math.max(.75,W/1500);
 for(const l of luci){if(l.arrivo&&t<l.arrivo)continue;const p=schermo(posto(l.i));l.x=p[0];l.y=p[1];let r=(21+3*Math.sin(t*1.7+l.i*2.1))*kk;if(l.arrivo)r*=1+4*Math.exp(-(t-l.arrivo)*1.8);if(l===scelta)r*=1.8;x.globalAlpha=(1-.8*m)*(.86+.14*Math.sin(t*2.3+l.i));x.drawImage(alone[l.c],p[0]-r,p[1]-r,2*r,2*r)}
 const s=schermo(G[F].stella),on=luci.length>=100;if(on){const r=(95+10*Math.sin(t*2))*kk;x.globalAlpha=1-m*.7;x.drawImage(alone[1],s[0]-r,s[1]-r,2*r,2*r)}
 // finale: le scintille lasciano i rami e scrivono 2027
 if(m>0&&luci.length){for(let i=0;i<NP;i++){const l=luci[i%luci.length],o=fr(i*.7548)*.55,k=ease(m*1.55-o),n=num[i];if(k<=0||l.x==null)continue;const a=(1-k)*k*4,X=l.x+(n[0]-l.x)*k+Math.sin(i*1.7+t*2)*26*a,Y=l.y+(n[1]-l.y)*k-70*a,r=(k>.98?4.6+1.4*Math.sin(t*5+i):6)*kk;x.globalAlpha=Math.min(1,k*2.2)*(.75+.25*Math.sin(t*4+i*3));x.drawImage(alone[i%7===0?2:i%3===0?0:1],X-r,Y-r,2*r,2*r)}}
 x.globalCompositeOperation='source-over';
 if(volo){const u=t-volo.t,l=volo.l,p=schermo(posto(l.i)),k=kk*1.12,T=calmo?.01:3.2,oy=150*k*300/640*.62;if(u<T){const e=ease(u/T),z=1.75-.75*e,Y0=p[1]-oy,X=(1-e)*(1-e)*-130+2*(1-e)*e*W*.34+e*e*p[0],Y=(1-e)*(1-e)*H*.5+2*(1-e)*e*H*-.02+e*e*Y0;drone(X,Y,k*z,t,true,l.c)}
  else{if(!volo.ok){volo.ok=1;l.arrivo=t;sporca=true;suono();consegnata(l)}const g=u-T;if(g<2.4&&!calmo)drone(p[0]+g*g*W*.13,p[1]-oy-g*g*H*.15,k,t,false,0);if(g>3.2){volo=null;finale()}}}
 if(fin!=null&&!calmo){const u=t-fin;if(u>1.8&&u<6.6&&t-ult>.36){ult=t;const X=W*(.08+.84*Math.random()),Y=H*(.06+.5*Math.random()),k=Math.floor(Math.random()*3),q=.7+Math.random()*.6;for(let i=0;i<72;i++){const a=i*GA,z=(.35+Math.sqrt(fr(i*.7548+.13)))*H*.0062*q;fuochi.push({X,Y,a:Math.cos(a)*z,b:Math.sin(a)*z,n:1,k})}}}
 if(fuochi.length){x.globalCompositeOperation='lighter';for(const f of fuochi){const X=f.X,Y=f.Y;f.X+=f.a;f.Y+=f.b;f.a*=.965;f.b=f.b*.965+.035;f.n-=.0125;x.globalAlpha=Math.max(0,f.n);x.strokeStyle=`rgb(${COL[f.k]})`;x.lineWidth=1.8;x.beginPath();x.moveTo(X-f.a*3,Y-f.b*3);x.lineTo(f.X,f.Y);x.stroke()}fuochi=fuochi.filter(f=>f.n>0);x.globalCompositeOperation='source-over'}
 x.fillStyle='#F4F2EE';for(const f of neve){if(!calmo){f.y+=f.v;f.x+=Math.sin(t*.7+f.z*20)*.35+.12;if(f.y>H+4){f.y=-4;f.x=Math.random()*W}if(f.x>W+4)f.x=-4}x.globalAlpha=.22+.4*f.z;x.beginPath();x.arc(f.x+pan*f.z*2,f.y,f.r,0,7);x.fill()}x.globalAlpha=1;
 if(!volo&&fin==null){if(auto&&t-cam>5.5){cam=t;const l=luci.filter(l=>l.dedica&&l!==scelta);if(l.length)mostra(l[Math.floor(Math.random()*l.length)])}
  if(scelta&&scelta.x!=null){const e=$('d'),w=e.offsetWidth,h=e.offsetHeight;let X=scelta.x+24,Y=scelta.y-h-14;if(X+w>W-12)X=scelta.x-w-24;e.style.transform=`translate(${Math.max(12,Math.min(W-w-12,X))}px,${Math.max(12,Math.min(H-h-12,Y))}px)`}}
}
function mostra(l){scelta=l;const e=$('d');if(l)e.textContent=testo(l)||(l.mia?L('La tua luce','Your light'):L('Una luce senza dedica','A light without a message'));e.classList.toggle('si',!!l)}
let au;function suono(){if(!au)return;[[0,79],[.12,83],[.24,86],[.42,91]].forEach(([d,m])=>[1,2.76].forEach((r,i)=>{const o=au.createOscillator(),g=au.createGain(),t=au.currentTime+d;o.frequency.value=440*2**((m-69)/12)*r;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(i?.03:.12,t+.01);g.gain.exponentialRampToValueAtTime(.0001,t+1.8);o.connect(g).connect(au.destination);o.start(t);o.stop(t+1.9)}))}
function contatore(){const n=luci.length;$('n').textContent=n;$('nt').textContent=n<100?L(`${n===1?'luce accesa':'luci accese'}. A 100 si accende la stella.`,`${n===1?'light':'lights'} on the tree. At 100 the star comes on.`):L('luci accese','lights on the tree')}
function finale(){fuochi=[];cifre();fin=ora();mostra(null);sez.classList.add('show')}
function dopo(i,d){$('f').hidden=true;$('poi').hidden=false;$('tit').textContent=L('La tua luce è accesa','Your light is on');$('sotto').textContent=L(`È la numero ${i+1} sull'albero. Consegna riuscita.${d?" La tua dedica comparirà agli altri appena l'avremo letta.":''}`,`It is number ${i+1} on the tree. Delivery successful.${d?' Others will see your message once we have read it.':''}`)}
function consegnata(l){contatore();dopo(l.i,l.dedica);l.mia=1;mostra(l)}
const mio=()=>{try{const n=JSON.parse(localStorage.getItem('auguri2026'));return Number.isInteger(n)?n:null}catch{return null}};
async function carica(){const r=await fetch(API+'api/luci');if(!r.ok)throw 0;const d=await r.json(),m=mio();luci=d.luci.map(l=>({...l,mia:l.i===m}));sporca=true;contatore();if(m!=null&&luci[m])dopo(m)}
const vai=()=>{if(F==='alto')sez.scrollIntoView({behavior:calmo?'auto':'smooth'})};
$('f').onsubmit=async e=>{e.preventDefault();const b=$('fai'),f=new FormData($('f'));$('err').textContent='';b.disabled=true;b.textContent=L('Il drone sta partendo','The drone is taking off');try{au=au||new(window.AudioContext||window.webkitAudioContext)();au.resume()}catch{}
 try{const r=await fetch(API+'api/luci',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({dedica:f.get('dedica'),sito:f.get('sito'),c:+f.get('c'),da:q})}),d=await r.json();if(!r.ok)throw new Error(d.errore);
  try{localStorage.setItem('auguri2026',d.i)}catch{}while(luci.length<d.i)luci.push({i:luci.length,c:0});const l={i:d.i,c:d.c,dedica:f.get('dedica').trim(),arrivo:1e9};luci.push(l);mostra(null);volo={t:ora(),l};document.activeElement?.blur();vai()}
 catch(z){$('err').textContent=z.message&&!/fetch|JSON|network/i.test(z.message)?(EN&&ERR[z.message]||z.message):L('La luce non è partita. Controlla la connessione e riprova.','Your light did not take off. Check your connection and try again.');b.disabled=false;b.textContent=L('Accendi la luce','Send my light')}};
$('mia').onclick=()=>{const l=luci[mio()];if(!l)return;auto=false;mostra(l);vai();setTimeout(()=>auto=true,7000)};
$('riv').onclick=()=>{finale();vai()};
$('passa').onclick=async()=>{const u=location.origin+location.pathname+'?da=condivisa';ev1('condiviso');if(navigator.share)navigator.share({title:L('Accendi una luce','Add a light'),url:u}).catch(()=>{});else try{await navigator.clipboard.writeText(u);$('passa').textContent=L('Link copiato','Link copied')}catch{$('passa').textContent=u}};
$('sito').onclick=()=>ev1('sito');
c.onpointermove=e=>{if(e.pointerType==='mouse'&&!calmo)panV=-(e.clientX/W-.5)*Math.min(26,B.w*.022)};
c.onclick=e=>{if(volo||fin!=null)return;const r=c.getBoundingClientRect(),X=e.clientX-r.left,Y=e.clientY-r.top;let b=null,m=34;for(const l of luci){const d=Math.hypot(l.x-X,l.y-Y);if(d<m){m=d;b=l}}cam=ora()+3;mostra(b);if(b?.dedica)ev1('dedica_letta')};
new IntersectionObserver(e=>{const o=vis;vis=e[0].isIntersecting;if(vis){ev1('albero_visto');if(!o)requestAnimationFrame(giro)}}).observe(sez);
addEventListener('resize',()=>{misura();if(G)formato()});
(async()=>{try{[G,DR]=await Promise.all([fetch(R+'posizioni.json').then(r=>r.json()),img(R+'drone.png')]);await formato();await carica();document.fonts.load('150px Michroma').then(cifre).catch(()=>{})}catch{$('n').textContent='';$('nt').textContent=L("L'albero non si carica. Ricarica la pagina.",'The tree did not load. Please reload the page.')}})();
setInterval(()=>{if(vis&&!volo&&fin==null&&!document.hidden)fetch(API+'api/luci').then(r=>r.json()).then(d=>{for(const l of d.luci){const o=luci[l.i];if(!o){luci.push({...l,arrivo:ora()});sporca=true}else if(l.dedica)o.dedica=l.dedica}contatore()}).catch(()=>{})},20000);
})();
