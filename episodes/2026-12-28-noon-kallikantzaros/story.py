"""The Kallikantzaros (Greek legend of the twelve nights after Christmas). Same format as El Silbon; lines with a dict as sixth value use the monster's voice.
Legend (Lawson, Modern Greek Folklore; To Vima; Greek Reporter; godsandmonsters.info): black, shaggy, goat legs, monkey arms, hooked nails; has to count
the holes of a sieve or colander and dares not say three, so he counts one, two, one, two until daylight; a hearth fire shuts the chimney; saws at the tree
that holds up the world, which heals while he is up here at Christmas.
Ending in one sentence: the sleepy narrator said "three" for him, so he could count on to nine, the last hole, and then he was allowed to come in."""
import numpy as np
from scipy.signal import butter,sosfilt
VOICE='am_michael';PITCH=.95;INTRO=3.3;CRICKETS=.35
M=dict(voice='am_fenrir',pitch=.78,rough=1,gap=.5)
LINES=[
('two',"This monster can only count to two.",.35,1.0),
('past',"If he ever gets past two, he comes inside.",.7,.96),
('name',"In Greece, they call him the Kallikantzaros. He comes in the twelve nights after Christmas.",.4,1.0,"In Greece, they call him the Kahlee-kahndza-rohs. He comes in the twelve nights after Christmas."),
('holy',"Three is a holy number. So he doesn't dare to say it.",.5,.98),
('three',"Remember three things. Put a colander at your door, and he has to count every hole before he can come in. Keep a fire burning, and he can't use the chimney. And when the sun comes up, he has to go.",.55,1.02),
('tree',"All year, they say, his kind live under the earth, and saw at the tree that holds up the world.",.35,1.0),
('heal',"But every Christmas, they climb up to scare us. And while they are gone, the tree heals.",.6,1.0),
('house',"I live alone, in an old stone house by the sea.",.4,1.02),
('ready',"That night, I lit a big fire. And I put my colander outside the door. It has nine holes.",.7,1.0),
('roof',"After midnight, I heard hooves on my roof.",.7,.98),
('chim',"He looked down the chimney. But he saw the fire.",.6,1.0),
('door',"So he climbed down to my door. And he found the colander.",.6,1.0),
('m1',"One. Two.",.7,.85,None,M),
('stuck',"Then he stopped. And he started again.",.45,1.0),
('m2',"One. Two.",.5,.85,None,M),
('hours',"He did that for hours. I only had to wait for the sun.",.5,1.0),
('sleep',"I sat by the fire, and my eyes got heavy.",.5,.94),
('m3',"One. Two.",.6,.8,None,M),
('said',"And half asleep, I said it for him.",.55,.93),
('isay',"Three.",.9,.85),
('quiet',"The counting stopped.",1.3,.92),
('m4',"Four.",1.0,.8,None,M),
('m5',"Five. Six. Seven.",.6,.95,None,dict(M,gap=.35)),
('sun',"I looked out of the window. The sun was almost up.",.5,1.03),
('m8',"Eight. Nine.",.8,.8,None,dict(M,gap=.7)),
('end',"And then, he opened my door.",4.0,.88)]
SAYS={'say1':("One.",M),'say2':("Two.",M)}
def bd(R,rng,lo,hi,n):return sosfilt(butter(2,[lo,hi],'band',fs=R,output='sos'),rng.standard_normal(n))
def q_(R,d):return np.arange(int(d*R))/R
def tink(R,rng):            # a hooked nail in a copper hole
    q=q_(R,1.3);return sum(a*np.sin(2*np.pi*f*q*(1+.001*np.sin(2*np.pi*5*q)))*np.exp(-q*k) for f,a,k in((1244,.3,5),(1873,.22,6),(2760,.16,8),(4120,.1,12)))*np.minimum(1,q/.002)+bd(R,rng,2500,9000,len(q))*np.exp(-q*70)*.5
def scrape(R,rng):          # nail dragged around the rim
    q=q_(R,1.1);return (bd(R,rng,1800,5200,len(q))*(.5+.5*np.sin(2*np.pi*38*q))+.2*np.sin(2*np.pi*(1700+260*q)*q))*np.sin(np.pi*q/1.1)*.3
def hoof(R,rng):
    q=q_(R,.4);return (np.sin(2*np.pi*(95*q+3*(1-np.exp(-q*40))))*np.exp(-q*14)+np.sin(2*np.pi*640*q)*np.exp(-q*60)*.5+bd(R,rng,500,2600,len(q))*np.exp(-q*80)*.8)*.8
def hooves(R,rng):
    o=np.zeros(int(3*R))
    for i,x in enumerate((0,.2,.75,.95,1.5,1.7,2.2)):h=hoof(R,rng);j=int(x*R);o[j:j+len(h)]+=h[:len(o)-j]*(.65+.05*i)
    return o
def fire(R,rng,d=3.4):
    q=q_(R,d);o=bd(R,rng,90,500,len(q))*.28*(.7+.3*np.sin(2*np.pi*1.7*q))
    for _ in range(34):
        j=int(rng.uniform(0,d-.05)*R);n=int(.03*R);p=q_(R,.03);o[j:j+n]+=bd(R,rng,1500,8000,n)*np.exp(-p*190)*rng.uniform(.4,1.4)
    return o*np.minimum(1,q/.25)*np.minimum(1,(d-q)/.6)
def whoomp(R,rng):q=q_(R,1.2);return bd(R,rng,120,1400,len(q))*np.minimum(1,q/.09)*np.exp(-q*3.6)*1.1
def sea(R,rng,d=5.):q=q_(R,d);return (bd(R,rng,250,1500,len(q))*.6+bd(R,rng,1800,6500,len(q))*.25)*(np.sin(np.pi*np.minimum(1,q/2.6))**2*(q<2.6)+np.sin(np.pi*np.clip((q-2.4)/2.6,0,1))**2)*.45
def saw(R,rng):
    o=np.zeros(int(3.1*R));q=q_(R,.42)
    for i in range(6):j=int(i*.5*R);o[j:j+len(q)]+=bd(R,rng,700 if i%2 else 1000,4200,len(q))*(.45+.55*np.sign(np.sin(2*np.pi*74*q)))*np.sin(np.pi*q/.42)*.42
    return o
def bloom(R,rng):q=q_(R,2.);return sum(np.sin(2*np.pi*f*np.clip(q-i*.13,0,9))*np.exp(-np.clip(q-i*.13,0,9)*2.4)*(q>i*.13) for i,f in enumerate((294,370,440,587,740,880)))*.07
def chuckle(R,rng):         # low throaty goat laugh
    o=np.zeros(int(1.9*R));q=q_(R,.17)
    for i in range(8):
        f=128-5*i;s=np.sign(np.sin(2*np.pi*f*q+1.2*np.sin(2*np.pi*31*q)));x=(s*.4+bd(R,rng,300,1700,len(q))*.7)*np.sin(np.pi*q/.17)**.8;j=int(i*.205*R);o[j:j+len(q)]+=x*(.9-.07*i)
    return sosfilt(butter(2,[120,1900],'band',fs=R,output='sos'),o)*.7
def sniff(R,rng):
    o=np.zeros(int(1.*R));q=q_(R,.2)
    for i in range(3):j=int(i*.27*R);o[j:j+len(q)]+=bd(R,rng,900,4200,len(q))*np.sin(np.pi*q/.2)**2*.7
    return o
def snarl(R,rng):
    q=q_(R,1.9);f=74+40*np.minimum(1,q/.3)-24*q;w=2*np.pi*np.cumsum(f)/R;x=np.sign(np.sin(w+2*np.sin(w*.5)))*.5+bd(R,rng,250,2600,len(q))*(.6+.4*np.sin(2*np.pi*33*q));return sosfilt(butter(2,[90,2800],'band',fs=R,output='sos'),x)*np.minimum(1,q/.08)*np.minimum(1,(1.9-q)/.5)*.9
def chime(R,rng):q=q_(R,2.4);return sum(a*np.sin(2*np.pi*f*q)*np.exp(-q*k) for f,a,k in((523,.3,1.6),(784,.24,1.9),(1047,.16,2.4),(1570,.1,3)))*np.minimum(1,q/.01)*.55
SOUNDS=dict(tink=tink,scrape=scrape,hoof=hoof,hooves=hooves,fire=fire,whoomp=whoomp,sea=sea,saw=saw,bloom=bloom,chuckle=chuckle,sniff=sniff,snarl=snarl,chime=chime)
SFX=[('sea','two','a',-3.3,.5),('tink','two','a',-2.75,1.),('say1','two','a',-2.7,1.),('tink','two','a',-1.65,1.),('say2','two','a',-1.6,1.),('scrape','two','a',-.75,.6),
('tink','two','a',.55,.5),('tink','two','a',1.2,.5),('sniff','two','b',-.3,.5),('creak','past','a',.9,.9),('sting','past','b',-1.3,.8),('thud','past','b',-.1,.9),
('thud','name','a',-.2,.9),('chuckle','name','b',-1.2,.55),('chime','holy','a',.15,.8),('snarl','holy','b',-1.1,.45),
('tick','three','a',1.4,.6),('tink','three','a',2.2,.55),('tink','three','a',2.8,.55),('whoomp','three','a',5.8,.6),('fire','three','a',5.8,.6),('chime','three','b',-1.9,.7),
('saw','tree','a',1.6,.75),('creak','tree','b',-1.0,.7),('hooves','heal','a',.6,.45),('bloom','heal','b',-1.9,1.),
('sea','house','a',-.3,.8),('whoomp','ready','a',.9,1.),('fire','ready','a',1.,.9),('tink','ready','b',-1.9,.7),('tink','ready','b',-.75,.35),
('hooves','roof','a',.7,1.1),('heart','roof','a',.8,.45),('sniff','chim','a',.5,.9),('fire','chim','b',-1.6,1.1),('snarl','chim','b',-.6,.55),
('hoof','door','a',1.35,1.1),('sniff','door','a',1.7,.6),('scrape','door','b',-.5,.7),
('sting','stuck','a',-.3,.45),('snarl','stuck','a',.35,.4),('fire','hours','a',.2,.6),('sea','hours','b',-1.6,.5),('fire','sleep','a',0,.7),('heart','sleep','a',1.,.4),
('heart','said','a',0,.5),('chime','isay','a',.05,1.),('thud','quiet','a',-.75,.9),('heart','quiet','a',.1,.9),
('sting','m4','a',-1.4,.9),('thud','m4','a',.05,1.1),('chuckle','m4','b',.1,.8),('heart','m5','a',0,.7),('heart','sun','a',.2,.8),('fire','sun','a',0,.4),
('sting','m8','b',-1.3,.7),('creak','end','a',.25,1.),('creak','end','b',-.75,1.),('chuckle','end','b',.35,.9),('sting','end','b',1.0,1.),('snarl','end','b',2.68,1.3),('thud','end','b',2.75,1.2)]
for l,n in(('m1',2),('m2',2),('m3',2),('m4',1),('m5',3),('m8',2)):SFX+=[('tink',l,i,-.14,.45 if l!='m3' else .35) for i in range(n)]      # a number: start of that sentence
MUSIC=[('name','heal'),('house','ready')]
SILENT=[('quiet','m4')]
