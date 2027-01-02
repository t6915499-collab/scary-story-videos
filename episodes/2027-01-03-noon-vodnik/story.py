"""Vodnik (Czech legend). Same format as El Silbon.
Legend (Wikipedia "Vodyanoy", Czech and Slovak part; bachelor's thesis on the vodnik, Charles University, dspace.cuni.cz 20.500.11956/148277, after Grohmann, Jungmann 1821,
Urban and Svatek; teraz.sk "vodnici"): a green man who lives in ponds and near mills and can pass for an ordinary man in a green coat; the left tail of his coat always
drips; on land he has no strength, in the water he pulls everything down; he hangs ribbons over the water as bait; he likes to play cards; he keeps the souls of the
drowned in little pots with lids, and in one tale a woman finds the pots in his house and sets the souls free. (The children in some versions are left out.)
Ending in one sentence: Jan had tied the dried-out Vodnik to a fence and opened his cups, but after ten weeks without rain it began to rain on the Vodnik's coat, so he
was wet and strong again, and put Jan's soul into the cup that was waiting with Jan's name on it."""
import numpy as np
from scipy.signal import butter,sosfilt
VOICE='am_michael';PITCH=.95;INTRO=3.3;CRICKETS=.35
GV=dict(voice='am_fenrir',pitch=.78,rough=1)
V="Vawd-nyeek";J="Yahn"
LINES=[
('open',"Look at his coat. If it drips on a dry day, run.",.5,1.0,None,dict(gap=.45)),
('name',"In Czech legends, he is called the Vodník. He lives in the mill pond, and he collects souls.",.5,1.0,f"In Czech legends, he is called the {V}. He lives in the mill pond, and he collects souls.",dict(gap=.25)),
('three',"Remember three things. The left side of his coat is always wet. On dry land he is weak, but in the water, nobody is stronger. And he keeps your soul in a cup, under a lid. Lift the lid, and it is free.",.6,1.0,None,dict(gap=.3)),
('ribbon',"They say he hangs pretty ribbons over the water. You reach for one, and he pulls you down.",.45,1.0,None,dict(gap=.25)),
('woman',"But one woman found his house. She lifted the lids, and the souls flew home.",.6,1.0,None,dict(gap=.25)),
('me',"My name is Jan, and I am a miller. Last summer, it did not rain for ten weeks.",.5,1.0,f"My name is {J}, and I am a miller. Last summer, it did not rain for ten weeks.",dict(gap=.25)),
('cards',"One hot night, a stranger sat at my table, and we played cards.",.6,1.0),
('drip',"Then I heard dripping.",1.3,.93),
('puddle',"There was water under his chair. Only on the left side.",.7,.97,None,dict(gap=.35)),
('stove',"So I put wood in the stove. More, and more. And his coat got dry.",.5,1.0,None,dict(gap=.3)),
('weak',"He got small, and thin, and weak.",.5,.95),
('beg',"Water! Just one drop!",.6,.95,None,GV),
('tie',"I tied him to the fence, in the dust. Then I let all the water out of his pond.",.5,1.0,None,dict(gap=.3)),
('house',"At the bottom stood his house. And inside were the cups.",.5,1.0,None,dict(gap=.35)),
('lids',"I lifted one lid after another. And the souls flew out, like little lights.",.7,1.0,None,dict(gap=.3)),
('last',"The last cup was empty. It had my name on it.",.7,.96,None,dict(gap=.5)),
('laugh',"I laughed. He was tied up, and he was dry.",.6,1.0,None,dict(gap=.3)),
('drip2',"Then I heard dripping.",1.3,.93),
('rain',"It was raining. On the roof. On the fence. On his coat.",2.7,.95,None,dict(gap=.5)),
('mine',"I kept it for you, Jan.",.9,.88,f"I kept it for you, {J}.",GV),
('end',"It is very dark under the lid.",4.2,.9)]
def bd(R,rng,lo,hi,n):return sosfilt(butter(2,[lo,hi],'band',fs=R,output='sos'),rng.standard_normal(n))
def q_(R,d):return np.arange(int(d*R))/R
def drip(R,rng,f=None):         # one drop falls into a puddle: a short note that bends up, and its echo
    f=f or rng.uniform(760,900);o=np.zeros(int(1.1*R));q=q_(R,.16);x=np.sin(2*np.pi*(f*q+2600*q*q))*np.minimum(1,q/.002)*np.exp(-q*30)+.35*np.sin(2*np.pi*(f*2.3*q+5200*q*q))*np.exp(-q*60)
    for d,g in((0,1.),(.17,.28),(.33,.13),(.52,.06)):i=int(d*R);o[i:i+len(x)]+=x*g
    return o*.75
def drips(R,rng,n=4,g=.62):
    o=np.zeros(int((n*g+1.2)*R))
    for i in range(n):x=drip(R,rng,(820,690,900,740)[i%4]);j=int(i*g*R);o[j:j+len(x)]+=x
    return o
def dripfast(R,rng):return drips(R,rng,9,.24)*.8
def croak(R,rng,d=1.1,f0=62):   # his voice: a frog as big as a man
    q=q_(R,d);k=q/d;f=f0*(1+.35*np.sin(np.pi*k));w=2*np.pi*np.cumsum(f)/R;x=sum(np.sin(h*w)/h**.5 for h in range(1,22));y=sum(sosfilt(butter(2,[a*.8,a*1.25],'band',fs=R,output='sos'),x)*g for a,g in((330,1.),(780,.8),(1500,.4)))
    p=np.clip(np.sin(2*np.pi*(17+13*k)*q),0,1)**.7;return (y*.5+bd(R,rng,300,1800,len(q))*.25)*p*np.sin(np.pi*k)**.5*1.0
def croakbig(R,rng):return croak(R,rng,2.3,44)*1.15+croak(R,rng,2.3,66)*.4
def frogs(R,rng,d=3.):          # small frogs at the pond
    o=np.zeros(int(d*R))
    for _ in range(int(d*3)):
        q=q_(R,.22);f=rng.uniform(900,1500);j=int(rng.uniform(0,d-.25)*R);o[j:j+len(q)]+=np.sin(2*np.pi*f*q)*np.clip(np.sin(2*np.pi*26*q),0,1)*np.sin(np.pi*q/.22)*rng.uniform(.05,.16)
    return o
def splash(R,rng,d=1.6):q=q_(R,d);return (bd(R,rng,300,2600,len(q))*np.exp(-q*4)+bd(R,rng,2500,9000,len(q))*np.exp(-q*5.5)*.6)*np.minimum(1,q/.012)*1.1+np.sin(2*np.pi*(60*q+3*(1-np.exp(-q*20))))*np.exp(-q*8)*.6
def bubbles(R,rng,d=1.6):
    o=np.zeros(int(d*R))
    for i in range(int(d*20)):
        L=rng.uniform(.04,.11);q=q_(R,L);f=rng.uniform(220,760);j=int(rng.uniform(0,d-.12)*R);o[j:j+len(q)]+=np.sin(2*np.pi*(f*q+f*3*q*q))*np.sin(np.pi*q/L)*rng.uniform(.15,.45)
    return o
def rush(R,rng,d=3.4):q=q_(R,d);return (bd(R,rng,120,900,len(q))*1.1+bd(R,rng,900,5000,len(q))*.35)*np.minimum(1,q/.25)*np.minimum(1,(d-q)/1.)*(.8+.2*np.sin(2*np.pi*5*q))
def rain(R,rng,d=9.5):
    n=int(d*R);q=np.arange(n)/R;o=bd(R,rng,1500,9500,n)*.3+bd(R,rng,300,1200,n)*.12
    for _ in range(int(d*40)):p=q_(R,.02);j=int(rng.uniform(0,d-.03)*R);o[j:j+len(p)]+=bd(R,rng,900,6000,len(p))*np.exp(-p*260)*rng.uniform(.3,1.)
    return o*np.minimum(1,q/.5)*np.minimum(1,(d-q)/1.2)
def thunder(R,rng):d=3.;q=q_(R,d);return bd(R,rng,32,170,len(q))*np.minimum(1,q/.03)*np.exp(-q*1.4)*(.6+.4*np.sin(2*np.pi*3.1*q+1))*2.2+bd(R,rng,300,2600,len(q))*np.exp(-q*12)*.5
def lid(R,rng,f=None):          # porcelain lid is lifted
    f=f or rng.uniform(1900,2500);q=q_(R,.55);return sum(np.sin(2*np.pi*f*r*q)*np.exp(-q*k)*g for r,k,g in((1,11,.5),(1.53,15,.35),(2.71,22,.25),(4.1,34,.12)))*.4+bd(R,rng,3000,9000,len(q))*np.exp(-q*80)*.2
def lidshut(R,rng):q=q_(R,.9);return sum(np.sin(2*np.pi*f*q)*np.exp(-q*k)*g for f,k,g in((640,13,.7),(1130,17,.5),(2070,24,.3)))*.5+np.sin(2*np.pi*(52*q+3*(1-np.exp(-q*25))))*np.exp(-q*6)*1.1+bd(R,rng,900,6000,len(q))*np.exp(-q*70)*.6
def rattlecup(R,rng):
    o=np.zeros(int(1.1*R))
    for i in range(8):x=lid(R,rng,1700+60*(i%3))*(.5+.3*(i%2));j=int((i*.075+rng.uniform(0,.02))*R);o[j:j+len(x)]+=x[:len(o)-j]
    return o*.7
def soul(R,rng):                # a soul flies up: three soft glass notes
    o=np.zeros(int(1.9*R))
    for i,f in enumerate((1318.5,1568.,1975.5,2637.)):q=q_(R,1.2);x=(np.sin(2*np.pi*f*q)+.3*np.sin(2*np.pi*f*2.01*q))*np.exp(-q*4.5)*np.minimum(1,q/.01);j=int(i*.11*R);o[j:j+len(x)]+=x*.16
    return o
def flick(R,rng):q=q_(R,.12);return bd(R,rng,1500,8000,len(q))*np.exp(-q*45)*.8
def crackle(R,rng,d=3.2):
    o=bd(R,rng,120,700,int(d*R))*.16
    for _ in range(int(d*17)):q=q_(R,.03);j=int(rng.uniform(0,d-.04)*R);o[j:j+len(q)]+=bd(R,rng,1200,8500,len(q))*np.exp(-q*190)*rng.uniform(.2,1.1)
    q=np.arange(len(o))/R;return o*np.minimum(1,q/.3)*np.minimum(1,(d-q)/.5)
def steam(R,rng,d=1.7):q=q_(R,d);return bd(R,rng,2600,9500,len(q))*np.sin(np.pi*q/d)**.7*.5
def wood(R,rng):q=q_(R,.3);return (np.sin(2*np.pi*190*q)+.5*np.sin(2*np.pi*430*q))*np.exp(-q*26)*.7+bd(R,rng,600,4000,len(q))*np.exp(-q*50)*.6
def shrink(R,rng):d=1.9;q=q_(R,d);k=q/d;w=2*np.pi*np.cumsum(330*(.25**k))/R;return (np.sign(np.sin(w))*.25+np.sin(w)*.6)*(.5+.5*np.sin(2*np.pi*(18-9*k)*q))*np.minimum(1,q/.05)*np.minimum(1,(d-q)/.3)*.4
def rope(R,rng):                # ropes stretch and snap
    q=q_(R,1.1);o=np.sign(np.sin(2*np.pi*(60+70*q)*q))*bd(R,rng,500,2200,len(q))*np.linspace(.2,1,len(q))*.35
    for d in(.62,.82,1.0):p=q_(R,.09);j=int(d*R);o[j:j+len(p)]+=bd(R,rng,900,9000,len(p))*np.exp(-p*55)*1.3
    return o
def knot(R,rng):q=q_(R,.5);return np.sign(np.sin(2*np.pi*(70+40*q)*q))*bd(R,rng,500,1900,len(q))*np.sin(np.pi*q/.5)*.45
def grow(R,rng):d=1.7;q=q_(R,d);k=q/d;w=2*np.pi*np.cumsum(38*(3.6**k))/R;return np.tanh(np.sin(w)*3)*.5*np.minimum(1,q/.08)*np.minimum(1,(d-q)/.05)*(.3+.7*k)
def gasp(R,rng):q=q_(R,.42);k=q/.42;return bd(R,rng,900,4600,len(q))*np.sin(np.pi*k**1.6)*.75
def chuckle(R,rng):             # Jan laughs, short
    o=[]
    for i in range(4):
        d=.15;q=q_(R,d);f=165*(1.15-.06*i);w=2*np.pi*f*q;x=sum(np.sin(h*w)/h**.7 for h in range(1,14));y=sum(sosfilt(butter(2,[a*.8,a*1.2],'band',fs=R,output='sos'),x)*g for a,g in((700,1.),(1200,.7)));o+=[(y*.6+bd(R,rng,700,4000,len(q))*.2)*np.sin(np.pi*q/d)**.7*.6,np.zeros(int(.07*R))]
    return np.concatenate(o)
SOUNDS=dict(drip=drip,drips=drips,dripfast=dripfast,croak=croak,croakbig=croakbig,frogs=frogs,splash=splash,bubbles=bubbles,rush=rush,rain=rain,thunder=thunder,lid=lid,lidshut=lidshut,rattlecup=rattlecup,soul=soul,flick=flick,crackle=crackle,steam=steam,wood=wood,shrink=shrink,rope=rope,knot=knot,grow=grow,gasp=gasp,chuckle=chuckle)
SFX=[('bubbles','open','a',-3.3,.9),('drip','open','a',-2.9,.9),('splash','open','a',-2.35,1.),('drip','open','a',-1.9,.9),('croakbig','open','a',-1.55,1.1),
('drip','open',0,1.15,1.),('drip','open',1,.95,.9),('drip','open','b',.05,1.),('croak','open','b',.05,.6),
('splash','name','a',-.15,.6),('croak','name',0,2.3,.7),('bubbles','name',1,-.2,.8),('lid','name','b',-.7,.5),('rattlecup','name','b',-.1,.5),
('drip','three',1,.3,.7),('drip','three',1,1.3,.8),('drip','three',1,2.1,.8),('steam','three',2,.1,.35),('splash','three',2,1.75,.8),('croak','three',2,3.2,.7),('tick','three',3,.1,.5),('rattlecup','three',3,1.5,.5),('lid','three',4,.3,.9),('soul','three',4,.7,1.),
('tick','ribbon','a',.1,.4),('frogs','ribbon','a',.3,.6),('splash','ribbon',1,1.3,1.),('bubbles','ribbon','b',-.2,.8),
('bubbles','woman','a',.2,.5),('lid','woman',1,.35,.8),('lid','woman',1,.75,.7),('soul','woman',1,1.1,.9),('soul','woman','b',-.2,.8),
('wood','me','a',.1,.4),('steam','me',1,.5,.35),('tick','me','b',-.2,.4),
('crackle','cards','a',-.1,.35),('flick','cards','a',1.9,.8),('flick','cards','a',2.5,.8),('flick','cards','b',-.35,.9),('croak','cards','b',-.05,.3),
('drip','drip','a',-.38,1.1),('drip','drip','b',.1,1.1),('drip','drip','b',.7,1.2),
('drip','puddle',0,1.45,.8),('drip','puddle',1,1.4,1.),('sting','puddle','b',-.9,.4),('heart','puddle','a',.2,.5),
('wood','stove',0,.9,.9),('wood','stove',1,.15,.9),('wood','stove',1,.75,1.),('crackle','stove',0,.9,.9),('crackle','stove',1,.5,.9),('steam','stove',2,.1,.8),
('shrink','weak','a',.2,.9),('steam','weak','a',0,.5),('croak','beg','b',-.05,.6),
('knot','tie',0,.5,1.),('knot','tie',0,1.1,.9),('wood','tie',1,.1,1.),('rush','tie',1,.55,.9),
('bubbles','house','a',.2,.5),('creak','house',1,-.25,.9),('rattlecup','house','b',-.5,.6),
('lid','lids',0,.5,.9),('lid','lids',0,1.0,.9),('lid','lids',0,1.45,.9),('soul','lids',0,.8,.8),('soul','lids',1,.1,1.),('soul','lids',1,1.,1.),('soul','lids','b',-.1,.9),
('lid','last',0,.1,.9),('sting','last','b',-1.2,.6),('thud','last','b',-.15,.8),
('chuckle','laugh','a',-.25,.7),('chuckle','laugh',1,-.35,.6),('steam','laugh',1,.4,.3),
('drip','drip2','a',-.38,1.1),('drip','drip2','b',.1,1.1),('dripfast','drip2','b',.55,1.),
('rain','rain','a',-.2,.5),('thunder','rain','a',-.15,.5),('dripfast','rain',1,.5,.5),('drip','rain',2,.75,.9),('drip','rain','b',.0,1.1),('rope','rain','b',.15,1.1),('grow','rain','b',.3,.7),('croakbig','rain','b',1.25,1.2),('thunder','rain','b',1.1,.7),
('splash','mine','a',-.3,.6),('drip','mine','b',.1,1.),('gasp','mine','b',.3,.7),
('heart','end','a',-.1,.8),('lidshut','end','a',.62,1.2),('rattlecup','end','b',.7,.9),('drip','end','b',1.25,1.),('croakbig','end','b',1.5,1.1),('rattlecup','end','b',2.5,.8),('drip','end','b',3.4,1.3)]
MUSIC=[('ribbon','woman')]
# The song. Three drops and a splash: the same short note three times, then a jump up and one step back down.
SONG=dict(root='E',scale='harmonic',bpm=136,folk='accordion',drop='fiddle',perc='wood',margin=11,
 hook ="5-5-5---8---7--- 4-4-4---7---6--- 3-3-3---6---5--- 5-4-3-2-1-------",bass ="1 4 3/6 5/1",
 hook2="8-8-8---9---8--- 6-6-6---8---6--- 5-5-5---6---4--- 3---2---1-------",bass2="6 4 1 5/1",
 plan=[('intro','full'),('open','groove'),('ribbon','folk'),('me','groove'),('cards','folk',dict(gain=.85)),('drip','stop',dict(at=-.25)),('puddle','tense'),('stove','full'),
  ('weak','groove'),('beg','tense'),('tie','groove'),('tie:1','full'),('house','box'),('lids','folk',dict(up=12,gain=.85)),('last','tense'),('last:b','stop',dict(at=.05)),('laugh','folk',dict(gain=.85)),
  ('drip2','stop',dict(at=-.25)),('rain','hits'),('rain:b','full',dict(at=.9)),('mine','tense'),('end','tense'),('end:b','full',dict(at=1.45)),('end:b','last',dict(at=3.75))])
SILENT=[('drip','puddle'),('drip2','rain')]
