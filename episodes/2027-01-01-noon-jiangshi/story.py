"""The Jiangshi (Chinese legend). Same format as El Silbon.
Legend (Wikipedia "Jiangshi"; ancient-origins.net "The Living Dead: Chinese Hopping Vampires"; theworldofchinese.com "The real walking dead"; historycollection.com): a stiff
corpse with greenish-white skin and long white hair that hops with its arms stretched out and feeds on the qi, the life breath, of the living; it is blind and cannot find you
while you hold your breath; a yellow paper on the forehead makes it stand still; it withdraws when the rooster crows; in Xiangxi (Hunan) priests with a bell led men who had
died far from home back at night, and the dead rested in inns of their own, standing in a row along the wall. Blood drinking and "corpse poison" come from films: left out.
Ending in one sentence: the innkeeper puts the paper back on the dead man's forehead, but then he breathes out, his breath blows the light paper away just as the wind did
before, the Jiangshi takes his life breath, and in the morning the priest counts eight dead men instead of seven, because the innkeeper is the eighth."""
import numpy as np
from scipy.signal import butter,sosfilt
VOICE='am_michael';PITCH=.95;INTRO=3.4;CRICKETS=0
J="jahng-shuh"
LINES=[
('open',"Hold your breath. If you breathe, he finds you.",.55,.97),
('name',"In China, they call him the Jiangshi. He is a dead man, and he hops.",.5,1.0,f"In China, they call him the {J}. He is a dead man, and he hops."),
('three',"Remember three things. He is blind, so he finds you by your breath. A yellow paper on his forehead makes him stand still. And when the rooster crows, his night is over.",.6,1.0),
('home',"Long ago, they say, many men died far from home. So a priest put a paper on every forehead, and rang his bell.",.4,1.0),
('march',"And at night, the dead men hopped home.",.5,.98),
('rest',"They even had their own inns. There they stood along the wall, and waited.",.6,1.0),
('me',"I kept one of these inns. One night, the wind was so strong that the priest had to stay.",.4,1.0),
('seven',"So seven dead men stood along my wall.",.7,.97),
('wind',"Then the wind pushed the window open. And one paper flew away.",.7,.98),
('six',"I picked it up. Then I counted the dead men. Six.",1.0,.95,None,dict(gap=.75)),
('hop',"And something hopped. Right behind me.",1.5,.93),
('hold',"I held my breath. His nose almost touched mine. But he couldn't find me.",.8,.97,None,dict(gap=.55)),
('press',"Very slowly, I lifted my hand. And I put the paper back on his forehead.",.6,.97),
('still',"He stood still.",1.0,.93),
('stuck',"I was stuck between his arms and the wall. But now I only had to wait for the rooster.",.5,1.0),
('out',"I had held my breath for so long. So I let it out. Right into his face.",1.0,.97,None,dict(gap=.3)),
('flew',"And the paper flew away.",3.0,.92),
('rooster',"Then the rooster crowed. One breath too late.",.9,.95),
('end',"In the morning, the priest counted the dead men along my wall. Eight.",4.4,.95,None,dict(gap=.75))]
def bd(R,rng,lo,hi,n):return sosfilt(butter(2,[lo,hi],'band',fs=R,output='sos'),rng.standard_normal(n))
def q_(R,d):return np.arange(int(d*R))/R
def hop(R,rng):                 # both stiff feet at once: heavy stamp on planks, a dry click of the knees, cloth
    q=q_(R,.75);x=np.sin(2*np.pi*(52*q+5*(1-np.exp(-q*30))))*np.exp(-q*8)*1.1+(np.sin(2*np.pi*168*q)*.5+np.sin(2*np.pi*271*q)*.3)*np.exp(-q*24)+bd(R,rng,200,1800,len(q))*np.exp(-q*42)*.9
    i=int(.05*R);p=q_(R,.09);x[i:i+len(p)]+=(np.sin(2*np.pi*1150*p)+bd(R,rng,900,4000,len(p)))*np.exp(-p*85)*.4;return x
def hops(R,rng,n=3,g=.8):
    o=np.zeros(int((n*g+.8)*R));h=hop(R,rng)
    for i in range(n):j=int(i*g*R);o[j:j+len(h)]+=h[:len(o)-j]*(.6+.4*(i+1)/n)
    return o
def hopfar(R,rng):return sosfilt(butter(2,520,fs=R,output='sos'),hops(R,rng,4,.62))*.8
def sniff(R,rng):               # his signature: three short dry pulls of air through a dead nose, then a long one
    o=[]
    for d,g in((.2,.6),(.2,.75),(.85,1.)):
        q=q_(R,d);k=q/d;n=bd(R,rng,900,5200,len(q))*.75+bd(R,rng,1700,2500,len(q))*(1.+.8*k);o+=[n*np.sin(np.pi*k**.6)**.8*(.75+.25*np.sin(2*np.pi*33*q))*g*.62,np.zeros(int(.1*R))]
    return np.concatenate(o)
def inhale(R,rng,d=1.9):        # he pulls the life breath out: rising air with a hollow tone
    q=q_(R,d);k=q/d;o=np.zeros(len(q))
    for j,f in enumerate((400,700,1200,2000,3300)):o+=bd(R,rng,f*.75,f*1.35,len(q))*np.exp(-((k*4-j)/1.1)**2)
    w=2*np.pi*np.cumsum(120*(3.2**k)*(1+.02*np.sin(2*np.pi*7*q)))/R;return (o*.8+(np.sin(w)+.5*np.sin(2.01*w)+.3*np.sin(3.02*w))*.35)*np.minimum(1,q/.1)*np.minimum(1,(d-q)/.05)*(.35+.65*k)*.8
def groan(R,rng):               # throat of a corpse
    q=q_(R,1.4);w=2*np.pi*np.cumsum(66*(1-.2*q/1.4)*(1+.04*np.sin(2*np.pi*4*q)))/R;x=sum(np.sin(h*w)/h**.6 for h in range(1,18));y=sum(sosfilt(butter(2,[a*.8,a*1.2],'band',fs=R,output='sos'),x)*g for a,g in((380,1.),(900,.6),(2200,.2)))
    return (y*.6+bd(R,rng,400,2400,len(q))*.25)*np.sin(np.pi*q/1.4)**.7*(.6+.4*np.sin(2*np.pi*19*q))*.8
def bell(R,rng,f=1720):         # the priest's small hand bell
    q=q_(R,1.7);return sum(np.sin(2*np.pi*f*r*q+r)*g*np.exp(-q*k) for r,g,k in((1,.8,3.2),(1.006,.5,3.4),(2.02,.35,6),(2.98,.28,9),(5.2,.12,18)))*.2*np.minimum(1,q/.001)
def bells(R,rng):
    o=np.zeros(int(3.2*R));b=bell(R,rng)
    for t,g in((0,1.),(.22,.6),(.88,1.),(1.10,.6)):j=int(t*R);o[j:j+len(b)]+=b[:len(o)-j]*g
    return o
def gust(R,rng,d=2.6):
    q=q_(R,d);e=np.sin(np.pi*q/d)**.8*(.65+.35*np.sin(2*np.pi*1.3*q));return (bd(R,rng,240,900,len(q))*.9+bd(R,rng,1000,1500,len(q))*np.clip(np.sin(2*np.pi*.8*q),0,1)*.45)*e*.8
def flap(R,rng,d=1.):           # one thin sheet of paper in the wind
    o=np.zeros(int((d+.1)*R));t=0.
    while t<d:q=q_(R,.05);x=bd(R,rng,1500,7500,len(q))*np.exp(-q*75)*rng.uniform(.4,.9);j=int(t*R);x=x[:len(o)-j];o[j:j+len(x)]+=x;t+=rng.uniform(.035,.085)
    return o*.8
def flapshort(R,rng):return flap(R,rng,.45)
def stick(R,rng):q=q_(R,.3);return bd(R,rng,600,5000,len(q))*np.exp(-q*50)*1.1+np.sin(2*np.pi*130*q)*np.exp(-q*24)*.6
def shutter(R,rng):
    q=q_(R,.6);x=(np.sin(2*np.pi*140*q)*.8+np.sin(2*np.pi*233*q)*.5+bd(R,rng,250,2600,len(q)))*np.exp(-q*17);o=np.zeros(int(1.2*R));o[:len(x)]+=x;j=int(.34*R);o[j:j+len(x)]+=x*.45;return o
def blow(R,rng):q=q_(R,1.1);return (bd(R,rng,500,2200,len(q))+bd(R,rng,2200,6000,len(q))*.5)*np.minimum(1,q/.08)*np.exp(-q*2.2)*np.minimum(1,(1.1-q)/.2)*.8
def gasp(R,rng):q=q_(R,.42);k=q/.42;return bd(R,rng,900,4600,len(q))*np.sin(np.pi*k**1.6)*.75
def crow(R,rng):                # rooster: ko-ko-ri-kooo
    o=[]
    for d,a,b,g in((.16,520,760,.8),(.15,700,900,.9),(.34,850,1120,1.),(1.05,1080,560,1.)):
        q=q_(R,d);k=q/d;f=a+(b-a)*(k**.8 if b>a else k**2.2);w=2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*24*q)))/R;x=sum(np.sin(h*w+.3*h)/h**.75 for h in range(1,11));x=np.tanh(x*(1+.25*np.sin(2*np.pi*70*q)));x=sosfilt(butter(2,[500,5200],'band',fs=R,output='sos'),x)
        o+=[x*np.minimum(1,q/.02)*np.minimum(1,(d-q)/.06)*g*.42,np.zeros(int(.035*R))]
    return np.concatenate(o)
def wblock(R,rng):q=q_(R,.25);return (np.sin(2*np.pi*760*q)+.6*np.sin(2*np.pi*1210*q))*np.exp(-q*36)*.6
def cloth(R,rng):q=q_(R,.6);return bd(R,rng,500,4600,len(q))*np.sin(np.pi*q/.6)**2*(.6+.4*np.sin(2*np.pi*11*q))*.7
def swish(R,rng):q=q_(R,.7);return bd(R,rng,300,2600,len(q))*np.sin(np.pi*q/.7)**3*1.2
def steps2(R,rng):
    o=np.zeros(int(2.*R));q=q_(R,.12)
    for i in range(4):j=int(i*.4*R);o[j:j+len(q)]+=(bd(R,rng,400,2400,len(q))*np.exp(-q*40)+np.sin(2*np.pi*170*q)*np.exp(-q*40)*.6)*.6
    return o
SOUNDS=dict(hop=hop,hops=hops,hopfar=hopfar,sniff=sniff,inhale=inhale,groan=groan,bell=bell,bells=bells,gust=gust,flap=flap,flapshort=flapshort,stick=stick,shutter=shutter,blow=blow,gasp=gasp,crow=crow,wblock=wblock,cloth=cloth,swish=swish,steps2=steps2)
SFX=[('hop','open','a',-3.05,.8),('hop','open','a',-2.25,.95),('hop','open','a',-1.45,1.15),('sniff','open','a',-1.35,.9),('groan','open','a',-2.9,.4),
('gasp','open','a',-.1,.5),('blow','open','b',-1.3,.35),('hop','open','b',-.05,.8),
('gust','name','a',.1,.4),('bell','name','a',.2,.4),('hop','name','b',-1.35,.6),('hop','name','b',-.6,.7),('hop','name','b',.12,.8),
('tick','three','a',1.4,.6),('sniff','three','a',2.7,.55),('tick','three','a',4.3,.6),('stick','three','a',5.08,.8),('tick','three','a',7.75,.6),('crow','three','a',7.95,.3),('thud','three','b',-.15,.8),
('gust','home','a',.4,.35),('stick','home','a',3.6,.7),('bells','home','b',-.75,.7),
('hopfar','march','a',-.1,.9),('bell','march','b',-.3,.45),
('hopfar','rest','a',.1,.3),('wblock','rest','b',-1.3,.5),('wblock','rest','b',-.2,.5),
('gust','me','a',0,.4),('creak','me','a',.6,.3),('gust','me','a',2.2,.7),('bell','me','b',-.9,.4),
('hop','seven','a',.0,.4),('thud','seven','b',-.3,.7),('flapshort','seven','b',-.1,.6),
('gust','wind','a',-.5,.8),('shutter','wind','a',1.15,1.),('flap','wind','b',-1.25,.8),('flap','wind','b',-.05,.6),
('steps2','six',0,-.2,.5),('wblock','six',1,.15,.55),('wblock','six',1,.45,.55),('wblock','six',1,.75,.55),('wblock','six',1,1.05,.55),('wblock','six',1,1.35,.55),('sting','six',2,-.9,.6),('thud','six',2,.05,.9),
('hop','hop','a',-.5,1.1),('hop','hop','b',.05,1.2),('hop','hop','b',.78,1.3),('sting','hop','b',-.9,.6),('gasp','hop','b',1.15,.8),
('heart','hold','a',.2,.9),('sniff','hold',1,-.75,.6),('sniff','hold','b',-.15,.85),
('heart','press','a',.0,.7),('cloth','press','a',.4,.5),('stick','press','b',-.35,1.1),
('groan','still','a',.6,.5),('thud','still','b',-.1,.6),
('gust','stuck','a',.3,.35),('tick','stuck','b',-1.9,.45),('tick','stuck','b',-1.1,.45),('tick','stuck','b',-.3,.45),
('heart','out','a',.0,.6),('blow','out',1,.35,.9),('blow','out','b',-.15,1.),
('flap','flew','a',.0,.9),('sting','flew','a',-.5,.6),('sniff','flew','b',.0,.8),('hop','flew','b',.75,1.3),('inhale','flew','b',.85,1.1),('thud','flew','b',2.65,1.3),
('crow','rooster','a',-.65,.75),('gust','rooster','a',1.6,.4),
('bell','end','a',.1,.4),('steps2','end','a',.2,.4),('wblock','end','a',0.90,.4),('wblock','end','a',1.23,.4),('wblock','end','a',1.56,.4),('wblock','end','a',1.89,.4),('wblock','end','a',2.22,.4),('wblock','end','a',2.55,.4),('wblock','end','a',2.88,.4),('sting','end',1,-.9,.7),('thud','end',1,.05,1.),
('gust','end','b',.7,.8),('flap','end','b',1.0,.9),('sniff','end','b',1.9,.9),('hop','end','b',3.35,1.3),('flapshort','end','b',3.2,1.)]
MUSIC=[('home','rest')]
# The song. The tune hops like he does: two short stamps, then a jump, and every jump lands higher.
SONG=dict(root='G',scale='pentatonic',bpm=136,folk='koto',drop='fiddle',perc='taiko',margin=11,
 hook ="1.1.5---4-5-----1.1.6---5-6-----1.1.8---6-8-----6-5-4-3-1-------",bass ="1 5 3 4/1",
 hook2="8---6-5-6-------5---4-3-4-------3.3.5---4-3-----2---3-2-1-------",bass2="2 5 3 4/1",
 plan=[('intro','full'),('open','groove'),('home','folk'),('march','folk',dict(up=12)),('rest','folk'),('me','groove'),('wind','tense'),('six','hits'),
  ('six:2','stop'),('hop','tense'),('hop:b','full'),('hold','stop'),('hold:1','tense'),('still','box'),('stuck','folk',dict(gain=.8)),('out','tense'),('flew','stop'),('flew:b','full',dict(at=.72)),
  ('rooster','folk'),('end','groove'),('end:1','stop',dict(at=-.3)),('end:b','full',dict(at=.6)),('end:b','last',dict(at=3.6))])
SILENT=[('hold','press'),('six','hop')]
