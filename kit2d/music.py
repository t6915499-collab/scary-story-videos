"""music.py: composes and plays the background song of an episode. Everything is synthesised here, nothing is sampled or copied.
sound.py calls song(E, T, D): E = story.py, T = timed lines, D = length in seconds -> (beat, tune, sections); beat and tune are stereo arrays (2, N).
How to write a SONG for a story: see README.md, "The song"."""
import re,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve,lfilter
R=48000
NOTE={n:i for i,n in enumerate(('C','C#','D','D#','E','F','F#','G','G#','A','A#','B'))}
SCALES=dict(minor=(0,2,3,5,7,8,10),harmonic=(0,2,3,5,7,8,11),dorian=(0,2,3,5,7,9,10),phrygian=(0,1,3,5,7,8,10),hijaz=(0,1,4,5,7,8,10),byzantine=(0,1,4,5,7,8,11),
 hungarian=(0,2,3,6,7,8,11),japan=(0,1,5,7,8),hirajoshi=(0,2,3,7,8),pelog=(0,1,3,7,8),pentatonic=(0,3,5,7,10))
# the song used when a story brings none of its own
DEFAULT=dict(root='A',scale='harmonic',bpm=136,folk='musicbox',perc='frame',gain=1.,plan=None,
 hook="1-1-5---4-3-2--- 2-2-6---5-4-3--- 3-3-8---7-6-5--- 5-4-3-2-1-------",hook2="8---7-6-5------- 6---5-4-3------- 4---3-2-1-2-3--- 2-----7,-1-------",bass="1 4 3/6 5/1")
# ---------- small tools
def sec(d):return np.arange(max(1,int(d*R)))/R
def flt(x,k,f,n=2):return sosfilt(butter(n,f,k,fs=R,output='sos'),x)
lp=lambda x,f,n=2:flt(x,'low',f,n);hp=lambda x,f,n=2:flt(x,'high',f,n);bp=lambda x,a,b,n=2:flt(x,'band',[a,b],n)
hz=lambda m:440*2**((np.asarray(m,float)-69)/12)
def put(bus,x,t,g=1.,pan=0.):                    # mix a mono or stereo sound into a stereo bus at time t
    i=int(round(t*R));x=np.atleast_2d(x);a=max(0,-i);i=max(0,i);x=x[:,a:a+max(0,bus.shape[1]-i)]
    if x.shape[1]:l,r=np.cos((pan+1)*np.pi/4)*1.414,np.sin((pan+1)*np.pi/4)*1.414;bus[0,i:i+x.shape[1]]+=x[0]*g*l;bus[1,i:i+x.shape[1]]+=x[-1]*g*r
def osc(f,ph=0.):                                 # clean (band-limited) saw wave; f = Hz for every sample
    d=f/R;p=(np.cumsum(d)+ph)%1.;x=2*p-1;a=p<d;t=p[a]/d[a];x[a]-=t+t-t*t-1;b=p>1-d;t=(p[b]-1)/d[b];x[b]-=t*t+t+t+1;return x
def fade(x,a=.002,b=.01):
    n=x.shape[-1];i,j=min(n,int(a*R)),min(n,int(b*R));x=x.copy();x[...,:i]*=np.linspace(0,1,i);x[...,n-j:]*=np.linspace(1,0,j);return x
def ground(E):return float(hz(28+(NOTE[{**DEFAULT,**(getattr(E,'SONG',None) or {})}['root']]-4)%12))      # lowest note of the song, the hum of the night is tuned to it
# ---------- notes. One character = one sixteenth: 1-9 note of the scale, ' octave up, , octave down, # b half a tone, - hold, . rest
def steps(s):
    out=[];n=0
    for d,mods in re.findall(r"([1-9\-.])([',#b]*)",re.sub(r"[\s|]","",s)):
        if d=='-':
            if out and out[-1][0]+out[-1][1]==n:out[-1][1]+=1
        elif d!='.':out.append([n,1,int(d),12*mods.count("'")-12*mods.count(",")+mods.count('#')-mods.count('b')])
        n+=1
    return out,max(16,(n+15)//16*16)
def semi(deg,sc):return sc[(deg-1)%len(sc)]+12*((deg-1)//len(sc))
def curve(notes,L,glide=.012,vib=14.,att=.005,rel=.03,sus=.75):    # pitch (midi) and loudness of a melody; notes = (start, length, midi)
    n=int(L*R);m=np.zeros(n);a=np.zeros(n);v=np.zeros(n)
    for t,d,p in sorted(notes):
        i=int(t*R);j=min(n,i+int(d*R))
        if i>=n:break
        q=np.arange(j-i)/R;m[i:]=p;e=np.minimum(1,q/att)*(sus+(1-sus)*np.exp(-q/.09));a[i:j]=e;k=min(n-j,int(rel*7*R));a[j:]=0
        if k>0 and len(e):a[j:j+k]=e[-1]*np.exp(-np.arange(k)/(rel*R))
        v[i:]=0
        if d>.3:v[i:j]=np.sin(2*np.pi*5.6*q)*np.clip((q-.14)/.22,0,1)*vib/100
    if notes:m[:int(min(x[0] for x in notes)*R)+1]=sorted(notes)[0][2]
    k=np.exp(-1/(glide*R));m=lfilter([1-k],[1,-k],m,zi=[k*m[0]])[0]+v;w=np.hanning(int(.005*R));return m,np.convolve(a,w/w.sum(),'same')
# ---------- electronic instruments
def lead(notes,L,bright=5200,top=.3,fifth=.22,rng=None):            # wide stack of detuned saws, the voice of the drop
    m,a=curve(notes,L);out=np.zeros((2,len(m)))
    for cents,pan,g in((-13,-.9,.6),(-8,.6,.8),(-3.5,-.4,.9),(0,0,1.),(4,.4,.9),(8.5,-.6,.8),(13.5,.9,.6)):put(out,osc(hz(m+cents/100),rng.random()),0,g*.2,pan)
    for cents,pan in((-7,-.7),(0,0),(7,.7)):put(out,osc(hz(m+12+cents/100),rng.random()),0,top*.2,pan)
    if fifth:
        for cents,pan in((-5,.5),(6,-.5)):put(out,osc(hz(m+7+cents/100),rng.random()),0,fifth*.2,pan)
    f=hz(m-12);p=rng.random();put(out,(osc(f,p)-osc(f,p+.5))*.045,0)
    return np.tanh(hp(lp(out,bright),190)*a*1.5)*.62
def kick(f0,soft=0):
    q=sec(.36);f=f0+(230-f0)*np.exp(-q/.017)+(0 if soft else 1300)*np.exp(-q/.0035);x=np.sin(2*np.pi*np.cumsum(f)/R)*np.minimum(1,q/.0008)*(1-np.clip((q-.15)/.17,0,1)**1.5)*(.42+.58*np.exp(-q/.075))
    if soft:return lp(x,170)*.9
    return lp(np.tanh(2.3*x),6500)*(.78+.5*np.exp(-q/.028))+hp(np.random.default_rng(3).standard_normal(len(q)),2500)*np.exp(-q/.0028)*.24
def bassnote(m,d):
    q=sec(d+.03);f=np.full(len(q),hz(m));w=osc(f)*.55+osc(f*1.006,.4)*.45+(osc(2*f,.2))*.35;e=np.exp(-q/.07);x=lp(w,330)+(lp(w,2100)-lp(w,330))*e*.9+np.sin(2*np.pi*f*q)*.55
    return fade(np.tanh(hp(x,38)*1.5)*.62,.003,.03)
def synpluck(m,d=.24):
    q=sec(d);f=np.full(len(q),hz(m));w=osc(f)+osc(f*1.007,.3)-osc(f*.5,.6)*.4;e=np.exp(-q/.045);return fade((lp(w,650)+(lp(w,4800)-lp(w,650))*e)*np.exp(-q/.11)*.34,.002,.02)
def clap(rng):
    q=sec(.34);n=lambda:rng.standard_normal(len(q));e=sum(np.where(q>=o,np.exp(-np.clip(q-o,0,9)/k),0)*g for o,k,g in((0,.006,.7),(.011,.006,.7),(.022,.085,1.)))
    body=np.sin(2*np.pi*(190*q+2.2*(1-np.exp(-q*60))))*np.exp(-q*24)*.5;return np.stack([bp(n(),850,7800)*e*.42+body,bp(n(),850,7800)*e*.42+body])
def hat(rng,d=.04):q=sec(d*5);return hp(rng.standard_normal(len(q)),7200,3)*np.exp(-q/d)*.32
def snare(rng,p=0.):q=sec(.16);return bp(rng.standard_normal(len(q)),1000+900*p,9000)*np.exp(-q*30)*.45+np.sin(2*np.pi*(200+140*p)*q)*np.exp(-q*42)*.5
def riser(L,m,rng):                               # noise and a tone that climb, with a drum roll that gets faster; ends in a tiny gap before the drop
    q=sec(L);k=q/L;o=np.zeros((2,len(q)));c=np.geomspace(350,9500,9)
    for ch in(0,1):
        n=rng.standard_normal(len(q))
        for j,f in enumerate(c):o[ch]+=bp(n,f*.72,min(f*1.4,20000))*np.exp(-((k*8-j)/1.05)**2)*.5
    o*=k**1.6*.62;s=lp(osc(hz(m+12*k**1.5))+osc(hz(m+.09+12*k**1.5),.5),2600)*k**2*.1;o+=s;t=0.
    while t<L-.05:u=t/L;st=L/16 if u<.5 else L/32 if u<.8 else L/64;put(o,snare(rng,u),t,.1+.42*u**1.5);t+=st
    return fade(o,.05,.07)
def boom(rng,g=1.):                               # impact on the first beat of a drop
    q=sec(2.4);x=np.sin(2*np.pi*(36*q+5.5*(1-np.exp(-q*13))))*np.exp(-q*2.7)*.75;return np.stack([hp(rng.standard_normal(len(q)),2600)*np.exp(-q*3.1)*.2*g+x*g for _ in(0,1)])
# ---------- traditional instruments
def string(m,d=1.2,t60=1.6,h=.4,pick=.13,bend=0.,buzz=0.,rng=None):   # plucked string
    f=float(hz(m));P=R/f;N=max(8,int(P-h));b=rng.uniform(-1,1,N);w=max(1,int(N*.02)+1);b=np.convolve(np.r_[b[-w:],b],np.ones(w)/w,'valid')[:N];b=b-np.roll(b,max(1,int(N*pick)));b-=b.mean();g=10**(-3*P/(R*t60));n=int(d*R*1.05)+N;o=np.empty(n+N)
    for i in range(0,n,N):o[i:i+N]=b;b=g*((1-h)*b+h*np.roll(b,1))
    q=sec(d);pos=np.cumsum(((N+h)/P)*2**(bend/1200*np.exp(-q/.05)));x=np.interp(pos,np.arange(len(o)),o)
    if buzz:x=x*(1-buzz)+np.tanh(x*6)*buzz*np.exp(-q*5)*.5
    x=x+lp(x,f*1.4)*1.8                           # the wooden body: a full tone under the bright pluck
    return fade(x,.0005,.05)
def bell(m,d,parts):q=sec(d);f=float(hz(m));return fade(sum(np.sin(2*np.pi*f*r*q+r)*g*np.exp(-q*k) for r,g,k in parts if f*r<18000),.001,.05)
def blown(notes,L,rng):                           # breathy flute
    m,a=curve([(t,d,p) for t,d,p in notes],L,.02,22,.03,.05,.9);f=hz(m);w=2*np.pi*np.cumsum(f)/R;n=rng.standard_normal(len(m));return (np.sin(w)+.3*np.sin(2*w)+.1*np.sin(3*w)+bp(n,500,4200)*.22+bp(n,3000,9000)*.06)*a*.5
def bowed(notes,L,rng,form=((300,1.),(700,.9),(1250,.7),(2700,.5)),att=.035,det=(-6,5),noise=.03,vib=20):     # fiddle, choir
    m,a=curve(notes,L,.022,vib,att,.05,.92);x=sum(osc(hz(m+c/100+.05*np.sin(2*np.pi*(4.7+.31*i)*np.arange(len(m))/R+i)),rng.random()) for i,c in enumerate(det))/len(det)**.6;x=lp(x,5200)+rng.standard_normal(len(m))*noise
    return (sum(bp(x,f*.8,f*1.25,1)*g for f,g in form)+x*.12)*a*.62
def reeds(notes,L,rng):                           # accordion
    m,a=curve(notes,L,.004,0,.022,.03,.95);return lp(sum(osc(hz(m+c/100),rng.random())-.7*osc(hz(m+c/100),rng.random()) for c in(-11,0,10)),3600)*a*.3
BELLS=dict(musicbox=(((1,1.,3.2),(2.,.16,5.),(6.27,.2,16.),(10.1,.07,30.)),1.6,12),gongs=(((1,1.,3.6),(1.51,.35,5.),(2.03,.5,5.),(2.74,.35,9.),(4.1,.2,14.),(5.4,.12,20.)),1.4,0),
 bells=(((.5,.5,1.4),(1,1.,2.),(1.19,.5,2.6),(1.5,.35,3.),(2,.6,3.4),(2.52,.25,5.),(3.01,.2,6.)),2.4,0),mbira=(((1,1.,4.5),(2.01,.25,9.),(5.42,.28,22.),(8.7,.1,40.)),1.1,0))
STRINGS=dict(koto=dict(t60=1.7,h=.36,pick=.19,bend=38),shamisen=dict(t60=.6,h=.28,pick=.13,bend=26,buzz=.35),oud=dict(t60=1.,h=.5,pick=.2,bend=16),guitar=dict(t60=1.9,h=.42,pick=.16),harp=dict(t60=2.6,h=.38,pick=.28),banjo=dict(t60=.42,h=.22,pick=.08))
def folk(kind,notes,L,rng,cache={}):              # play a melody on one of the instruments -> stereo
    o=np.zeros((2,int(L*R)));notes=[x for x in notes if x[0]<L]
    if not notes:return o
    if kind in STRINGS or kind in BELLS:
        for i,(t,d,m) in enumerate(notes):
            k=(kind,round(m,2))
            if k not in cache:
                if kind in BELLS:p,dd,up=BELLS[kind];x=bell(m+up,dd,p)
                else:x=string(m,d=1.5,rng=rng,**STRINGS[kind])
                cache[k]=x/np.sqrt(np.mean(x[:int(.25*R)]**2))*.12
            put(o,cache[k],t,1.,.25*(-1)**i)
        return o
    x=blown(notes,L,rng) if kind=='flute' else reeds(notes,L,rng) if kind=='accordion' else bowed(notes,L,rng,((730,1.),(1090,.6),(2440,.25)),.07,(-12,-5,0,6,13),.015,26) if kind=='choir' else bowed(notes,L,rng)
    v=abs(x)>1e-3;return np.stack([x,np.roll(x,int(.011*R))])/max(1e-6,np.sqrt(np.mean(x[v]**2)) if v.any() else 1)*.12
def drum(kind,c,rng):                             # hand drums: D deep, T sharp, k soft
    if kind=='taiko':
        if c=='D':q=sec(.9);return np.tanh((np.sin(2*np.pi*(64*q+2.6*(1-np.exp(-q*24))))*np.exp(-q*5.5)+lp(rng.standard_normal(len(q)),900)*np.exp(-q*42)*.9)*1.4)*.75
        q=sec(.12);g=1. if c=='T' else .5;return (np.sin(2*np.pi*1150*q)*np.exp(-q*70)+bp(rng.standard_normal(len(q)),1500,6000)*np.exp(-q*110)*.8)*.4*g
    if kind=='wood':q=sec(.12);f=dict(D=620,T=980,k=1240)[c];return (np.sin(2*np.pi*f*q)+.4*np.sin(2*np.pi*f*2.6*q))*np.exp(-q*52)*.45
    if kind=='shaker':q=sec(.1);return hp(rng.standard_normal(len(q)),5000)*np.sin(np.pi*np.minimum(1,q/.09))**2*dict(D=.34,T=.24,k=.13)[c]
    if c=='D':q=sec(.5);return (np.sin(2*np.pi*(82*q+1.1*(1-np.exp(-q*35))))*np.exp(-q*9)+lp(rng.standard_normal(len(q)),1400)*np.exp(-q*70)*.5)*.75       # frame drum
    q=sec(.14);return (bp(rng.standard_normal(len(q)),1400,6500)*np.exp(-q*48)+hp(rng.standard_normal(len(q)),8000)*np.exp(-q*24)*.3)*(.42 if c=='T' else .2)
GROOVE=dict(taiko="D..k..D.D..k.kTk",frame="D.T..kT.D..kT.kk",wood="D..T..k.D..T.k.k",shaker="DkTkDkTkDkTkDkTk")
# ---------- the plan: which part of the song plays when
MODES=('full','groove','folk','tense','box','hits','stop','last')
def sections(E,T,D,G):
    A={q['id']:q for q in T};ids=[q['id'] for q in T];raw=G['plan']
    if not raw:                                   # no plan: song from the first picture, breaks where the story is silent, drop after each break
        raw=[('intro','full'),(ids[0],'groove')];lg=[x for x in getattr(E,'MUSIC',[]) if x[0] in A][:1]
        for a,b in lg:raw+=[(a,'folk')]+([(ids[ids.index(b)+1],'groove')] if ids.index(b)+1<len(ids) else [])
        for a,b in getattr(E,'SILENT',[]):
            i=ids.index(b);raw+=[(a,'stop'),(b,'tense')]
            if i+1<len(ids):raw+=[(ids[i+1],'full')]
        raw+=[(ids[-1]+':b','full'),(ids[-1]+':b','stop',dict(at=max(1.,D-T[-1]['b']-1.7)))]
    out=[]
    for x in raw:
        w,m,o=x[0],x[1],(x[2] if len(x)>2 else {});assert m in MODES,'SONG plan: unknown part %r, use one of %s'%(m,MODES)
        i,_,s=w.partition(':');assert i=='intro' or i in A,'SONG plan: no line called %r'%i
        t=0. if i=='intro' else A[i]['b'] if s=='b' else A[i]['a']-.15+(A[i].get('w',[0])[int(s)] if s else 0);out.append(dict(t=max(0.,t+o.get('at',0.)),mode=m,o=o,id=i))
    out.sort(key=lambda s:s['t'])
    for i,s in enumerate(out):s['e']=out[i+1]['t'] if i+1<len(out) else D
    return [s for s in out if s['e']-s['t']>.05]
def song(E,T,D):
    G={**DEFAULT,**(getattr(E,'SONG',None) or {})};rng=np.random.default_rng(11)
    for k,ok in (('scale',SCALES),('root',NOTE),('folk',[*STRINGS,*BELLS,'flute','fiddle','accordion','choir']),('perc',[*GROOVE,'none'])):assert G[k] in ok,'SONG: %s=%r does not exist, use one of %s'%(k,G[k],', '.join(ok))
    sc=SCALES[G['scale']];pc=NOTE[G['root']];LO=28+(pc-4)%12;HI=62+(pc-2)%12;B=60/G['bpm'];st=B/4;bar=4*B;N=int(D*R)+1
    hA,nA=steps(G['hook']);hB,nB=steps(G['hook2'] or G['hook']);bl=lambda x:[[int(y) for y in z.split('/')] for z in x.split()];bA=bl(G['bass']);bB=bl(G.get('bass2') or G['bass']);kf=float(hz(LO))
    while kf>62:kf*=.75
    Z=lambda:np.zeros((2,N),np.float32);kk,ba,dr,ld,pl,fk,pd,fx=(Z() for _ in range(8));KT=[];A={q['id']:q for q in T};S=sections(E,T,D,G);free=('stop','tense','box','hits','last')
    K,KS=kick(kf),kick(kf,1);wide=lambda x:np.atleast_2d(x)
    for i,s in enumerate(S):                      # beats run on through full/groove/folk; after a break they start again exactly on the story's cut
        p=S[i-1] if i else None;s['ph']=0.
        if p and s['mode'] not in free and p['mode'] not in free:k=max(1,round((s['t']-p['t'])/B));s['t']=p['e']=p['t']+k*B;s['ph']=p['ph']+k*B       # ph: how far into the tune we are
    fifth=lambda d:min(range(1,len(sc)+1),key=lambda j:abs(semi(d+j,sc)-semi(d,sc)-7))
    for i,s in enumerate(S):
        m,t0,t1,up,nx=s['mode'],s['t'],s['e'],s['o'].get('up',0),(S[i+1]['mode'] if i+1<len(S) else None);L=t1-t0;prev=S[i-1]['mode'] if i else None;pat=[];chords=[]
        b=0;c=0;P=s['ph'];kb=round(P/B)
        while b*bar<P+L:                          # the tune goes A A B A and flows on when only the arrangement changes
            h,n,bs=(hB,nB,bB) if c%4==2 else (hA,nA,bA)
            for z in range(n//16):
                for j,d in enumerate(bs[z%len(bs)]):k=len(bs[z%len(bs)]);chords.append(((b+z)*bar+j*bar/k-P,bar/k,d))
            pat+=[(b*bar+x*st-P,l*st,semi(d,sc)+a+up) for x,l,d,a in h];b+=n//16;c+=1
        pat=[(max(0.,t),min(t+d,L)-max(0.,t),p) for t,d,p in pat if t<L-.03 and t+d>.09];chords=[(a,l,d) for a,l,d in chords if a<L and a+l>.01];cho=lambda t:next((d for a,l,d in reversed(chords) if a<=t+1e-6),1)
        if m=='full' and i and prev in('tense','folk','box','groove','hits') and s['o'].get('riser',1):r=min(2*bar if prev=='tense' else bar,.62*(S[i-1]['e']-S[i-1]['t']));put(fx,riser(r,HI-12+up,rng),t0-r,.8)
        if m=='full':put(fx,boom(rng),t0,.62 if i else .4)
        elif m in('groove','folk') and prev in free:put(fx,boom(rng,.5),t0,.5)
        if m in('full','groove'):
            F=m=='full';nk=int(np.ceil((L-.02)/B))
            for k in range(nk):
                t=k*B;fill=F and (k+kb)%16==15 and t+B<L-.05
                if fill:
                    for j,v in enumerate((.35,.45,.6,.8)):put(dr,snare(rng,j/4),t0+t+j*st,v*.6)
                else:put(kk,K,t0+t,1. if F else .8);KT.append(t0+t)
                if (k+kb)%2 and not fill:put(dr,clap(rng),t0+t,.62 if F else .34)
                put(dr,hat(rng,.075),t0+t+2*st,.6 if F else .42,.2)
                for j in(1,3):put(dr,hat(rng,.022),t0+t+j*st,.4 if F else .2,-.25)
                d=cho(t)
                for j,l in((2,.9),(3,.8)):
                    if t+j*st<L-.02:put(ba,bassnote(LO+(semi(d,sc)%12 if semi(d,sc)%12<8 else semi(d,sc)%12-12)+up,l*st),t0+t+j*st,.9 if F else .75)
            rif=[]
            for k in range(int(np.ceil((L-.02)/(2*st)))):t=k*2*st;d=cho(t);rif.append((t,2*st,HI-12+up+semi(d+(0,0,1,0,fifth(d),0,1,0)[(k+2*kb)%8],sc)%24))
            for k,(t,d,p) in enumerate(rif):put(pl,synpluck(p),t0+t,(.55 if F else .75)*(1.15 if k%2==0 else .85),.45*(-1)**k)
            tail=.25 if nx!='stop' else .02;put(ld,fade(lead([(t,d,HI+p) for t,d,p in pat],L+tail,6200 if F else 1900,.44 if F else .16,.22 if F else 0,rng),.002,.03),t0,1. if F else .5)
            put(fk,fade(folk(G.get('drop') or G['folk'],[(t,d,HI+p) for t,d,p in pat],L+(1.4 if nx!='stop' else .05),rng),.001,.05),t0,.8 if F else 1.25)
            if F:
                w=np.zeros(int(L*R));n=len(w)
                for a,l,d in chords:
                    x0,x1=max(0,int(a*R)),min(n,int((a+l)*R))
                    if x0<n:
                        f=float(hz(HI-24+up+semi(d,sc)%12));q=np.full(x1-x0,f);w[x0:x1]+=fade(sum(osc(q*r,rng.random())*g for r,g in((1,.5),(1.004,.5),(1.4983,.4),(2.003,.3))),.01,.02)
                put(pd,lp(w,1100),t0,.2)
        elif m=='folk':
            put(fk,fade(folk(G['folk'],[(t,d,HI+p) for t,d,p in pat],L+1.4,rng),.001,.05),t0,1.7*s['o'].get('gain',1.));put(fk,fade(folk(G['folk'],[(a+j*bar/4,bar/4,HI-12+up+semi(d,sc)%12) for a,l,d in chords for j in range(int(round(l/(bar/4)))) if -.01<a+j*bar/4<L-.05],L+1.,rng),.001,.05),t0,.7*s['o'].get('gain',1.))
            g=GROOVE.get(G['perc'],'')
            for k in range(int(L/st)):
                ch=g[(k+4*kb)%16] if g else '.'
                if ch!='.':put(dr,drum(G['perc'],ch,rng),t0+k*st,.62*s['o'].get('gain',1.),.15 if ch!='D' else 0)
        elif m=='tense':                           # quiet pulse and trembling strings that swell; beats are counted back from the drop
            n=int(L*R);q=np.arange(n)/R;k=q/L;off=(L%B) if nx=='full' else 0.;tr=.55+.45*np.cos(2*np.pi*(q-off)/(2*st));o=np.zeros((2,n))
            for j,(p,g) in enumerate(((0,1.),(semi(2,sc),.55),(12,.5))):
                x=osc(np.full(n,float(hz(HI+up+p))),rng.random())+osc(np.full(n,float(hz(HI+up+p)*1.005)),rng.random());put(o,(lp(x,700)*(1-k)+lp(x,2600)*k)*tr*g*.1*(.35+.65*k**1.4),0,1.,(-.6,.6,0)[j])
            put(pd,fade(o,.4,.03),t0);c=np.full(n,float(hz(LO+up)));put(pd,fade(lp(osc(c)+osc(c*1.004,.3),260),.4,.03)*.3,t0,.6);j=0
            while off+j*B<L-.04:put(kk,KS,t0+off+j*B,(.75 if j%2==0 else .4)*(.7+.3*(off+j*B)/L));put(dr,hat(rng,.02),t0+off+j*B+2*st,.22);j+=1
        elif m=='box':                             # music box, half as fast
            x=[(2*t,2*d,HI+p) for t,d,p in pat if 2*t<L-.1];put(fk,fade(folk('musicbox',x,L+1.2,rng),.001,.3),t0,1.35)
        elif m=='hits':                            # one stab on every sentence, each lower than the last, then a run down the scale
            w=A[s['id']].get('w',[0]);w=[x+A[s['id']]['a'] for x in w];ds=[8,6,5,4,3,2,1]
            for j,x in enumerate(w[1:] if len(w)>1 else w):
                if x>t1-.1:continue
                d=ds[min(j,len(ds)-1)];p=HI+up+semi(d,sc);put(fk,folk(G['folk'],[(0,.5,p),(0,.5,p-12)],1.6,rng),x-.03,1.9);put(kk,K,x-.03,.8);put(ld,lead([(0,.16,p-12)],.5,2600,.2,.2,rng),x-.03,.8);put(dr,drum('taiko','D',rng),x-.03,.5)
            if len(w)>1:
                for j in range(9):put(fk,folk(G['folk'],[(0,.2,HI+up+semi(9-j,sc))],1.2,rng),w[-1]+.35+j*.09,1.5)
            j=0
            while j*2*st<L-.1:put(dr,hat(rng,.018),t0+j*2*st,.24 if j%2 else .34);j+=1
        elif m=='last':put(fx,boom(rng),t0,.9);put(fk,folk(G['folk'],[(0,2.,HI+up),(0,2.,HI-12+up)],min(3.,D-t0),rng),t0,1.8);put(ba,bassnote(LO+up,.5),t0,.8)
    # the kick makes room for itself: everything else ducks on every beat
    pump=np.ones(N,np.float32);q=sec(.3);v=1-.7*(1-np.clip(q/.27,0,1))**1.4
    for t in KT:
        a=int(t*R);n=min(N-a,len(v))
        if n>0:pump[a:a+n]=np.minimum(pump[a:a+n],v[:n])
    w=np.hanning(int(.006*R));pump=np.convolve(pump,w/w.sum(),'same').astype(np.float32)
    tune=(ld*1.6+pd*.95+pl*.48)*pump+fk*1.25*(.35+.65*pump)
    # echo (bounces left and right) and room
    e=bp(tune[::-1],450,4200);dl=int(3*st*R);ec=np.zeros_like(tune)
    for j,g in enumerate((.2,.12,.07,.04)):ec[:,(j+1)*dl:]+=(e if j%2==0 else e[::-1])[:,:N-(j+1)*dl]*g
    q=sec(1.7);wet=np.stack([fftconvolve(hp(lp(x,6500),330),(lambda h:h/np.sqrt((h**2).sum()))(np.r_[np.zeros(int(.014*R)),rng.standard_normal(len(q))*np.exp(-q*4.2)]))[:N] for x in (tune+ec)*.17+dr*.09+fx*.16])
    tune=(tune+ec+wet).astype(np.float32);beat=kk*.98+ba*.5*(.12+.88*pump)+dr*.95;air=fx*.8
    # a break cuts everything dead. Coming out of the beat it stops like a record
    for i,s in enumerate(S):
        if s['mode']!='stop' or not i:continue
        a=int(s['t']*R);z=min(N,int(s['e']*R));p=S[i-1]['mode']
        if p in('full','groove') and S[i-1]['e']-S[i-1]['t']>1.5 and s['o'].get('tape',1):
            n=int(.34*R);a0=a-n
            if a0>0:
                k=np.arange(n)/n;pos=np.cumsum((1-k)**1.3)
                for x in(tune,beat):
                    for ch in(0,1):x[ch,a0:a]=np.interp(pos,np.arange(n),x[ch,a0:a].copy())*(1-k**4)
        g=np.exp(-np.arange(z-a)/(.22*R)) if z>a else np.zeros(0);tune[:,a:z]*=g;air[:,a:z]*=g;n=int(.012*R);beat[:,a:z]*=np.r_[np.linspace(1,0,min(n,z-a)),np.zeros(max(0,z-a-n))]
    return beat*G['gain'],(tune+air)*G['gain'],S
