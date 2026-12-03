"""VacuBridge logo generator: outlined SVGs (no font dependency) + PNG renders."""
import subprocess, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

NAVY, GRAY, YELLOW, WHITE = "#1c2d55", "#7f8790", "#f5c400", "#ffffff"
FONT = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
OUT = "out"; os.makedirs(OUT, exist_ok=True)

font = TTFont(FONT)
GS = gs = font.getGlyphSet(); CMAP = cmap = font.getBestCmap(); UPM = upm = font["head"].unitsPerEm
HMTX = hmtx = font["hmtx"]

def kern_table():
    k = {}
    if "GPOS" not in font: return k
    gpos = font["GPOS"].table
    for lookup in gpos.LookupList.Lookup:
        for st in lookup.SubTable:
            if lookup.LookupType == 9: st = st.ExtSubTable
            if getattr(st, "LookupType", lookup.LookupType) != 2: continue
            cov = st.Coverage.glyphs
            if st.Format == 1:
                for i, g1 in enumerate(cov):
                    for pvr in st.PairSet[i].PairValueRecord:
                        v = getattr(pvr.Value1, "XAdvance", 0) or 0
                        if v: k.setdefault((g1, pvr.SecondGlyph), v)
            elif st.Format == 2:
                c1 = st.ClassDef1.classDefs; c2 = st.ClassDef2.classDefs
                for g1 in cov:
                    r = st.Class1Record[c1.get(g1, 0)]
                    for g2, cl2 in list(c2.items()):
                        v = getattr(r.Class2Record[cl2].Value1, "XAdvance", 0) or 0
                        if v: k.setdefault((g1, g2), v)
    return k
KERN = kern_table()

TAG = TTFont("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf")
def text_path(txt, size, x0, y0, track=0, f=None):
    """returns (svg path d, width) with baseline at y0"""
    gs, cmap, hmtx, upm, KERN_ = (TAG.getGlyphSet(), TAG.getBestCmap(), TAG["hmtx"], TAG["head"].unitsPerEm, {}) if f == "tag" else (GS, CMAP, HMTX, UPM, KERN)
    s = size / upm; x = 0; ds = []; prev = None
    for ch in txt:
        g = cmap[ord(ch)]
        if prev: x += KERN_.get((prev, g), 0)
        pen = SVGPathPen(gs)
        tp = TransformPen(pen, (s, 0, 0, -s, x0 + x * s, y0))
        gs[g].draw(tp); ds.append(pen.getCommands())
        x += hmtx[g][0] + track; prev = g
    return " ".join(ds), (x - track) * s

def icon(x, y, sz, frame=NAVY, bar=YELLOW, sheet=GRAY, cups=NAVY):
    """gantry mark in a 100x100 box scaled to sz"""
    k = sz / 100
    def R(rx, ry, w, h, c, r=0): return f'<rect x="{x+rx*k:.2f}" y="{y+ry*k:.2f}" width="{w*k:.2f}" height="{h*k:.2f}" rx="{r*k:.2f}" fill="{c}"/>'
    parts = [R(8, 12, 84, 13, frame, 2.5), R(10, 12, 13, 74, frame, 2), R(77, 12, 13, 74, frame, 2),
             R(5, 83, 21, 5, frame, 1.5), R(74, 83, 21, 5, frame, 1.5),
             R(46.5, 25, 7, 11, frame), R(29, 36, 42, 12, bar, 2.5)]
    for cx in (37, 50, 63):
        parts.append(f'<path d="M{x+(cx-5)*k:.2f} {y+48*k:.2f} h{10*k:.2f} l{-2*k:.2f} {5*k:.2f} h{-6*k:.2f} z" fill="{cups}"/>')
    parts.append(R(27, 56, 46, 4.5, sheet, 1))
    return "".join(parts)

def svg(w, h, body, bg=None):
    b = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{b}{body}</svg>'

def horizontal(dark=False, tagline=None):
    c1, c2 = (WHITE, YELLOW) if dark else (NAVY, GRAY)
    fr = WHITE if dark else NAVY
    size = 100
    d1, w1 = text_path("Vacu", size, 0, 0)
    d2, w2 = text_path("Bridge", size, 0, 0)
    pad = 24; isz = 120; gap = 26
    tx = pad + isz + gap; base = pad + 86
    d1, w1 = text_path("Vacu", size, tx, base)
    d2, w2 = text_path("Bridge", size, tx + w1 + 2, base)
    W = int(tx + w1 + 2 + w2 + pad); H = isz + 2 * pad
    body = icon(pad, pad, isz, frame=fr, cups=fr) + f'<path d="{d1}" fill="{c1}"/><path d="{d2}" fill="{c2}"/>'
    if tagline:
        tw = w1 + 2 + w2
        _, nat = text_path(tagline, 100, 0, 0, track=90, f='tag')
        tsz = 100 * (tw - 4) / nat
        dt, wt = text_path(tagline, tsz, tx + 3, base + 34 + tsz * 0.73, track=90, f='tag')
        body += f'<path d="{dt}" fill="{GRAY if not dark else "#b9c2d6"}"/>'
        H += int(34 + tsz * 0.73 - 4)
    return svg(W, H, body, NAVY if dark else None)

def stacked(dark=False):
    c1, c2 = (WHITE, YELLOW) if dark else (NAVY, GRAY)
    fr = WHITE if dark else NAVY
    size = 90
    _, w1 = text_path("Vacu", size, 0, 0); _, w2 = text_path("Bridge", size, 0, 0)
    tw = w1 + 2 + w2; pad = 30; isz = 180
    W = int(max(tw, isz) + 2 * pad); H = int(pad + isz + 20 + 78 + pad)
    ix = (W - isz) / 2; tx = (W - tw) / 2; base = pad + isz + 20 + 66
    d1, _ = text_path("Vacu", size, tx, base); d2, _ = text_path("Bridge", size, tx + w1 + 2, base)
    body = icon(ix, pad, isz, frame=fr, cups=fr) + f'<path d="{d1}" fill="{c1}"/><path d="{d2}" fill="{c2}"/>'
    return svg(W, H, body, NAVY if dark else None)

def app_icon():
    # square badge: navy rounded square, white gantry, yellow bar
    S = 512
    body = f'<rect width="{S}" height="{S}" rx="96" fill="{NAVY}"/>' + icon(86, 80, 340, frame=WHITE, cups=WHITE, sheet="#b9c2d6")
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">{body}</svg>'

def icon_only():
    return svg(120, 120, icon(10, 10, 100))

files = {
    "VacuBridge-logo-horizontal.svg": horizontal(),
    "VacuBridge-logo-horizontal-dark.svg": horizontal(dark=True),
    "VacuBridge-logo-tagline.svg": horizontal(tagline="VACUUM GANTRY SHEET LOADERS"),
    "VacuBridge-logo-stacked.svg": stacked(),
    "VacuBridge-logo-stacked-dark.svg": stacked(dark=True),
    "VacuBridge-icon.svg": icon_only(),
    "VacuBridge-app-icon.svg": app_icon(),
}
for name, s in files.items():
    open(f"{OUT}/{name}", "w").write(s)
    w = 2000 if "icon" not in name else 1024
    subprocess.run(["rsvg-convert", "-w", str(w), f"{OUT}/{name}", "-o", f"{OUT}/{name[:-4]}.png"], check=True)
print("kern pairs:", len(KERN), "V-a:", KERN.get((cmap[ord('V')], cmap[ord('a')])))
