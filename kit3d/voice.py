"""Dialogue voices + sound mix + lip-sync envelope. Usage: voice.py"""
import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from scipy.signal import resample_poly,butter,sosfilt
# speaker, voice, line, pause after, speed, pitch factor (<1 = deeper), shot
import os
OLD=json.load(open('build/t3d.json'))['lines'] if os.environ.get('KEEP') else None   # KEEP=1: new sound on the old timing
L=[('phone','af_sarah',"Someone has left your house.",.35,1.0,1,0),
('lemon','am_puck',"Left? But I live alone!",.45,1.08,1.04,1),
('plum','af_bella',"Lenny, search the house. Now!",.4,1.08,1,2),
('lemon','am_puck',"I checked everywhere. Even the closet. It's empty.",.4,1.05,1.04,3),
('plum','af_bella',"Then it's gone. Quick, lock the door!",.9,1.08,1,4),
('lemon','am_puck',"Locked. I'm safe now.",.8,.95,1.04,5),
('phone','af_sarah',"Someone has come home.",.6,.95,1,6),
('lemon','am_puck',"But, I just locked the door.",1.9,.92,1.04,7),
('banana','am_onyx',"I have a key, Lenny.",.5,.85,.92,8),
('lemon','am_puck',"Who are you?",.5,1.05,1.06,9),
('banana','am_onyx',"I live in your closet. For two years now.",.6,.88,.92,10),
('banana','am_onyx',"I only went out for milk.",1.1,.88,.92,11),
('banana','am_onyx',"Goodnight, Lenny.",2.6,.8,.92,12)]
R=48000;k=Kokoro('build/k.onnx','build/voices.bin');t=.55;T=[];parts=[]
for who,v,x,p,s,pt,sh in L:
    a,sr=k.create(x,voice=v,speed=s/pt,lang='en-us');i=np.where(abs(a)>.01)[0];a=a[max(0,i[0]-200):i[-1]+1200]
    a=resample_poly(a,2*100,int(round(100*pt)))
    a=a/np.sqrt(np.mean(a[abs(a)>.02]**2))*.13
    if who=='phone':a=sosfilt(butter(2,[350,3800],'band',fs=R,output='sos'),a)*1.2
    if who=='banana':a=1.15*a+.1*np.concatenate([np.zeros(2400),a[:-2400]])
    if OLD:t=OLD[len(T)]['a']
    d=len(a)/R;T.append(dict(who=who,text=x,a=t,b=t+d,shot=sh));parts.append((t,a));t+=d+p
D=t;N=int(D*R);y=np.zeros(N);env={w:np.zeros(int(D*24)+2) for w in('lemon','plum','banana','phone')}
for (at,a),q in zip(parts,T):
    i=int(at*R);a=a[:N-i];y[i:i+len(a)]+=a
    for f in range(int(at*24),min(int(q['b']*24)+1,len(env['lemon']))):
        s=a[max(0,int((f/24-at)*R)):max(1,int((f/24-at)*R)+2000)];env[q['who']][f]=float(np.sqrt(np.mean(s**2))) if len(s) else 0
for w in env:env[w]=[round(float(min(1,v/.17)),3) for v in env[w]]
r=np.random.default_rng(3);tt=np.arange(N)/R;m=np.zeros(N)
duck=np.convolve(np.where(abs(y)>.01,1.,0.),np.ones(9600)/9600,'same')
m+=sum(np.sin(2*np.pi*52*f*tt+np.sin(tt*.4*i))*(.6+.4*np.sin(tt*.23*i)) for i,f in enumerate((1,1.06,1.5,2.013),1))*.022
def band(lo,hi,n):return sosfilt(butter(2,[lo,hi],'band',fs=R,output='sos'),r.standard_normal(n))
def add(at,x,g=1.):
    i=max(0,int(at*R));x=x[:max(0,N-i)];m[i:i+len(x)]+=x*g
def thud():q=np.arange(int(.5*R))/R;return np.sin(2*np.pi*(48*q+3*(1-np.exp(-q*30))))*np.exp(-q*9)
def buzz():q=np.arange(int(.38*R))/R;return np.sign(np.sin(2*np.pi*155*q))*np.sin(np.pi*q/.38)**.3*.07+np.sin(2*np.pi*880*q)*np.exp(-q*12)*.12
def click():q=np.arange(int(.09*R))/R;return band(900,5000,len(q))*np.exp(-q*70)*.9+np.sin(2*np.pi*170*q)*np.exp(-q*50)*.4
def creak(d=1.1):q=np.arange(int(d*R))/R;return np.sign(np.sin(2*np.pi*(40+26*q)*q))*band(400,1800,len(q))*np.sin(np.pi*q/d)*.3
def sting(d=1.4):q=np.arange(int(d*R))/R;return sum(np.sin(2*np.pi*f*q*(1+.02*q)) for f in(233,247,349,370))*np.minimum(q/(d*.8),1)**2*np.minimum(1,(d-q)/.1)*.05
add(.05,buzz());add(T[6]['a']-.5,buzz());add(T[6]['a']-.5,thud(),.5)
add(T[4]['b']+.55,click());add(T[5]['a']-.05,thud(),.3)
K=T[7]['b'];add(K+.35,click(),.8);add(K+.55,click(),.6);add(K+.75,creak());add(K+.4,sting(1.5));add(K+1.85,thud(),.7)
for i in range(9):add(K-1.6+i*.42,thud(),.22);add(K-1.45+i*.42,thud(),.13)
add(T[12]['b']+.35,creak(.8),.7);add(T[12]['b']+1.1,thud(),.8);add(T[12]['b']+1.12,click(),.5)
sf.write('build/mix3d.wav',np.tanh((y*1.5+m*(1-.45*np.clip(duck*2,0,1)))*1.1)*.9,R)
if not OLD:json.dump(dict(lines=T,dur=D,env=env),open('build/t3d.json','w'))
for q in T:print(round(q['a'],2),round(q['b'],2),q['shot'],q['who'],q['text'])
print('LENGTH',round(D,1))
