from pathlib import Path
from math import sin,cos,pi
import json
root=Path(__file__).resolve().parents[1]
xy=json.loads((root/'docs/identity-data.json').read_text())['trajectory_xy']
a=['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 340" width="1280" height="340" role="img" aria-label="Begovic — software development and numerical verification">
<defs>
<radialGradient id="sky" cx="81%" cy="42%" r="76%"><stop stop-color="#133b41"/><stop offset=".65" stop-color="#0b1923"/><stop offset="1" stop-color="#09131b"/></radialGradient>
<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="4" cy="4" r="1" fill="#94b7bb" opacity=".23"/></pattern>
</defs>
<rect width="1280" height="340" rx="18" fill="url(#sky)"/>
<path d="M690 0H1260V340H690Z" fill="url(#dots)"/>
<g fill="#f1f6f4" font-family="Arial, sans-serif">
<text x="62" y="76" font-family="monospace" font-size="20" letter-spacing="3" fill="#71e4c9">PYTHON   /   SQL   /   RUST</text>
<text x="55" y="196" font-size="116" font-weight="700" letter-spacing="-6">Begovic</text>
<text x="62" y="274" font-size="32" fill="#c6d7da">Data quality and software verification</text></g>
<g stroke="#86c2ba" opacity=".38" stroke-width="1"><path d="M730 170H1190 M960 15V325"/></g>''']
pts=[(960+(x-.28666)*201,170-y*201) for x,y in xy]
for j in range(80,261,45):
 a.append(f'<circle cx="960" cy="170" r="{j}" stroke="#87d4cb" stroke-dasharray="2 6" stroke-opacity=".25" fill="none"/>')
for i in range(128):
 x,y=pts[i];u,v=pts[i+1]
 a.append(f'<path d="M{x:.2f} {y:.2f}L{u:.2f} {v:.2f}" stroke="#6ef7d0" stroke-width="4" stroke-opacity="{.21+.79*((i-45)%128)/128:.3f}" stroke-linecap="round"/>')
for j,(x,y) in enumerate(pts[::8]):
 a.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3" fill="#effffc"/>')
x,y=pts[45]
for r,o in [(26,.09),(15,.22),(8,1)]:
 a.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" opacity="{o}" fill="#ffbf70"/>')
a.append(f'<path d="M{x+12:.1f} {y:.1f}l32 -24h120" stroke="#ffbf70" fill="none"/><text x="{x+52:.1f}" y="{y-34:.1f}" font-family="monospace" fill="#ffcd91" font-size="18" letter-spacing="2">ORBITLAB</text></svg>')
(root/'assets/begovic.svg').write_text('\n'.join(a)+'\n',encoding='utf8')
