"""Build the animated monochrome headers (wave + lava lamp name) from header-{dark,light}.svg."""
import math, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
T = {
 "dark":  dict(base="#e5e7eb", blobs=("#7d848f","#ffffff","#9aa1ab"), rest="#59606b", peak="#8fa3d6", mid="#6f7a94"),
 "light": dict(base="#292e35", blobs=("#6b7480","#9aa1ab","#4a515b"), rest="#aab0b8", peak="#4f66a6", mid="#8591b3"),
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
ICON_COLORS = [("#e76f00", "#5382a1"), ("#6db33f", "#a8d38a"), ("#4695eb", "#ff004a"),
               ("#00758f", "#f29111"), ("#336791", "#7aa6cf"), ("#2496ed", "#7cc0f5"), ("#3776ab", "#ffd43b")]


DOCKER_D = "M20.5 5A2.5 2.5 0 0 0 18 7.5 2.5 2.5 0 0 0 15.5 5H12v2a3 3 0 0 0 3 3h1.5v1.5H15A4.5 4.5 0 0 1 10.5 7V5H4a4 4 0 0 0-4 4v6a4 4 0 0 0 4 4h11a4 4 0 0 0 4-4v-5h2a3 3 0 0 0 3-3V5Z"
DOCKER_SVG = ('<svg xmlns="http://www.w3.org/2000/svg" width="19" height="19" fill="none" viewBox="0 0 32 32" x="0" y="0" filter="url(#monochrome)">'
              '<rect width="32" height="32" rx="7.5" fill="#242938"/>'
              f'<path transform="translate(4 4)" fill="#fff" d="{DOCKER_D}"/></svg>')


from glyph_postgres import D as PG_D, TRANSFORM as PG_TRANSFORM
PG_SVG = ('<svg xmlns="http://www.w3.org/2000/svg" width="19" height="19" fill="none" viewBox="0 0 32 32" x="0" y="0" filter="url(#monochrome)">'
          '<rect width="32" height="32" rx="7.5" fill="#242938"/>'
          f'<path transform="{PG_TRANSFORM}" fill="#fff" fill-rule="evenodd" d="{PG_D}"/></svg>')


def icon_lava_defs():
    """Radial gradients and keyframes for the blobs that move inside each icon's drawing."""
    cols = sorted({c for pair in ICON_COLORS for c in pair})
    d = ''.join(
        f'<radialGradient id="ic{c[1:]}"><stop offset="0" stop-color="{c}" stop-opacity="1"/>'
        f'<stop offset=".6" stop-color="{c}" stop-opacity=".55"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
        for c in cols)
    d += ('<style>.i1{animation:ia 4.4s ease-in-out infinite alternate}.i2{animation:ib 5.6s ease-in-out infinite alternate}'
          '@keyframes ia{0%{cx:10%;cy:15%}50%{cx:60%;cy:85%}100%{cx:90%;cy:25%}}'
          '@keyframes ib{0%{cx:85%;cy:80%}50%{cx:30%;cy:10%}100%{cx:10%;cy:70%}}'
          '@media (prefers-reduced-motion:reduce){.i1,.i2{animation:none}}</style>')
    return d


def icon_lava(n, nested):
    """Overlay clipped to the icon's glyph paths (not its tile), in the icon's own coordinates."""
    a, b = ICON_COLORS[n]
    box = re.search(r'viewBox="0 0 (\d+) (\d+)"', nested).group(1)
    paths = ''
    for attrs in re.findall(r'<path\b([^>]*?)/>', nested):
        d_attr = re.search(r'\bd="([^"]+)"', attrs).group(1)
        tr = re.search(r'\btransform="([^"]+)"', attrs)
        extra = (' clip-rule="evenodd"' if 'evenodd' in attrs else '') + (f' transform="{tr.group(1)}"' if tr else '')
        paths += f'<path d="{d_attr}"{extra}/>'
    k = int(box)
    shape = f'<clipPath id="glyph{n}">{paths}</clipPath>'
    ref = f'clip-path="url(#glyph{n})"'
    return (f'<svg x="0" y="0" width="19" height="19" viewBox="0 0 {box} {box}"><defs>{shape}</defs>'
            f'<g {ref}>'
            f'<circle class="i1" style="animation-delay:-{n * 1.3:.1f}s" cx="{k * .1:.0f}" cy="{k * .15:.0f}" r="{k * .55:.0f}" fill="url(#ic{a[1:]})"/>'
            f'<circle class="i2" style="animation-delay:-{n * 0.9:.1f}s" cx="{k * .85:.0f}" cy="{k * .8:.0f}" r="{k * .55:.0f}" fill="url(#ic{b[1:]})"/></g></svg>')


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
.l1{{animation:la 6.9s ease-in-out infinite alternate}}.l2{{animation:lb 8.1s ease-in-out infinite alternate}}.l3{{animation:lc 10.6s ease-in-out infinite alternate}}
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
    count = [0]
    def add_lava(match):
        nested = DOCKER_SVG if count[0] == 5 else PG_SVG if count[0] == 4 else match.group(0)
        overlay = icon_lava(count[0], nested)
        count[0] += 1
        return nested + overlay
    out = re.sub(r'<svg xmlns="http://www.w3.org/2000/svg" (?:x="0" y="0" )?width="19".*?</svg>', add_lava, out, flags=re.S)
    assert count[0] == 7, count[0]
    out = out.replace('<defs>', '<defs>' + icon_lava_defs(), 1)
    out=out.replace('@@NAME@@',lava.replace('<g clip-path','<g clip-path',1))
    # lava group sits inside the font group; font-family attribute already inherited there
    open(f"assets/header-animated-{theme}.svg","w").write(out)
