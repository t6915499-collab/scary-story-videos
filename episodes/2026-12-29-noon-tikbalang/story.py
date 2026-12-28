"""The Tikbalang (Philippine legend). Same format as El Silbon; the line with a dict as sixth value is the brother's voice.
Legend (Wikipedia "Tikbalang"; historicmysteries.com/tikbalang; puertoparrot.com): tall and bony, head and hooves of a horse, limbs so long that its knees are
higher than its head when it squats; guards great old trees and the hidden kingdom of the forest; leads travellers in a circle back to the same spot; a shirt worn
inside out breaks the trick, so does asking out loud to pass; takes the shape of someone you know, but smells of tobacco; rain in sunshine = a tikbalang wedding.
Ending in one sentence: the "brother" who told him to turn his shirt the right way round was the Tikbalang (tobacco smell), so the circle closed again and he never got home."""
import numpy as np
from scipy.signal import butter,sosfilt
VOICE='am_michael';PITCH=.95;INTRO=3.2;CRICKETS=1.2
LINES=[
('open',"You walk past this tree. Ten minutes later, you walk past it again.",.4,1.0),
('found',"That means the Tikbalang has found you.",.6,.95,"That means the Teek-bah-lahng has found you."),
('name',"In the Philippines, they say he has the head of a horse. And when he sits down, his knees are higher than his ears.",.45,1.02),
('circle',"He bends your path into a circle. You can walk all night, and you will never get home.",.5,1.0),
('three',"Remember three things. Turn your shirt inside out, and his circle breaks. Ask out loud before you walk through his forest. And he can look like someone you know, but he always smells of tobacco.",.55,1.02),
('guard',"They say he guards the oldest trees, and the hidden kingdom behind them.",.35,1.0),
('wed',"And when it rains while the sun is shining, a Tikbalang is getting married.",.6,1.0,"And when it rains while the sun is shining, a Teek-bah-lahng is getting married."),
('late',"That night it was raining, and I was late. So I took the short way home, through the forest.",.4,1.02),
('sing',"I was singing. And I forgot to ask.",.55,.97),
('scarf',"I passed a huge old tree, and a branch pulled off my yellow scarf. I left it there.",.5,1.02),
('again',"Ten minutes later, I saw my scarf again.",.7,.95),
('other',"So I ran the other way. And there was my scarf.",.6,1.0),
('knees',"Then I looked up. The two branches above me were not branches. They were knees.",.9,.93),
('shirt',"I pulled off my shirt, turned it inside out, and put it back on.",.45,1.06),
('break',"He screamed. And the path was straight again.",.6,1.0),
('lamp',"I ran until I saw a lamp. It was my brother. He had come to look for me.",.5,1.02),
('say',"Your shirt is inside out. Turn it around.",.5,.92,None,dict(voice='am_fenrir',pitch=.93)),
('fix',"I laughed. I was safe now. So I turned it around, and I followed his lamp.",.7,1.0),
('smell',"Then I smelled tobacco.",.9,.9),
('smoke',"My brother doesn't smoke.",.9,.9),
('back',"And on the tree in front of us, was my yellow scarf.",2.9,.92),
('end',"I never got home.",3.6,.85)]
def bd(R,rng,lo,hi,n):return sosfilt(butter(2,[lo,hi],'band',fs=R,output='sos'),rng.standard_normal(n))
def q_(R,d):return np.arange(int(d*R))/R
def neigh(R,rng,d=2.1,f0=880,lo=.34):       # a horse's whinny that turns into a laugh: falling, shaking tone with rough breath
    q=q_(R,d);k=q/d;f=f0*(1-(1-lo)*k**.8)*(1+.10*np.sin(2*np.pi*(11-4*k)*q))*np.minimum(1,.55+q*5);w=2*np.pi*np.cumsum(f)/R
    x=np.sin(w)+.6*np.sin(2*w+.4)+.45*np.sin(3*w)+.25*np.sin(5*w)+.3*np.sign(np.sin(w*.5));am=.35+.65*np.clip(np.sin(2*np.pi*(11-4*k)*q+1),0,1)**.7
    x=x*am+bd(R,rng,900,5000,len(q))*(.35+.4*k);x=sosfilt(butter(2,[260,4300],'band',fs=R,output='sos'),np.tanh(x*.9));return x*np.minimum(1,q/.05)*np.minimum(1,(d-q)/.5)*.5
def scream(R,rng):return neigh(R,rng,1.9,1350,.5)*1.25+sosfilt(butter(2,[90,900],'band',fs=R,output='sos'),neigh(R,rng,1.9,420,.4))*.9
def snort(R,rng):q=q_(R,.75);return bd(R,rng,180,2300,len(q))*(.5+.5*np.sin(2*np.pi*24*q))*np.minimum(1,q/.03)*np.exp(-q*4.5)*1.2
def clop(R,rng):
    q=q_(R,.35);return (np.sin(2*np.pi*(120*q+4*(1-np.exp(-q*45))))*np.exp(-q*16)+.6*np.sin(2*np.pi*760*q)*np.exp(-q*55)+.7*bd(R,rng,600,3000,len(q))*np.exp(-q*75))*.8
def clops(R,rng):
    o=np.zeros(int(2.6*R))
    for i,x in enumerate((0,.62,1.24,1.86)):h=clop(R,rng);j=int(x*R);o[j:j+len(h)]+=h*(.7+.1*i)
    return o
def rain(R,rng,d=9.):
    q=q_(R,d);o=bd(R,rng,1400,8000,len(q))*.11+bd(R,rng,300,1200,len(q))*.07
    for _ in range(int(d*16)):
        j=int(rng.uniform(0,d-.06)*R);n=int(.045*R);p=q_(R,.045)[:n];f=rng.uniform(900,2600);o[j:j+n]+=np.sin(2*np.pi*f*p*(1+3*p))*np.exp(-p*110)*rng.uniform(.03,.14)
    return o*np.minimum(1,q/.8)*np.minimum(1,(d-q)/1.2)
def thunder(R,rng):q=q_(R,3.6);return (bd(R,rng,30,190,len(q))*(.6+.4*np.sin(2*np.pi*2.3*q+np.sin(q*5)))*2.4+bd(R,rng,200,1500,len(q))*np.exp(-q*7)*.8)*np.minimum(1,q/.04)*np.exp(-q*1.1)
def cloth(R,rng):q=q_(R,.6);return bd(R,rng,500,5200,len(q))*np.sin(np.pi*q/.6)**2*(.6+.4*np.sin(2*np.pi*13*q))*.75
def rip(R,rng):q=q_(R,.4);return bd(R,rng,700,6000,len(q))*(.4+.6*(rng.random(len(q))>.4))*np.sin(np.pi*q/.4)*.6
def wood(R,rng):    # long groaning wood: the path bends
    q=q_(R,2.4);f=48+34*np.sin(np.pi*q/2.4)+6*np.sin(2*np.pi*3*q);w=2*np.pi*np.cumsum(f)/R;return sosfilt(butter(2,[140,1700],'band',fs=R,output='sos'),np.sign(np.sin(w))*(.6+.4*np.sin(2*np.pi*7*q)))*np.sin(np.pi*q/2.4)*.45
def snap(R,rng):q=q_(R,1.1);return bd(R,rng,900,9000,len(q))*np.exp(-q*50)*1.2+sum(np.sin(2*np.pi*f*q)*np.exp(-q*5)*.12 for f in(392,588,784,1176))
def ember(R,rng):       # drawing on a cigar
    d=1.6;q=q_(R,d);o=bd(R,rng,2500,9000,len(q))*.16*np.sin(np.pi*q/d)
    for _ in range(26):
        j=int(rng.uniform(.1,d-.1)*R);n=int(.02*R);p=q_(R,.02)[:n];o[j:j+n]+=bd(R,rng,2000,9000,n)*np.exp(-p*260)*rng.uniform(.3,.9)
    return o
def frogs(R,rng):
    o=np.zeros(int(3.*R));q=q_(R,.13)
    for i in range(9):
        f=rng.choice((520,610,760));j=int(rng.uniform(0,2.8)*R);x=np.sin(2*np.pi*f*q)*(.5+.5*np.sign(np.sin(2*np.pi*55*q)))*np.sin(np.pi*q/.13)*.16;o[j:j+len(q)]+=x
    return o
def gong(R,rng):        # kulintang: small bronze gongs for the wedding
    o=np.zeros(int(3.6*R));q=q_(R,1.4)
    for i,f in enumerate((392,466,523,622,523,466,622,698,523,466,392,466)):j=int(i*.18*R);o[j:j+len(q)]+=(np.sin(2*np.pi*f*q)+.45*np.sin(2*np.pi*f*2.76*q)*np.exp(-q*5)+.2*np.sin(2*np.pi*f*5.4*q)*np.exp(-q*14))*np.exp(-q*4.5)*.17
    return o
def hum(R,rng):         # the narrator's careless la la la
    o=[]
    for f,d in((196,.26),(247,.26),(294,.26),(247,.26),(330,.4),(294,.5)):
        q=q_(R,d);w=2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*5.5*q)))/R;x=sum(np.sin(h*w)*a for h,a in((1,.6),(2,.5),(3,.42),(4,.22),(5,.1)));o.append(x*np.minimum(1,q/.05)*np.minimum(1,(d-q)/.06))
    return np.concatenate(o)*.16
def squelch(R,rng):
    o=np.zeros(int(2.2*R));q=q_(R,.16)
    for i in range(9):j=int(i*.22*R);o[j:j+len(q)]+=bd(R,rng,250,1500,len(q))*np.sin(np.pi*q/.16)*np.exp(-q*9)*.9
    return o
SOUNDS=dict(neigh=neigh,scream=scream,snort=snort,clop=clop,clops=clops,rain=rain,thunder=thunder,cloth=cloth,rip=rip,wood=wood,snap=snap,ember=ember,frogs=frogs,gong=gong,hum=hum,squelch=squelch)
SFX=[('rain','open','a',-3.2,.8),('thud','open','a',-3.0,.8),('neigh','open','a',-2.75,1.),('ember','open','a',-1.2,.7),
('squelch','open','a',.1,.35),('sting','open','b',-1.7,.8),('thud','open','b',-.45,.9),
('wood','found','a',.0,.6),('snort','found','b',-.1,.9),
('thud','name','a',-.2,.9),('neigh','name','a',2.0,.4),('wood','name','a',4.0,.8),('thud','name','b',-1.0,.7),
('wood','circle','a',.2,1.1),('squelch','circle','a',2.6,.4),('sting','circle','b',-1.4,.5),
('tick','three','a',1.4,.6),('cloth','three','a',2.2,.9),('snap','three','a',3.6,.5),('tick','three','a',5.2,.6),('tick','three','a',8.6,.6),('ember','three','b',-1.5,1.),
('clops','guard','a',.6,.5),('snort','guard','b',-.7,.5),('rain','wed','a',-.2,.5),('gong','wed','a',.6,.8),
('thunder','late','a',-.2,.7),('rain','late','a',-.3,1.),('frogs','late','a',1.5,.7),('squelch','late','a',3.0,.5),
('hum','sing','a',-.35,.55),('frogs','sing','b',-.6,.6),('thud','sing','b',.05,.7),
('rain','scarf','a',-.3,.7),('squelch','scarf','a',.3,.4),('rip','scarf','a',2.0,.9),
('heart','again','a',.4,.7),('sting','again','b',-1.3,.7),('thud','again','b',.05,.8),
('squelch','other','a',.1,.8),('thud','other','b',-.3,1.),('heart','other','b',-.4,.7),
('wood','knees','a',1.2,.9),('sting','knees','b',-1.4,1.),('thud','knees','b',-.15,1.1),('neigh','knees','b',.1,.7),
('cloth','shirt','a',.2,1.),('heart','shirt','a',0,.7),('cloth','shirt','a',1.5,1.),('cloth','shirt','b',-.8,.9),
('snap','break','a',-.25,.9),('scream','break','a',-.1,1.),('wood','break','a',1.3,.6),
('squelch','lamp','a',0,.7),('frogs','lamp','a',2.0,.6),('frogs','fix','a',.3,.5),('cloth','fix','a',2.4,.9),('squelch','fix','b',-1.4,.4),
('ember','smell','a',-.4,1.2),('heart','smell','a',.4,.8),('ember','smoke','a',-.3,1.2),('heart','smoke','a',.6,.9),
('sting','back','b',-1.3,1.),('thud','back','b',.1,1.2),('neigh','back','b',.75,1.1),('wood','back','b',.15,1.),('thunder','back','b',.1,.8),
('rain','end','a',-.5,.7),('clops','end','b',.1,.7),('squelch','end','b',.0,.4),('snort','end','b',1.4,.9),('thud','end','b',2.9,1.)]
MUSIC=[('name','wed'),('fix','fix')]
SILENT=[('smell','smoke')]
