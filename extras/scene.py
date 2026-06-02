import math, random, cairosvg
random.seed(11)
W,H=1280,440
S=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
S.append('<defs>')
S.append('<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#060814"/><stop offset="0.34" stop-color="#0a1430"/><stop offset="0.58" stop-color="#0b2238"/><stop offset="0.78" stop-color="#0a3146"/><stop offset="1" stop-color="#041f2c"/></linearGradient>')
S.append('<radialGradient id="horizon" cx="0.5" cy="0.52" r="0.65"><stop offset="0" stop-color="#3a6f86" stop-opacity="0.30"/><stop offset="1" stop-color="#3a6f86" stop-opacity="0"/></radialGradient>')
S.append('<radialGradient id="bio" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#7FE3FF"/><stop offset="0.5" stop-color="#7FE3FF" stop-opacity="0.5"/><stop offset="1" stop-color="#7FE3FF" stop-opacity="0"/></radialGradient>')
S.append('<filter id="gr"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" stitchTiles="stitch" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.5 0"/></filter>')
S.append('</defs>')
S.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
S.append(f'<rect width="{W}" height="{H}" fill="url(#horizon)"/>')
# stars (upper region, fade out by ~55%)
for i in range(150):
    x=random.random()*W; y=random.random()*H*0.6
    fade=max(0,1-(y/(H*0.6)))
    r=0.4+random.random()*1.3
    op=(0.2+random.random()*0.8)*fade
    col='#e9edf6' if random.random()>0.2 else '#bcd0ff'
    S.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{col}" opacity="{op:.2f}"/>')
# a couple of asteroids (irregular polygons) upper area
def rock(cx,cy,rad,seed):
    random.seed(seed); pts=[]
    for a in range(0,360,40):
        rr=rad*(0.7+random.random()*0.5); th=math.radians(a)
        pts.append(f'{cx+rr*math.cos(th):.0f},{cy+rr*math.sin(th):.0f}')
    return 'M'+' L'.join(pts)+' Z'
for (cx,cy,rad,sd) in [(250,120,26,1),(1040,80,18,2),(720,150,12,3)]:
    S.append(f'<path d="{rock(cx,cy,rad,sd)}" fill="#171c2b" stroke="#39405a" stroke-width="1.2"/>')
    S.append(f'<path d="{rock(cx,cy,rad*0.55,sd+9)}" fill="#1d2438" opacity="0.7"/>')
# caustic light shafts in ocean (lower)
for i in range(5):
    x0=120+i*240+random.random()*60; w=70+random.random()*40
    S.append(f'<polygon points="{x0:.0f},{H*0.45:.0f} {x0+w:.0f},{H*0.45:.0f} {x0+w*2.4:.0f},{H} {x0-w*0.8:.0f},{H}" fill="#7fd0e0" opacity="0.05"/>')
# bioluminescent motes (lower)
for i in range(22):
    x=random.random()*W; y=H*0.55+random.random()*H*0.45
    r=0.8+random.random()*1.6
    spark=random.random()<0.25
    if spark: S.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r*5:.0f}" fill="url(#bio)" opacity="0.5"/>')
    S.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#a9f0ea" opacity="{0.3+random.random()*0.5:.2f}"/>')
# kelp silhouettes rising from bottom
random.seed(5)
for i in range(9):
    bx=60+i*140+random.random()*40
    ht=120+random.random()*180
    sway=20+random.random()*30
    d=f'M{bx:.0f},{H} '
    seg=6
    for s in range(1,seg+1):
        yy=H-ht*s/seg
        xx=bx+sway*math.sin(s*0.9+i)
        d+=f'Q{bx+sway*math.sin(s*0.9+i-0.5)+10:.0f},{yy+10:.0f} {xx:.0f},{yy:.0f} '
    S.append(f'<path d="{d}" fill="none" stroke="#0c3a3a" stroke-width="{5+random.random()*4:.0f}" stroke-linecap="round" opacity="0.55"/>')
    S.append(f'<path d="{d}" fill="none" stroke="#1b6a5e" stroke-width="2" stroke-linecap="round" opacity="0.4"/>')
# faint descent line center
S.append(f'<line x1="{W/2:.0f}" y1="20" x2="{W/2:.0f}" y2="{H-20}" stroke="#7FE3FF" stroke-width="1" stroke-dasharray="2 10" opacity="0.18"/>')
S.append(f'<rect width="{W}" height="{H}" filter="url(#gr)" opacity="0.04"/>')
S.append('</svg>')
open('tile-deep.svg','w').write(''.join(S))
cairosvg.svg2png(url='tile-deep.svg',write_to='tile-deep.png',output_width=1280,output_height=440)
print('deep tile ok')
