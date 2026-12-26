"""Lady Midday (Pripoldnica / Mittagsfrau, Sorbian legend, Lusatia, eastern Germany). Same format as El Silbon.
Legend (Veckenstedt, Wendische Sagen, ch. X; Cerny): white woman with a sickle, comes between noon and one, beheads whoever cannot
talk about flax for an hour, is gone when the clock strikes one, grows taller as she comes closer.
Ending in one sentence: he forgot to wind the church clock, so it stopped before one, the bell that sends her away never rang, and he ran out of words."""
import numpy as np
from scipy.signal import butter,sosfilt
VOICE='am_michael';PITCH=.95;INTRO=2.9;CRICKETS=1.6
LINES=[
('keep',"If she asks you a question, start talking.",.35,1.0),
('stop',"If you stop before one o'clock, she cuts off your head.",.65,.96),
('name',"In the fields of eastern Germany, they call her Připołdnica. Lady Midday.",.3,1.0,"In the fields of eastern Germany, they call her Pshee-poad-neetsa. Lady Midday."),
('noon',"She doesn't come at night. She comes at noon, in bright sunshine.",.4,1.0),
('three',"Remember three things. She carries a sickle. She only wants to hear about flax, the plant we make linen from. And when the bell rings one, she has to leave.",.55,1.0),
('girl',"Long ago, they say, a girl kept working in the field at noon. And the lady came.",.35,1.0),
('spun',"The girl told her how flax is planted, and spun, and woven. For one whole hour.",.4,1.0),
('gone',"Then the church bell rang one. And the lady was gone.",.7,.98),
('job',"In my village, I wind the old church clock, every single morning.",.4,1.02),
('busy',"But one day, I was in a hurry. I went straight to my field.",.5,1.02),
('twelve',"At noon, the church bell rang twelve. I kept working.",.6,1.0),
('wind',"Then the wind stopped. The birds stopped. And the dust began to spin.",.8,.96),
('she',"She came through the wheat. With every step, she got taller.",.7,.96),
('ask',"Tell me about flax, she said.",.8,.92),
('talk',"So I talked. I told her how you plant it, and how it blooms blue.",.4,1.03),
('breath',"Once, I stopped to take a breath. The sickle touched my neck.",.7,.98),
('pull',"So I told her how you pull it, and comb it, and spin it.",.45,1.05),
('throat',"My throat was burning. But I only had to wait for the bell.",.7,.98),
('shadow',"No bell came. And the shadows were getting long.",.7,.95),
('clock',"I looked up at the church. The clock had stopped, at five past twelve.",.7,.95),
('forgot',"I had forgotten to wind it.",.8,.92),
('never',"The bell was never going to ring.",.8,.92),
('end',"And I had nothing left to say.",4.3,.86)]
def bd(R,rng,lo,hi,n):return sosfilt(butter(2,[lo,hi],'band',fs=R,output='sos'),rng.standard_normal(n))
def q_(R,d):return np.arange(int(d*R))/R
def shing(R,rng):          # her sickle: stone along steel, then the blade rings
    q=q_(R,2.2);s=bd(R,rng,2500,9000,len(q))*np.clip(q/.3,0,1)**2*(q<.34)*(.6+.4*np.sin(2*np.pi*70*q))*.55
    p=np.clip(q-.3,0,9);return s+sum(a*np.sin(2*np.pi*f*q*(1+.0015*np.sin(2*np.pi*4*q)))*np.exp(-p*k) for f,a,k in((2093,.12,2.2),(3322,.1,2.6),(4870,.07,3.4),(6410,.04,4.5)))*(q>.3)*np.minimum(1,p/.01)
def slash(R,rng):
    q=q_(R,1.6);w=np.exp(-((q-.2)/.085)**2);x=bd(R,rng,700,7000,len(q))*w*1.3
    p=np.clip(q-.24,0,9);return x+(q>.24)*(np.sin(2*np.pi*2350*q)*.12+np.sin(2*np.pi*3710*q)*.08)*np.exp(-p*4)+(q>.24)*np.sin(2*np.pi*(44*p+3*(1-np.exp(-p*24))))*np.exp(-p*6)*.9
def bell(R,rng,f=196,d=3.6):
    q=q_(R,d);return sum(a*np.sin(2*np.pi*f*m*q+i)*np.exp(-q*k) for i,(m,a,k) in enumerate(((.5,.5,.7),(1,.55,1.),(1.19,.4,1.3),(1.5,.25,1.7),(2,.45,1.8),(2.52,.2,2.6),(3.01,.18,3.2),(4.1,.12,4.5))))*np.minimum(1,q/.004)*.34*np.minimum(1,(d-q)/.4)
def bells(R,rng):
    o=np.zeros(int(6.4*R))
    for i in range(4):b=bell(R,rng);j=int(i*.95*R);o[j:j+len(b)]+=b[:len(o)-j]*(.95-.1*i)
    return o
def heat(R,rng,d=3.):       # cicadas swelling like hot air
    q=q_(R,d);return (bd(R,rng,4200,7800,len(q))*(.5+.5*np.sign(np.sin(2*np.pi*46*q)))+.25*np.sin(2*np.pi*5200*q)*np.clip(np.sin(2*np.pi*46*q),0,1))*np.sin(np.pi*q/d)**1.6*.42
def whirl(R,rng,d=3.2):
    q=q_(R,d);g=.55+.45*np.sin(2*np.pi*(1.2*q+.45*q*q));return (bd(R,rng,300,1500,len(q))*g+bd(R,rng,1800,5200,len(q))*.35*g**3)*np.sin(np.pi*np.minimum(q/d,1)**.8)*.6
def whisper(R,rng,d=1.5):   # breath with a hollow voice under it
    q=q_(R,d);f=300+90*np.sin(2*np.pi*1.3*q);n=bd(R,rng,900,4200,len(q))*(.35+.65*np.abs(np.sin(2*np.pi*3.1*q))**1.5);return (n*.5+np.sin(2*np.pi*np.cumsum(f)/R)*.10+np.sin(2*np.pi*np.cumsum(f*1.06)/R)*.08)*np.sin(np.pi*q/d)*.8
def birds(R,rng):
    o=np.zeros(int(3*R))
    for i in range(13):
        q=q_(R,.09);f=rng.uniform(2700,4300);x=np.sin(2*np.pi*(f*q+rng.choice([-1,1])*4500*q*q))*np.sin(np.pi*q/.09)*.16;j=int(rng.uniform(0,2.8)*R);o[j:j+len(x)]+=x
    return o
def ratchet(R,rng):
    o=np.zeros(int(2.3*R));q=q_(R,.07)
    for i in range(16):
        j=int(i*.135*R);o[j:j+len(q)]+=(bd(R,rng,900,5000,len(q))*np.exp(-q*110)+np.sin(2*np.pi*410*q)*np.exp(-q*60)*.6)*(.55+.25*(i%2))
    return o
def reap(R,rng):
    o=np.zeros(int(1.5*R));q=q_(R,.4)
    for i in range(2):j=int(i*.75*R);o[j:j+len(q)]+=bd(R,rng,900,6500,len(q))*np.sin(np.pi*q/.4)**2*.5
    return o
def rustle(R,rng):
    o=np.zeros(int(2.7*R));q=q_(R,.6)
    for i in range(3):j=int(i*.85*R);x=bd(R,rng,1200,7000,len(q))*np.sin(np.pi*q/.6)**2*.5+np.sin(2*np.pi*(40+0*q)*q)*np.exp(-q*7)*.7;o[j:j+len(q)]+=x*(.6+.25*i)
    return o
def halt(R,rng):            # the clockwork slows down and stops
    o=np.zeros(int(3*R));q=q_(R,.08);t=0.;s=.28
    while t<2.7:j=int(t*R);o[j:j+len(q)]+=(np.sin(2*np.pi*900*q)*.5+bd(R,rng,1500,6000,len(q))*.5)*np.exp(-q*90)*.7;t+=s;s*=1.38
    return o
SOUNDS=dict(shing=shing,slash=slash,bell=bell,bells=bells,heat=heat,whirl=whirl,whisper=whisper,birds=birds,ratchet=ratchet,reap=reap,rustle=rustle,halt=halt)
SFX=[('heat','keep','a',-2.9,1.),('thud','keep','a',-2.6,.9),('shing','keep','a',-2.05,1.),('whisper','keep','a',.1,.6),('sting','stop','a',1.0,.6),('slash','stop','b',-.72,1.),
('thud','name','a',-.2,.9),('shing','name','b',-1.1,.5),('birds','noon','a',1.7,.6),('heat','noon','a',1.6,.8),('thud','noon','a',1.75,.7),
('tick','three','a',1.7,.7),('shing','three','a',1.75,.45),('tick','three','a',3.2,.7),('tick','three','b',-1.95,.7),('bell','three','b',-1.75,.35),
('reap','girl','a',1.2,.6),('sting','girl','b',-1.3,.5),('bell','gone','a',.75,.8),('whirl','gone','b',-1.2,.5),
('ratchet','job','a',1.0,.9),('birds','busy','a',.3,.6),('steps','busy','a',2.6,.35),('bells','twelve','a',.1,.7),('reap','twelve','b',-1.0,.8),
('whirl','wind','b',-1.7,1.),('heart','she','a',-.4,.55),('rustle','she','a',.5,1.),('sting','she','b',-1.0,.6),('thud','she','b',-.25,1.),
('whisper','ask','a',-.35,1.),('heat','ask','a',-.4,.8),('birds','talk','b',-1.6,.5),
('shing','breath','a',1.55,.9),('heart','breath','a',1.6,.6),('thud','breath','b',-.35,.8),('reap','pull','a',.7,.5),('rattle','pull','b',-1.3,.35),
('heart','throat','a',.2,.6),('heat','throat','a',.8,.7),('whirl','shadow','a',.4,.5),('sting','shadow','b',-1.1,.5),
('halt','clock','a',.9,.9),('thud','clock','b',-.6,.8),('sting','forgot','a',-.3,.6),('heart','forgot','a',0,.6),('creak','never','a',.5,.5),
('whisper','end','a',.2,.8),('heat','end','a',1.0,.9),('shing','end','b',.15,1.1),('sting','end','b',.25,.9),('slash','end','b',1.72,1.2),('thud','end','b',2.75,.7)]
MUSIC=[('name','gone'),('talk','pull')]
SILENT=[('wind','ask'),('forgot','end')]
