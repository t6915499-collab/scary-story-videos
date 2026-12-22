import json,sys,importlib.util,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
s=importlib.util.spec_from_file_location('ep',sys.argv[1]);ep=importlib.util.module_from_spec(s);s.loader.exec_module(ep)
k=Kokoro('build/k.onnx','build/voices.bin');t=.35;out=[np.zeros(int(.35*24000))];T=[]
for s,x,p,v in ep.LINES:
    a,sr=k.create(x,voice='af_nicole',speed=v*1.1,lang='en-us')
    i=np.where(abs(a)>.01)[0];a=a[max(0,i[0]-300):i[-1]+1500];d=len(a)/sr
    T.append(dict(scene=s,text=x,a=t,b=t+d));out+=[a,np.zeros(int(p*sr))];t+=d+int(p*sr)/sr
y=np.concatenate(out);sf.write('build/voice.wav',y/abs(y).max()*.85,24000);D=len(y)/24000
json.dump(dict(lines=T,dur=D),open('build/t.json','w'),indent=0)
for q in T:print(round(q['a'],2),round(q['b'],2),q['scene'],q['text'])
print('LENGTH',round(D,1),'s');assert D<58,'Too long for the format: shorten the story'
