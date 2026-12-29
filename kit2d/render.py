"""render.py EPISODE_DIR sheet T T..   |   render.py EPISODE_DIR film OUT.mp4   |   render.py EPISODE_DIR audio OUT.mp4 (new sound for a finished film, pictures stay)"""
import sys,json,base64,os,subprocess,glob
from playwright.sync_api import sync_playwright
ep=sys.argv[1].rstrip('/');mode=sys.argv[2];D=json.load(open('build/t2d.json'));tot=int(D['dur']*30);os.makedirs('build/f2d',exist_ok=True)
def run(frames,out):
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport=dict(width=400,height=400));bad=[]
        g.on('pageerror',lambda e:bad.append(str(e)[:900]));g.set_content('<body style="margin:0"><span style="font-family:Anton">A</span><span style="font-family:Montserrat;font-weight:800">A</span></body>')
        g.add_script_tag(content='const D='+json.dumps(D)+';\n'+open('kit2d/engine.js').read()+'\n'+open(ep+'/film.js').read()+'\nwindow.fr=frame;');
        if bad:raise SystemExit(bad[0])
        for f in frames:open(out%f+'.tmp','wb').write(base64.b64decode(g.evaluate('n=>fr(n)',f).split(',')[1]));os.rename(out%f+'.tmp',out%f)
        b.close()
if mode=='sheet':
    for x in glob.glob('build/f2d/s*.jpg'):os.remove(x)
    run([int(float(x)*30) for x in sys.argv[3:]],'build/f2d/s%05d.jpg')
    subprocess.run("ffmpeg -y -loglevel error -pattern_type glob -i 'build/f2d/s*.jpg' -vf scale=360:-1,tile=5x4 -frames:v 1 build/sheet2d.jpg",shell=True,check=True)
elif mode=='audio':
    f=sys.argv[3];subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-i','build/mix2d.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f+'.new.mp4'],check=True);os.replace(f+'.new.mp4',f)
elif mode=='part':i,n=int(sys.argv[3]),int(sys.argv[4]);run([f for f in range(tot) if f%n==i],'build/f2d/%05d.jpg')
else:
    for x in glob.glob('build/f2d/*.jpg'):os.remove(x)
    ps=[subprocess.Popen([sys.executable,__file__,ep,'part',str(i),'2']) for i in range(2)]
    assert all(p.wait()==0 for p in ps);assert len(glob.glob('build/f2d/[0-9]*.jpg'))==tot
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i','build/f2d/%05d.jpg','-i','build/mix2d.wav','-c:v','libx264','-b:v','5500k','-maxrate','8M','-bufsize','12M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[3]],check=True)
