import json,sys,subprocess,importlib.util,os
from draw import *
def load(p):
    s=importlib.util.spec_from_file_location('ep',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
ep=load(sys.argv[1]);J=json.load(open('build/t.json'));L=J['lines'];D=J['dur'];BG=ep.scenes();NS=len(BG)
# captions
def cap(t,big):
    s,c=surf(W,330,C.FORMAT_ARGB32);c.select_font_face('Montserrat',0,1);z=132 if big else 88;ws=t.split();c.set_font_size(z)
    lines=[t] if c.text_extents(t)[2]<900 else [' '.join(ws[:(len(ws)+1)//2]),' '.join(ws[(len(ws)+1)//2:])]
    for i,l in enumerate(lines):
        w=c.text_extents(l)[4];c.move_to((W-w)/2,165+z*.35+(i-(len(lines)-1)/2)*z*1.12);c.text_path(l);c.set_line_join(1);c.set_source_rgba(0,0,0,.9);c.set_line_width(18);c.stroke_preserve();c.set_source_rgb(*((1,.27,.2) if big else (1,1,1)));c.fill()
    a=arr(s);return a[...,:3],cv2.cvtColor(255-a[...,3],cv2.COLOR_GRAY2BGR)
CAP=[]
for q in L:
    ws=q['text'].split();big=len(ws)==1;g=[];cur=[]
    for i,w in enumerate(ws):
        cur.append(w)
        if len(cur)==3 or w[-1] in'.,':g.append(cur);cur=[]
    if cur:g.append(cur)
    if len(g)>1 and len(g[-1])==1 and g[-2][-1][-1] not in '.,':x=g.pop();g[-1]+=x
    n=[sum(len(w)+1.5+(4 if w[-1] in'.,' else 0) for w in x) for x in g];t=q['a']
    for x,m in zip(g,n):
        d=(q['b']-q['a'])*m/sum(n);CAP.append([t,t+d,cap(' '.join(x),big)]);t+=d
for a,b in zip(CAP,CAP[1:]):a[1]=min(b[0],a[1]+.25)
ST=[0]+[next(q['a'] for q in L if q['scene']==s)-.25 for s in range(1,NS)]+[D]
rng=np.random.default_rng(1);GR=[cv2.resize(rng.integers(0,20,(H//2,W//2),np.uint8),(W,H)) for _ in range(8)];GR=[cv2.merge([g]*3) for g in GR]
yy,xx=np.mgrid[0:H//4,0:W//4].astype(np.float32);v=1-.75*np.clip(((xx/(W/4)-.5)**2*1.7+(yy/(H/4)-.47)**2*1.9),0,1)**.9
VIG=cv2.merge([cv2.resize((v*255).astype(np.uint8),(W,H))]*3)
Z=getattr(ep,'ZOOM',[(.92,1.0) if i%2==0 else (1.0,.92) for i in range(NS)])
EFF=getattr(ep,'effect',None);T0={q['text']:q['a'] for q in L};T1={q['text']:q['b'] for q in L}
def frame(t):
    s=max(i for i in range(NS) if t>=ST[i]);u=(t-ST[s])/(ST[s+1]-ST[s]);b=BG[s];z=Z[s][0]+(Z[s][1]-Z[s][0])*u;cx,cy=BW/2,BH/2
    if EFF:b=EFF(s,t-ST[s],t,b,dict(start=T0,end=T1,dur=D))
    sh=(2*math.sin(t*1.3),2*math.sin(t*1.7))
    f=cv2.warpAffine(b,np.float32([[z,0,W/2-z*cx+sh[0]],[0,z,H/2-z*cy+sh[1]]]),(W,H),flags=cv2.INTER_LINEAR)
    f=cv2.multiply(f,VIG,scale=1.3/255*(1+.03*math.sin(t*11)*math.sin(t*4.3)));f=cv2.subtract(cv2.add(f,GR[int(t*F)%8]),(8,8,8,0))
    e=min((t-ST[s])/.25 if s else 1,(ST[s+1]-t)/.25)
    if s==NS-1:e=min((t-ST[s])/.05,1) if t<D-.45 else 0
    if e<1:f=cv2.convertScaleAbs(f,alpha=max(0,e))
    for a,b2,(p,m) in CAP:
        if a<=t<b2 :
            r=f[1210:1540];f[1210:1540]=cv2.add(cv2.multiply(r,m,scale=1/255),p)
    return f
if len(sys.argv)>2:
    o=[cv2.resize(frame(float(x)),(360,640),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]];k=5;o+=[o[0]*0]*(-len(o)%k)
    cv2.imwrite('build/sheet.jpg',np.vstack([np.hstack(o[i:i+k]) for i in range(0,len(o),k)]))
else:
    p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {F} -i - -c:v libx264 -crf 24 -preset veryfast -pix_fmt yuv420p build/tmp.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(int(D*F)):p.stdin.write(frame(i/F).tobytes())
    p.stdin.close();assert p.wait()==0;os.rename('build/tmp.mp4','build/pic.mp4')
