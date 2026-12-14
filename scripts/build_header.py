"""Build the animated monochrome headers (wave + lava lamp name) from header-{dark,light}.svg."""
import math, re, sys
T = {
 "dark":  dict(base="#e5e7eb", blobs=("#6f86bd","#ffffff","#cfc4ae"), rest="#59606b", peak="#8fa3d6", mid="#6f7a94"),
 "light": dict(base="#292e35", blobs=("#52669f","#8a9ac4","#6b7480"), rest="#aab0b8", peak="#4f66a6", mid="#8591b3"),
}
W,H=900,210
bars=[]
N=61
for i in range(N):
    x=i*15
    env=math.exp(-((x-560)/170)**2)
    rhythm=.45+.55*math.sin(i*.67+.4)**2
    h=8+78*env*rhythm
    bars.append((x,h,i))
for theme,c in T.items():
    src=open(f"assets/header-{theme}.svg").read()
    # keep the original body (role line, stack line, icons); replace the name line
    name=re.search(r'<text x="24" y="82"[^>]*>Erick Murakami</text>',src).group(0)
    attrs=re.sub(r'^<text ','',name)
    clip_text=name.replace(' fill="%s"'%c["base"],'') if False else re.sub(r' fill="[^"]*"','',name)
    body=src.replace(name,'@@NAME@@')
    wave=''.join(f'<path class="b" d="M{x} {105-h/2:.1f}v{h:.1f}" style="animation-delay:-{(i*0.11)%2.8:.2f}s"/>' for x,h,i in bars)
    defs=f'''<style>
.b{{stroke:{c["rest"]};stroke-width:4;stroke-linecap:round;transform-box:fill-box;transform-origin:center;animation:w 2.8s ease-in-out infinite}}
@keyframes w{{0%,100%{{transform:scaleY(.45);opacity:.5;stroke:{c["rest"]}}}45%{{transform:scaleY(1);opacity:.95;stroke:{c["peak"]}}}70%{{transform:scaleY(.65);opacity:.65;stroke:{c["mid"]}}}}}
.l1{{animation:la 11s ease-in-out infinite alternate}}.l2{{animation:lb 13s ease-in-out infinite alternate}}.l3{{animation:lc 17s ease-in-out infinite alternate}}
@keyframes la{{0%{{cx:40px;cy:55px}}50%{{cx:210px;cy:90px}}100%{{cx:420px;cy:45px}}}}
@keyframes lb{{0%{{cx:500px;cy:75px}}50%{{cx:300px;cy:40px}}100%{{cx:170px;cy:90px}}}}
@keyframes lc{{0%{{cx:200px;cy:40px}}50%{{cx:420px;cy:70px}}100%{{cx:260px;cy:92px}}}}
@media (prefers-reduced-motion:reduce){{.b,.l1,.l2,.l3{{animation:none}}}}
</style>
<linearGradient id="fade" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".1"/><stop offset=".55" stop-color="#fff" stop-opacity=".5"/><stop offset=".72" stop-color="#fff" stop-opacity=".3"/><stop offset=".78" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="wm" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
<radialGradient id="g1"><stop offset="0" stop-color="{c["blobs"][0]}" stop-opacity="1"/><stop offset=".55" stop-color="{c["blobs"][0]}" stop-opacity=".7"/><stop offset="1" stop-color="{c["blobs"][0]}" stop-opacity="0"/></radialGradient>
<radialGradient id="g2"><stop offset="0" stop-color="{c["blobs"][1]}" stop-opacity="1"/><stop offset=".55" stop-color="{c["blobs"][1]}" stop-opacity=".7"/><stop offset="1" stop-color="{c["blobs"][1]}" stop-opacity="0"/></radialGradient>
<radialGradient id="g3"><stop offset="0" stop-color="{c["blobs"][2]}" stop-opacity="1"/><stop offset=".55" stop-color="{c["blobs"][2]}" stop-opacity=".7"/><stop offset="1" stop-color="{c["blobs"][2]}" stop-opacity="0"/></radialGradient>
<clipPath id="nameclip">{clip_text.replace("<text ",'<text font-family="Inter, Segoe UI, Arial, sans-serif" ')}</clipPath>'''
    lava=f'''<g clip-path="url(#nameclip)" font-family="Inter, Segoe UI, Arial, sans-serif">
<rect x="0" y="20" width="560" height="80" fill="{c["base"]}"/>
<circle class="l1" cx="40" cy="55" r="75" fill="url(#g1)"/>
<circle class="l2" cx="500" cy="75" r="70" fill="url(#g2)"/>
<circle class="l3" cx="200" cy="40" r="60" fill="url(#g3)"/>
</g>'''
    out=body.replace('<defs>','<defs>'+defs,1)
    out=out.replace('<g font-family="Inter, Segoe UI, Arial, sans-serif">','<g mask="url(#wm)">'+wave+'</g>\n<g font-family="Inter, Segoe UI, Arial, sans-serif">',1)
    out=out.replace('type="saturate" values="0"','type="saturate" values="0.4"')
    out=out.replace('@@NAME@@',lava.replace('<g clip-path','<g clip-path',1))
    # lava group sits inside the font group; font-family attribute already inherited there
    open(f"assets/header-animated-{theme}.svg","w").write(out)
