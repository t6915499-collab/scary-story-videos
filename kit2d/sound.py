"""sound.py EPISODE_DIR -> build/mix2d.wav (voice, effects and the song, finished loudness), build/t2d.json
sound.py EPISODE_DIR stems   also writes build/voice.wav, build/song.wav, build/fx.wav to check the balance"""
import sys,os,re,json,hashlib,importlib.util,numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve,lfilter
from scipy.ndimage import maximum_filter1d,minimum_filter1d
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import music
from kokoro_onnx import Kokoro
s=importlib.util.spec_from_file_location('st',sys.argv[1].rstrip('/')+'/story.py');E=importlib.util.module_from_spec(s);s.loader.exec_module(E)
R=48000;t=E.INTRO
K=[]
def tts(x,voice,speed):                            # spoken audio is kept in build/tts, so a second run only takes seconds
    os.makedirs('build/tts',exist_ok=True);f='build/tts/%s.npy'%hashlib.md5(('%s|%s|%.4f'%(x,voice,speed)).encode()).hexdigest()
    if not os.path.exists(f):
        if not K:K.append(Kokoro('build/k.onnx','build/voices.bin'))
        a,sr=K[0].create(x,voice=voice,speed=speed,lang='en-us');assert sr==24000;np.save(f,a)
    return np.load(f)
t=E.INTRO;T=[];P=[];pt=E.PITCH
def speak(say,sp,o={}):                                # o: voice, pitch, rough (monster voice), gap (seconds between sentences) -> audio, sentence starts
    pt=o.get('pitch',E.PITCH);out=[];w=[];n=0
    for x in (re.findall(r'[^.?!]+[.?!]',say) if 'gap' in o else [say]):
        a=tts(x.strip(),o.get('voice',E.VOICE),sp*1.08/pt);j=np.where(abs(a)>.01)[0];a=a[max(0,j[0]-200):j[-1]+1500]
        a=resample_poly(a,200,int(round(100*pt)))
        if o.get('rough'):
            q=np.arange(len(a))/R;a=np.tanh(a*(.86+.14*np.sin(2*np.pi*31*q))*2)*.4        # light: heavier settings made words unintelligible
        if out:g=np.zeros(int(o['gap']*R));out.append(g);n+=len(g)
        w.append(round(n/R,3));out.append(a);n+=len(a)
    a=np.concatenate(out);return a/np.sqrt(np.mean(a[abs(a)>.02]**2))*.15,w
for q in E.LINES:
    i,x,p,sp=q[:4];o=q[5] if len(q)>5 else {};a,w=speak((q[4] if len(q)>4 else None) or x,sp,o);d=len(a)/R
    T.append(dict(id=i,text=x,a=round(t,3),b=round(t+d,3),**({'w':w} if len(w)>1 else {})));P.append((t,a));t+=d+p
D=t;N=int(D*R);tt=np.arange(N)/R;r=np.random.default_rng(5);y=np.zeros(N);fx=np.zeros(N);wet=np.zeros(N);A={q['id']:q for q in T}
for at,a in P:i=int(at*R);y[i:i+len(a)]+=a[:N-i]
def band(lo,hi,n):return sosfilt(butter(2,[lo,hi],'band',fs=R,output='sos'),r.standard_normal(n))
def tm(d):return np.arange(int(d*R))/R
def thud():q=tm(.7);return np.sin(2*np.pi*(46*q+4*(1-np.exp(-q*26))))*np.exp(-q*7)*.8
def bone(f=None):
    q=tm(.16);f=f or r.uniform(850,1300);return (np.sin(2*np.pi*f*q)*np.exp(-q*55)+.6*np.sin(2*np.pi*f*2.71*q)*np.exp(-q*80)+.35*band(600,5000,len(q))*np.exp(-q*120))*.5
def many(fn,n,d):
    o=np.zeros(int((d+.4)*R))
    for _ in range(n):x=fn();i=int(r.uniform(0,d)*R);o[i:i+len(x)]+=x*r.uniform(.3,.8)
    return o
def whistle():                                   # do re mi fa sol la si
    o=[];ph=0.;fs=[1046.5,1174.7,1318.5,1396.9,1568,1760,1975.5];prev=fs[0]*.93
    for i,f in enumerate(fs):
        d=.27 if i<6 else .75;q=tm(d);g=prev+(f-prev)*(1-np.exp(-q*45));g=g*(1+.006*np.sin(2*np.pi*5.5*q)*(q>.08));
        if i==6:g*=1-.05*np.clip((q-.35)/.4,0,1)**2
        w=ph+2*np.pi*np.cumsum(g)/R;ph=w[-1];e=np.minimum(1,q/.03)*np.minimum(1,(d-q)/(.05 if i<6 else .35));o.append((np.sin(w)+.06*np.sin(2*w)+.05*band(900,3500,len(q)))*e*(.75+.25*(i%2==0)));prev=f
    return np.concatenate(o)*.3
def bark():
    q=tm(.2);f=430*np.exp(-q*5)+150;w=2*np.pi*np.cumsum(f)/R;x=np.sign(np.sin(w))*.5+np.sin(w*.5)+band(300,2500,len(q))*.9;return sosfilt(butter(2,[280,2300],'band',fs=R,output='sos'),x)*np.sin(np.pi*np.minimum(q/.2,1)**.55)*.55
def growl():q=tm(1.1);return band(70,420,len(q))*(.55+.45*np.sign(np.sin(2*np.pi*27*q)))*np.sin(np.pi*q/1.1)*.8
def crack():q=tm(.35);sw=band(500,2500,len(q))*np.clip(q/.16,0,1)**3*(q<.17)*.35;return sw+band(1200,9000,len(q))*(q>=.17)*np.exp(-np.clip(q-.17,0,9)*45)*1.4
def puff():q=tm(.8);return band(300,3500,len(q))*np.minimum(1,q/.03)*np.exp(-q*6)*.8
def creak():q=tm(1.);return np.sign(np.sin(2*np.pi*(36+30*q)*q))*band(400,1800,len(q))*np.sin(np.pi*q)*.4
def sting():q=tm(1.7);return sum(np.sin(2*np.pi*f*q*(1+.02*q)) for f in(233,247,349,370,494))*np.minimum(q/1.35,1)**2*np.minimum(1,(1.7-q)/.12)*.055
def heart():
    o=np.zeros(int(6*R));b=sosfilt(butter(2,95,fs=R,output='sos'),thud())
    for i in range(7):
        for d,g in((0,.6),(.2,.4)):j=int((i*.78+d)*R);o[j:j+len(b)]+=b[:len(o)-j]*g
    return o
def tick():q=tm(.35);return(np.sin(2*np.pi*620*q)+.5*np.sin(2*np.pi*930*q))*np.exp(-q*14)*.25
def rattle():q=tm(.9);return band(1800,6000,len(q))*np.clip(np.sin(2*np.pi*23*q),0,1)*np.sin(np.pi*q/.9)*.35
def steps():
    o=np.zeros(int(1.8*R));b=thud()
    for i in range(7):j=int(i*.19*R);o[j:j+len(b)]+=b[:len(o)-j]*(.7-.09*i)
    return o
F=dict(thud=thud,bone=bone,bones=lambda:many(bone,16,.55),whistle=whistle,whistle_far=lambda:sosfilt(butter(2,1500,fs=R,output='sos'),whistle()),bark=bark,growl=growl,crack=crack,puff=puff,creak=creak,sting=sting,heart=heart,tick=tick,rattle=rattle,steps=steps)
for n,f in getattr(E,'SOUNDS',{}).items():F[n]=(lambda f=f:f(R,r))      # sounds made for one episode: f(sample_rate, rng) -> mono array
for n,(x,o) in getattr(E,'SAYS',{}).items():F[n]=lambda x=x,o=o:speak(x,.85,o)[0]*1.5
for n,l,e,o,g in E.SFX:                          # e: 'a' start, 'b' end, or a number: start of that sentence
    x=F[n]()*g;i=max(0,int(((A[l]['a']+A[l].get('w',[0])[e] if isinstance(e,int) else A[l][e])+o)*R));x=x[:N-i];fx[i:i+len(x)]+=x*(.55 if 'whistle' in n else .9);wet[i:i+len(x)]+=x*(1. if 'far' in n else .45 if n in('whistle','bark','bones','bone','crack') else .12)
q=tm(2.2);ir=r.standard_normal(len(q))*np.exp(-q*2.6);ir=sosfilt(butter(1,3500,fs=R,output='sos'),ir);ir/=np.sqrt((ir**2).sum());wet=fftconvolve(wet,ir)[:N]*.7
# bed: drone, wind, crickets, plucked harp
SONG_ON=getattr(E,'SONG',{}) is not None                   # SONG=None in story.py: no song, only the old harp
m=sum(np.sin(2*np.pi*(music.ground(E) if SONG_ON else 49)*f*tt+np.sin(tt*.4*i))*(.6+.4*np.sin(tt*.23*i)) for i,f in enumerate((1,1.06,1.5,2.01),1))*.022
amb=sosfilt(butter(2,[160,520],'band',fs=R,output='sos'),r.standard_normal(N))*(.5+.5*np.sin(tt*.6))*.045+np.sin(2*np.pi*4200*tt)*np.clip(np.sin(2*np.pi*31*tt),0,1)*(np.sin(2*np.pi*.9*tt)>.2)*.0045*getattr(E,'CRICKETS',1)
gate=np.ones(N)
for a,b in E.SILENT:gate[int((A[a]['a']-.2)*R):int((A[b]['a'])*R)]=0
w=int(.15*R);gate=np.convolve(np.pad(gate,w,'edge'),np.ones(w)/w,'same')[w:-w]
hp=np.zeros(N)
def pluck(f,d=1.8):
    n=int(R/f);b=r.uniform(-1,1,n);o=np.zeros(int(d*R));o[:n]=b
    for j in range(n,len(o),n):
        b=.4985*(b+np.roll(b,1));e=min(n,len(o)-j);o[j:j+e]=b[:e]
    return o*.16
seq=[146.8,220,293.7,349.2,293.7,220,116.5,174.6,233.1,293.7,233.1,174.6,98,146.8,196,233.1,196,146.8,110,164.8,220,277.2,220,164.8]
if not SONG_ON:
    for a,b in E.MUSIC:
        c=A[a]['a']-.1;n=0
        while c<A[b]['b']:x=pluck(seq[n%len(seq)]);i=int(c*R);x=x[:N-i];hp[i:i+len(x)]+=x;c+=.3;n+=1
sp=np.convolve((abs(y)>.01).astype(float),np.ones(9600)/9600,'same').clip(0,.5)*2
voice=y*1.45;eff=(fx+wet)*(1-(.45 if SONG_ON else .35)*sp);bed=(m+amb+hp*.55)*gate*(1-.35*sp)
def lufs(x):                                       # loudness as YouTube measures it (ITU-R BS.1770)
    x=np.atleast_2d(x);k=lfilter([1,-2,1],[1,-1.99004745483398,.99007225036621],lfilter([1.53512485958697,-2.69169618940638,1.19839281085285],[1,-1.69065929318241,.73248077421585],x));e=np.cumsum(np.pad((k**2).sum(0)*(2/len(x)),(1,0)));w=int(.4*R);h=w//4
    if len(e)<=w:return -99.
    q=(e[w::h]-e[:-w:h][:len(e[w::h])])/w;f=lambda v:-.691+10*np.log10(v.mean()+1e-12) if len(v) else -99.;q=q[-.691+10*np.log10(q+1e-12)>-70];return f(q[-.691+10*np.log10(q+1e-12)>f(q)-10]) if len(q) else -99.
stereo=lambda x:np.stack([x,x]);st=np.zeros((2,N))
if SONG_ON:
    beat,tune,PLAN=music.song(E,T,D);beat=beat[:,:N];tune=tune[:,:N]
    # the song steps back whenever somebody speaks: down 60 ms before the first word, up again a quarter of a second after the last one
    on=(np.sqrt(np.convolve(y**2,np.ones(960)/960,'same'))>.012).astype(float);a,b=int(.05*R),int(.24*R);duck=maximum_filter1d(on,a+b+1,origin=(b-a)//2);w=np.hanning(int(.14*R));duck=np.convolve(duck,w/w.sum(),'same').clip(0,1)
    band=lambda x,lo,hi:sosfilt(butter(2,[lo,hi],'band',fs=R,output='sos'),x);say=duck>.95
    st=(tune-band(tune,900,3800)*duck*.38)*(1-.64*duck)+beat*(1-.45*duck)
    # and it is set by measuring: while he speaks, the voice stays this many dB above the song where speech lives (300-4000 Hz)
    want=getattr(E,'SONG',None) or {};want=want.get('margin',10.);rms=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9);v=rms(band(voice,300,4000)[say]);loud=[q for q in PLAN if q['mode'] in('full','groove')];mk=np.zeros(N,bool)
    for q in loud:mk[int(q['t']*R):int(q['e']*R)]=1
    mk&=say;g=10**((v-want-rms(band(st,300,4000)[:,mk]))/20) if mk.any() else 1.;st*=g;bed=bed*(1-.6*np.convolve(mk,np.ones(4800)/4800,'same'))
    for q in PLAN:
        a,b=int(q['t']*R),int(q['e']*R);z=say[a:b]
        if b-a>R:print('SONG %6.2f-%6.2f %-7s loudness %5.1f  voice above song %s'%(q['t'],q['e'],q['mode'],lufs(st[:,a:b]),'%4.1f dB'%(rms(band(voice,300,4000)[a:b][z])-rms(band(st,300,4000)[:,a:b][:,z])) if (on[a:b]>0).mean()>.05 else '  -'))
mix=stereo(voice+eff+bed)+st;c=int(.5*R);mix[:,-c:]*=np.linspace(1,0,c)
# finished loudness: -13 LUFS, true peak below -2 dB (YouTube compresses it once more)
for _ in range(3):
    mix=mix*10**((-13-lufs(mix))/20);pk=abs(resample_poly(mix,4,1,axis=1)).max(0).reshape(-1,4).max(1);w=int(.006*R);k=minimum_filter1d(np.minimum(1,10**(-2.1/20)/np.maximum(pk,1e-9)),2*w+1);h=np.hanning(w);mix=mix*np.convolve(np.pad(k,w,'edge'),h/h.sum(),'same')[w:-w]
sf.write('build/mix2d.wav',mix.T,R,subtype='PCM_24');json.dump(dict(lines=T,dur=D),open('build/t2d.json','w'))
if 'stems' in sys.argv[2:]:
    for n,x in (('voice',stereo(voice)),('song',st),('fx',stereo(eff+bed))):sf.write('build/%s.wav'%n,x.T,R)
for x in T:print(x['a'],x['b'],x['id'],x['text'])
print('LENGTH',round(D,1),'LOUDNESS',round(lufs(mix),1))
