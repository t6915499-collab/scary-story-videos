import * as T from 'three';
import {RoundedBoxGeometry as RB} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
const V=(x,y,z)=>new T.Vector3(x,y,z),sm=x=>{x=Math.min(1,Math.max(0,x));return x*x*(3-2*x)},mix=(a,b,k)=>a+(b-a)*k;
let seed=7;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647},R=(a,b)=>a+(b-a)*rnd();
export const W=720,H=1280;
const ren=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});ren.setSize(W,H);document.body.appendChild(ren.domElement);
ren.shadowMap.enabled=true;ren.shadowMap.type=T.PCFShadowMap;ren.toneMapping=T.ACESFilmicToneMapping;ren.toneMappingExposure=.92;
const S=new T.Scene(),cam=new T.PerspectiveCamera(30,W/H,.05,60);S.background=new T.Color(0x05070d);
S.environment=new T.PMREMGenerator(ren).fromScene(new RoomEnvironment(),.04).texture;S.environmentIntensity=.22;
function tex(w,h,f,rx=1,ry=1,col=true){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rx,ry);t.anisotropy=4;if(col)t.colorSpace=T.SRGBColorSpace;return t}
const noise=(n,lo,hi,r0,r1)=>(g,w,h)=>{g.fillStyle='#808080';g.fillRect(0,0,w,h);for(let i=0;i<n;i++){const v=R(lo,hi)|0;g.fillStyle=`rgba(${v},${v},${v},.5)`;g.beginPath();g.arc(R(0,w),R(0,h),R(r0,r1),0,7);g.fill()}};
const pores=tex(512,512,noise(1500,20,110,2,5),2,2,false),grain=tex(256,256,noise(6000,60,200,.5,1.6),6,6,false);
const mat=(c,o={})=>new T.MeshPhysicalMaterial({color:c,roughness:.6,...o});
const skin=(c,o={})=>mat(c,{roughness:.38,clearcoat:.35,clearcoatRoughness:.4,bumpMap:pores,bumpScale:1.2,...o});
const cloth=(c,o={})=>mat(c,{roughness:.95,bumpMap:grain,bumpScale:1.5,sheen:.5,sheenRoughness:.6,sheenColor:new T.Color(c),...o});
function add(p,g,m,x=0,y=0,z=0){const o=new T.Mesh(g,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;p.add(o);return o}
const box=(p,w,h,d,m,x,y,z,r=.02)=>add(p,new RB(w,h,d,3,Math.min(r,w/2.1,h/2.1,d/2.1)),m,x,y,z);
function bone(m,a,b){const d=b.clone().sub(a),l=d.length();m.position.copy(a).addScaledVector(d,.5);m.quaternion.setFromUnitVectors(V(0,1,0),d.normalize());m.scale.y=l}
// ---------------------------------------------------------------- characters
class Char{
 constructor(o){this.o=o;const g=this.g=new T.Group();S.add(g);const sk=this.sk=skin(o.skin,o.skinOpt),top=this.top=cloth(o.top,{map:o.topMap||null});if(o.topMap)top.color.set(0xffffff);
  const s=o.tall||1,sh=.215*(o.wide||1);this.nY=1.02*s;
  const pts=[[0,.52],[.17,.52],[.2,.56],[.195,.7],[.2,.85],[.205,.95],[.17,1.0],[.09,1.03],[0,1.04]].map(p=>new T.Vector2(p[0]*(o.wide||1),p[1]*s));
  const b=add(g,new T.LatheGeometry(new T.SplineCurve(pts).getPoints(50),48),top);b.scale.z=.78;
  if(o.coat){const cp=[[.0,.1],[.3,.1],[.27,.4],[.21,.6]].map(p=>new T.Vector2(p[0],p[1]*s));const c=add(g,new T.LatheGeometry(cp,40),top);c.scale.z=.8;
   for(let i=0;i<4;i++)add(g,new T.SphereGeometry(.017,16,12),mat(0x1a1210,{roughness:.2}),0,(.62+i*.1)*s,.163);
   for(const q of[-1,1]){const l=box(g,.12,.24,.03,top,q*.075,.93*s,.13,.012);l.rotation.set(-.25,q*.25,q*.4)}}
  else{const col=add(g,new T.TorusGeometry(.1,.026,12,32),cloth(o.collar||o.top),0,1.02*s,0);col.rotation.x=Math.PI/2;
   if(o.buttons)for(let i=0;i<4;i++)add(g,new T.SphereGeometry(.013,12,10),mat(0xffffff,{roughness:.25}),0,.62*s+i*.1,.166)}
  const pant=cloth(o.pants||0x333344);for(const q of[-1,1]){add(g,new T.CapsuleGeometry(.082,.4*s,6,20),pant,q*.095,.34*s,0);const f=add(g,new T.SphereGeometry(.09,24,16),cloth(o.shoe||0x884433),q*.1,.05,.05);f.scale.set(.9,.6,1.5)}
  if(o.pants)add(g,new T.SphereGeometry(.19,32,16),pant,0,.53*s,0).scale.set(1,.5,.78);
  add(g,new T.CylinderGeometry(.055,.07,.16*s,20),sk,0,1.06*s,0);
  // head: a deformed sphere, its front surface is sampled so the face can sit on it
  const h=this.h=new T.Group();g.add(h);h.position.y=1.1*s;const hg=new T.SphereGeometry(1,96,72),P=hg.attributes.position;
  for(let i=0;i<P.count;i++){const v=V().fromBufferAttribute(P,i);o.shape(v);P.setXYZ(i,v.x,v.y,v.z)}hg.computeVertexNormals();
  const hm=this.hm=add(h,hg,o.headMap?skin(0xffffff,{...o.skinOpt,map:o.headMap}):sk);h.updateMatrixWorld(true);
  const rc=new T.Raycaster();this.N=40;this.zm=[];const inv=h.matrixWorld.clone().invert();
  for(let j=0;j<=40;j++)for(let i=0;i<=40;i++){const p=V((i/40-.5)*.7,j/40*1.0-.1,3).applyMatrix4(h.matrixWorld);rc.set(p,V(0,0,-1));const r=rc.intersectObject(hm)[0];this.zm.push(r?r.point.applyMatrix4(inv).z:0)}
  const e=o.eye;this.eyes=[-1,1].map(q=>{const G=new T.Group();G.position.set(q*e.x,e.y,this.z(q*e.x,e.y)-e.r*.45);h.add(G);
   const ball=add(G,new T.SphereGeometry(e.r,48,32),mat(0xffffff,{roughness:.08,clearcoat:1,map:tex(512,256,(c,w,H)=>{c.fillStyle=e.white||'#f7f4ee';c.fillRect(0,0,w,H);const X=w*.25,Y=H/2,z=(r,f)=>{c.fillStyle=f;c.beginPath();c.arc(X,Y,r,0,7);c.fill()};z(e.iris*1.08,'#120c08');const gr=c.createRadialGradient(X,Y,3,X,Y,e.iris);gr.addColorStop(0,e.c1);gr.addColorStop(1,e.c2);z(e.iris,gr);z(e.pupil,'#050305')})}));
   ball.castShadow=false;
   const hl=add(G,new T.SphereGeometry(e.r*.13,12,10),new T.MeshBasicMaterial({color:0xffffff}),e.r*.3,e.r*.36,e.r*.88);hl.castShadow=false;
   const lm=skin(o.lid||o.skin,{side:T.DoubleSide,bumpScale:0}),U=add(G,new T.SphereGeometry(e.r*1.07,40,20,0,6.2832,0,Math.PI/2),lm),D=add(G,new T.SphereGeometry(e.r*1.06,40,20,0,6.2832,0,Math.PI/2),lm);U.castShadow=D.castShadow=false;
   const br=add(h,new T.TubeGeometry(new T.QuadraticBezierCurve3(V(-e.r*.95,0,0),V(0,e.r*.42,.02),V(e.r*.95,-.01,0)),16,o.browR||.013,10),mat(o.brow,{roughness:.8}));br.castShadow=false;return{q,G,ball,U,D,br}});
  const mg=()=>{const g=new T.BufferGeometry();return g};this.inM=add(h,mg(),new T.MeshBasicMaterial({color:o.mouthIn||0x2a0608,side:T.DoubleSide}));this.teeth=add(h,mg(),mat(o.teeth||0xfffaf0,{roughness:.25,side:T.DoubleSide,emissive:0x222222}));this.tong=add(h,mg(),mat(0xc8434a,{roughness:.3,side:T.DoubleSide}));this.lip=add(h,mg(),skin(o.lip,{bumpScale:0,roughness:.3}));for(const m of[this.inM,this.teeth,this.tong,this.lip])m.castShadow=false;
  if(o.nose){const n=add(h,new T.SphereGeometry(o.nose.r,24,18),sk,0,o.nose.y,this.z(0,o.nose.y)+.003);n.scale.set(1,.85,.8)}
  if(o.extra)o.extra(this,h,g);
  this.arms=[-1,1].map(q=>{const u=add(g,new T.CapsuleGeometry(.058,1,6,16),top),f=add(g,new T.CapsuleGeometry(.05,1,6,16),top),el=add(g,new T.SphereGeometry(.058,16,12),top),so=add(g,new T.SphereGeometry(.07,20,14),top,q*sh*.9,.94*s,0);
   u.geometry=new T.CylinderGeometry(.056,.066,1,18);f.geometry=new T.CylinderGeometry(.043,.056,1,18);
   const ha=new T.Group();g.add(ha);add(ha,new T.SphereGeometry(.05,24,16),sk,0,.03,0).scale.set(.95,1.1,.55);const fi=[];
   for(let i=0;i<4;i++){const G=new T.Group();G.position.set((i-1.5)*.024,.072,0);ha.add(G);add(G,new T.CapsuleGeometry(.0125,.045*(o.finger||1),5,10),sk,0,.027*(o.finger||1),0);const G2=new T.Group();G2.position.y=.055*(o.finger||1);G.add(G2);add(G2,new T.CapsuleGeometry(.0115,.03*(o.finger||1),5,10),sk,0,.018*(o.finger||1),0);fi.push([G,G2])}
   const th=add(ha,new T.CapsuleGeometry(.015,.05,5,10),sk,-q*.05,.045,.01);th.rotation.z=q*.7;return{q,u,f,el,ha,fi,sh:V(q*sh*.92,.94*s,0)}});
  this.set({})}
 z(x,y){const n=40,i=Math.min(n-.001,Math.max(0,(x/.7+.5)*n)),j=Math.min(n-.001,Math.max(0,(y+.1)*n)),a=i|0,b=j|0,u=i-a,v=j-b,g=(p,q)=>this.zm[q*(n+1)+p];return(g(a,b)*(1-u)+g(a+1,b)*u)*(1-v)+(g(a,b+1)*(1-u)+g(a+1,b+1)*u)*v}
 set(p){const o=this.o,e=o.eye,d={x:0,z:0,y:0,ry:0,yaw:0,pitch:0,roll:0,open:0,smile:0,lid:0,low:0,brow:0,ang:0,gx:0,gy:0,hl:[-.3,.52,.06],hr:[.3,.52,.06],hrl:null,hrr:null,curl:.35,curlR:null,lean:0,round:0,...p};
  this.g.visible=true;this.g.position.set(d.x,d.y,d.z);this.g.rotation.set(d.lean,d.ry,0);this.h.rotation.set(d.pitch,d.yaw,d.roll);
  for(const E of this.eyes){E.ball.rotation.set(-d.gy,d.gx,0);E.U.rotation.x=mix(-.62,1.05,Math.min(1,d.lid));E.D.rotation.x=Math.PI+mix(.75,.0,d.low);const by=e.y+e.r*1.32+d.brow*.045;E.br.position.set(E.q*e.x,by,this.z(E.q*e.x,by)+.012);E.br.rotation.set(-.15,E.q*.3,-E.q*d.ang)}
  // mouth: outline from two curves, laid on the head surface
  const m=o.mouth,w=m.w*(1-.38*d.round*Math.min(1,d.open*1.5))*(1+.18*Math.max(0,d.smile)),n=18,top=[],bot=[],A=d.open*m.o;
  for(let i=0;i<=n;i++){const u=i/n*2-1,k=Math.sqrt(Math.max(0,1-u*u)),x=u*w,c=m.y+d.smile*m.w*.55*(u*u-.35);top.push([x,c+k*A*.32+.001]);bot.push([x,c-k*A*.75-.001])}
  const strip=(M,a,b,off)=>{const q=[],id=[],K=8;for(let i=0;i<=n;i++)for(let k=0;k<=K;k++){const x=mix(a[i][0],b[i][0],k/K),y=mix(a[i][1],b[i][1],k/K);q.push(x,y,this.z(x,y)+off);if(i<n&&k<K){const j=i*(K+1)+k;id.push(j,j+1,j+K+1,j+1,j+K+2,j+K+1)}}M.geometry.dispose();const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(q,3));g.setIndex(id);g.computeVertexNormals();M.geometry=g};
  strip(this.inM,top,bot,.004);const hh=i=>top[i][1]-bot[i][1];strip(this.teeth,top,top.map((q,i)=>[q[0],q[1]-Math.min(m.t||.022,hh(i)*.45)]),.007);
  strip(this.tong,bot.map((q,i)=>{const u=(i/n*2-1);return[q[0]*.62,m.y+d.smile*m.w*.55*(-.3)-A*.72+Math.sqrt(1-u*u)*A*.32]}),bot.map((q,i)=>[q[0]*.62,m.y+d.smile*m.w*.55*(-.3)-A*.72*Math.sqrt(1-(i/n*2-1)**2*.35)]),.006);this.tong.visible=d.open>.25;this.teeth.visible=d.open>.06||!!m.grin;
  const ring=[...top,...bot.slice(1,-1).reverse()].map(q=>V(q[0],q[1],this.z(...q)+.005));this.lip.geometry.dispose();this.lip.geometry=new T.TubeGeometry(new T.CatmullRomCurve3(ring,true),70,m.l,8,true);
  for(const a of this.arms){const t=V(...(a.q<0?d.hl:d.hr)),L=.25*(o.tall||1)*(o.arm||1),D=t.clone().sub(a.sh);if(D.length()>2*L-.005)t.copy(a.sh).add(D.setLength(2*L-.005));const mid=a.sh.clone().add(t).multiplyScalar(.5),half=t.clone().sub(a.sh).length()/2,ax=t.clone().sub(a.sh).normalize(),pole=V(a.q*.7,-.8,-.5);pole.addScaledVector(ax,-pole.dot(ax)).normalize();const el=mid.addScaledVector(pole,Math.sqrt(Math.max(0,L*L-half*half)));
   bone(a.u,el,a.sh);bone(a.f,t,el);a.el.position.copy(el);a.ha.position.copy(t);const r=a.q<0?d.hrl:d.hrr;if(r)a.ha.rotation.set(...r);else a.ha.quaternion.setFromUnitVectors(V(0,1,0),t.clone().sub(el).normalize());
   const cu=a.q>0&&d.curlR!=null?d.curlR:d.curl;a.fi.forEach(([G,G2],i)=>{G.rotation.x=cu*(1+.08*i);G2.rotation.x=cu*1.2;G.rotation.z=-(i-1.5)*.1*(1-cu)})}
  return this}}
const leafG=(w,l)=>{const g=new T.SphereGeometry(1,20,14);const P=g.attributes.position;for(let i=0;i<P.count;i++){let x=P.getX(i),y=P.getY(i),z=P.getZ(i);const k=(y+1)/2;P.setXYZ(i,x*w*Math.sin(Math.PI*Math.pow(k,.8)+.05),k*l,z*w*.18+k*k*l*.35)}g.computeVertexNormals();return g};
const stripes=(a,b)=>tex(256,64,(g,w,h)=>{g.fillStyle=a;g.fillRect(0,0,w,h);g.fillStyle=b;for(let i=0;i<4;i++)g.fillRect(i*64,0,22,h)},4,1);
const lemon=new Char({skin:0xffc81a,lid:0xf0b010,lip:0xd98a10,brow:0x4a2c08,top:0x6fa0e0,topMap:stripes('#5f93d8','#e8f0fb'),collar:0xe8f0fb,buttons:1,pants:0x5f93d8,shoe:0xb5473a,
 shape(v){const y=v.y,t=Math.pow(Math.abs(y),9);v.x*=.29*(1-.12*t);v.z*=.27*(1-.12*t);v.y=.31+y*.3+(y>0?1:-.35)*t*.07},
 eye:{x:.098,y:.37,r:.079,iris:31,pupil:15,c1:'#7a4a1c',c2:'#3a1e08'},mouth:{y:.19,w:.085,o:.12,l:.0095},nose:{r:.03,y:.285},
 extra(c,h){const gm=mat(0x4f9a35,{roughness:.5,side:T.DoubleSide}),st=add(h,new T.CylinderGeometry(.012,.018,.07,12),mat(0x6b4a20),0,.7,0);for(const[a,l,t]of[[.3,.25,.7],[1.7,.2,1.0],[3.2,.24,.85],[4.6,.19,1.05],[5.6,.22,.8]]){const G=new T.Group();G.position.y=.675;G.rotation.y=a;const m=add(G,leafG(.055,l),gm);m.rotation.x=t;h.add(G)}for(const q of[-1,1]){const e=add(h,new T.SphereGeometry(.05,20,16),c.sk,q*.285,.32,-.01);e.scale.set(.5,1,.8)}}});
const plum=new Char({skin:0x8436a8,lid:0x6a2590,lip:0xc23a78,brow:0x260a38,top:0xf08a4a,collar:0xffc08a,pants:0x3a4a7a,shoe:0xffffff,
 shape(v){const cr=1-.07*Math.exp(-(v.x*v.x)/.012)*(v.z<.35?1:.0);v.x*=.31*cr;v.z*=.28*cr;v.y=.3+v.y*.285-.03*Math.exp(-(v.x*v.x+v.z*v.z)/.004)*(v.y>0?1:0)},
 eye:{x:.102,y:.34,r:.083,iris:33,pupil:15,c1:'#4fae6a',c2:'#145030'},mouth:{y:.16,w:.078,o:.115,l:.0125},nose:{r:.025,y:.255},
 extra(c,h){const gm=mat(0x3f8a4a,{roughness:.5,side:T.DoubleSide}),hm=mat(0x2c1440,{roughness:.45,sheen:1});
  for(let i=0;i<70;i++){const a=R(0,6.283),e=R(.25,1.35),front=Math.sin(a)>.15;if(front&&e<.95)continue;const r=1.03,x=Math.cos(a)*Math.cos(e)*.31*r,y=.3+Math.sin(e)*.29*r,z=Math.sin(a)*Math.cos(e)*.28*r;add(h,new T.SphereGeometry(R(.045,.07),16,12),hm,x,y,z)}
  for(let i=0;i<22;i++){const a=R(0,6.283),b=R(-1,1);add(h,new T.SphereGeometry(R(.04,.06),14,10),hm,Math.cos(a)*.075,.68+b*.06,Math.sin(a)*.075-.03)}
  for(const q of[-1,1]){const E=add(h,new T.TorusGeometry(.035,.007,10,24),mat(0xffd050,{metalness:1,roughness:.2}),q*.305,.17,.02);E.rotation.y=.6}
  const G=add(h,leafG(.05,.2),gm,.05,.7,.03);G.rotation.set(.6,.6,-.6);for(const q of[-1,1]){const l=add(h,new T.TubeGeometry(new T.CatmullRomCurve3([V(q*.03,0,0),V(q*.075,-.004,.006),V(q*.115,.02,-.012)]),10,.006,6),hm,q*.102-q*.03,.41,.0);l.position.z=c.z(q*.1,.42)+.03}}});
const bmap=tex(1024,1024,(g,w,h)=>{g.fillStyle='#c9a236';g.fillRect(0,0,w,h);for(let i=0;i<6;i++){g.fillStyle='rgba(90,55,15,.16)';g.fillRect(i*w/6,0,26,h)}for(let i=0;i<420;i++){g.fillStyle=`rgba(${R(35,70)|0},${R(18,36)|0},8,${R(.35,.9)})`;g.beginPath();g.ellipse(R(0,w),R(0,h),R(2,16),R(4,30),R(-.3,.3),0,7);g.fill()}for(const y of[0,1]){const q=g.createLinearGradient(0,y?h:0,0,y?h-170:150);q.addColorStop(0,'rgba(30,18,6,1)');q.addColorStop(1,'rgba(30,18,6,0)');g.fillStyle=q;g.fillRect(0,0,w,h)}});
const banana=new Char({skin:0xa8842c,headMap:bmap,lid:0x6b4a18,lip:0x3d2408,brow:0x241304,browR:.016,top:0x34363f,coat:1,shoe:0x1a1512,tall:1.38,wide:1.12,arm:1.12,finger:1.7,
 shape(v){const y=v.y,k=Math.pow(Math.max(0,1-Math.pow(Math.abs(y),2.6)),.12);v.x*=.215*k;v.z*=.215*k;v.y=.42+y*.5;v.z+=.16*y*y-.02+(y>.75?(y-.75)*.12:0);if(y>.9){v.x*=.75}},
 eye:{x:.082,y:.5,r:.062,iris:22,pupil:7,c1:'#fff2a0',c2:'#d08a10',white:'#f4e6b0'},mouth:{y:.27,w:.115,o:.09,l:.009,t:.026,grin:1},teeth:0xe9d79a,mouthIn:0x120404,
 extra(c,h){add(h,new T.CylinderGeometry(.028,.045,.17,14),mat(0x3b2a12,{roughness:.9}),0,.97,.13).rotation.x=.35}});
// ---------------------------------------------------------------- the flat
const room=new T.Group();S.add(room);
const wood=tex(1024,1024,(g,w,h)=>{for(let j=0;j<8;j++){let x=-R(0,300);while(x<w){const l=R(260,480),k=R(.75,1.1);g.fillStyle=`rgb(${128*k|0},${78*k|0},${44*k|0})`;g.fillRect(x,j*128,l,128);g.strokeStyle='rgba(50,25,10,.25)';for(let i=0;i<9;i++){const y=j*128+R(5,123);g.lineWidth=R(1,3);g.beginPath();g.moveTo(x,y);g.bezierCurveTo(x+l*.3,y+R(-9,9),x+l*.7,y+R(-9,9),x+l,y);g.stroke()}g.strokeStyle='#23120a';g.lineWidth=4;g.strokeRect(x,j*128,l,128);x+=l}}},3,3);
const fl=add(room,new T.PlaneGeometry(9,9),mat(0xffffff,{map:wood,roughness:.42}),0,0,0);fl.rotation.x=-Math.PI/2;
const wp=tex(256,256,(g,w,h)=>{g.fillStyle='#55707c';g.fillRect(0,0,w,h);g.fillStyle='#4c6672';g.fillRect(0,0,128,h);g.fillStyle='rgba(210,220,200,.16)';for(const[x,y]of[[64,64],[192,192]])for(let i=0;i<6;i++){g.beginPath();g.ellipse(x+Math.cos(i*1.047)*17,y+Math.sin(i*1.047)*17,13,6,i*1.047,0,7);g.fill()}});
const wallM=(w,h,x,y)=>{const t=wp.clone();t.repeat.set(w/.7,h/.7);t.offset.set(x/.7,y/.7);t.needsUpdate=true;return mat(0xffffff,{map:t,roughness:.9})};
const wall=(x0,x1,y0,y1)=>add(room,new T.BoxGeometry(x1-x0,y1-y0,.12),wallM(x1-x0,y1-y0,x0,y0),(x0+x1)/2,(y0+y1)/2,-3.06);
wall(-4.5,-2.15,0,3.2);wall(-1.05,1.0,0,3.2);wall(2.05,4.5,0,3.2);wall(-2.15,-1.05,2.36,3.2);wall(1.0,2.05,2.36,3.2);
for(const q of[-1,1]){const w=add(room,new T.PlaneGeometry(9,3.2),wallM(9,3.2,0,0),q*4,1.6,1);w.rotation.y=-q*Math.PI/2}
const trim=mat(0xe8dcc6,{roughness:.5});for(const[a,b]of[[-4.5,-2.22],[-.98,.93],[2.12,4.5]])box(room,b-a,.16,.05,trim,(a+b)/2,.08,-2.98);
for(const x of[-1.6,1.525]){for(const q of[-1,1])box(room,.11,2.42,.09,trim,x+q*.575,1.21,-2.98);box(room,1.26,.12,.1,trim,x,2.42,-2.98)}
// closet interior
const cl=new T.Group();room.add(cl);const cm=mat(0x5b4030,{side:T.DoubleSide,roughness:.9});box(cl,1.1,2.4,.04,cm,-1.6,1.2,-4.0);for(const q of[-1,1])box(cl,.04,2.4,.95,cm,-1.6+q*.56,1.2,-3.55);box(cl,1.1,.04,.95,cm,-1.6,2.36,-3.55);
const rail=add(cl,new T.CylinderGeometry(.018,.018,1.1,12),mat(0xb0b0b0,{metalness:1,roughness:.3}),-1.6,2.12,-3.6);rail.rotation.z=Math.PI/2;
const hang=(x,c,l)=>{const G=new T.Group();G.position.set(x,2.1,-3.6);cl.add(G);add(G,new T.TorusGeometry(.03,.005,8,16),mat(0x999999,{metalness:1}),0,.02,0);const b=box(G,.09,l,.36,cloth(c),0,-.1-l/2,0,.04);b.rotation.x=R(-.03,.03)};
hang(-2.05,0x7a2f35,.95);hang(-1.95,0x2f5a4a,.8);hang(-1.27,0x3b4f86,.9);hang(-1.17,0x9a7a3a,1.0);
box(cl,.8,.12,.6,cloth(0x6a5f78),-1.6,.09,-3.55,.05);const pil=box(cl,.42,.15,.28,cloth(0xd9cfc0),-1.75,.22,-3.7,.07);pil.rotation.set(.3,.1,.05);
function door(x,c,hingeL){const P=new T.Group();P.position.set(x+(hingeL?-.5:.5),0,-3.0);room.add(P);const s=hingeL?1:-1,m=mat(c,{roughness:.5});box(P,1.0,2.33,.06,m,s*.5,1.175,0,.012);const m2=mat(new T.Color(c).multiplyScalar(.72),{roughness:.5});for(const[y,h]of[[1.68,.85],[.62,.8]])for(const q of[-.22,.22]){box(P,.34,h,.075,m2,s*.5+q,y,0,.015);box(P,.26,h-.09,.095,m,s*.5+q,y,0,.03)}
 const k=new T.Group();k.position.set(s*.9,1.08,.03);P.add(k);const br=mat(0xe0b050,{metalness:1,roughness:.22});const pl=box(k,.075,.26,.02,br,0,.03,.01,.01);const kn=add(k,new T.SphereGeometry(.043,28,20),br,0,-.03,.075);add(k,new T.CylinderGeometry(.014,.014,.06,12),br,0,-.03,.04).rotation.x=Math.PI/2;const tb=box(k,.02,.062,.03,br,0,.1,.035,.006);box(kn,.05,.008,.008,mat(0x7a5a20),0,0,.04,.002);return{P,k,kn,tb}}
const front=door(1.525,0x9c3a2c,false),closet=door(-1.6,0xb99a72,true);
const mk=tex(256,128,(g,w,h)=>{g.fillStyle='#50402c';g.fillRect(0,0,w,h);g.fillStyle='#d8c9a0';g.font='bold 62px Montserrat';g.textAlign='center';g.fillText('HOME',128,86)});const matt=add(room,new T.PlaneGeometry(.95,.5),mat(0xffffff,{map:mk,roughness:1}),1.52,.012,-2.55);matt.rotation.x=-Math.PI/2;
// night outside
const sky=add(room,new T.PlaneGeometry(9,6),new T.MeshBasicMaterial({map:tex(512,512,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'#0a1a3a');q.addColorStop(.6,'#3f6f9a');q.addColorStop(1,'#1a2c44');g.fillStyle=q;g.fillRect(0,0,w,h);g.fillStyle='#fff';for(let i=0;i<60;i++){g.globalAlpha=R(.2,.9);g.fillRect(R(0,w),R(0,300),2,2)}})}),1.5,1.6,-6.5);sky.castShadow=false;
const gr=add(room,new T.PlaneGeometry(9,3.6),mat(0x2a3a48),1.5,-.02,-4.9);gr.rotation.x=-Math.PI/2;
// window, picture, sofa, lamp, plant, rug
const win=add(room,new T.PlaneGeometry(.95,1.15),new T.MeshBasicMaterial({map:tex(256,320,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'#142c5a');q.addColorStop(1,'#5a8ab8');g.fillStyle=q;g.fillRect(0,0,w,h);g.fillStyle='#f4f2dc';g.beginPath();g.arc(170,80,30,0,7);g.fill();g.fillStyle='#0b1626';for(let i=0;i<7;i++)g.fillRect(i*40-8,h-R(50,120),34,130)})}),0,1.75,-2.985);
for(const q of[-1,0,1])box(room,.05,1.25,.06,trim,q*.49,1.75,-2.97);for(const q of[-1,0,1])box(room,1.03,.05,.06,trim,0,1.75+q*.6,-2.97);
const cu=cloth(0x8a3440);for(const q of[-1,1])for(let i=0;i<4;i++)add(room,new T.CylinderGeometry(.05,.06,1.55,14),cu,q*(.55+i*.075),1.68,-2.9);
const so=new T.Group();so.position.set(-.02,0,-2.25);room.add(so);const sc=cloth(0x3f7f78);box(so,1.7,.35,.8,sc,0,.28,0,.08);box(so,1.7,.75,.25,sc,0,.6,-.32,.1);for(const q of[-1,1])box(so,.22,.6,.85,sc,q*.85,.36,0,.09);for(const q of[-1,1])box(so,.72,.16,.6,sc,q*.37,.5,.05,.06);const pi=box(so,.38,.38,.14,cloth(0xe0a040),.5,.75,-.05,.06);pi.rotation.set(-.3,0,.2);
const lp=new T.Group();lp.position.set(-3.0,0,-2.5);room.add(lp);add(lp,new T.CylinderGeometry(.015,.015,1.5,12),mat(0x333333,{metalness:1,roughness:.3}),0,.75,0);add(lp,new T.CylinderGeometry(.14,.16,.03,24),mat(0x333333),0,.015,0);add(lp,new T.CylinderGeometry(.15,.24,.3,32,1,true),new T.MeshBasicMaterial({color:0xffc878,side:T.DoubleSide}),0,1.6,0).castShadow=false;
const po=new T.Group();po.position.set(2.75,0,-2.55);room.add(po);add(po,new T.CylinderGeometry(.18,.13,.34,28),mat(0xd8cdb8),0,.17,0);for(let i=0;i<13;i++){const m=add(po,leafG(.08,R(.6,1.0)),mat(0x3a7a44,{side:T.DoubleSide}),0,.3,0);m.rotation.set(R(.1,.7),i*.5,0,'YXZ')}
const rug=add(room,new T.CylinderGeometry(1.25,1.25,.02,64),cloth(0xa0564a),0,.01,-.4);rug.scale.z=.8;
const pic=box(room,.5,.64,.04,mat(0x2a1a10),-.0+3.2,1.75,-2.97);add(room,new T.PlaneGeometry(.4,.54),mat(0xffffff,{map:tex(128,160,(g,w,h)=>{g.fillStyle='#e8c890';g.fillRect(0,0,w,h);g.fillStyle='#d8703a';g.beginPath();g.arc(64,70,30,0,7);g.fill();g.fillStyle='#4a7a5a';g.fillRect(0,110,w,60)})}),3.2,1.75,-2.945);
// Plum's kitchen, far away from the flat
const K=new T.Group();K.position.set(30,0,0);S.add(K);add(K,new T.PlaneGeometry(6,3.4),mat(0xf0a890),0,1.7,-1.9);const kt=add(K,new T.PlaneGeometry(6,.7),mat(0xffffff,{roughness:.25,map:tex(256,128,(g,w,h)=>{g.fillStyle='#fff6ea';g.fillRect(0,0,w,h);g.strokeStyle='#d9b9a0';g.lineWidth=5;for(let i=0;i<4;i++)for(let j=0;j<2;j++)g.strokeRect(i*64,j*64,64,64)},10,2.3)}),0,1.25,-1.88);
box(K,6,.07,.65,mat(0x9a6a42),0,.92,-1.6);box(K,6,.88,.6,mat(0x4f9a94),0,.44,-1.6);for(let i=-3;i<4;i++)box(K,.62,.7,.02,mat(0x5cb0a8),i*.68,.48,-1.29);
for(const[x,c,h]of[[-.75,0xd8453a,.24],[-.55,0xf0b030,.19],[.85,0xffffff,.28]])add(K,new T.CylinderGeometry(.08,.08,h,28),mat(c,{roughness:.2}),x,.955+h/2,-1.65);box(K,2.4,.05,.3,mat(0x9a6a42),0,1.95,-1.75);for(let i=0;i<7;i++)add(K,new T.CylinderGeometry(.06,.045,.13,22),mat([0xe05a4a,0xf5c050,0x4a90b0,0xffffff][i%4],{roughness:.2}),-.95+i*.31,2.04,-1.72);
const kf=add(K,new T.PlaneGeometry(6,6),mat(0xb08a68),0,0,0);kf.rotation.x=-Math.PI/2;
// props: phones, milk, key
const phoneTex=(a,b)=>tex(512,1024,(g,w,h)=>{const q=g.createLinearGradient(0,0,w,h);q.addColorStop(0,'#27407a');q.addColorStop(1,'#7a3a70');g.fillStyle=q;g.fillRect(0,0,w,h);g.textAlign='center';g.fillStyle='#fff';g.font='600 120px Montserrat';g.fillText('3:00',w/2,215);
 g.fillStyle='rgba(255,255,255,.95)';g.beginPath();g.roundRect(26,330,w-52,330,40);g.fill();g.fillStyle='#d0402a';g.beginPath();g.roundRect(56,362,64,64,16);g.fill();g.fillStyle='#fff';g.beginPath();g.moveTo(88,374);g.lineTo(110,394);g.lineTo(66,394);g.fill();g.fillRect(72,394,32,20);g.textAlign='left';g.fillStyle='#666';g.font='600 34px Montserrat';g.fillText('FRONT DOOR',140,406);g.fillStyle='#111';g.font='bold 51px Montserrat';g.fillText(a,56,515);g.fillText(b,56,592)});
const callTex=tex(256,512,(g,w,h)=>{g.fillStyle='#1c3a2a';g.fillRect(0,0,w,h)});
function phone(t){const G=new T.Group();S.add(G);box(G,.15,.3,.016,mat(0x16181c,{roughness:.2,metalness:.5}),0,0,0,.007);const s=add(G,new T.PlaneGeometry(.138,.284),new T.MeshBasicMaterial({map:t,toneMapped:false}),0,0,.0095);s.castShadow=false;G.s=s;return G}
const TX=[phoneTex('Someone has','left your house'),phoneTex('Someone has','come home')],ph=phone(TX[0]),ph2=phone(callTex);
const milk=new T.Group();S.add(milk);box(milk,.12,.2,.12,mat(0xffffff,{map:tex(256,256,(g,w,h)=>{g.fillStyle='#fdfdf8';g.fillRect(0,0,w,h);g.fillStyle='#3a80c8';g.fillRect(0,170,w,86);g.fillStyle='#1d4f8a';g.font='bold 72px Montserrat';g.textAlign='center';g.fillText('MILK',128,125)}),roughness:.4}),0,0,0,.006);const pr=add(milk,new T.CylinderGeometry(.085,.085,.118,3),mat(0xfdfdf8),0,.125,0);pr.rotation.set(0,0,Math.PI/2);pr.scale.set(.55,1,.75);box(milk,.12,.035,.012,mat(0x3a80c8),0,.18,0,.004);
// ---------------------------------------------------------------- lights
const key=new T.SpotLight(0xffd9a8,60,0,.6,.7,2);key.castShadow=true;key.shadow.mapSize.set(1536,1536);key.shadow.bias=-.0006;key.shadow.normalBias=.012;key.shadow.radius=5;S.add(key,key.target);
const rim=new T.SpotLight(0x5f9dff,60,0,.8,.8,2);S.add(rim,rim.target);const fill=new T.PointLight(0x7fa8ff,2,0,2);S.add(fill);const lampL=new T.PointLight(0xffa850,7,0,2);lampL.position.set(-3,1.6,-2.2);S.add(lampL);const out=new T.SpotLight(0x8fc0ff,0,0,.5,.6,2);out.position.set(1.5,2.6,-6);out.target.position.set(1.4,.4,-1);out.castShadow=true;out.shadow.mapSize.set(1024,1024);out.shadow.bias=-.001;S.add(out,out.target);
function light(p,ki,kc,rp,ri,rc,fi,off=[-1.1,1.5,2.0]){key.position.set(p[0]+off[0],p[1]+off[1],p[2]+off[2]);key.target.position.set(...p);key.intensity=ki*.62;key.color.set(kc);rim.position.set(p[0]+rp[0],p[1]+rp[1],p[2]+rp[2]);rim.target.position.set(...p);rim.intensity=ri;rim.color.set(rc);fill.position.set(p[0]+1.2,p[1]+.1,p[2]+1.8);fill.intensity=fi}
function shot(a,b,ta,tb,fa,fb,k){const l=(p,q)=>p.map((v,i)=>mix(v,q[i],k));cam.position.set(...l(a,b));cam.fov=mix(fa,fb,k);cam.lookAt(...l(ta,tb));cam.updateProjectionMatrix()}
// ---------------------------------------------------------------- the film
export function frame(D,n){const t=n/24,L=D.lines,E=w=>{const e=D.env[w];return((e[n]||0)*2+(e[n-1]||0)+(e[n+1]||0))/4};
 const st=L.map((q,i)=>i==0?0:i==8?L[7].b+.3:i==6?q.a-.55:i==5?q.a-.85:q.a-.12);let s=0;for(let i=0;i<L.length;i++)if(t>=st[i])s=i;const g=t-st[s],end=(st[s+1]||D.dur)-st[s],u=g/end,q=L[s],tl=t-q.a;
 for(const c of[lemon,plum,banana])c.g.visible=false;ph.visible=ph2.visible=milk.visible=false;out.intensity=0;lampL.intensity=7;front.P.rotation.y=0;closet.P.rotation.y=0;front.tb.rotation.z=0;front.kn.rotation.z=0;S.environmentIntensity=.12;so.visible=!(s==3||s==5||s==12);K.visible=s==2||s==4;room.visible=!K.visible;
 const bl=(o=0)=>{const p=(t+o)%2.7;return p<.16?Math.sin(p/.16*Math.PI):0},w1=Math.sin(t*1.7),w2=Math.sin(t*2.9+1),tr=Math.sin(t*47)*.004;
 const hold=(c,p,off,rot)=>{c.g.updateMatrixWorld(true);const v=V(...off).applyMatrix4(c.g.matrixWorld);p.visible=true;p.position.copy(v);p.rotation.set(rot[0],rot[1]+c.g.rotation.y,rot[2])};
 const mo=E('lemon'),mp=E('plum'),mb=E('banana');
 if(s==0||s==6){                                                    // phone close-up
  const bz=g<.42?Math.sin(g*160)*.006:0;const P=[.25,1.0,-.5];ph.s.material.map=TX[s==0?0:1];lemon.set({x:.25,z:-1.02,pitch:.25,lid:.0,brow:.8,ang:.35,gy:-.45,hr:[.045,1.0,.36],hl:[-.09,.93,.38],hrr:[-.5,0,.35],hrl:[-.45,0,-.5],curl:.9,open:.2,round:1});
  ph.visible=true;ph.position.set(.25+bz,1.045,-.6);ph.rotation.set(-.32,0,-.04+bz*2);lemon.arms.forEach(a=>{});
  shot([.25,1.22,.42],[.25,1.18,.2],[.25,1.0,-.6],[.25,1.015,-.6],30,30,sm(u));light([.25,1.1,-.7],14,0xffc890,[1.4,1,-1],25,0x5f9dff,1.6)}
 else if(s==1){const jump=sm(g/.12)*(1-sm((g-.12)/.25))*.05;
  lemon.set({x:.25,z:-1,y:jump,ry:-.1,yaw:-.05+w1*.03,pitch:mix(.3,-.03,sm(g/.2)),roll:w2*.02,open:mo,round:.4,smile:-.5,lid:bl(1)*.9-.15,brow:1.1,ang:.35,gx:mix(0,-.1,u),hr:[.3,1.02+mo*.05,.32],hl:[-.33,1.0+mo*.07,.3],hrr:[0,0,.1],hrl:[-.2,.4,.3],curlR:.9,curl:.15});hold(lemon,ph,[.3,1.09,.37],[-.2,2.6,.1]);
  shot([.0,1.42,1.55],[.05,1.43,1.15],[.24,1.33,-1],[.24,1.37,-1],30,30,sm(u));light([.25,1.35,-1],30,0xffc890,[1.5,1,-1.2],45,0x5f9dff,3)}
 else if(s==2||s==4){const urg=s==4;S.environmentIntensity=.22;
  plum.set({x:30,z:-.3,ry:urg?-.28:.22,yaw:(urg?.18:-.12)+w1*.05,pitch:-.02+mp*.06,roll:(urg?-.07:.07)+w2*.02,open:mp,round:.25,smile:-.15,lid:bl(.4)*1,brow:.5+mp*.5,ang:urg?-.2:.3,gx:urg?.1:-.1,hr:[.27,1.27,.13],hl:[-.27,1.0+mp*.12+w2*.02,.33],hrr:[.0,-.7,.35],hrl:[-.3,.3,.15],curlR:.7,curl:urg?.9:.2});if(urg)plum.arms[0].fi[3][0].rotation.x=plum.arms[0].fi[3][1].rotation.x=0;hold(plum,ph2,[.335,1.35,.09],[.0,1.2,-.12]);
  shot([urg?30.2:29.8,1.42,1.9],[urg?30.15:29.85,1.42,1.6],[30,1.34,-.3],[30,1.36,-.3],30,30,sm(u));light([30,1.3,-.3],34,0xfff0dc,[-1.6,1,-1],30,0xffa0c0,3.5)}
 else if(s==3){closet.P.rotation.y=-1.75*sm(g/.45+.45);const look=sm((tl-1.7)/.35);
  lemon.set({x:-.92,z:-2.3,ry:mix(-.55,.1,look),yaw:mix(-.5,.05,look),pitch:.02,roll:w2*.02,open:mo,round:.2,smile:-.3,lid:bl(.9),brow:.6,ang:.35,gx:mix(-.3,0,look),hl:[-.34-.05*look,1.05+mo*.05,.22],hr:[.3,.62,.12],hrl:[-.2,0,.5],curl:.12});
  shot([-1.05,1.4,1.7],[-1.15,1.38,1.25],[-1.3,1.18,-2.8],[-1.32,1.2,-2.8],31,31,sm(u));light([-1.4,1.2,-3],44,0xffd0a0,[2,1,1],14,0x5f9dff,4,[.4,1.2,3.0])}
 else if(s==5){const turn=sm((tl+.12)/.3),k=sm((g-.12)/.2);front.tb.rotation.z=1.57*k;
  lemon.set({x:.98,z:-2.45,ry:mix(2.35,.35,turn),yaw:mix(.25,-.2,turn),pitch:-.02,roll:-.05*turn+w2*.01,open:mo,smile:mix(-.3,.7,turn),lid:bl(2.2)*.8+.12*turn,brow:.35,ang:.25*(1-turn)+.05,hr:mix(0,1,turn)>.5?[.12,.98,.2]:[.02,1.12,.42],hl:turn>.5?[-.3,.6,.12]:[.0,1.15,.42],curl:.3,y:-.02*turn});
  shot([.9,1.42,.75],[1.05,1.42,.35],[1.2,1.25,-2.7],[1.15,1.33,-2.7],29,29,sm(u));light([1.2,1.3,-2.6],46,0xffd0a0,[-2,1,.8],12,0x5f9dff,3,[-.6,1.2,2.8])}
 else if(s==7){const fr=sm((tl-.2)/.8);
  lemon.set({x:.25,z:-1,ry:-.05,yaw:.02+tr*2,pitch:-.02,roll:tr*3,y:-.02*fr,open:mo+(tl>1.3?.12:0),round:.7,smile:-.8,lid:-.2+bl(1.7)*.8,brow:1.25,ang:.45,gx:mix(0,.55,sm((tl-1.15)/.15)),hr:[.1,.98+tr,.28],hl:[-.1,.97-tr,.28],hrr:[-.2,0,.5],hrl:[-.2,0,-.5],curl:.8});
  shot([.12,1.4,1.1],[.2,1.41,.45],[.25,1.33,-1],[.25,1.3,-1],30,30,sm(u));light([.25,1.35,-1],17,0xffb880,[1.4,.8,-1],70,0x5f9dff,2.4,[-1.3,.5,1.7])}
 else if(s==8){const o=sm((g-.62)/1.0),kk=sm((g-.08)/.14);lampL.intensity=2.5;front.tb.rotation.z=1.57*(1-kk);front.kn.rotation.z=-1.2*sm((g-.3)/.2);front.P.rotation.y=1.7*o;out.intensity=150*o;
  banana.set({x:1.5,z:-3.9+.8*sm((g-.95)/1.05),yaw:w1*.02,pitch:.1,roll:.1*sm((g-1.4)/.8),open:mb,smile:.75,lid:.22,low:.3,brow:-.35,ang:-.35,hr:[.14,1.42,.42],hl:[-.36,.75,.08],hrr:[0,0,.1],curlR:.9,curl:.25});
  banana.g.visible=g>.62;if(g<.62)shot([1.0,1.3,-1.75],[1.02,1.28,-1.95],[1.12,1.13,-3],[1.12,1.13,-3],30,30,g/.62);else shot([1.15,1.15,1.7],[1.25,1.25,.9],[1.5,1.32,-3],[1.5,1.5,-3],31,31,sm((g-.62)/(end-.62)));
  light([1.4,1.5,-3.1],g<.62?16:mix(4,26,sm((g-1.2)/.8)),0xffc090,[-.6,1,-3],0,0x8fc0ff,g<.62?1.5:.7,[-1.4,.2,2.4])}
 else if(s==9){lemon.set({x:.25,z:-1,ry:.35,yaw:.2,pitch:-.12,roll:tr*3,open:mo*1.1+.08,round:.3,smile:-.6,lid:-.25,brow:1.35,ang:.4,gx:.15,gy:.15,hr:[.3,1.1+tr,.3],hl:[-.24,1.12-tr,.32],hrr:[-.3,0,-.1],hrl:[-.3,0,.1],curl:.12});
  shot([.55,1.55,1.0],[.52,1.55,.8],[.27,1.36,-1],[.27,1.36,-1],31,31,sm(g/.3));light([.25,1.35,-1],24,0xffb880,[1.4,.8,-1],70,0x5f9dff,3)}
 else if(s==10||s==11){const m=s==11;lampL.intensity=9;const pt=!m?sm((tl-.15)/.3)*(1-sm((tl-1.7)/.4)):0;
  banana.set({x:.9,z:-1.7,ry:-.12,lean:m?0:.1,yaw:-.08+w1*.04,pitch:m?.04:.1,roll:(m?-.14:.1)+w2*.02,open:mb,smile:.8,lid:.18+bl(m?.6:1.4)*.8,low:.3,brow:-.3+(m?.7:0),ang:m?.15:-.3,gx:-.05,hr:m?[.2,mix(1.1,1.42,sm(g/.35)),.4]:[.38,.8,.1],hl:pt>.0?[mix(-.36,-.5,pt),mix(.75,1.3,pt),.2]:[-.36,.75,.08],hrr:m?[-.2,0,.3]:null,curlR:m?.75:.3,curl:.25});
  if(m)hold(banana,milk,[.17,mix(1.17,1.49,sm(g/.35)),.46],[0,.15,.05+w2*.03]);
  if(m)shot([.75,1.72,1.35],[.78,1.72,1.1],[.93,1.6,-1.7],[.93,1.62,-1.7],30,30,sm(u));else shot([.6,1.45,.9],[.7,1.6,.2],[.9,1.83,-1.6],[.9,1.88,-1.6],30,30,sm(u));
  light([.9,1.8,-1.5],m?44:26,m?0xffc890:0xffa860,[1.4,.8,-1.1],70,0x5f9dff,m?3:1.6,m?[-1.1,.9,2.2]:[-.9,-.75,1.5])}
 else{const c=sm((t-q.b-.3)/.85);closet.P.rotation.y=-1.7*(1-c);lampL.intensity=6;
  banana.set({x:-1.6,z:-3.5,lean:.03,yaw:.1,pitch:.05,roll:.14,open:mb,smile:.95,lid:.15+bl(.2)*.8,low:.3,brow:0,ang:-.2,gx:.12,hr:[.22,1.35+.0*w1,.35],hl:[-.16,.95,.32],hrr:[0,0,Math.sin(t*7)*.3],curlR:.08+.25*(Math.sin(t*7)*.5+.5),curl:.8});if(c<.99)hold(banana,milk,[-.13,1.05,.39],[0,.1,0]);else banana.g.visible=false;
  const lk=sm((t-q.b-1.35)/.4);lemon.set({x:-.72,z:-2.0,ry:mix(-.5,.02,lk),yaw:mix(-.35,-.0,lk),pitch:tr*2,roll:tr*3,open:.16+.1*lk,round:.9,smile:-.8,lid:-.2+(lk>.95?bl(t<0?0:.0)*.9:0),brow:1.2,ang:.42,gx:mix(-.35,0,lk),hr:[.28,.7,.1],hl:[-.28,.72,.12],curl:.5});
  shot([-1.05,1.42,2.3],[-1.05,1.42,1.95],[-1.18,1.22,-2.8],[-1.16,1.24,-2.8],31,30,sm(u));light([-1.3,1.4,-3],50,0xffd0a0,[2,1,1],22,0x5f9dff,4,[.5,1.0,3.2])}
 ren.render(S,cam);return ren.domElement.toDataURL('image/jpeg',.93)}
window.frame=frame;window.ready=true;
