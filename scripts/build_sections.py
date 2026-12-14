"""Build the Stack panel and the project cards (SVG, dark and light) in the style of the activity cards.

Both use the same visual language: muted caps labels, lava-lamp text, and glyph icons that carry a
lava lamp in each technology's brand colours.
"""
import re
import sys
import textwrap
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parent))
import svg_fx  # noqa: E402
from glyph_postgres import D as PG_D, TRANSFORM as PG_T  # noqa: E402
from glyph_langchain4j import D as L4_D, TRANSFORM as L4_T  # noqa: E402
from stack_glyphs import GLYPHS  # noqa: E402

THEMES = {
    'dark': dict(border='#41454B', primary='#E5E7EB', secondary='#B8BEC6', muted='#8B929C', mix='#8b929c'),
    'light': dict(border='#cbd0d6', primary='#292e35', secondary='#59636f', muted='#7a828d', mix='#59636f'),
}
FONT = 'font-family=\'"Segoe UI", Ubuntu, sans-serif\''

# name -> (glyph key, brand colour, second colour)
TECH = {
    'Java 17 / 21 / 25': ('java', '#e76f00', '#5382a1'), 'Python': ('python', '#3776ab', '#ffd43b'),
    'Spring': ('spring', '#6db33f', '#a8d38a'), 'Spring Boot': ('spring', '#6db33f', '#a8d38a'),
    'Quarkus': ('quarkus', '#4695eb', '#ff004a'), 'LangChain4j': ('langchain4j', '#8bc34a', '#f39a2b'),
    'FastAPI': ('fastapi', '#009688', '#5fd0c4'), 'PostgreSQL': ('postgres', '#336791', '#7aa6cf'),
    'MySQL': ('mysql', '#00758f', '#f29111'), 'SQL Server': ('sqlserver', '#cc2927', '#8b929c'),
    'MongoDB': ('mongodb', '#47a248', '#a3d9a5'), 'Redis': ('redis', '#ff4438', '#ffb3ad'),
    'Docker': ('docker', '#2496ed', '#7cc0f5'), 'Podman': ('podman', '#892ca0', '#c48ad4'),
    'Testcontainers': ('testcontainers', '#17a398', '#8fe0d6'), 'Git': ('git', '#f05032', '#ffb199'),
    'Hibernate': ('hibernate', '#8aa0ad', '#59666c'), 'Flyway': ('flyway', '#cc0200', '#ff8a85'),
    'Lua': ('lua', '#4b5bb5', '#8aa0ff'), 'OpenTelemetry': ('opentelemetry', '#425cc7', '#f5a800'),
    'RabbitMQ': ('rabbitmq', '#ff6600', '#ffb27a'),
}

STACK = [
    ('LANGUAGES', ['Java 17 / 21 / 25', 'Python']),
    ('FRAMEWORKS', ['Spring', 'Quarkus', 'LangChain4j', 'FastAPI']),
    ('DATA', ['PostgreSQL', 'MySQL', 'SQL Server', 'MongoDB', 'Redis']),
    ('TOOLING', ['Docker', 'Podman', 'Testcontainers', 'Git']),
]

PROJECTS = [
    ('quarkus-schema-per-tenant', 'MULTITENANCY', "What stops one customer from reading another's data?",
     'Schema-per-tenant multitenancy with the tenant resolved from the JWT, compared with shared-schema tenancy. Backed by tenant isolation tests.',
     ['Quarkus', 'Hibernate', 'PostgreSQL', 'Flyway']),
    ('quarkus-rate-limiter', 'RATE LIMITING', 'What happens when two requests read the counter at once?',
     'Fixed and sliding window limiting on Redis, with atomic Lua scripts to close the race. Tested against a real Redis and traced with OpenTelemetry.',
     ['Quarkus', 'Redis', 'Lua', 'OpenTelemetry']),
    ('Econolyze', 'MICROSERVICES', 'Where do the service boundaries go in a finance system?',
     'Four Quarkus services (gateway, auth, financial, AI) with reactive and blocking persistence kept deliberately separate.',
     ['Quarkus', 'PostgreSQL', 'LangChain4j']),
    ('Logistic', 'CONCURRENCY', 'How do you keep an order consistent under concurrent updates?',
     'State validation, optimistic locking and asynchronous events, tested with Testcontainers.',
     ['Spring Boot', 'PostgreSQL', 'Redis', 'RabbitMQ']),
]

# Testcontainers has no icon in the open sets used here: a plain cube with a check, as a stand-in.
TESTCONTAINERS_D = ('M12 1.5 21.2 6.75V17.25L12 22.5 2.8 17.25V6.75ZM12 4.1 5.1 8v8L12 19.9 18.9 16V8Z'
                    'M8.1 12.2 9.5 10.8 11.2 12.5 15 8.7 16.4 10.1 11.2 15.3Z')


def text_width(text, size):
    """Approximate advance width of Arial-like text, so tag rows space evenly."""
    w = 0.0
    for ch in text:
        if ch in "ilIj.,'|!": w += .26
        elif ch in 'ftr': w += .32
        elif ch in 'mwMW': w += .84
        elif ch.isupper(): w += .68
        elif ch.isdigit(): w += .56
        elif ch == ' ': w += .28
        else: w += .55
    return w * size


def glyph(key):
    """(box size, path d, transform, clip rule) of a glyph in its own coordinate box."""
    if key == 'postgres':
        tx, ty, sc = map(float, re.findall(r'-?[\d.]+', PG_T))
        return 24, PG_D, f'translate({tx - 4:.3f} {ty - 4:.3f}) scale({sc})', 'evenodd'
    if key == 'langchain4j':
        return 24, L4_D, L4_T, 'evenodd'
    if key == 'testcontainers':
        return 24, TESTCONTAINERS_D, '', 'evenodd'
    g = GLYPHS[key]
    return g['size'], g['d'], '', g['rule']


class Icons:
    """Collects gradients and emits lava-lamp glyphs; one instance per SVG."""

    def __init__(self, c):
        self.c, self.n, self.colors = c, 0, set()

    def icon(self, name, x, y, px):
        key, c1, c2 = TECH[name]
        size, d, tr, rule = glyph(key)
        if key == 'langchain4j':  # intricate mark: 20% larger, same centre, so it stays readable
            big = round(px * 1.2)
            x, y, px = x - (big - px) / 2, y - (big - px) / 2, big
        t = f' transform="{tr}"' if tr else ''
        self.colors |= {c1, c2}
        n, self.n = self.n, self.n + 1
        return (f'<svg x="{x:g}" y="{y:g}" width="{px}" height="{px}" viewBox="0 0 {size} {size}">'
                f'<defs><clipPath id="ic{n}"><path d="{d}"{t} clip-rule="{rule}"/></clipPath></defs>'
                f'<g clip-path="url(#ic{n})"><rect width="{size}" height="{size}" fill="{self.c["mix"]}" opacity=".5"/>'
                f'<circle class="i1" style="animation-delay:-{(n * 1.3) % 7:.1f}s" cx="{size * .1:.0f}" cy="{size * .15:.0f}" r="{size * .6:.0f}" fill="url(#sg{c1[1:]})"/>'
                f'<circle class="i2" style="animation-delay:-{(n * .9) % 9:.1f}s" cx="{size * .85:.0f}" cy="{size * .8:.0f}" r="{size * .6:.0f}" fill="url(#sg{c2[1:]})"/></g></svg>')

    def defs(self):
        d = ''.join(
            f'<radialGradient id="sg{x[1:]}"><stop offset="0" stop-color="{x}"/><stop offset=".6" stop-color="{x}" stop-opacity=".55"/>'
            f'<stop offset="1" stop-color="{x}" stop-opacity="0"/></radialGradient>' for x in sorted(self.colors))
        return ('<defs><style>.i1{animation:ia 4.4s ease-in-out infinite alternate}.i2{animation:ib 5.6s ease-in-out infinite alternate}'
                '@keyframes ia{0%{cx:10%;cy:15%}50%{cx:60%;cy:85%}100%{cx:90%;cy:25%}}'
                '@keyframes ib{0%{cx:85%;cy:80%}50%{cx:30%;cy:10%}100%{cx:10%;cy:70%}}'
                '@media (prefers-reduced-motion:reduce){.i1,.i2{animation:none}}</style>' + d + '</defs>')


def frame(w, h, c, body, label, icons):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">'
            f'<title>{escape(label)}</title>{icons.defs()}'
            f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="4.5" fill="none" stroke="{c["border"]}"/>{body}</svg>\n')


def tile(w, h, c, body, label, icons, pos):
    """One quarter of the project grid. Tiles abut with no gap: outer edges (rounded at the outer corner only)
    plus inset inner dividers, like the Stack panel, so the four read as one framed block."""
    r, i = 4.5, 20
    o = f'{c["border"]}'
    top, left = pos in ('tl', 'tr'), pos in ('tl', 'bl')
    d = ''
    # outer edges
    if top:
        d += (f'M{r + .5} .5H{w}' if left else f'M0 .5H{w - r - .5}')
    else:
        d += (f'M{r + .5} {h - .5}H{w}' if left else f'M0 {h - .5}H{w}')
    if left:
        d += (f'M.5 {r + .5}V{h}' if top else f'M.5 0V{h - r - .5}')
        d += (f'M.5 {r + .5}Q.5 .5 {r + .5} .5' if top else f'M.5 {h - r - .5}Q.5 {h - .5} {r + .5} {h - .5}')
    else:
        d += (f'M{w - .5} {r + .5}V{h}' if top else f'M{w - .5} 0V{h}')
        d += (f'M{w - r - .5} .5Q{w - .5} .5 {w - .5} {r + .5}' if top else f'M{w - .5} {h - r - .5}Q{w - .5} {h - .5} {w - r - .5} {h - .5}')
    # inner dividers (inset from the outer frame)
    if pos == 'tl':
        d += f'M{w - .5} {i}V{h}M{i} {h - .5}H{w}'
    elif pos == 'tr':
        d += f'M0 {h - .5}H{w - i}'
    elif pos == 'bl':
        d += f'M{w - .5} 0V{h - i}'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">'
            f'<title>{escape(label)}</title>{icons.defs()}<path d="{d}" fill="none" stroke="{o}"/>{body}</svg>\n')


def stack(c):
    """Four quadrants (languages, frameworks, data, tooling)."""
    qw, qh = 390, 150
    w, h = qw * 2, qh * 2
    ic = Icons(c)
    body = (f'<line x1="{qw}" y1="20" x2="{qw}" y2="{h - 20}" stroke="{c["border"]}"/>'
            f'<line x1="20" y1="{qh}" x2="{w - 20}" y2="{qh}" stroke="{c["border"]}"/>')
    for qi, (label, items) in enumerate(STACK):
        ox, oy = (qi % 2) * qw, (qi // 2) * qh
        body += f'<text x="{ox + 28}" y="{oy + 36}" fill="{c["muted"]}" {FONT} font-size="11.5" font-weight="600" letter-spacing="1.6" class="lb">{label}</text>'
        for ii, name in enumerate(items):
            x, y = ox + 28 + (ii % 2) * 180, oy + 54 + (ii // 2) * 31
            body += ic.icon(name, x, y, 22)
            body += f'<text x="{x + 31}" y="{y + 16}" fill="{c["primary"]}" {FONT} font-size="15" font-weight="600" class="lv">{escape(name)}</text>'
    label = '; '.join(f'{k.title()}: {", ".join(v)}' for k, v in STACK)
    return frame(w, h, c, body, label, ic)


def project_cards(c):
    w = 390
    laid = [(n, cat, textwrap.wrap(q, 49), textwrap.wrap(d, 55), tags) for n, cat, q, d, tags in PROJECTS]
    div = max(90 + 19 * len(q) + 8 + 18 * len(d) + 12 for _, _, q, d, _ in laid)
    h = div + 48
    cards = []
    for pos, (name, cat, q, d, tags) in zip(('tl', 'tr', 'bl', 'br'), laid):
        ic = Icons(c)
        body = f'<text x="24" y="34" fill="{c["muted"]}" {FONT} font-size="11.5" font-weight="600" letter-spacing="1.6" class="lb">{cat}</text>'
        body += f'<text x="24" y="62" fill="{c["primary"]}" {FONT} font-size="18" font-weight="700" class="lv">{escape(name)}</text>'
        y = 92
        for line in q:
            body += f'<text x="24" y="{y}" fill="{c["primary"]}" {FONT} font-size="14" font-style="italic">{escape(line)}</text>'
            y += 19
        y += 8
        for line in d:
            body += f'<text x="24" y="{y}" fill="{c["secondary"]}" {FONT} font-size="13.5">{escape(line)}</text>'
            y += 18
        body += f'<line x1="24" y1="{div}" x2="{w - 24}" y2="{div}" stroke="{c["border"]}"/>'
        x = 22
        for tag in tags:
            body += ic.icon(tag, x, div + 15, 16)
            body += f'<text x="{x + 22}" y="{div + 28}" fill="{c["secondary"]}" {FONT} font-size="12" class="lb">{escape(tag)}</text>'
            x += 22 + text_width(tag, 12) + 9
        label = f'{name}: {" ".join(q)} {" ".join(d)} ({", ".join(tags)})'
        cards.append((name, tile(w, h, c, body, label, ic, pos)))
    return cards


for theme, c in THEMES.items():
    light = theme == 'light'
    suffix = '-light' if light else ''
    out = {f'assets/stack{suffix}.svg': stack(c)}
    for name, svg in project_cards(c):
        out[f'assets/project-{name.lower()}{suffix}.svg'] = svg
    for path, svg in out.items():
        Path(path).write_text(svg_fx.add_text_lava(svg, light=light, selector='text.lv'))
