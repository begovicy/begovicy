"""Generate the portfolio artwork and reproducible scientific previews.
Run from the parent directory of the sibling project checkouts.
Requires Python, Pillow, and (for MP4 files) FFmpeg.
"""
from pathlib import Path
import importlib.util
import sys
import math
import json
import shutil
import subprocess
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
PROFILE = ROOT / "begovicy"
BG = "#08111f"
PANEL = "#101e30"
LINE = "#263b50"
INK = "#f0f5fa"
MUTED = "#9db0c5"
CYAN = "#56dfdf"
ORANGE = "#ffc079"
FONTDIR = Path("C:/Windows/Fonts")

def font(size, bold=False, mono=False):
    name = "consola.ttf" if mono else ("segoeuib.ttf" if bold else "segoeui.ttf")
    return ImageFont.truetype(str(FONTDIR / name),size)

def text(d,xy,s,size=20,color=INK,bold=False,mono=False,anchor=None):
    d.text(xy,s,font=font(size,bold,mono),fill=color,anchor=anchor)

def canvas(w,h):
    im=Image.new("RGB",(w,h),BG)
    d=ImageDraw.Draw(im)
    for y in range(h):
        v=y/h
        d.line((0,y,w,y),fill=(8+int(v*8),17+int(v*10),31+int(v*12)))
    for x in range(0,w,40):d.line((x,0,x,h),fill="#132337")
    for y in range(0,h,40):d.line((0,y,w,y),fill="#132337")
    d.rounded_rectangle((8,8,w-9,h-9),radius=18,outline=LINE,width=2)
    return im,d

PROJECTS = [
("meridian-lab","MERIDIAN","RESEARCH INFRASTRUCTURE","Reproduce computational experiments","Plan / execute / verify",CYAN,"dag"),
("orbitlab","ORBITLAB","COMPUTATIONAL PHYSICS","Analytical orbital trajectory validation","Kepler reference / RK4 / Verlet","#80aaff","orbit"),
("genesis-survival","GENESIS SURVIVAL","BIOSTATISTICS","Right-censored survival estimation","Risk sets / uncertainty / RMST","#70e2ad","survival"),
("prometheus-thermal","PROMETHEUS THERMAL","ENERGY SYSTEMS","Conservative layered heat conduction","Finite volumes / implicit solvers",ORANGE,"thermal"),
("evaldelta","EVALDELTA","AI EVALUATION","Paired and clustered model comparisons","Bootstrap / confidence intervals","#b6a2f9","distribution"),
("frameaudit","FRAMEAUDIT","GRAPHICS ENGINEERING","Frame-time distributions and regression gates","Latency / stutter episodes","#e2b66e","trace"),
("reprostamp","REPROSTAMP","DATA INTEGRITY","Deterministic file manifests","SHA-256 / verification / diff","#76d6c6","hash"),
("signalprobe","SIGNALPROBE","SYSTEM RELIABILITY","Bounded synthetic HTTP observations","Availability / error budgets","#86b2ff","signal"),
("envshape","ENVSHAPE","CONFIGURATION","Validate environment contracts","Typed rules / redacted diagnostics","#b7aee7","config")
]

def schematic(d, kind, box, accent):
    x,y,w,h=box
    def p(a,b):return (int(x+a*w),int(y+b*h))
    def line(points,fill=accent,width=3):
        d.line([p(*v) for v in points],fill=fill,width=width,joint="curve")
    def dot(a,b,r=5):
        cx,cy=p(a,b);d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=accent)
    if kind=="orbit":
        for e in (.25,.38,.49):
            d.ellipse((*p(.5-e,.5-e*.85),*p(.5+e,.5+e*.85)),outline=LINE,width=2)
        line([(.5+.46*math.cos(i/50*math.tau),.5+.34*math.sin(i/50*math.tau)) for i in range(51)])
        dot(.5,.5,8);dot(.96,.5,6)
    elif kind=="survival":
        line([(.08,.12),(.30,.12),(.30,.36),(.55,.36),(.55,.60),(.84,.60),(.84,.85),(.96,.85)])
        line([(.08,.12),(.43,.12),(.43,.27),(.67,.27),(.67,.51),(.96,.51)],"#91aac6",2)
    elif kind=="thermal":
        for i in range(24):
            t=i/23
            d.rectangle((*p(i/24,.12),*p((i+1)/24,.88)),fill=(int(242-170*t),int(165-80*t),int(70+115*t)))
        for a in (.37,.67):line([(a,.08),(a,.92)],INK,2)
    elif kind=="distribution":
        for shift,color in ((-.12,"#7288a9"),(.13,accent)):
            line([(i/100,.91-.72*math.exp(-((i/100-.5-shift)/.21)**2)) for i in range(101)],color)
    elif kind in ("trace","signal"):
        a=[.7,.72,.69,.71,.22,.69,.70,.68,.35,.70,.72,.69] if kind=="trace" else [.25,.25,.25,.8,.8,.25,.25,.25,.25,.25,.25,.25]
        line([(i/(len(a)-1),v) for i,v in enumerate(a)])
        line([(0,.53),(1,.53)],LINE,2)
    elif kind=="dag":
        for a,b in [((.12,.5),(.49,.22)),((.12,.5),(.49,.78)),((.49,.22),(.88,.5)),((.49,.78),(.88,.5))]:line([a,b],accent,2)
        for a,b in ((.12,.5),(.49,.22),(.49,.78),(.88,.5)):
            cx,cy=p(a,b);d.rounded_rectangle((cx-17,cy-17,cx+17,cy+17),radius=5,fill=PANEL,outline=accent,width=2)
    elif kind=="hash":
        for row in range(4):
            for col in range(7):
                a,b=p(.08+col*.13,.15+row*.22)
                d.rectangle((a,b,a+15,b+15),fill=accent if (col*3+row*7)%5<2 else LINE)
    else:
        for i,length in enumerate((.61,.81,.42,.74)):
            line([(.12,.19+i*.21),(.12+length,.19+i*.21)],accent,4)
            dot(.05,.19+i*.21,4)

def banner(project):
    slug,title,area,desc,detail,accent,kind=project
    im,d=canvas(1200,320)
    d.rectangle((36,36,43,284),fill=accent)
    text(d,(68,40),"BEGOVIC  /  "+area,18,accent,True,True)
    text(d,(65,85),title,49 if len(title)<19 else 42,INK,True)
    text(d,(68,158),desc,26,INK)
    text(d,(68,206),detail,19,MUTED)
    text(d,(68,263),"OPEN SOURCE  /  RESEARCH PROTOTYPE",15,MUTED,False,True)
    d.rounded_rectangle((855,50,1157,270),radius=13,fill=PANEL,outline=LINE,width=2)
    schematic(d,kind,(885,79,242,162),accent)
    out=ROOT/slug/"assets";out.mkdir(exist_ok=True)
    im.save(out/"cover.png",optimize=True)
    return im

def load_module(slug,name):
    path=ROOT/slug/(name+".py")
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec);sys.modules[name]=mod;spec.loader.exec_module(mod)
    return mod

def chart_base(title,subtitle,xlabel,ylabel):
    im,d=canvas(960,540)
    text(d,(40,28),"BEGOVIC / COMPUTATIONAL EXPERIMENT",16,CYAN,True,True)
    text(d,(40,58),title,34,INK,True)
    text(d,(42,111),subtitle,18,MUTED)
    rect=(92,165,905,455)
    d.rounded_rectangle((66,144,928,478),radius=12,fill=PANEL,outline=LINE)
    for i in range(5):
        y=rect[1]+i*(rect[3]-rect[1])/4
        d.line((rect[0],y,rect[2],y),fill=LINE,width=1)
    for i in range(6):
        x=rect[0]+i*(rect[2]-rect[0])/5
        d.line((x,rect[1],x,rect[3]),fill=LINE,width=1)
    text(d,(70,492),ylabel,16,MUTED)
    text(d,(906,492),xlabel,16,MUTED,anchor="ra")
    return im,d,rect

def map_xy(rect,x,y,xmin,xmax,ymin,ymax):
    l,t,r,b=rect
    return (round(l+(x-xmin)/(xmax-xmin)*(r-l)),round(b-(y-ymin)/(ymax-ymin)*(b-t)))

def gif_save(slug,frames):
    out=ROOT/slug/"assets"
    frames[0].save(out/"demo.gif",save_all=True,append_images=frames[1:],duration=125,loop=0,optimize=True,disposal=2)
    frames[-1].save(out/"result.png",optimize=True)
    ffmpeg=shutil.which("ffmpeg")
    if not ffmpeg:raise RuntimeError("FFmpeg is required for the video")
    subprocess.run([ffmpeg,"-hide_banner","-loglevel","error","-y","-i",str(out/"demo.gif"),"-vf","fps=24","-c:v","libx264","-pix_fmt","yuv420p","-movflags","+faststart",str(out/"demo.mp4")],check=True)
    for f in ("demo.gif","demo.mp4","result.png"):
        if (out/f).stat().st_size<=0 or (out/f).stat().st_size>9_000_000:raise RuntimeError("Unexpected media size: "+str(out/f))

def orbit_demo():
    orb=load_module("orbitlab","orbitlab")
    rows=list(orb.simulate(.3,512,1,"rk4"))
    frames=[]
    for j in range(41):
        im,d,rect=chart_base("Orbital dynamics","RK4 integration | eccentricity 0.3 | normalized units","x / normalized","y / normalized")
        # Use equal spatial scale in a square plot; right side is numerical readout.
        rect=(112,169,398,455)
        pts=[map_xy(rect,r["x"],r["y"],-1.45,1.45,-1.45,1.45) for r in rows]
        d.line(pts,fill="#405b75",width=2)
        idx=round(j*(len(rows)-1)/40)
        if idx:d.line(pts[:idx+1],fill=CYAN,width=4)
        x,y=pts[idx];d.ellipse((x-6,y-6,x+6,y+6),fill=CYAN)
        x0,y0=map_xy(rect,0,0,-1.45,1.45,-1.45,1.45)
        d.ellipse((x0-8,y0-8,x0+8,y0+8),fill=ORANGE)
        row=rows[idx]
        text(d,(505,183),"SIMULATED ORBIT",18,MUTED,True,True)
        text(d,(505,226),f"{idx:03d} / 512 steps",30,INK,True,True)
        text(d,(505,291),"MAX POSITION ERROR",15,MUTED,True,True)
        text(d,(505,321),f'{row["max_position_error"]:.3e}',29,CYAN,True,True)
        text(d,(505,395),"Analytical Kepler reference",18,MUTED)
        frames.append(im)
    gif_save("orbitlab",frames)

def thermal_demo():
    mod=load_module("prometheus-thermal","thermal")
    cfg=json.loads((ROOT/"prometheus-thermal/examples/layered.json").read_text())
    model=mod.ThermalModel([mod.Layer(**v) for v in cfg["layers"]],mod.Boundary(**cfg["left"]),mod.Boundary(**cfg["right"]))
    dt=cfg["duration"]/cfg["steps"];solver=model.prepare(dt,1.0);t=model.initial.copy()
    frames=[]
    for step in range(cfg["steps"]+1):
        if step%15==0:
            im,d,rect=chart_base("Layered heat conduction","Backward Euler | illustrative material properties","Position / m","Temperature / K")
            xlim=sum(model.width)
            pts=[map_xy(rect,x,y,0,xlim,285,355) for x,y in zip(model.x,t)]
            boundary=map_xy(rect,.02,285,0,xlim,285,355)[0]
            d.line((boundary,rect[1],boundary,rect[3]),fill=ORANGE,width=2)
            d.line(pts,fill=CYAN,width=4)
            for value in (290,320,350):
                y=map_xy(rect,0,value,0,xlim,285,355)[1]
                text(d,(85,y),str(value),14,MUTED,anchor="rm")
            text(d,(906,123),f"t = {step*dt:.0f} s",18,CYAN,True,True,anchor="ra")
            frames.append(im)
        if step<cfg["steps"]:t=model.step(t,dt,1.0,solver)
    gif_save("prometheus-thermal",frames)

def survival_demo():
    mod=load_module("genesis-survival","genesis")
    groups=mod.load_cohorts(ROOT/"genesis-survival/examples/synthetic.csv")
    result=mod.analyze(groups,4)
    frames=[]
    for j in range(41):
        horizon=5*j/40
        im,d,rect=chart_base("Survival estimation","Kaplan-Meier curves | fabricated cohorts, not patient data","Follow-up / arbitrary units","Estimated survival")
        for val in (0,.25,.5,.75,1):
            y=map_xy(rect,0,val,0,5,0,1)[1]
            text(d,(85,y),f"{val:.2f}",14,MUTED,anchor="rm")
        for n,(label,g) in enumerate(result["groups"].items()):
            color=CYAN if n==0 else ORANGE
            prev=1;pts=[(0,1)]
            for row in g["timeline"]:
                t=row["time"]
                if t>horizon:break
                pts.extend([(t,prev),(t,row["survival"])])
                prev=row["survival"]
            pts.append((min(horizon,g["timeline"][-1]["time"]),prev))
            d.line([map_xy(rect,x,y,0,5,0,1) for x,y in pts],fill=color,width=4)
            text(d,(710+n*100,123),"Group "+label,17,color,True)
        frames.append(im)
    gif_save("genesis-survival",frames)

def main():
    for p in PROJECTS:banner(p)
    orbit_demo();thermal_demo();survival_demo()
    im,d=canvas(1400,420)
    text(d,(62,55),"INDEPENDENT OPEN-SOURCE RESEARCH",19,CYAN,True,True)
    text(d,(56,103),"BEGOVIC",104,INK,True)
    text(d,(65,246),"COMPUTATION  /  SCIENCE  /  ENGINEERING",26,MUTED,True)
    text(d,(65,325),"Reproducible methods. Inspectable software. Measurable results.",23,INK)
    schematic(d,"orbit",(1010,65,320,290),CYAN)
    im.save(PROFILE/"assets/hero.png",optimize=True)
    for slug,*_ in PROJECTS:
        src=ROOT/slug/"assets/cover.png"
        shutil.copyfile(src,PROFILE/"assets"/(slug+".png"))
    print("Generated 9 project covers, 3 GIFs, 3 MP4s, 3 result stills and profile artwork.")

if __name__=="__main__":main()
