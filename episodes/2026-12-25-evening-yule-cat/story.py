"""The Yule Cat (Jolakotturinn, Iceland). Same format as El Silbon.
Ending in one sentence: he never cut the thread of the sock that saved him, so the cat played with the ball of wool outside, unravelled the sock, and now he has nothing new to wear."""
import numpy as np
from scipy.signal import butter,sosfilt
VOICE='am_michael';PITCH=.95;INTRO=2.9;CRICKETS=0
LINES=[
('rule',"If you got something new to wear for Christmas, you're safe.",.35,1.0),
('eats',"If you got nothing new, he eats you.",.65,.95),
('name',"In Iceland, they call him Jólakötturinn. The Yule Cat.",.3,1.0,"In Iceland, they call him Yola kuh-turrin. The Yule Cat."),
('big',"He's bigger than a house, and he comes through the snow at Christmas.",.4,1.0),
('three',"Remember three things. He looks in through your window. He takes your dinner first. And one new sock can save you.",.55,1.0),
('wool',"Long ago, the farmers had to knit all their wool before Christmas.",.3,1.0),
('work',"If you helped, you got new clothes.",.3,1.0),
('lazy',"If you were lazy, you got nothing. And the cat came for you.",.7,.97),
('farm',"Last Christmas Eve, I was alone on an old farm. Nobody had sent me a present.",.4,1.02),
('old',"My sweater was old. My socks were old. I had nothing new at all.",.6,1.0),
('steps',"Then I heard something very heavy, walking in the snow.",1.0,.98),
('lamb',"My Christmas dinner was hanging outside the door. One bite, and it was gone.",.6,1.0),
('next',"I was next.",.6,.92),
('knit',"So I grabbed some red wool, and I knitted one sock, as fast as I could.",.35,1.05),
('ball',"The ball of wool rolled away, and out under the door. I kept knitting.",.5,1.03),
('eye',"Then the window turned yellow. It was his eye.",.9,.95),
('last',"The sock was done, but there was no time to cut the thread.",.3,1.05),
('foot',"I put it on, and I held up my foot.",.6,1.0),
('look',"He looked at it for a long, long time.",.9,.92),
('left',"Then he blinked, and walked away.",.6,.97),
('sleep',"I was safe. I fell asleep by the fire.",.9,.97),
('cold',"Later I woke up, because my foot was cold.",.6,.95),
('gone',"The sock was gone. There was just one red thread, going out under the door.",.6,.95),
('played',"The cat had found my ball of wool. He pulled, and pulled, until there was no sock left.",.7,.97),
('nothing',"Now I had nothing new to wear.",.9,.92),
('end',"And the door was opening.",3.9,.86)]
def bd(R,rng,lo,hi,n):return sosfilt(butter(2,[lo,hi],'band',fs=R,output='sos'),rng.standard_normal(n))
def purr(R,rng,d=2.6):
    q=np.arange(int(d*R))/R;g=.5+.5*np.sin(2*np.pi*.75*q-1.2);p=np.clip(np.sin(2*np.pi*(23+2*g)*q),0,1)**2
    return (bd(R,rng,60,380,len(q))*1.3+np.sin(2*np.pi*58*q)*.7)*p*(.45+.55*g)*np.minimum(1,q/.2)*np.minimum(1,(d-q)/.3)*.8
def meow(R,rng,d=1.9,f0=150):     # huge, slow, wrong
    q=np.arange(int(d*R))/R;u=q/d;f=f0*(1+.75*np.sin(np.pi*u**.7)-.25*u);f=f*(1+.02*np.sin(2*np.pi*17*q));w=2*np.pi*np.cumsum(f)/R
    x=sum(np.sin(w*k)/k**.8*np.exp(-((k*f-(500+900*np.sin(np.pi*u)))/650)**2) for k in range(1,16));return (x*.4+bd(R,rng,300,1800,len(q))*.12)*np.sin(np.pi*u)**.6*.6
def step(R,rng):
    q=np.arange(int(.9*R))/R;return np.sin(2*np.pi*(38*q+3*(1-np.exp(-q*20))))*np.exp(-q*6)*.9+bd(R,rng,700,4500,len(q))*np.exp(-((q-.07)/.07)**2)*.45
def steps4(R,rng):
    o=np.zeros(int(4*R));
    for i in range(4):s=step(R,rng);j=int(i*.8*R);o[j:j+len(s)]+=s*(.6+.13*i)
    return o
def munch(R,rng):
    q=np.arange(int(.5*R))/R;o=np.zeros(int(1.5*R))
    for i in range(3):j=int(i*.36*R);o[j:j+len(q)]+=(bd(R,rng,300,3500,len(q))*np.exp(-q*22)+np.sin(2*np.pi*75*q)*np.exp(-q*15)*.8)*(1-.22*i)
    return o
def needles(R,rng):
    o=np.zeros(int(3.2*R));q=np.arange(int(.05*R))/R;x=0
    while x<3:j=int(x*R);o[j:j+len(q)]+=np.sin(2*np.pi*rng.uniform(2300,3100)*q)*np.exp(-q*110)*.4;x+=rng.uniform(.09,.17)
    return o
def roll(R,rng):q=np.arange(int(1.6*R))/R;return bd(R,rng,150,900,len(q))*(.5+.5*np.sin(2*np.pi*(9-2.5*q)*q))*np.sin(np.pi*q/1.6)*.5
def zipp(R,rng):                    # stitches running open
    o=np.zeros(int(2.4*R));q=np.arange(int(.03*R))/R
    for i in range(44):j=int(i*.052*R);o[j:j+len(q)]+=bd(R,rng,900,5000,len(q))*np.exp(-q*140)*(.5+.5*(i%11>2))*.6
    return o
def door(R,rng):q=np.arange(int(2.4*R))/R;return np.sign(np.sin(2*np.pi*(30*q+9*q*q+2*np.sin(3*q))))*bd(R,rng,350,1500,len(q))*np.sin(np.pi*q/2.4)*.55
def gust(R,rng):q=np.arange(int(3*R))/R;return bd(R,rng,250,1100,len(q))*np.sin(np.pi*q/3)**1.5*.35
def roar(R,rng):
    q=np.arange(int(1.5*R))/R;w=2*np.pi*np.cumsum(95+60*np.sin(np.pi*q/1.5))/R;return (np.sign(np.sin(w))*.35+bd(R,rng,120,2400,len(q))*(.6+.4*np.sin(2*np.pi*31*q)))*np.minimum(1,q/.12)*np.minimum(1,(1.5-q)/.15)*.7
SOUNDS=dict(purr=purr,meow=meow,step=step,steps4=steps4,munch=munch,needles=needles,roll=roll,zipp=zipp,door=door,gust=gust,roar=roar)
SFX=[('gust','rule','a',-2.9,1.),('step','rule','a',-2.75,1.),('meow','rule','a',-2.1,1.),('purr','rule','a',.6,.55),('roar','eats','b',-.75,.6),('thud','eats','b',-.05,1.),
('thud','name','a',-.2,.9),('purr','name','b',-1.6,.5),('step','big','a',.2,.9),('step','big','a',1.2,.9),('step','big','a',2.2,.9),('tick','three','a',1.75,.7),('tick','three','a',3.3,.7),('tick','three','a',5.1,.7),
('needles','wool','a',.4,.6),('sting','lazy','a',1.2,.55),('meow','lazy','b',-.9,.55),('gust','farm','a',-.1,.8),
('steps4','steps','a',.55,1.),('heart','steps','a',1.2,.5),('munch','lamb','b',-1.6,1.),('purr','next','a',-.6,.7),('sting','next','a',-1.2,.6),
('needles','knit','a',1.6,1.),('roll','ball','a',.35,1.),('needles','ball','b',-1.1,1.),('step','eye','a',-.35,1.),('purr','eye','a',1.1,.9),('sting','eye','a',.2,.7),('thud','eye','b',-.6,1.),
('needles','last','a',-.4,.8),('heart','foot','a',.2,.75),('purr','look','a',.1,.9),('thud','left','a',.6,.5),('step','left','a',1.1,.9),('step','left','a',1.9,.6),
('gust','sleep','a',1.2,.5),('heart','gone','a',0,.45),('sting','gone','a',-.5,.5),('roll','gone','a',2.6,.5),('zipp','played','a',2.1,1.),('purr','played','a',.2,.8),
('heart','nothing','a',.2,.8),('door','end','a',-.5,1.),('gust','end','a',.1,1.2),('purr','end','b',.2,1.1),('sting','end','b',.75,.9),('roar','end','b',2.2,1.1),('thud','end','b',3.45,1.)]
MUSIC=[('name','lazy'),('sleep','sleep')]
SILENT=[('cold','nothing')]
