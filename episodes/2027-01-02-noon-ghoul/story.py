"""The Ghoul (Arabian legend). Same format as El Silbon.
Legend (Encyclopaedia Iranica "Gul"; A. Al-Rawi, "The Arabic Ghoul and its Western Transformation" / "The Mythical Ghoul in Arabic Culture", Cultural Analysis 8; Wikipedia
"Ghoul"): a desert demon that lights fires at night to draw travellers off their way and can look like anybody, but never changes its feet, which stay the feet of an ass; it
has the head of a cat, a forked tongue, hairy skin and bent legs; a single blow kills it, a second blow brings it back to life. The poet Ta'abbata Sharran, before the
year 600, tells how he struck one in the dark, how it asked for a second blow, and how he refused and waited for the morning. (Grave robbing comes from later books: left out.)
Ending in one sentence: the narrator killed the ghoul with one blow and left his stick behind, his friend Salim found the dead ghoul and the stick, hit him a second
time "to be sure", and so the ghoul is awake again and stands behind them."""
import numpy as np
from scipy.signal import butter,sosfilt
VOICE='am_michael';PITCH=.95;INTRO=3.4;CRICKETS=.25
GV=dict(voice='am_fenrir',pitch=.78,rough=1);SV=dict(voice='am_puck',pitch=1.0)
S="Suh-leem"
LINES=[
('open',"Hit him once, and he falls down dead. Hit him twice, and he gets up again.",.5,1.0,None,dict(gap=.45)),
('name',"In the Arabian desert, they call him the ghoul. And he can look like any person he wants.",.5,1.0,None,dict(gap=.25)),
('three',"Remember three things. At night he lights a fire, so that lost people come to him. He can change everything but his feet, and they are donkey hooves. One blow kills him, but a second blow wakes him up.",.6,1.0,None,dict(gap=.3)),
('poet',"They say a poet once met a ghoul in the dark. He hit him once, and the ghoul fell down.",.4,1.0,None,dict(gap=.25)),
('whisper',"And then the dead ghoul whispered.",.45,.97),
('again',"Hit me again.",.7,.82,None,GV),
('morning',"But the poet knew the rule. He did not hit him again. And the ghoul never got up.",.6,1.0,None,dict(gap=.25)),
('me',"One night, my friend Salim and I lost our camel. So he went one way, and I went the other.",.4,1.0,f"One night, my friend {S} and I lost our camel. So he went one way, and I went the other.",dict(gap=.25)),
('fire',"Far away, I saw a small fire. An old man sat there, all alone. He smiled, and he gave me tea.",.6,1.0,None,dict(gap=.3)),
('wind',"Then the wind lifted his long coat.",.7,.97),
('hooves',"He had hooves.",1.0,.9),
('change',"He saw my eyes. And he stopped looking like a man.",1.9,.96,None,dict(gap=.5)),
('hit',"I took my stick, and I hit him. Once.",.9,.97,None,dict(gap=.35)),
('fell',"He fell into the sand, and it was quiet. Then I heard it.",.7,.97,None,dict(gap=.45)),
('again2',"Hit me again.",.9,.8,None,GV),
('run',"But I knew the rule. I dropped my stick, and I ran.",1.0,1.0,None,dict(gap=.25)),
('salim',"Hours later, I found Salim. He had our camel. I looked at his feet first. They were normal feet.",.6,1.0,f"Hours later, I found {S}. He had our camel. I looked at his feet first. They were normal feet.",dict(gap=.35)),
('stick',"But he was holding my stick.",.6,.95),
('say1',"I found it next to a dead ghoul!",.45,1.0,None,SV),
('say2',"So I hit him again. Just to be sure.",.9,.98,None,dict(gap=.55,**SV)),
('end',"And behind him, I heard hooves.",4.1,.9)]
def bd(R,rng,lo,hi,n):return sosfilt(butter(2,[lo,hi],'band',fs=R,output='sos'),rng.standard_normal(n))
def q_(R,d):return np.arange(int(d*R))/R
def clop(R,rng,f=620):          # one donkey hoof on stony ground: hollow knock and a little grit
    q=q_(R,.4);x=(np.sin(2*np.pi*f*q)+.6*np.sin(2*np.pi*f*1.62*q)+.3*np.sin(2*np.pi*f*2.6*q))*np.exp(-q*42)+np.sin(2*np.pi*(95*q+1.6*(1-np.exp(-q*50))))*np.exp(-q*20)*.9+bd(R,rng,1500,6500,len(q))*np.exp(-q*28)*.3
    return x*.75
def clops(R,rng,n=4,g=.36,up=1):
    o=np.zeros(int((n*g+.6)*R))
    for i in range(n):h=clop(R,rng,620 if i%2 else 540);j=int((i*g+(.03 if i%2 else 0))*R);o[j:j+len(h)]+=h[:len(o)-j]*(.55+.45*(i+1)/n if up else .9)
    return o
def clopfar(R,rng):return sosfilt(butter(2,900,fs=R,output='sos'),clops(R,rng,4,.34))*1.1
def voicebox(R,rng,f,br=.3,am=27,forms=((700,1.),(1300,.7),(2900,.35))):
    w=2*np.pi*np.cumsum(f)/R;x=sum(np.sin(h*w)/h**.65 for h in range(1,16));y=sum(sosfilt(butter(2,[a*.8,a*1.2],'band',fs=R,output='sos'),x)*g for a,g in forms)
    q=np.arange(len(f))/R;return (y*.55+bd(R,rng,700,5200,len(f))*br)*(.65+.35*np.sin(2*np.pi*am*q))
def yowl(R,rng,d=1.5):          # his cry: the yowl of a big cat that breaks into a donkey's rasp
    q=q_(R,d);k=q/d;f=190+260*np.sin(np.pi*np.minimum(1,k*1.25))**1.3-60*k+14*np.sin(2*np.pi*7*q);return voicebox(R,rng,f,.45,34)*np.minimum(1,q/.05)*np.minimum(1,(d-q)/.25)*.95
def yowlbig(R,rng):d=2.3;q=q_(R,d);k=q/d;f=120+230*np.sin(np.pi*np.minimum(1,k*1.15))**1.2+10*np.sin(2*np.pi*6*q);return (voicebox(R,rng,f,.5,29)+voicebox(R,rng,f*.505,.1,19)*.8)*np.minimum(1,q/.06)*np.minimum(1,(d-q)/.4)*.85
def purr(R,rng,d=1.8):          # low purr that is not friendly
    q=q_(R,d);p=np.clip(np.sin(2*np.pi*24*q),0,1)**2;return (bd(R,rng,90,520,len(q))*1.5+bd(R,rng,900,2400,len(q))*.25)*p*np.sin(np.pi*q/d)**.6*1.1
def hiss(R,rng,d=.9):q=q_(R,d);k=q/d;return bd(R,rng,2400,9500,len(q))*np.minimum(1,q/.03)*(1-k)**.8*(.8+.2*np.sin(2*np.pi*44*q))*.75
def giggle(R,rng):              # hyena
    o=[]
    for i in range(6):
        d=.13+.02*(i%2);q=q_(R,d);f=(430+70*i)*(1+.35*np.sin(np.pi*q/d));o+=[voicebox(R,rng,f,.2,50,((900,1.),(1800,.8)))*np.sin(np.pi*q/d)**.7*.6,np.zeros(int(.055*R))]
    return np.concatenate(o)
def whoosh(R,rng):q=q_(R,.3);k=q/.3;return bd(R,rng,500,3600,len(q))*np.sin(np.pi*k**1.8)**2*1.1
def whack(R,rng):               # the stick
    q=q_(R,.6);x=(np.sin(2*np.pi*410*q)+.5*np.sin(2*np.pi*890*q))*np.exp(-q*38)+np.sin(2*np.pi*(58*q+4*(1-np.exp(-q*32))))*np.exp(-q*9)*1.2+bd(R,rng,700,8500,len(q))*np.exp(-q*52)*1.5;return np.tanh(x*1.2)*1.1
def drop(R,rng):                # a body falls into sand
    q=q_(R,1.1);return np.sin(2*np.pi*(44*q+2.5*(1-np.exp(-q*22))))*np.exp(-q*8)*1.1+bd(R,rng,900,5200,len(q))*np.minimum(1,q/.02)*np.exp(-q*4.5)*.5
def sandy(R,rng,d=1.2):q=q_(R,d);return bd(R,rng,1800,8000,len(q))*np.sin(np.pi*q/d)**1.4*(.6+.4*np.sin(2*np.pi*5*q))*.5
def crackle(R,rng,d=3.2):       # camp fire
    o=bd(R,rng,120,700,int(d*R))*.16
    for _ in range(int(d*15)):q=q_(R,.03);j=int(rng.uniform(0,d-.04)*R);o[j:j+len(q)]+=bd(R,rng,1200,8500,len(q))*np.exp(-q*190)*rng.uniform(.2,1.1)
    q=np.arange(len(o))/R;return o*np.minimum(1,q/.3)*np.minimum(1,(d-q)/.5)
def wind(R,rng,d=3.):
    q=q_(R,d);e=np.sin(np.pi*q/d)**.8*(.6+.4*np.sin(2*np.pi*.9*q));return (bd(R,rng,220,760,len(q))+bd(R,rng,900,1250,len(q))*np.clip(np.sin(2*np.pi*.6*q+1),0,1)*.6)*e*.8
def cloth(R,rng):q=q_(R,.8);return bd(R,rng,400,4200,len(q))*np.sin(np.pi*q/.8)**1.5*(.5+.5*np.sign(np.sin(2*np.pi*9*q)))*.7
def pour(R,rng):                # tea into a small glass: bubbles that climb
    o=np.zeros(int(1.2*R))
    for i in range(46):q=q_(R,.05);f=700+900*i/46+rng.uniform(-120,160);j=int((i*.022+rng.uniform(0,.01))*R);o[j:j+len(q)]+=np.sin(2*np.pi*(f*q+2500*q*q))*np.exp(-q*70)*.3
    return o+bd(R,rng,2500,7000,len(o))*np.sin(np.pi*np.arange(len(o))/len(o))*.07
def clink(R,rng):q=q_(R,.7);return sum(np.sin(2*np.pi*f*q)*np.exp(-q*k)*g for f,k,g in((2310,9,.5),(3870,13,.35),(6120,20,.2)))*.35
def camel(R,rng):               # camel: a long bubbling groan
    d=1.3;q=q_(R,d);k=q/d;f=105+38*np.sin(np.pi*k)+9*np.sin(2*np.pi*11*q);return voicebox(R,rng,f,.12,13,((420,1.),(900,.7),(1900,.25)))*np.sin(np.pi*k)**.6*.8
def rise(R,rng):                # something heavy comes up out of the sand
    d=1.3;q=q_(R,d);k=q/d;w=2*np.pi*np.cumsum(38*(3.2**k))/R;return (np.tanh(np.sin(w)*3)*.5+bd(R,rng,500,4200,len(q))*.55*k)*np.minimum(1,q/.08)*np.minimum(1,(d-q)/.05)*(.3+.7*k)
def bones_(R,rng):
    o=np.zeros(int(1.*R))
    for i in range(7):q=q_(R,.1);f=rng.uniform(500,1100);j=int((i*.11+rng.uniform(0,.04))*R);o[j:j+len(q)]+=(np.sin(2*np.pi*f*q)*np.exp(-q*60)+bd(R,rng,900,5000,len(q))*np.exp(-q*130)*.5)*.5
    return o
def runs(R,rng):
    o=np.zeros(int(2.2*R));q=q_(R,.14)
    for i in range(9):j=int(i*.215*R);o[j:j+len(q)]+=(bd(R,rng,700,4500,len(q))*np.exp(-q*30)*.6+np.sin(2*np.pi*88*q)*np.exp(-q*30))*.6
    return o
def gasp(R,rng):q=q_(R,.42);k=q/.42;return bd(R,rng,900,4600,len(q))*np.sin(np.pi*k**1.6)*.75
SOUNDS=dict(clop=clop,clops=clops,clopfar=clopfar,yowl=yowl,yowlbig=yowlbig,purr=purr,hiss=hiss,giggle=giggle,whoosh=whoosh,whack=whack,drop=drop,sandy=sandy,crackle=crackle,wind=wind,cloth=cloth,pour=pour,clink=clink,camel=camel,rise=rise,bones_=bones_,runs=runs,gasp=gasp)
SFX=[('clop','open','a',-3.0,1.1),('clop','open','a',-2.35,1.2),('clop','open','a',-1.7,1.3),('purr','open','a',-3.3,.6),('yowlbig','open','a',-1.45,.95),
('whoosh','open',0,.28,.7),('whack','open',0,.55,1.),('drop','open',0,1.5,.8),('whoosh','open',1,.3,.7),('whack','open',1,.57,1.),('rise','open',1,.95,.6),('bones_','open',1,1.1,.6),('hiss','open','b',-.1,.8),
('wind','name','a',.1,.5),('clopfar','name',0,.7,.8),('puff','name',1,.0,.5),('puff','name',1,.6,.5),('puff','name',1,1.2,.5),('yowl','name','b',-.1,.6),
('tick','three','a',1.2,.5),('crackle','three',1,.0,.8),('tick','three',2,-.1,.5),('clop','three',2,1.5,.7),('clop','three',2,1.85,.8),('whoosh','three',3,-.05,.5),('whack','three',3,.3,.7),('whack','three',3,1.75,.8),('hiss','three','b',-.2,.5),
('sandy','poet','a',.2,.4),('crackle','poet',0,.3,.4),('whack','poet',1,.45,.8),('drop','poet',1,1.35,.7),
('purr','whisper','a',.2,.6),('hiss','again','b',-.15,.5),
('tick','morning','a',.2,.4),('wind','morning','a',1.,.3),('clink','morning','b',-.5,.4),
('wind','me','a',0,.5),('camel','me',0,1.9,.5),('sandy','me',1,.2,.6),('sandy','me',1,1.3,.6),
('wind','fire','a',-.1,.4),('crackle','fire',1,-.3,.9),('crackle','fire',2,-.3,.8),('pour','fire',2,.6,.7),('clink','fire','b',-.1,.7),
('wind','wind','a',-.4,.9),('cloth','wind','a',.8,.9),('cloth','wind','a',1.35,.8),
('thud','hooves','a',-.05,1.),('clop','hooves','b',.15,1.1),('clop','hooves','b',.45,1.2),('sting','hooves','a',-.9,.4),
('heart','change','a',-.1,.8),('purr','change',1,-.45,.8),('bones_','change',1,.6,.9),('rise','change','b',-.9,.8),('yowlbig','change','b',-.05,1.1),
('hiss','hit','a',.1,.5),('whoosh','hit',1,-.55,.9),('whack','hit',1,-.28,1.3),('bones_','hit',1,.1,.4),
('drop','fell','a',.15,1.),('sandy','fell','a',.6,.5),('crackle','fell',0,.6,.5),('heart','fell',1,-.3,.6),
('purr','again2','a',-.3,.4),('hiss','again2','b',-.05,.7),
('drop','run',1,.75,.5),('runs','run',1,1.0,1.),('gasp','run','b',.2,.6),
('wind','salim','a',0,.35),('camel','salim',1,.4,.8),('tick','salim',3,.0,.5),
('whoosh','stick','a',.5,.4),('sting','stick','b',-.9,.4),
('whoosh','say2',0,.3,.7),('whack','say2',0,.62,1.2),('hiss','say2',0,1.15,.5),('clopfar','say2','b',-.2,.7),
('clop','end','a',-.35,.8),('heart','end','a',-.2,.7),('clop','end','b',.1,1.2),('clop','end','b',.5,1.3),('clop','end','b',.9,1.4),('camel','end','b',.75,.6),('yowlbig','end','b',1.25,1.4),('giggle','end','b',3.0,.7),('thud','end','b',3.6,1.3)]
MUSIC=[('poet','morning')]
# The song. One long note, then two short ones: one blow, two blows. Each time he gets up, he is a little higher.
SONG=dict(root='D',scale='hijaz',bpm=136,folk='oud',drop='flute',perc='frame',margin=12,
 hook ="1---5-5-4-3----- 2---6-6-5-4----- 3---7-7-6-5----- 5-4-3-2-1-------",bass ="1 2 3 2/1",
 hook2="8---8-7-6-5----- 7---7-6-5-4----- 6---6-5-4-3----- 2-3-4-2-1-------",bass2="1 7 2 2/1",
 plan=[('intro','full'),('open','groove'),('poet','folk'),('whisper','stop'),('again','tense'),('morning','folk'),('me','groove'),('fire','folk',dict(gain=.85)),('wind','tense'),('hooves','stop'),
  ('change','tense'),('change:b','full',dict(at=-.1)),('hit','groove'),('hit:1','stop',dict(at=-.15)),('fell','box'),('fell:1','stop'),('again2','tense'),('run','full'),
  ('salim','folk',dict(gain=.85)),('stick','groove'),('say2','hits'),('end','tense'),('end:b','full',dict(at=1.2)),('end:b','last',dict(at=3.7))])
SILENT=[('hooves','change'),('fell','again2')]
