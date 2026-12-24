"""render.py sheet T T T...  | render.py part I N   -> frames in build/f3d"""
import sys,json,base64,os,subprocess,glob
from playwright.sync_api import sync_playwright
os.makedirs('build/f3d',exist_ok=True);D=json.load(open('build/t3d.json'))
if sys.argv[1]=='sheet':fr=[int(float(x)*24) for x in sys.argv[2:]];pat='build/f3d/s%05d.jpg'
else:i,n=int(sys.argv[2]),int(sys.argv[3]);tot=int(D['dur']*24);fr=[f for f in range(tot) if f%n==i and not os.path.exists('build/f3d/%05d.jpg'%f)];pat='build/f3d/%05d.jpg'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=720,height=1280))
    g.on('console',lambda m:print('JS',m.text[:300]) if m.type=='error' else None);g.on('pageerror',lambda e:print('ERR',str(e)[:600]))
    g.set_content('<body style="margin:0;font-family:Montserrat">x</body>');g.add_script_tag(path='build/scene.bundle.js');g.wait_for_function('window.ready',timeout=180000)
    g.evaluate('d=>{window.D=d}',D)
    for f in fr:
        u=g.evaluate('n=>frame(D,n)',f);open((pat%f)+'.tmp','wb').write(base64.b64decode(u.split(',')[1]));os.rename((pat%f)+'.tmp',pat%f)
    b.close()
