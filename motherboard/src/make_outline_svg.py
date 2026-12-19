# SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
# SPDX-License-Identifier: MIT
# Usage: python make_outline_svg.py [output.svg]   (default figures/board_outline.svg, run from src/)
# The coordinates below are copied from the outline Gerber (GKO) of the order export, the mounting-hole list of
# the SL8B r4 copper file and the CPL; change them there first if the board changes.
# Draws the MB top-view outline from the GKO outline coordinates, the hole list (R4 work file) and CPL centres.
s=3.4; L=46; T=34; H=125.3
def X(x): return round(L+x*s,1)
def Y(y): return round(T+(H-y)*s,1)
W=int(L+190.6*s+40); HH=int(T+H*s+80)
o=[]
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {HH}" width="{W}" height="{HH}" font-family="Noto Sans, Arial, sans-serif" font-size="9">')
o.append('<title>Motherboard outline, holes and main connectors</title>')
o.append(f'<rect x="0" y="0" width="{W}" height="{HH}" fill="#ffffff"/>')
r=0.5*s
# outline path (counter-clockwise from origin), arcs 0.5 mm
p=(f'M{X(0)},{Y(0)} L{X(185.2)},{Y(0)} L{X(185.2)},{Y(120)} L{X(177.9)},{Y(120)} '
   f'A{r},{r} 0 0 0 {X(177.4)},{Y(120.5)} L{X(177.4)},{Y(124.8)} A{r},{r} 0 0 1 {X(176.9)},{Y(125.3)} '
   f'L{X(142.4)},{Y(125.3)} A{r},{r} 0 0 1 {X(141.9)},{Y(124.8)} L{X(141.9)},{Y(120.5)} '
   f'A{r},{r} 0 0 0 {X(141.4)},{Y(120)} L{X(0)},{Y(120)} Z')
o.append(f'<path d="{p}" fill="#f4f8f1" stroke="#1a1a1a" stroke-width="1.4"/>')
# slots: pin fields x c-1.27..c+1.27, y 9.37..57.63
for i,c in enumerate([28.15,45.75,63.35,80.95,98.55,116.15,133.75]):
    x0=c-2.54; o.append(f'<rect x="{X(x0)}" y="{Y(58.9)}" width="{round(5.08*s,1)}" height="{round(50.8*s,1)}" fill="#e3f2e3" stroke="#2e6b2e"/>')
    o.append(f'<text x="{X(c)}" y="{Y(54.5)}" text-anchor="middle" font-weight="bold">S{i+1}</text>')
# J101 pin field
o.append(f'<rect x="{X(176.3)}" y="{Y(58.9)}" width="{round(5.04*s,1)}" height="{round(50.3*s,1)}" fill="#fbefd9" stroke="#7a4b00"/>')
o.append(f'<text x="{X(178.8)}" y="{Y(60.6)}" text-anchor="middle" font-weight="bold">J101</text>')
# U201 module outline
o.append(f'<rect x="{X(149)}" y="{Y(63.5)}" width="{round(20*s,1)}" height="{round(24*s,1)}" fill="none" stroke="#5b2c83" stroke-dasharray="4,2"/>')
o.append(f'<text x="{X(159)}" y="{Y(51.5)}" text-anchor="middle" fill="#5b2c83" font-weight="bold">U201</text>')
# J610 2x8 at (112,74) rot 0: 8 x 2.54 along x
o.append(f'<rect x="{X(112-10.8)}" y="{Y(76.6)}" width="{round(21.6*s,1)}" height="{round(5.2*s,1)}" fill="#efe6f6" stroke="#5b2c83"/>')
o.append(f'<text x="{X(112)}" y="{Y(79)}" text-anchor="middle" font-weight="bold">J610</text>')
# J801 2x8 rot 270 at (19.15,41): along y
o.append(f'<rect x="{X(19.15-2.6)}" y="{Y(51.8)}" width="{round(5.2*s,1)}" height="{round(21.6*s,1)}" fill="#dbe9f7" stroke="#1f4e79"/>')
o.append(f'<text x="{X(19.15)}" y="{Y(54)}" text-anchor="middle" font-weight="bold">J801</text>')
# point parts
pts=[('J102',151.9,17.3,'r'),('J301',49.4,88.65,'r'),('J403',169.65,120.675,'a'),('J405',142.0,92.0,'r'),
     ('J501',150.8,115.39,'b'),('J502',145.5,22.25,'r'),('J702',154.5,7.8,'r'),('J703',172.5,95.5,'l'),
     ('SW101',181.0,117.7,'b'),('SW201',138.75,115.5,'l')]
for n,x,y,a in pts:
    o.append(f'<rect x="{X(x)-4}" y="{Y(y)-4}" width="8" height="8" fill="#1f4e79"/>')
    if a=='r': o.append(f'<text x="{X(x)+7}" y="{Y(y)+3}">{n}</text>')
    elif a=='l': o.append(f'<text x="{X(x)-7}" y="{Y(y)+3}" text-anchor="end">{n}</text>')
    elif a=='a': o.append(f'<text x="{X(x)}" y="{Y(y)-7}" text-anchor="middle">{n}</text>')
    else: o.append(f'<text x="{X(x)}" y="{Y(y)+16}" text-anchor="middle">{n}</text>')
# jumpers
for x in [32.75,50.35,85.55,120.75]:
    o.append(f'<rect x="{X(x)-3}" y="{Y(50)-5}" width="6" height="10" fill="#7a4b00"/>')
# holes (R4 work-file numbering)
holes=[(1,4,4),(2,62,4),(3,122,4),(4,176,4),(5,4,62),(6,62,62.5),(7,123,62),(8,164,34),(9,4,116),
       (10,96,73),(11,129,73),(12,177,70),(13,67,102),(14,124,100.5),(15,181,108)]
for n,x,y in holes:
    hall = n in (10,11,13,14)
    o.append(f'<circle cx="{X(x)}" cy="{Y(y)}" r="{round(2.5*s,1)}" fill="{"#efe6f6" if hall else "#ffffff"}" stroke="#1a1a1a"/>')
    o.append(f'<circle cx="{X(x)}" cy="{Y(y)}" r="{round(1.35*s,1)}" fill="#1a1a1a"/>')
    left = x>170 or n==10
    dx = -9 if left else 9; anc = 'end' if left else 'start'
    o.append(f'<text x="{X(x)+dx}" y="{Y(y)-6}" text-anchor="{anc}" font-size="8">MH{n}</text>')
# dimensions
yb=Y(0)+26
o.append(f'<line x1="{X(0)}" y1="{yb}" x2="{X(185.2)}" y2="{yb}" stroke="#1a1a1a" marker-start="url(#d)" marker-end="url(#d)"/>')
o.append(f'<text x="{X(92.6)}" y="{yb-4}" text-anchor="middle">185.2</text>')
xl=X(0)-24
o.append(f'<line x1="{xl}" y1="{Y(0)}" x2="{xl}" y2="{Y(120)}" stroke="#1a1a1a" marker-start="url(#d)" marker-end="url(#d)"/>')
o.append(f'<text x="{xl-4}" y="{Y(60)}" text-anchor="middle" transform="rotate(-90 {xl-4} {Y(60)})">120.0</text>')
o.append(f'<text x="{X(159.65)}" y="{Y(125.3)-6}" text-anchor="middle">rear tab to y 125.3 (x 141.9–177.4)</text>')
o.append(f'<text x="{X(0)}" y="{Y(0)+46}">Front edge (y 0) at the bottom, rear edge at the top, origin bottom left; pin 1 of every slot is at the front end.</text>')
o.append(f'<text x="{X(0)}" y="{Y(0)+60}">Rings: mounting holes, 2.7 mm drill, 5.0 mm pad; purple rings: HALL Board standoffs. Dimensions in mm.</text>')
o.insert(3,'<defs><marker id="d" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#1a1a1a"/></marker></defs>')
o.append('</svg>')
import sys
out=sys.argv[1] if len(sys.argv)>1 else 'figures/board_outline.svg'
open(out,'w',encoding='utf-8').write('\n'.join(o))
print(W,HH)
