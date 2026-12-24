"""Capture real CLI output from public examples, then render readable excerpts."""
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import threading, subprocess, tempfile, shutil, json, sys, os, textwrap
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(__file__).resolve().parents[2]
FONT=Path("C:/Windows/Fonts")
class Health(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200 if self.path=="/health" else 503)
        self.end_headers()
    def log_message(self,*args):pass

def run(slug,argv,cwd,expected=0,env=None,display=None,replace=()):
    proc=subprocess.run(argv,cwd=cwd,env=env,capture_output=True,text=True,encoding="utf-8",errors="replace",timeout=60)
    if proc.returncode!=expected:raise RuntimeError(slug+": unexpected exit "+str(proc.returncode)+" "+proc.stderr[:200])
    cmd=display or " ".join(argv)
    output=proc.stdout.rstrip()
    if proc.stderr:output+="\n[stderr]\n"+proc.stderr.rstrip()
    for a,b in replace:output=output.replace(a,b)
    full="$ "+cmd+"\n"+output+"\n\nExit code: "+str(proc.returncode)+"\n"
    out=ROOT/slug/"assets"
    (out/"cli-output.txt").write_text(full,encoding="utf-8")
    lines=[]
    for line in output.splitlines():lines.extend(textwrap.wrap(line,width=99,replace_whitespace=False,drop_whitespace=False) or [""])
    if len(lines)>22:lines=lines[:22]+["... (full captured output in cli-output.txt)"]
    w,h=1200,188+25*len(lines)
    im=Image.new("RGB",(w,h),"#08111f");d=ImageDraw.Draw(im)
    f=lambda n,name="consola.ttf":ImageFont.truetype(str(FONT/name),n)
    d.rounded_rectangle((8,8,w-9,h-9),radius=15,outline="#31475c",width=2,fill="#101d2d")
    d.text((32,28),slug.upper()+" / CAPTURED CLI OUTPUT",font=f(20,"segoeuib.ttf"),fill="#64e0dc")
    d.text((32,64),"Executed public example. Terminal output excerpt (not a GUI).",font=f(17,"segoeui.ttf"),fill="#a0b1c7")
    d.text((32,103),"$ "+cmd,font=f(18),fill="#f4c083")
    for i,line in enumerate(lines):d.text((32,139+i*25),line,font=f(18),fill="#eef4fc")
    d.text((32,h-32),"Exit code: "+str(proc.returncode),font=f(17),fill="#a0b1c7")
    im.save(out/"cli-preview.png",optimize=True)
    print(slug,proc.returncode)

def main():
    py=sys.executable
    node=shutil.which("node")
    with tempfile.TemporaryDirectory(prefix="begovic-preview-") as d:
        temp=Path(d)
        def execute(slug,args,expected=0,**kwargs):
            run(slug,[py,*args],ROOT/slug,expected,display="python "+" ".join(args),**kwargs)
        execute("orbitlab",["orbitlab.py","simulate","--method","rk4","--eccentricity","0.3","--steps","1024"])
        execute("evaldelta",["evaldelta.py","examples/scores.json","--samples","10000","--seed","42"])
        execute("frameaudit",["frameaudit.py","examples/frames.csv"])
        execute("genesis-survival",["genesis.py","examples/synthetic.csv","--tau","4"])
        execute("prometheus-thermal",["thermal.py","benchmark"])
        # Temporary fixture with no personal or private files.
        data=temp/"data";data.mkdir();(data/"example.txt").write_text("public example",encoding="utf-8")
        manifest=temp/"manifest.json"
        repo=ROOT/"reprostamp"
        subprocess.run([py,str(repo/"reprostamp.py"),"create","data","manifest.json"],cwd=temp,check=True,capture_output=True)
        run("reprostamp",[py,str(repo/"reprostamp.py"),"verify","data","manifest.json"],temp,display="python reprostamp.py verify data manifest.json")
        workspace=temp/"workspace";workspace.mkdir()
        repo=ROOT/"meridian-lab"
        run("meridian-lab",[py,"-m","meridian","run","examples/plan.json","--workspace",str(workspace),"--runs",str(temp/"runs")],repo,display="python -m meridian run examples/plan.json --workspace workspace",replace=((str(temp).replace("\\","\\\\"),"<temporary directory>"),(str(temp),"<temporary directory>")))
        # Use only fabricated config; no private dotenv files are read.
        schema=temp/"schema.json";schema.write_text(json.dumps({"PORT":{"type":"integer"},"MODE":{"enum":["demo"]}}))
        fixture=temp/"example.env";fixture.write_text("PORT=8080\nMODE=demo\n")
        run("envshape",[node,str(ROOT/"envshape/bin/envshape.mjs"),"schema.json","--env","example.env","--json"],temp,display="node bin/envshape.mjs schema.json --env example.env --json")
        with ThreadingHTTPServer(("127.0.0.1",0),Health) as server:
            th=threading.Thread(target=server.serve_forever,daemon=True);th.start()
            try:
                targets=temp/"targets.json";targets.write_text(json.dumps([{"name":"local demo","url":f"http://127.0.0.1:{server.server_port}/health"}]))
                run("signalprobe",[node,str(ROOT/"signalprobe/bin/signalprobe.mjs"),"targets.json","--rounds","3","--interval-ms","100","--json"],temp,display="node bin/signalprobe.mjs targets.json --rounds 3 --interval-ms 100 --json")
            finally:server.shutdown();th.join()

if __name__=="__main__":main()
