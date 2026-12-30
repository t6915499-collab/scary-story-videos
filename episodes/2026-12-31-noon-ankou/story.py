"""The Ankou (Breton legend, western France). Same format as El Silbon.
Legend (Anatole Le Braz, "La legende de la mort", reprinted on breizh-info.com; Becedia, "The Ankou in Lower-Brittany"; Wikipedia "Ankou"): a very tall, thin man with long white
hair and a wide felt hat over his face, or a skeleton whose head turns all the time like a weather vane; whoever hears the wheels of his cart grind knows that somebody
dies; two companions walk beside the cart, a lean and a fat horse pull it in single file, the blade of his scythe points outwards; the last dead of the year, in each parish,
becomes its Ankou for the whole next year.
Ending in one sentence: the blacksmith mends the stranger's wheel and oils the axle, so the one warning, the creak, is gone; the Ankou comes back without a sound just before
midnight, the blacksmith is the last to die in the old year, so he has to drive the cart now, and it no longer creaks."""
import numpy as np
from scipy.signal import butter,sosfilt
VOICE='am_michael';PITCH=.95;INTRO=3.3;CRICKETS=0
LINES=[
('open',"If you hear this creak tonight, somebody dies.",.6,.97),
('name',"In Brittany, in the west of France, they call him the Ankou. He collects the dead.",.5,1.0,"In Brittany, in the west of France, they call him the Ahn-koo. He collects the dead."),
('three',"Remember three things. You hear his cart before you see him. His head turns all the way around, like a weather vane. And whoever dies last in the old year must take his place.",.6,1.0),
('last',"They say every village has its own Ankou. He was the last one there to die in the old year.",.4,1.0,"They say every village has its own Ahn-koo. He was the last one there to die in the old year."),
('gets',"So he got the hat, the scythe and the cart. And he must drive until the next New Year's Eve.",.6,1.0),
('smith',"I was the blacksmith in my village. Last New Year's Eve, I worked late.",.35,1.0),
('loud',"I was hammering so loud that I heard nothing else.",.75,1.0),
('knock',"Then somebody knocked.",.7,.95),
('tall',"A tall man stood there, with his hat over his face. The wheel of his cart was broken.",.5,1.0),
('mend',"So I mended the wheel. And I put oil on the axle, so it would never creak again.",.6,1.0),
('away',"He drove away without a word.",.7,.97),
('head',"Then his head turned. All the way around.",1.5,.93),
('lock',"It was the Ankou. I locked the door. I only had to stay alive until midnight.",.45,1.02,"It was the Ahn-koo. I locked the door. I only had to stay alive until midnight."),
('listen',"If he came back, I would hear his cart first. So I listened.",.8,.98),
('count',"Ten minutes. Five minutes. One minute. Not one creak.",.9,.95,None,dict(gap=.5)),
('oil',"Then I saw the oil on my hands.",1.1,.93),
('door',"His cart was already standing at my door. And nobody was sitting on it.",2.9,.95),
('bells',"The bells rang for the new year. I was the last one to die in the old year.",.8,.97),
('end',"Now I drive the cart. And you won't hear me coming.",4.0,.9)]
def bd(R,rng,lo,hi,n):return sosfilt(butter(2,[lo,hi],'band',fs=R,output='sos'),rng.standard_normal(n))
def q_(R,d):return np.arange(int(d*R))/R
def axle(R,rng,d=1.25,f0=310,f1=560):     # dry wood on wood: stick-slip, one long rising squeal and a short falling answer
    o=[]
    for dd,a,b,g in((d*.62,f0,f1,1.),(d*.3,f1*.92,f0*.8,.7)):
        q=q_(R,dd);k=q/dd;f=a*(b/a)**(k**.8)*(1+.03*np.sin(2*np.pi*7*q)+.012*np.interp(q,np.arange(0,dd+.05,.03),rng.standard_normal(len(np.arange(0,dd+.05,.03)))));w=2*np.pi*np.cumsum(f)/R
        s=sum(np.sin(h*w+h)/h**.8 for h in range(1,9))*(.6+.4*np.sign(np.sin(w*.125)));s=sosfilt(butter(2,[280,4200],'band',fs=R,output='sos'),np.tanh(s*.8))
        o+=[(s*.5+bd(R,rng,600,3500,len(q))*.18)*np.minimum(1,q/.05)*np.minimum(1,(dd-q)/.07)*g*(.7+.3*k),np.zeros(int(.07*R))]
    return np.concatenate(o)*.62
def axle2(R,rng):return axle(R,rng,.95,360,640)
def axlefar(R,rng):return sosfilt(butter(2,1300,fs=R,output='sos'),axle(R,rng))*.6
def hoof(R,f=170):q=q_(R,.16);return np.sin(2*np.pi*(f*q+3*(1-np.exp(-q*40))))*np.exp(-q*32)
def hooves(R,rng,n=4,g=.62):              # two horses in single file, slow walk
    o=np.zeros(int((n*g+.5)*R))
    for i in range(n):
        for d,a in((0,1.),(.13,.6),(.3,.8),(.42,.5)):h=hoof(R,rng.uniform(140,230))+bd(R,rng,900,3200,int(.16*R))*np.exp(-q_(R,.16)*60)*.3;j=int((i*g+d)*R);o[j:j+len(h)]+=h[:len(o)-j]*a*.5
    return o
def clang(R,rng,f=1180):
    q=q_(R,1.1);return (sum(np.sin(2*np.pi*f*r*q+r)*g*np.exp(-q*k) for r,g,k in((1,.8,6),(1.48,.5,8),(2.41,.45,11),(3.17,.3,15),(4.6,.2,24)))+bd(R,rng,2500,11000,len(q))*np.exp(-q*70)*.9)*.32
def clangs(R,rng,n=3):
    o=np.zeros(int((n*.62+1.2)*R))
    for i in range(n):x=clang(R,rng,1180*(1+.02*(i%2)));j=int(i*.62*R);o[j:j+len(x)]+=x*(1-.15*(i%2))
    return o
def knocks(R,rng):
    o=np.zeros(int(1.5*R));q=q_(R,.22)
    for i in range(3):x=(np.sin(2*np.pi*(96*q+1.5*(1-np.exp(-q*50))))*np.exp(-q*20)+bd(R,rng,250,1500,len(q))*np.exp(-q*45)*.8);j=int(i*.36*R);o[j:j+len(x)]+=x
    return o
def vane(R,rng):                         # his neck: bone turning on bone, clicking round and round
    o=np.zeros(int(1.5*R));t=0.;i=0
    while t<1.25:
        q=q_(R,.05);x=(np.sin(2*np.pi*(780+rng.uniform(-90,90))*q)+bd(R,rng,900,5000,len(q)))*np.exp(-q*90)*.55;j=int(t*R);o[j:j+len(x)]+=x;t+=.105-.055*np.sin(np.pi*t/1.3);i+=1
    q=q_(R,1.3);o[:len(q)]+=axle(R,rng,1.3,190,300)[:len(q)]*.5
    return o
def shing(R,rng):q=q_(R,1.2);return (sum(np.sin(2*np.pi*f*q*(1+.004*q))*np.exp(-q*3) for f in(2310,3470,4980,6120))*.12+bd(R,rng,3000,12000,len(q))*np.exp(-((q-.1)/.09)**2)*.7)*np.minimum(1,q/.03)
def swish(R,rng):q=q_(R,.7);return bd(R,rng,350,3200,len(q))*np.sin(np.pi*q/.7)**3*1.2
def toll(R,rng,f=196):q=q_(R,3.6);return sum(np.sin(2*np.pi*f*r*q+r)*g*np.exp(-q*k) for r,g,k in((.5,.6,.8),(1,.9,1.1),(1.19,.6,1.4),(1.5,.4,1.8),(2,.7,2.2),(2.67,.3,3.4),(4,.25,5.5)))*.24
def tolls(R,rng):
    o=np.zeros(int(6.2*R))
    for i,(f,t) in enumerate(((196,0),(220,.75),(196,1.5),(174.6,2.25))):x=toll(R,rng,f);j=int(t*R);o[j:j+len(x)]+=x[:len(o)-j]*.7
    return o
def wind(R,rng):q=q_(R,3.2);return (bd(R,rng,260,900,len(q))*(.5+.5*np.sin(2*np.pi*.6*q))+bd(R,rng,900,1500,len(q))*np.clip(np.sin(2*np.pi*.45*q+1),0,1)*.5)*np.sin(np.pi*q/3.2)*.7
def drip(R,rng):q=q_(R,.22);return np.sin(2*np.pi*(520*q+900*q*q*2))*np.exp(-q*22)*.5
def bolt(R,rng):q=q_(R,.5);x=bd(R,rng,400,2600,len(q))*np.sin(np.pi*np.minimum(q/.3,1))*.5;c=clang(R,rng,420)[:len(q)//2];x[len(q)//2:len(q)//2+len(c)]+=c[:len(q)-len(q)//2]*1.6;return x
def tock(R,rng):q=q_(R,.3);return (np.sin(2*np.pi*430*q)*np.exp(-q*36)+bd(R,rng,900,4000,len(q))*np.exp(-q*110))*.7
def owl(R,rng):q=q_(R,.9);f=900+900*np.sin(np.pi*q/.9);w=2*np.pi*np.cumsum(f)/R;return (np.sin(w)*.4+bd(R,rng,1500,5200,len(q))*.8)*np.sin(np.pi*q/.9)**.6*(.6+.4*np.sin(2*np.pi*38*q))*.4
def rasp(R,rng,p=74):                    # one long breath through an empty rib cage
    q=q_(R,1.5);w=2*np.pi*np.cumsum(p*(1-.25*q/1.5)*(1+.05*np.sin(2*np.pi*5*q)))/R;x=sum(np.sin(h*w)/h**.6 for h in range(1,16));return (sosfilt(butter(2,[180,700],'band',fs=R,output='sos'),x)*.35+bd(R,rng,500,2600,len(q))*.4)*np.sin(np.pi*q/1.5)**.8*(.6+.4*np.sin(2*np.pi*13*q))*.7
def hiss(R,rng):q=q_(R,1.3);return bd(R,rng,1800,9000,len(q))*np.minimum(1,q/.03)*np.exp(-q*3)*.55
SOUNDS=dict(axle=axle,axle2=axle2,axlefar=axlefar,hooves=hooves,clang=clang,clangs=clangs,knocks=knocks,vane=vane,shing=shing,swish=swish,toll=toll,tolls=tolls,wind=wind,drip=drip,bolt=bolt,tock=tock,owl=owl,rasp=rasp,hiss=hiss)
SFX=[('axle','open','a',-3.2,1.),('hooves','open','a',-3.1,.5),('vane','open','a',-1.75,.8),('shing','open','a',-.55,.5),
('axle','open','b',-.05,.8),('hooves','open','a',.2,.3),('puff','open','b',-.5,.5),
('wind','name','a',.2,.5),('axlefar','name','a',2.0,.5),('shing','name','a',3.2,.5),('thud','name','b',-.3,.7),
('axle2','three','a',2.9,.45),('tick','three','a',2.3,.6),('tick','three','a',5.3,.6),('vane','three','a',4.0,.6),('tick','three','a',9.3,.6),('thud','three','b',-.2,.9),
('owl','last','a',2.0,.4),('puff','last','b',-.6,.6),('swish','gets','a',.5,.6),('shing','gets','a',1.1,.5),('axle2','gets','a',2.0,.5),('hooves','gets','b',-2.2,.4),
('wind','smith','a',0,.4),('clangs','smith','b',-1.5,.45),('clangs','loud','a',.0,.45),('clangs','loud','b',-.9,.5),
('knocks','knock','a',-.72,1.),('knocks','knock','b',-.1,1.),('creak','tall','a',-.35,.8),('wind','tall','a',.1,.4),('sting','tall','b',-1.6,.4),
('clang','mend','a',.35,.5),('clang','mend','a',.95,.5),('drip','mend','a',2.3,.8),('drip','mend','a',2.9,.8),('drip','mend','b',.05,.9),
('hooves','away','a',-.1,.6),('wind','away','a',.2,.5),
('vane','head','a',.35,1.),('sting','head','a',.0,.6),('thud','head','b',-.1,1.1),('shing','head','b',.1,.7),('rasp','head','b',.2,.9),
('heart','lock','a',0,.6),('bolt','lock','a',1.45,.8),('hiss','lock','b',-1.1,.4),
('wind','listen','a',.4,.5),('owl','listen','b',.05,.35),
('tock','count',0,-.12,1.),('tock','count',1,-.12,1.),('tock','count',2,-.12,1.),('heart','count',2,.0,.7),
('drip','oil','a',.9,.9),('drip','oil','b',.15,1.),('sting','oil','b',-.6,.7),
('heart','door','a',.0,.8),('sting','door','b',-.9,.9),('rasp','door','b',.15,1.),('vane','door','b',.5,.7),('thud','door','b',1.15,1.3),('swish','door','b',.95,1.1),
('tolls','bells','a',-.5,.55),('puff','bells','b',-1.0,.5),('toll','bells','b',-.2,.5),
('hooves','end','a',-.2,.35),('vane','end','b',.35,1.),('rasp','end','b',1.6,.9),('swish','end','b',2.95,1.2),('shing','end','b',3.05,1.1),('thud','end','b',3.35,1.3)]
MUSIC=[('last','gets')]
# The song. The tune does what his wheel does: every phrase rolls down and comes up again, and the last bar brings it back to where it began.
SONG=dict(root='D',scale='dorian',bpm=136,folk='harp',drop='fiddle',perc='frame',margin=11,
 hook ="5-3-1-3-5--6---- 4-2-1-2-4--5---- 3-1-7,-1-3--4---- 5-4-3-2-1-------",bass ="1 4 3/7 5/1",
 hook2="8---7-8-6------- 6---5-6-4------- 5-3-1-3-5--8---- 7-6-4-2-1-------",bass2="6 4 1 5/1",
 plan=[('intro','full'),('open','groove'),('last','folk'),('smith','groove'),('knock','stop',dict(at=-.6)),('tall','tense'),('mend','folk',dict(gain=.8)),
  ('away','tense'),('head','full',dict(at=.3)),('lock','groove'),('listen','stop',dict(at=2.9)),('count','hits'),('oil','stop'),('door','tense'),('door:b','full',dict(at=1.0)),('bells','box'),
  ('end','groove'),('end:b','full'),('end:b','last',dict(at=3.35))])
SILENT=[('knock','tall'),('listen','oil')]
