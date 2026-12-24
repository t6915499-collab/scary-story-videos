"""Frames + captions + sound -> build/sample.mp4   (or: finish.py sheet)"""
import re,json,sys,subprocess,glob
sys.path.insert(0,'kit');from draw import *
J=json.load(open('build/t3d.json'));L=J['lines'];COL=dict(lemon=(1,.87,.25),plum=(.93,.66,1),banana=(1,.36,.26),phone=(1,1,1))
def cap(t,col):
    s,c=surf(W,330,C.FORMAT_ARGB32);c.select_font_face('Montserrat',0,1);z=92;ws=t.split();c.set_font_size(z)
    ls=[t] if c.text_extents(t)[2]<900 else [' '.join(ws[:(len(ws)+1)//2]),' '.join(ws[(len(ws)+1)//2:])]
    for i,l in enumerate(ls):
        w=c.text_extents(l)[4];c.move_to((W-w)/2,165+z*.35+(i-(len(ls)-1)/2)*z*1.12);c.text_path(l);c.set_line_join(1);c.set_source_rgba(0,0,0,.92);c.set_line_width(20);c.stroke_preserve();c.set_source_rgb(*col);c.fill()
    a=arr(s);return a[...,:3],cv2.cvtColor(255-a[...,3],cv2.COLOR_GRAY2BGR)
CAP=[]
for q in L:
    g=[]
    for sn in re.findall(r'[^.?!]+[.?!]',q['text']):
        ws=sn.split();k=max(1,math.ceil(len(ws)/4));g+=[ws[len(ws)*i//k:len(ws)*(i+1)//k] for i in range(k)]
    n=[sum(len(w)+1.5+(4 if w[-1] in '.,?!' else 0) for w in x) for x in g];t=q['a']
    for x,m in zip(g,n):d=(q['b']-q['a'])*m/sum(n);CAP.append([t,t+d,cap(' '.join(x),COL[q['who']])]);t+=d
    CAP[-1][1]+=.2
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);v=1-.6*np.clip((xx/W-.5)**2*1.5+(yy/H-.45)**2*1.6,0,1);VIG=cv2.merge([(v*255).astype(np.uint8)]*3)
rng=np.random.default_rng(1);GR=[cv2.merge([cv2.resize(rng.integers(0,9,(H//2,W//2),np.uint8),(W,H))]*3) for _ in range(6)]
def comp(i,p='build/f3d/%05d.jpg'):
    t=i/24;f=cv2.resize(cv2.imread(p%i),(W,H),interpolation=cv2.INTER_LANCZOS4);b=cv2.GaussianBlur(f,(0,0),1.6);f=cv2.addWeighted(f,1.35,b,-.35,0)
    gl=cv2.resize(cv2.GaussianBlur(cv2.resize(cv2.subtract(f,(165,)*3+(0,)),(W//8,H//8)),(0,0),9),(W,H));f=cv2.add(f,cv2.convertScaleAbs(gl,alpha=.5))
    f=cv2.add(cv2.multiply(f,VIG,scale=1/255),GR[i%6])
    if t>J['dur']-.35:f=cv2.convertScaleAbs(f,alpha=max(0,(J['dur']-t)/.35))
    for a,b2,(q,m) in CAP:
        if a<=t<b2:f[1230:1560]=cv2.add(cv2.multiply(f[1230:1560],m,scale=1/255),q);break
    return f
if __name__=='__main__':
    if sys.argv[1:]==['sheet']:
        fs=sorted(int(x[-9:-4]) for x in glob.glob('build/f3d/s*.jpg'));o=[cv2.resize(comp(i,'build/f3d/s%05d.jpg'),(360,640),interpolation=cv2.INTER_AREA) for i in fs];o+=[o[0]*0]*(-len(o)%5);cv2.imwrite('build/sheet3d.jpg',np.vstack([np.hstack(o[i:i+5]) for i in range(0,len(o),5)]))
    else:
        p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 24 -i - -i build/mix3d.wav -c:v libx264 -b:v 11M -maxrate 16M -bufsize 22M -preset medium -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000 -c:a aac -b:a 192k -shortest -movflags +faststart build/sample.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(int(J['dur']*24)):p.stdin.write(comp(i).tobytes())
        p.stdin.close();assert p.wait()==0
