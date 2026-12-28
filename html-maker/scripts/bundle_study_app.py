#!/usr/bin/env python3
"""Bundle the five study-app pages + hub into ONE offline .html file.

Usage:
  python3 bundle_study_app.py --pages DIR --hub HUB.html --out APP.html \
      [--prefix dp] [--icon-text A2] [--flag 141414,dd0000,ffce00]

DIR must hold tracker.html exam.html vocab.html grammar.html writing.html
(finished, self-contained pages built from assets/study-app/). HUB.html is
assets/study-app/hub.html after its texts are adapted. The hub keeps the
placeholders %%ICON%% %%BASE%% %%PAGES%%, which this script fills.

What it does to every page:
  * adds a ⌂ button before .brand that calls parent.dpHome()
  * makes the theme toggle write a shared '<prefix>:theme' key and read it
  * rewrites every storage key and IndexedDB name from 'dp' to --prefix, so
    two study apps (German, French…) never share progress in one browser
  * base64-encodes the page into the hub's JSON block (opened as srcdoc
    iframes: same origin, so localStorage / IndexedDB / mic all still work)
It also draws the app icon (gradient + text + 3-colour flag bar) as a PNG data URI.
Needs Pillow and numpy only for the icon.
"""
import argparse, base64, io, json, os, re, sys

KEYS = ['tracker', 'exam', 'vocab', 'grammar', 'writing']
HOME = ('<button class="theme" type="button" aria-label="Back to the home screen" title="Home" '
        'onclick="try{parent.dpHome()}catch(e){}" style="font-size:20px">⌂</button>\n    <div class="brand">')


def reprefix(s, prefix):
    if prefix == 'dp':
        return s
    s = re.sub(r"""(['"])dp(\d?)(?=[:'"])""", lambda m: m.group(1) + prefix + m.group(2), s)
    s = s.replace('/^dp/', '/^' + prefix + '/')
    s = re.sub(r'\bdp(\d):(?=[\[{])', lambda m: prefix + m.group(1) + ':', s)
    return s


def patch_page(s, prefix):
    s = s.replace("S.theme=document.body.classList.contains('light')?'dark':'light';save();",
                  "S.theme=document.body.classList.contains('light')?'dark':'light';try{localStorage.setItem('dp:theme',S.theme)}catch(e){}save();", 1)
    s = s.replace("const applyTheme=()=>{",
                  "const applyTheme=()=>{try{const tt=localStorage.getItem('dp:theme');if(tt)S.theme=tt}catch(e){}", 1)
    if s.count('<div class="brand">') != 1:
        sys.exit('page must contain exactly one <div class="brand"> (the top bar)')
    if 'dp:theme' not in s:
        sys.exit('theme toggle not found: keep the stock applyTheme / theme button code')
    s = s.replace('<div class="brand">', HOME, 1)
    return reprefix(s, prefix)


def icon(text, flag, size=192):
    try:
        from PIL import Image, ImageDraw, ImageFont
        import numpy as np
    except ImportError:
        return ''
    S = size * 4
    y, x = np.mgrid[0:S, 0:S]
    t = ((x + y) / (2 * S))[..., None]
    a, b = np.array([139, 92, 246]), np.array([59, 130, 246])
    im = Image.fromarray((a * (1 - t) + b * t).astype('uint8')).convert('RGBA')
    ov = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(ov).ellipse((S * .58, S * .58, S * 1.2, S * 1.2), fill=(255, 255, 255, 28))
    im = Image.alpha_composite(im, ov)
    d = ImageDraw.Draw(im)
    font = None
    for p in ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf']:
        if os.path.exists(p):
            font = ImageFont.truetype(p, int(S * (0.42 if len(text) <= 2 else 0.3)))
    font = font or ImageFont.load_default()
    bb = d.textbbox((0, 0), text, font=font)
    d.text(((S - (bb[2] - bb[0])) / 2 - bb[0], (S - (bb[3] - bb[1])) / 2 - bb[1] - S * .04), text, font=font, fill='white')
    cols = [tuple(int(c[i:i + 2], 16) for i in (0, 2, 4)) for c in flag.split(',') if c]
    if cols:
        bw = S * .44; x0 = (S - bw) / 2; y0 = S * .72
        for i, c in enumerate(cols):
            d.rectangle((x0 + i * bw / len(cols), y0, x0 + (i + 1) * bw / len(cols), y0 + S * .035), fill=c)
    im = im.convert('RGB').resize((size, size), Image.LANCZOS)
    m = Image.new('L', (size, size), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, size - 1, size - 1), radius=int(size * .22), fill=255)
    o = Image.new('RGBA', (size, size), (0, 0, 0, 0)); o.paste(im, (0, 0), m)
    buf = io.BytesIO(); o.save(buf, 'PNG')
    return 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pages', required=True)
    ap.add_argument('--hub', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--base', default=os.path.join(os.path.dirname(__file__), '..', 'assets', 'study-app', 'base-css.html'))
    ap.add_argument('--prefix', default='dp', help='storage prefix, letters only, unique per app (e.g. fr, es, jp)')
    ap.add_argument('--icon-text', default='A2')
    ap.add_argument('--flag', default='141414,dd0000,ffce00', help='comma-separated hex colours for the flag bar, or empty')
    a = ap.parse_args()
    if not re.fullmatch(r'[a-z]{2,6}', a.prefix):
        sys.exit('--prefix must be 2-6 lowercase letters')
    pages = {}
    for k in KEYS:
        p = os.path.join(a.pages, k + '.html')
        if not os.path.exists(p):
            sys.exit('missing ' + p)
        pages[k] = base64.b64encode(patch_page(open(p, encoding='utf-8').read(), a.prefix).encode()).decode()
    hub = open(a.hub, encoding='utf-8').read()
    for ph in ('%%ICON%%', '%%BASE%%', '%%PAGES%%'):
        if ph not in hub:
            sys.exit('hub is missing placeholder ' + ph)
    hub = reprefix(hub, a.prefix)
    ic = icon(a.icon_text, a.flag)
    hub = hub.replace('%%ICON%%', ic).replace('%%BASE%%', open(a.base, encoding='utf-8').read()).replace('%%PAGES%%', json.dumps(pages))
    if not ic:
        hub = hub.replace('<link rel="icon" href="">', '').replace('<link rel="apple-touch-icon" href="">', '').replace('<img src="" alt="">', '')
    open(a.out, 'w', encoding='utf-8').write(hub)
    left = re.findall(r"""['"]dp\d?[:'"]""", hub) if a.prefix != 'dp' else []
    print(f'wrote {a.out} ({os.path.getsize(a.out)//1024} KB), prefix={a.prefix}' + (f'  WARNING leftover dp keys: {left[:5]}' if left else ''))


if __name__ == '__main__':
    main()
