"""Isometric illustration of a vacuum gantry sheet loader over a laser shuttle table.
Gantry = solid shaded; laser shuttle table = wireframe (not part of the product).
Usage: python3 render.py <out.svg> <frame_hex> <box_hex> <accent_hex>
"""
import math, sys

OUT = sys.argv[1]
FRAME = sys.argv[2] if len(sys.argv) > 2 else "#4a525c"
BOX = sys.argv[3] if len(sys.argv) > 3 else "#1f6fb2"
ACC = sys.argv[4] if len(sys.argv) > 4 else "#f2a900"

# ---------- projection (camera from front-left, slightly above) ----------
AZ = math.radians(float(sys.argv[5]) if len(sys.argv)>5 else 40)   # rotation about z
EL = math.radians(float(sys.argv[6]) if len(sys.argv)>6 else 24)
S = 0.16                 # mm -> px
CX, CY = 640, 760

def rot(p):
    x, y, z = p
    xr = x * math.cos(AZ) - y * math.sin(AZ)
    yr = x * math.sin(AZ) + y * math.cos(AZ)
    # screen: u = xr, v = z*cos(EL) - yr*sin(EL); depth = yr*cos(EL)+z*sin(EL)
    u = xr
    v = z * math.cos(EL) - yr * math.sin(EL)
    d = yr * math.cos(EL) + z * math.sin(EL)
    return u, v, d

EXT=[1e9,1e9,-1e9,-1e9]
def P(p):
    u, v, _ = rot(p)
    x, y = CX + u * S, CY - v * S
    EXT[0]=min(EXT[0],x);EXT[1]=min(EXT[1],y);EXT[2]=max(EXT[2],x);EXT[3]=max(EXT[3],y)
    return (x, y)

def depth(p):
    return rot(p)[2]

def shade(hexc, f):
    hexc = hexc.lstrip('#')
    r, g, b = [int(hexc[i:i+2], 16) for i in (0, 2, 4)]
    if f >= 1:
        r, g, b = [int(c + (255 - c) * (f - 1)) for c in (r, g, b)]
    else:
        r, g, b = [int(c * f) for c in (r, g, b)]
    return "#%02x%02x%02x" % (r, g, b)

LIGHT = (-0.45, -0.6, 0.66)
def lit(n):
    l = math.sqrt(sum(c*c for c in LIGHT))
    dot = sum(a*b for a, b in zip(n, LIGHT)) / l
    return 0.78 + 0.5 * max(0, dot)

faces = []   # (depth, svg)
lines_front = []

def poly(pts3, color, n, stroke=None, sw=0.6):
    # back-face cull: normal pointing away from viewer
    view = (math.sin(AZ) * -math.cos(EL) * 0 , 0, 0)
    # viewer direction in world coords
    vx = -math.sin(-AZ) * math.cos(EL)
    vdir = view_dir()
    if sum(a*b for a, b in zip(n, vdir)) <= 0:
        return
    pts = " ".join("%.1f,%.1f" % P(p) for p in pts3)
    c = shade(color, lit(n))
    st = stroke or shade(color, 0.55)
    d = sum(depth(p) for p in pts3) / len(pts3)
    faces.append((d, f'<polygon points="{pts}" fill="{c}" stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"/>'))

def view_dir():
    # direction from scene toward camera in world coords (inverse of depth axis, negated)
    # depth d = yr*cosEL + z*sinEL ; larger d = farther. camera dir = -grad(d)
    # grad wrt world: yr = x sinAZ + y cosAZ
    gx = math.sin(AZ) * math.cos(EL)
    gy = math.cos(AZ) * math.cos(EL)
    gz = math.sin(EL)
    return (gx, gy, gz)

def box(x0, y0, z0, x1, y1, z1, color):
    c = [(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
    F = [((0,1,2,3),(0,0,-1)),((4,5,6,7),(0,0,1)),((0,1,5,4),(0,-1,0)),
         ((2,3,7,6),(0,1,0)),((1,2,6,5),(1,0,0)),((3,0,4,7),(-1,0,0))]
    for idx, n in F:
        poly([c[i] for i in idx], color, n)

def norm(v):
    l = math.sqrt(sum(a*a for a in v)); return tuple(a/l for a in v)
def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def add(a, b, k=1): return tuple(x + k*y for x, y in zip(a, b))

def beam(p0, p1, w, h, color, up=(0,0,1)):
    """square/rect section beam between p0 and p1"""
    ax = norm(tuple(b-a for a, b in zip(p0, p1)))
    u = up if abs(sum(a*b for a, b in zip(ax, up))) < 0.9 else (1,0,0)
    s1 = norm(cross(ax, u)); s2 = norm(cross(s1, ax))
    corners = []
    for p in (p0, p1):
        for a, b in ((-1,-1),(1,-1),(1,1),(-1,1)):
            corners.append(add(add(p, s1, a*w/2), s2, b*h/2))
    # faces
    for i in range(4):
        j = (i+1) % 4
        q = [corners[i], corners[j], corners[4+j], corners[4+i]]
        mid = tuple(sum(c[k] for c in q)/4 for k in range(3))
        cen = tuple((a+b)/2 for a, b in zip(p0, p1))
        n = norm(tuple(m-c for m, c in zip(mid, cen)))
        poly(q, color, n)
    poly(corners[:4][::-1], color, tuple(-a for a in ax))
    poly(corners[4:], color, ax)

def cylinder(cx, cy, z0, z1, r, color, seg=20):
    pts0 = [(cx + r*math.cos(2*math.pi*i/seg), cy + r*math.sin(2*math.pi*i/seg)) for i in range(seg)]
    for i in range(seg):
        a, b = pts0[i], pts0[(i+1) % seg]
        q = [(a[0],a[1],z0),(b[0],b[1],z0),(b[0],b[1],z1),(a[0],a[1],z1)]
        mx, my = (a[0]+b[0])/2 - cx, (a[1]+b[1])/2 - cy
        poly(q, color, norm((mx, my, 0)), stroke=shade(color, lit(norm((mx,my,0)))), sw=0.4)
    poly([(x, y, z1) for x, y in pts0], color, (0,0,1))
    poly([(x, y, z0) for x, y in pts0][::-1], color, (0,0,-1))

def cone(cx, cy, z0, z1, r0, r1, color, seg=22):
    for i in range(seg):
        t0, t1 = 2*math.pi*i/seg, 2*math.pi*(i+1)/seg
        q = [(cx+r0*math.cos(t0), cy+r0*math.sin(t0), z0), (cx+r0*math.cos(t1), cy+r0*math.sin(t1), z0),
             (cx+r1*math.cos(t1), cy+r1*math.sin(t1), z1), (cx+r1*math.cos(t0), cy+r1*math.sin(t0), z1)]
        tm = (t0+t1)/2
        n = norm((math.cos(tm), math.sin(tm), (r0-r1)/(z1-z0)))
        poly(q, color, n, stroke=shade(color, lit(n)), sw=0.4)
    poly([(cx+r1*math.cos(2*math.pi*i/seg), cy+r1*math.sin(2*math.pi*i/seg), z1) for i in range(seg)], color, (0,0,1))
    poly([(cx+r0*math.cos(2*math.pi*i/seg), cy+r0*math.sin(2*math.pi*i/seg), z0) for i in range(seg)][::-1], color, (0,0,-1))

# ---------- geometry (mm). X = along table (3000), Y = across (1500) ----------
import os
TL, TW = int(os.environ.get('TL',4000)), int(os.environ.get('TW',2000))           # shuttle table footprint
GX0, GX1 = int(TL*0.15), int(TL*0.85)          # gantry portal positions along X
GY0, GY1 = -550, TW + 550     # legs outside table width
H = 2700                      # top of frame
L = 160                       # leg section

# --- wireframe laser shuttle table (drawn as lines, later) ---
wire = []
def wl(a, b, dash=False, w=1.1):
    wire.append((a, b, dash, w))
tz0, tz1 = 0, 900
# outer frame top & bottom rectangle
rect = lambda z: [(0,0,z),(TL,0,z),(TL,TW,z),(0,TW,z)]
for z in (tz1, tz1-180):
    r = rect(z)
    for i in range(4): wl(r[i], r[(i+1)%4])
for x, y in ((0,0),(TL,0),(TL,TW),(0,TW)):
    wl((x,y,tz1-180),(x,y,tz1))
# legs/supports
for x in (350, TL-350):
    for y in (0, TW):
        wl((x,y,0),(x,y,tz1-180)); wl((x+180,y,0),(x+180,y,tz1-180))
        wl((x,y,0),(x+180,y,0))
# slats
for i in range(1, 40):
    x = TL * i / 40
    wl((x,0,tz1),(x,TW,tz1), w=0.6)
# rails into machine (dashed)
for y in (60, TW-60):
    wl((TL, y, tz1-180), (TL+900, y, tz1-180), dash=True)

# --- gantry ---
# floor plates
for x in (GX0, GX1):
    for y in (GY0, GY1):
        box(x-170, y-170, 0, x+170, y+170, 18, shade(FRAME, 1.15))
# legs
for x in (GX0, GX1):
    for y in (GY0, GY1):
        box(x-L/2, y-L/2, 18, x+L/2, y+L/2, H-200, FRAME)
# portal cross beams (across Y) at top
for x in (GX0, GX1):
    box(x-L/2-10, GY0-L/2, H-200, x+L/2+10, GY1+L/2, H, FRAME)
    # knee braces
    for y, s in ((GY0, 1), (GY1, -1)):
        beam((x, y + s*L/2, H-750), (x, y + s*520, H-200), 110, 110, FRAME, up=(1,0,0))
# longitudinal top rails (along X) with overhang toward stack side
for y in (GY0 + 250, GY1 - 250):
    box(GX0-600, y-70, H, GX1+300, y+70, H+170, shade(FRAME, 1.08))
# cable tray / drag chain on one rail
cy = GY1 - 250
box(GX0-500, cy+70, H+40, GX1+200, cy+240, H+60, "#9aa1a8")
# carriage across rails
CXc = TL/2
box(CXc-260, GY0+150, H+170, CXc+260, GY1-150, H+290, shade(FRAME, 1.2))
# drag chain (series of links)
for i in range(int(TL/180)):
    x0 = GX0-450 + i*120
    if x0+100 > CXc: break
    box(x0, cy+90, H+60, x0+105, cy+220, H+130, "#1d1f22")
# motor on carriage
cylinder(CXc+120, GY1-420, H+290, H+560, 110, "#5b636b")
box(CXc+20, GY1-520, H+290, CXc+220, GY1-320, H+330, "#5b636b")
# vertical guide rods
BZ0, BZ1 = 1650, 2150         # suction box bottom/top
BOXL = int(os.environ.get('BOXL',2100)); BX0, BX1 = CXc-BOXL/2, CXc+BOXL/2
BY0, BY1 = 150, TW-150
for x in (CXc-BOXL*0.24, CXc+BOXL*0.24):
    for y in (BY0+200, BY1-200):
        cylinder(x, y, BZ1, H+600, 32, "#c9ced3")
# lift column (central)
box(CXc-70, TW/2-70, BZ1, CXc+70, TW/2+70, H+650, "#c9ced3")
# suction box (the hero)
box(BX0, BY0, BZ0, BX1, BY1, BZ1, BOX)
# accent stripe on box
box(BX0-4, BY0-4, BZ1-90, BX1+4, BY1+4, BZ1-55, ACC)
# vacuum cups: stems + bellows + pads, 3 x 2
NC=int(os.environ.get('NC',3))
for x in [BX0+300+(BOXL-600)*i/(NC-1) for i in range(NC)]:
    for y in (BY0+250, BY1-250):
        cylinder(x, y, BZ0-260, BZ0, 22, "#b9bec4")
        cone(x, y, BZ0-330, BZ0-260, 90, 55, "#2a2c2f")
        cone(x, y, BZ0-360, BZ0-330, 150, 100, "#1b1c1e")
# control cabinet on leg
box(GX1-160, GY0-330, 1150, GX1+160, GY0-90, 1650, "#dfe3e6")
box(GX1+40, GY0-350, 1480, GX1+100, GY0-330, 1540, "#d8262f")
# e-stop on front leg
box(GX0-95, GY0-60, 1350, GX0-80, GY0+60, 1450, ACC)

# ---------- write SVG ----------
W, Hpx = 1400, 1000
out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{Hpx}" viewBox="0 0 {W} {Hpx}">',
       '<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">'
       '<stop offset="0" stop-color="#f4f6f8"/><stop offset="1" stop-color="#dde2e7"/></linearGradient>'
       '<radialGradient id="sh" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#000" stop-opacity="0.22"/>'
       '<stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient></defs>',
       f'<rect width="{W}" height="{Hpx}" fill="url(#bg)"/>']
# floor shadow
fx = [P((GX0-500, GY0-500, 0)), P((GX1+500, GY0-500, 0)), P((GX1+500, GY1+500, 0)), P((GX0-500, GY1+500, 0))]
cxs = sum(p[0] for p in fx)/4; cys = sum(p[1] for p in fx)/4
out.append(f'<ellipse cx="{cxs:.0f}" cy="{cys:.0f}" rx="430" ry="120" fill="url(#sh)"/>')

# split wireframe by depth: lines behind gantry centre drawn first, others last
gd = depth((CXc, TW/2, 1200))
def wline(a, b, dash, w):
    (x1, y1), (x2, y2) = P(a), P(b)
    da = ' stroke-dasharray="8 6"' if dash else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#2f8fd8" stroke-width="{w}" stroke-opacity="0.85"{da}/>'
items = [(d, s) for d, s in faces]
for a, b, dash, w in wire:
    n = 24
    for i in range(n):
        p0 = tuple(a[k]+(b[k]-a[k])*i/n for k in range(3))
        p1 = tuple(a[k]+(b[k]-a[k])*(i+1)/n for k in range(3))
        if dash and i % 2: continue
        items.append(((depth(p0)+depth(p1))/2 + 1, wline(p0, p1, False, w)))
items.sort(key=lambda t: t[0])
out += [s for _, s in items]
out.append('</svg>')
pad=70
x0,y0,x1,y1=EXT[0]-pad,EXT[1]-pad,EXT[2]+pad,EXT[3]+pad
# widen to 4:3
w,h=x1-x0,y1-y0
if w/h<1.4:
    nw=h*1.4; x0-=(nw-w)/2; w=nw
else:
    nh=w/1.4; y0-=(nh-h)/2; h=nh
out[0]=f'<svg xmlns="http://www.w3.org/2000/svg" width="2400" height="{2400/1.4:.0f}" viewBox="{x0:.0f} {y0:.0f} {w:.0f} {h:.0f}">'
out[2]=f'<rect x="{x0-10:.0f}" y="{y0-10:.0f}" width="{w+20:.0f}" height="{h+20:.0f}" fill="url(#bg)"/>'
open(OUT, 'w').write("\n".join(out))
print("faces", len(faces), "wire", len(wire))
