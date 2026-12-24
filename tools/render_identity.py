"""Generate the profile masthead from a real ORBITLAB numerical experiment.

Run from any directory: python tools/render_identity.py
Only Python standard library. The input is a compact, attributed snapshot.
"""
import json
import math
from pathlib import Path
from xml.sax.saxutils import escape
ROOT=Path(__file__).resolve().parents[1]
d=json.loads((ROOT/"docs/identity-data.json").read_text(encoding="utf-8"))
points=d["trajectory_xy"]
xmin,xmax=min(p[0] for p in points),max(p[0] for p in points)
ymin,ymax=min(p[1] for p in points),max(p[1] for p in points)
scale=208/max(xmax-xmin,ymax-ymin)
cx,cy=(xmin+xmax)/2,(ymin+ymax)/2
def point(p):return (955+(p[0]-cx)*scale,171-(p[1]-cy)*scale)
path=" ".join(("M" if i==0 else "L")+f"{x:.2f} {y:.2f}" for i,(x,y) in enumerate(map(point,points)))
res=d["residuals"]
logs=[math.log10(v) for v in res]
xs=[685+i*35 for i in range(len(logs))]
ys=[254-(v-min(logs))/(max(logs)-min(logs))*94 for v in logs]
curve=" ".join(("M" if i==0 else "L")+f"{x:.2f} {y:.2f}" for i,(x,y) in enumerate(zip(xs,ys)))
grid="".join(f'<path d="M{x} 68V286"/>' for x in range(645,1190,28))+"".join(f'<path d="M645 {y}H1190"/>' for y in range(68,287,28))
dots="".join(f'<circle cx="{x}" cy="{y:.2f}" r="3.5" fill="#f1bf7d"/>' for x,y in zip(xs,ys))
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="360" viewBox="0 0 1200 360" role="img" aria-labelledby="title desc">
<title id="title">BEGOVIC — Open systems engineering</title><desc id="desc">Actual computed Earth-Moon halo orbit projection and shooting convergence from ORBITLAB; idealized model, not flight data.</desc>
<rect width="1200" height="360" rx="8" fill="#0b1118"/>
<rect x="1" y="1" width="1198" height="358" rx="7" fill="none" stroke="#394651"/>
<rect x="1" y="1" width="1198" height="4" fill="#83dfce"/>
<g font-family="Arial,Helvetica,sans-serif">
<text x="38" y="41" font-size="12" letter-spacing="3" fill="#83dfce">INDEPENDENT ENGINEERING / TURKIYE</text>
<text x="34" y="119" font-size="79" font-weight="800" letter-spacing="-5" fill="#f0f4f7">BEGOVIC</text>
<text x="39" y="165" font-size="26" font-weight="600" fill="#dce5eb">Open systems. Measurable results.</text>
<text x="39" y="199" font-size="16" fill="#9fb3c0">Scientific computing / optimization / trustworthy software</text>
<path d="M39 226H603 M626 20V303 M39 304H1161" stroke="#394651"/>
<text x="39" y="251" font-size="11" letter-spacing="1.2" fill="#9fb3c0">RESEARCH PROTOTYPES</text>
<text x="39" y="275" font-size="17" fill="#e0e9ed">Methods, tests, raw data and reproduction.</text>
<text x="645" y="41" font-size="12" letter-spacing="2" fill="#83dfce">01 / ORBITLAB — CR3BP</text>
<g stroke="#283641" stroke-width=".6">{grid}</g>
<path d="{path}" fill="none" stroke="#83dfce" stroke-width="2.2"/>
<circle cx="{point(points[0])[0]:.2f}" cy="{point(points[0])[1]:.2f}" r="5" fill="#f1bf7d"/>
<path d="{curve}" fill="none" stroke="#f1bf7d" stroke-width="1.5"/>{dots}
<text x="655" y="139" fill="#c4d1da" font-size="11">LOG RESIDUAL</text>
<text x="655" y="277" fill="#c4d1da" font-size="11">0–3 NEWTON UPDATES</text>
<text x="945" y="295" fill="#c4d1da" font-size="11">XY / NORMALIZED</text>
<text x="39" y="335" font-size="12" letter-spacing="1.2" fill="#a5b7c2">SOURCE AVAILABLE / REPRODUCIBLE EXPERIMENTS / OPEN CONTRIBUTIONS</text>
<text x="1160" y="335" text-anchor="end" font-size="11" fill="#a5b7c2">MODEL DATA, NOT FLIGHT TELEMETRY</text>
</g></svg>'''
(ROOT/"assets/engineering-identity.svg").write_text(svg+"\n",encoding="utf-8")
