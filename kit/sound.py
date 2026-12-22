import json,sys,importlib.util,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
s=importlib.util.spec_from_file_location('ep',sys.argv[1]);ep=importlib.util.module_from_spec(s);s.loader.exec_module(ep)
J=json.load(open('build/t.json'));Q=J['lines'];R=48000;v,_=sf.read('build/voice.wav');v=resample_poly(v,2,1);N=len(v);t=np.arange(N)/R
r=np.random.default_rng(getattr(ep,'SEED',2));k0=getattr(ep,'DRONE',55)
m=sum(np.sin(2*np.pi*k0*f*t+np.sin(t*.4*i))*(.6+.4*np.sin(t*.23*i)) for i,f in enumerate((1,1.06,1.5,2.013),1))*.03*(.6+.9*t/t[-1])
m+=sosfilt(butter(2,[180,600],'band',fs=R,output='sos'),r.standard_normal(N))*(.5+.5*np.sin(t*.7))*.05
def add(at,x):
    i=max(0,int(at*R));x=x[:max(0,N-i)];m[i:i+len(x)]+=x
def thud(a):
    k=np.arange(int(.5*R))/R;return a*np.sin(2*np.pi*(48*k+3*(1-np.exp(-k*30))))*np.exp(-k*9)
def band(lo,hi,n):return sosfilt(butter(2,[lo,hi],'band',fs=R,output='sos'),r.standard_normal(n))
for kind,line,edge,off in ep.CUES:
    at=Q[line][edge]+off
    if kind=='thud':add(at,thud(.55))
    elif kind=='heartbeat':
        for i in range(12):add(at+i*.72,thud(.2+.012*i));add(at+i*.72+.2,thud(.13))
    elif kind=='breath':
        n=int(6*R);k=np.arange(n)/R;add(at,band(250,1100,n)*np.clip(np.sin(k*2.1),0,1)**1.5*.13)
    elif kind=='creak':
        n=int(.9*R);k=np.arange(n)/R;add(at,np.sign(np.sin(2*np.pi*(38+30*k)*k))*band(400,1800,n)*np.sin(np.pi*k/.9)*.25)
    elif kind=='knock':
        for i in range(3):add(at+i*.34,(thud(.4)[:int(.2*R)]+band(300,1500,int(.2*R))*np.exp(-np.arange(int(.2*R))/R*45)*.5))
    elif kind=='sting':
        n=int(1.6*R);k=np.arange(n)/R;add(at,sum(np.sin(2*np.pi*f*k*(1+.02*k)) for f in(311,329,466,493))*np.minimum(k/1.2,1)**2*.07)
    else:raise SystemExit('unknown cue '+kind)
g=np.ones(N);last=max(q['scene'] for q in Q)
for q in Q:g[int((q['a']-.1)*R):int((q['b']+.05)*R)]=.62 if q['scene']<last/2 else .36
w=int(.12*R);g=np.convolve(np.pad(g,w,'edge'),np.ones(w)/w,'same')[w:-w]
y=v*.95+m*.68*g;c=int((t[-1]-.45)*R);y[c:]*=np.linspace(1,0,N-c)**4;sf.write('build/mix.wav',np.tanh(y*1.1)*.9,R)
