"""Mikoshi-nyudo (Japanese legend). Same format as El Silbon.
Legend (Wikipedia "Mikoshi-nyudo" and "Shidaidaka"; yokai.jp; yokai-wiki.com; pantheon.org; jmplumbley.com): a small bald monk on a night road who grows the longer you look
up at him; looking down makes him shrink; the words "mikoshita" (I have seen past you) make him vanish; he goes for the throat of anyone who keeps looking up; on Iki
Island bamboo rustles before he comes; in Fukushima he is really a weasel; eyes that shine like mirrors.
Ending in one sentence: the narrator only shrank him and forgot the words that make him vanish, so he followed him home, sat on the beam above the bed, where a man on his
back can only look up, grew again and got his throat."""
import numpy as np
from scipy.signal import butter,sosfilt
VOICE='am_michael';PITCH=.95;INTRO=3.2;CRICKETS=0
M="Mee-koh-shee nyoo-doh"
LINES=[
('open',"Never look up at him. The longer you look up, the taller he grows.",.5,1.0),
('name',"In Japan, he is called Mikoshi-nyudo. He looks like a small bald monk, all alone on a night road.",.45,1.0,f"In Japan, he is called {M}. He looks like a small bald monk, all alone on a night road."),
('three',"Remember three things. Look down, and he shrinks. Say, I saw past you, and he is gone. But if you keep looking up, he goes for your throat.",.6,1.0),
('wind',"They say you hear the bamboo first. It rustles, when there is no wind.",.4,1.0),
('weasel',"And some say he is not a monk at all. He is a weasel, wearing the shape of a man.",.6,1.0),
('late',"One foggy night, I walked home through the bamboo. There was no wind.",.7,1.0),
('rustle',"Then the bamboo rustled.",.8,.93),
('monk',"A small monk stood on the path. He didn't even reach my shoulder. I looked him in the face.",.5,1.0),
('up',"Then he was taller than me. Then he was taller than the bamboo. And I could not stop looking up.",.45,1.0),
('hand',"My head went back, and his long hand came down to my throat.",.5,1.0),
('down',"So I forced my eyes down. His mouth. His belt. His feet. And with every look, he shrank.",.6,1.0,None,dict(gap=.32)),
('small',"Soon he was as small as a mouse. He looked so silly that I laughed, and I walked home.",.6,1.02),
('forgot',"But I forgot to say the words.",1.0,.93),
('bed',"That night I lay in bed, on my back. The window was shut.",.7,.98),
('inside',"And I heard bamboo rustle. Inside my room.",.9,.92),
('beam',"I opened my eyes. He was sitting on the beam above my bed, still as small as a mouse.",.6,.97),
('only',"But now he was above me. And I was already looking up.",.8,.93),
('grew',"He grew, until he filled the whole room.",.7,.95),
('end',"I opened my mouth to say the words. But his hand was already on my throat.",3.9,.9)]
def bd(R,rng,lo,hi,n):return sosfilt(butter(2,[lo,hi],'band',fs=R,output='sos'),rng.standard_normal(n))
def q_(R,d):return np.arange(int(d*R))/R
def knock(R,rng,f=None):      # two hollow canes touch
    q=q_(R,.3);f=f or rng.uniform(330,620);return (np.sin(2*np.pi*f*q)*np.exp(-q*26)+.5*np.sin(2*np.pi*f*2.8*q)*np.exp(-q*50)+.25*bd(R,rng,900,4000,len(q))*np.exp(-q*90))*.5
def rustle(R,rng,d=2.4):      # wara wara: dry leaves in waves, with hollow knocks
    q=q_(R,d);e=(.25+.75*np.clip(np.sin(2*np.pi*2.6*q+np.sin(q*7)),0,1)**1.5)*np.sin(np.pi*q/d)**.6
    o=bd(R,rng,2200,9500,len(q))*e*.62+bd(R,rng,700,2200,len(q))*e*.25
    for _ in range(int(d*42)):j=int(rng.uniform(0,d-.05)*R);p=q_(R,.03);o[j:j+len(p)]+=bd(R,rng,3000,10000,len(p))*np.exp(-p*200)*rng.uniform(.2,.9)*e[j]
    for _ in range(int(d*2.2)):k=knock(R,rng)*rng.uniform(.3,.8);j=int(rng.uniform(.1,max(.2,d-.4))*R);k=k[:len(o)-j];o[j:j+len(k)]+=k
    return o
def rustle1(R,rng):return rustle(R,rng,1.1)       # short one for the pauses, so that the words about it stay clear
def grow(R,rng,d=1.9,a=44,b=150):   # a groan that climbs, like a rope being stretched
    q=q_(R,d);k=q/d;f=a*(b/a)**(k**1.3)*(1+.02*np.sin(2*np.pi*6*q));w=2*np.pi*np.cumsum(f)/R
    x=np.sign(np.sin(w))*(.55+.45*np.sin(2*np.pi*(9+16*k)*q))+.7*np.sin(w*2.01)+.5*np.sin(w*3.02);x=sosfilt(butter(2,[70,1500],'band',fs=R,output='sos'),x)
    return x*np.minimum(1,q/.15)*np.minimum(1,(d-q)/.12)*(.4+.6*k)*.42
def growbig(R,rng):return grow(R,rng,2.8,36,190)*1.2+np.pad(bd(R,rng,40,140,int(2.8*R))*np.linspace(0,1,int(2.8*R))**2*1.4,(0,0))
def shrink(R,rng):            # quick slide down with a small pop
    d=.42;q=q_(R,d);k=q/d;f=620*(.22**k);w=2*np.pi*np.cumsum(f)/R;x=(np.sin(w)+.35*np.sin(2*w))*np.minimum(1,q/.02)*np.minimum(1,(d-q)/.05)*.34;p=q_(R,.12);x[-len(p):]+=np.sin(2*np.pi*170*p)*np.exp(-p*30)*.5;return x
def laugh(R,rng,p0=88,n=5):   # ho ho ho, deep, through a very long throat
    o=[]
    for i in range(n):
        d=.27;q=q_(R,d);f=p0*(1.1-.05*i)*(1-.12*q/d);w=2*np.pi*np.cumsum(f)/R;x=sum(np.sin(h*w)/h**.7 for h in range(1,14));y=sum(sosfilt(butter(2,[c*.82,c*1.18],'band',fs=R,output='sos'),x)*g for c,g in((430,1.),(820,.7),(2300,.16)))
        o+=[(y+bd(R,rng,500,2600,len(q))*.2)*np.sin(np.pi*q/d)**.7*.5,np.zeros(int(.09*R))]
    return np.concatenate(o)
def giggle(R,rng):return laugh(R,rng,330,5)*.8
def shine(R,rng):             # mirror eyes catch the light
    q=q_(R,1.6);return sum(np.sin(2*np.pi*f*q*(1+.0006*i))*np.exp(-q*(2+i*.4)) for i,f in enumerate((1567,2093,2637,3322,4186)))*.055*np.minimum(1,q/.02)
def flute(R,rng):             # breathy bamboo flute
    o=[]
    for f,d in((293.7,.55),(349.2,.4),(440.,1.3)):
        q=q_(R,d);v=f*(1-.05*np.exp(-q*14))*(1+.012*np.sin(2*np.pi*4.6*q)*np.minimum(1,q*2));w=2*np.pi*np.cumsum(v)/R;o.append((np.sin(w)+.28*np.sin(2*w)+.1*np.sin(3*w)+bd(R,rng,f*.9,f*5,len(q))*.35)*np.minimum(1,q/.06)*np.minimum(1,(d-q)/.12))
    return np.concatenate(o)*.2
def sandal(R,rng,n=5,g=.42):
    o=np.zeros(int((n*g+.4)*R));q=q_(R,.12)
    for i in range(n):j=int(i*g*R);o[j:j+len(q)]+=(bd(R,rng,500,2800,len(q))*np.exp(-q*38)+np.sin(2*np.pi*240*q)*np.exp(-q*50)*.5)*(.6+.2*(i%2))
    return o
def chitter(R,rng):           # the weasel
    o=np.zeros(int(1.1*R));q=q_(R,.055)
    for i in range(11):j=int((i*.085+rng.uniform(0,.02))*R);f=rng.uniform(1700,2900);o[j:j+len(q)]+=np.sin(2*np.pi*(f*q+3000*q*q))*np.sin(np.pi*q/.055)*.2
    return o
def cloth(R,rng):q=q_(R,.6);return bd(R,rng,500,4600,len(q))*np.sin(np.pi*q/.6)**2*(.6+.4*np.sin(2*np.pi*11*q))*.7
def swish(R,rng):q=q_(R,.8);return bd(R,rng,250,1900,len(q))*np.sin(np.pi*q/.8)**3*1.1
def flick(R,rng):q=q_(R,.5);return bd(R,rng,200,3000,len(q))*np.exp(-q*9)*(.5+.5*np.sin(2*np.pi*17*q))*.8
def wblock(R,rng):return knock(R,rng,760)*1.2
def himlaugh(R,rng):return laugh(R,rng,150,4)*.8
SOUNDS=dict(knock=knock,rustle=rustle,rustle1=rustle1,grow=grow,growbig=growbig,shrink=shrink,laugh=laugh,giggle=giggle,shine=shine,flute=flute,sandal=sandal,chitter=chitter,cloth=cloth,swish=swish,flick=flick,wblock=wblock,himlaugh=himlaugh)
SFX=[('rustle','open','a',-3.2,.35),('growbig','open','a',-2.9,.5),('shine','open','a',-.9,.7),('laugh','open','a',-1.5,.5),
('grow','open','a',1.6,.8),('grow','open','b',-1.2,.9),('thud','open','b',-.1,.8),
('thud','name','a',-.2,.9),('flute','name','a',.1,.9),('sandal','name','b',-2.6,.5),('shine','name','b',-.3,.6),
('tick','three','a',1.4,.6),('shrink','three','a',2.2,.9),('tick','three','a',3.2,.6),('puff','three','a',5.0,.8),('tick','three','a',6.0,.6),('grow','three','a',6.4,.8),('thud','three','b',-.2,1.),
('rustle','wind','a',.8,.7),('knock','wind','b',-1.5,.8),('rustle','wind','b',-1.9,.6),
('chitter','weasel','a',.5,.6),('chitter','weasel','a',3.0,.9),('grow','weasel','b',-1.9,.7),
('flute','late','a',-.2,.6),('sandal','late','a',.2,.8),('sandal','late','a',2.4,.5),
('rustle1','rustle','a',-.62,.95),('rustle','rustle','a',0,.32),('rustle1','rustle','b',-.1,.75),('knock','rustle','b',-.3,.9),('sting','rustle','b',-.7,.6),
('thud','monk','a',.2,.6),('shine','monk','b',-.6,1.),('heart','monk','b',-1.4,.6),
('grow','up','a',-.2,1.),('growbig','up','a',1.9,.6),('rustle','up','a',2.2,.25),('heart','up','b',-1.4,.8),('shine','up','b',-.4,.8),
('swish','hand','a',1.4,.9),('laugh','hand','a',-.1,.7),('sting','hand','b',-1.4,.9),('thud','hand','b',.0,.9),
('shrink','down',1,.25,1.),('shrink','down',2,.25,1.),('shrink','down',3,.25,1.),('shrink','down','b',-.5,1.1),('puff','down','b',-.1,.7),
('giggle','small','a',.9,.5),('himlaugh','small','a',3.0,.7),('sandal','small','b',-1.3,.8),
('shine','forgot','a',.1,.9),('giggle','forgot','b',-.3,.6),
('creak','bed','a',2.0,.3),('cloth','bed','a',.3,.7),('tick','bed','b',-.3,.4),
('rustle1','inside','a',-.62,.85),('rustle','inside','a',.2,.3),('rustle1','inside','b',-.05,.7),('sting','inside','b',-1.0,.8),('knock','inside','b',.2,.8),
('heart','beam','a',.2,.8),('creak','beam','a',1.4,.6),('shine','beam','a',2.6,.7),('giggle','beam','b',-.2,.6),
('heart','only','a',.3,.9),('sting','only','b',-1.3,.9),
('growbig','grew','a',-.2,.75),('creak','grew','a',.6,.9),('creak','grew','b',-.5,.9),('rustle','grew','b',-.9,.6),
('heart','end','a',-.2,.8),('swish','end','a',1.9,1.1),('sting','end','b',-1.5,1.),('thud','end','b',-.1,1.3),('laugh','end','b',.6,1.),('flick','end','b',1.9,1.1),('shine','end','b',2.2,1.),('thud','end','b',3.3,1.2)]
MUSIC=[('wind','weasel'),('small','small')]
# The song. The tune does what the monster does: every phrase climbs higher than the one before, then it falls back to the ground.
SONG=dict(root='A',scale='japan',bpm=136,folk='koto',drop='shamisen',perc='taiko',
 hook ="1--1--2-4------- 2--2--3-5------- 3--3--4-6------- 5-4-3-2-1-------",bass ="1 2 3 4/1",
 hook2="6---6-5-4---4-3- 4-------5-4-3-4- 5---5-4-3---3-2- 1-------1-2-1---",bass2="1 4 3 1",
 plan=[('intro','full'),('open','groove'),('wind','folk'),('late','stop',dict(at=2.75)),        # "There was no wind.": the song stops dead
  ('rustle','tense'),('up','full'),('down','hits'),('small','folk',dict(up=12,gain=.8)),('forgot','stop'),   # he is tiny, so is the tune
  ('bed','box'),('inside','stop'),('beam','tense'),('grew','full',dict(up=2)),('end:b','stop',dict(at=1.87)),('end:b','last',dict(at=3.2))])
SILENT=[('late','rustle'),('inside','beam')]
