"""Lava-lamp colour drift (1.6x the original speed) inside the text (and icon glyphs) of the card and button SVGs.

Text keeps its own shape; only its fill becomes a gradient whose stop colours drift out of phase.
Monochrome with a faded blue, readable in both themes, static under prefers-reduced-motion.
"""
import re

# (base, highlight, accent) for text; icon palettes use brand colours, faded.
TEXT = {
    'dark': ('#b8bec6', '#ffffff', '#8fa3d6'),
    'light': ('#3b424b', '#6b7480', '#52669f'),
}
ICON = {
    'linkedin': ('#0a66c2', '#7ab0e6', '#cfd4dc'),
    'portfolio': ('#6f86bd', '#cfc4ae', '#cfd4dc'),
    'repositories': ('#8b929c', '#6f86bd', '#cfd4dc'),
}
ICON_LIGHT = {
    'linkedin': ('#0a66c2', '#3f7fc1', '#59636f'),
    'portfolio': ('#52669f', '#8a7f68', '#59636f'),
    'repositories': ('#59636f', '#52669f', '#8a9ac4'),
}


def _gradient(gid, colors, durations):
    stops = ''
    n = len(colors)
    for i in range(n + 2):  # 5 bands across the text
        stops += f'<stop class="fxs{i % 3}" offset="{i / (n + 1):.2f}" stop-color="{colors[i % n]}"/>'
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="0.6">{stops}</linearGradient>'


def _keyframes(prefix, colors):
    a, b, c = colors
    return (f'.{prefix}0{{animation:{prefix}-a 5.6s ease-in-out infinite alternate}}'
            f'.{prefix}1{{animation:{prefix}-b 7.5s ease-in-out infinite alternate}}'
            f'.{prefix}2{{animation:{prefix}-c 9.4s ease-in-out infinite alternate}}'
            f'@keyframes {prefix}-a{{0%{{stop-color:{a}}}100%{{stop-color:{c}}}}}'
            f'@keyframes {prefix}-b{{0%{{stop-color:{b}}}100%{{stop-color:{a}}}}}'
            f'@keyframes {prefix}-c{{0%{{stop-color:{c}}}100%{{stop-color:{b}}}}}')


def add_text_lava(content, *, light=False, icon=None, selector='text'):
    """Give every <text> a drifting gradient fill; optionally do the same for a button's icon glyph."""
    if 'fx-lava' in content:
        return content
    root = re.search(r'<svg\b[^>]*>', content)
    text_colors = TEXT['light' if light else 'dark']
    css = _keyframes('fxs', text_colors)
    defs = _gradient('fx-lava', text_colors, None)
    rules = selector + '{fill:url(#fx-lava)!important}'
    if icon:
        icon_colors = (ICON_LIGHT if light else ICON)[icon]
        css += _keyframes('fxi', icon_colors)
        defs += _gradient('fx-icon', icon_colors, None).replace('fxs', 'fxi')
        content = re.sub(r'(<g transform="translate\(\d+ \d+\) scale\([\d.]+\)" )fill="[^"]*"', r'\1fill="url(#fx-icon)"', content, count=1)
    block = (f'<defs><style>{rules}{css}'
             '@media (prefers-reduced-motion:reduce){[class^="fx"]{animation:none}}</style>'
             f'{defs}</defs>')
    root = re.search(r'<svg\b[^>]*>', content)
    return content[:root.end()] + block + content[root.end():]
