#!/usr/bin/env python3
"""
animated-profile-radar — generate a hand-built animated SVG "opportunity radar"
banner for your GitHub profile README. No templates, no third-party widgets.

Edit CONFIG below, then:  python radar.py   ->  out/hero-dark.svg + hero-light.svg

Requires: fonttools, cairosvg  (pip install fonttools cairosvg)
Text is rendered to vector paths, so the banner looks identical everywhere
with zero font dependency. MIT licensed.
"""
import math, glob, os, sys

# ─────────────────────────── CONFIG — edit me ───────────────────────────
CONFIG = dict(
    name      = "david russell",                       # the big wordmark (lowercase reads well)
    eyebrow   = "SOLO OPERATOR   ·   SOUTH FLORIDA",
    tagline   = ["i build small, evergreen internet businesses —",
                 "and the systems that run them."],
    meta      = "LIVE   ·   cura   ·   let’s chat   ·   davidrussell.co",
    hud_label = "OPPORTUNITY RADAR",
    coords    = "26.27°N 80.27°W",                     # shown in the HUD; set "" to hide
    contacts  = ["CURA", "SCAM", "L.CHAT", "DRCO", "CI"],  # your projects, as short labels
    tracked   = "CURA",                                # the one under the persistent target-lock
    themes    = ("dark", "light"),                     # which files to emit
    outdir    = "out",
)
# ─────────────────────────────────────────────────────────────────────────

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from typeset import text_paths

def ff(*n):
    for x in n:
        h = glob.glob(f'/usr/share/fonts/**/{x}', recursive=True)
        if h: return h[0]
    raise SystemExit("Font not found: " + n[0] + " (install Liberation fonts, or edit ff())")
SANS_B = ff('LiberationSans-Bold.ttf'); SANS_R = ff('LiberationSans-Regular.ttf')
MONO_R = ff('LiberationMono-Regular.ttf'); MONO_B = ff('LiberationMono-Bold.ttf')

W, H = 1280, 440
TH = {'dark':  dict(bg0='#080C18',bg1='#0E1638',bg2='#06090F',ink='#F6F1E6',mist='#AAB2D2',faint='#6B76A0',
                    cobalt='#2f2bf0',glow='#7C88FF',line='#3742B5',bright='#8E99FF',coral='#FF6A3D',radar='#7FE3FF',grain=0.05),
      'light': dict(bg0='#fbf5ea',bg1='#fffefb',bg2='#f1e9d8',ink='#1b1812',mist='#5b5446',faint='#8a7f6c',
                    cobalt='#2f2bf0',glow='#2f2bf0',line='#6f6bf4',bright='#2f2bf0',coral='#E2531F',radar='#178fb0',grain=0.03)}

def P(F,r,a):
    a=math.radians(a); return (round(F[0]+r*math.cos(a),1), round(F[1]+r*math.sin(a),1))
def sector(F,r,a0,a1):
    p0=P(F,r,a0);p1=P(F,r,a1);lg=1 if (a1-a0)%360>180 else 0
    return f'M{F[0]},{F[1]} L{p0[0]},{p0[1]} A{r},{r} 0 {lg} 1 {p1[0]},{p1[1]} Z'
def topo(F,r,wob,da=8):
    p=[];a=0.0
    while a<360:
        th=math.radians(a);rr=r+wob(th,r);p.append(f'{round(F[0]+rr*math.cos(th))},{round(F[1]+rr*math.sin(th))}');a+=da
    return 'M'+' L'.join(p)+' Z'

def place_contacts(labels, tracked):
    """Auto-distribute contacts around the scope at varied bearings + radii."""
    F=(982,212); R=206; n=max(1,len(labels)); out=[]
    base=[305,344,18,70,110,150,200,250]            # pleasant spread; cycles if more
    for i,lab in enumerate(labels):
        brg=base[i % len(base)] + (7*((i//len(base))))
        frac=0.50 + 0.34*((i*0.618) % 1)            # golden-ratio jitter on radius
        x,y=P(F,R*frac,brg)
        out.append((x,y,lab,(lab==tracked)))
    return F,R,out

def build(theme, cfg):
    t=TH[theme]; dark=theme=='dark'; S=[]; period=7.0
    F,R,contacts = place_contacts(cfg['contacts'], cfg['tracked'])
    aria=f"{cfg['name']} — {cfg['hud_label'].lower()} tracking: " + ", ".join(cfg['contacts'])
    S.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Liberation Sans,Arial,sans-serif" role="img" aria-label="{aria}">')
    S.append('<defs>')
    S.append(f'<linearGradient id="bg" x1="0" y1="0" x2="0.3" y2="1"><stop offset="0" stop-color="{t["bg1"]}"/><stop offset="0.55" stop-color="{t["bg0"]}"/><stop offset="1" stop-color="{t["bg2"]}"/></linearGradient>')
    S.append(f'<radialGradient id="sg" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{t["cobalt"]}" stop-opacity="{0.30 if dark else 0.12}"/><stop offset="0.6" stop-color="{t["cobalt"]}" stop-opacity="{0.08 if dark else 0.04}"/><stop offset="1" stop-color="{t["cobalt"]}" stop-opacity="0"/></radialGradient>')
    S.append(f'<radialGradient id="halo" cx="0.3" cy="0.55" r="0.5"><stop offset="0" stop-color="{t["cobalt"]}" stop-opacity="{0.16 if dark else 0.06}"/><stop offset="1" stop-color="{t["cobalt"]}" stop-opacity="0"/></radialGradient>')
    S.append(f'<linearGradient id="lf" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t["bg0"]}" stop-opacity="{0.97 if dark else 0.92}"/><stop offset="0.4" stop-color="{t["bg0"]}" stop-opacity="{0.62 if dark else 0.5}"/><stop offset="0.66" stop-color="{t["bg0"]}" stop-opacity="0"/></linearGradient>')
    S.append(f'<radialGradient id="cg" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{t["coral"]}" stop-opacity="0.7"/><stop offset="1" stop-color="{t["coral"]}" stop-opacity="0"/></radialGradient>')
    S.append(f'<radialGradient id="bgl" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{t["radar"]}" stop-opacity="0.9"/><stop offset="1" stop-color="{t["radar"]}" stop-opacity="0"/></radialGradient>')
    S.append('<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" stitchTiles="stitch" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.6 0"/></filter>')
    S.append(f'<clipPath id="scope"><circle cx="{F[0]}" cy="{F[1]}" r="{R}"/></clipPath>')
    S.append('</defs>')
    S.append('<style>'
      '@keyframes typein{from{opacity:0;transform:translateY(9px)}to{opacity:1;transform:translateY(0)}}.ty{animation:typein .5s cubic-bezier(.2,.7,.2,1) both}'
      '@keyframes blink{0%,46%{opacity:1}54%,100%{opacity:0}}.caret{opacity:0;animation:blink 1.1s steps(1,end) 1.5s infinite}'
      '@keyframes ring{0%,100%{opacity:var(--o0)}50%{opacity:var(--o1)}}.rr{animation:ring 6s ease-in-out infinite}'
      '@keyframes blip{0%{opacity:0}3%{opacity:1}24%{opacity:.25}100%{opacity:.12}}'
      '@keyframes ping{0%{opacity:0;transform:scale(.2)}5%{opacity:.9}55%{opacity:0;transform:scale(2.3)}100%{opacity:0}}.ping{transform-origin:center;transform-box:fill-box}'
      '@keyframes acq{0%{opacity:0;transform:scale(1.5)}4%{opacity:1;transform:scale(1)}16%{opacity:1}26%{opacity:0}100%{opacity:0}}.acq{transform-origin:center;transform-box:fill-box}'
      '@keyframes flare{0%{opacity:.5}4%{opacity:1}24%{opacity:1}40%{opacity:.5}100%{opacity:.5}}'
      '@media(prefers-reduced-motion:reduce){*{animation:none!important}.ty{opacity:1}.acq{opacity:0}}'
      '</style>')
    S.append(f'<rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#halo)"/>')
    S.append(f'<circle cx="{F[0]}" cy="{F[1]}" r="{R}" fill="url(#sg)"/>')
    S.append('<g clip-path="url(#scope)">')
    def wob(th,r):
        f=0.16+0.84*min(r/300,1); return f*(16*math.sin(2*th+0.4)+10*math.sin(3*th+1.3)+6*math.sin(5*th+2.1))
    for i in range(4):
        S.append(f'<path d="{topo(F,48+i*46,wob)}" fill="none" stroke="{t["line"]}" stroke-width="1" opacity="{0.10 if dark else 0.14}"/>')
    for k,frac in enumerate((0.32,0.55,0.78,1.0)):
        rr=round(R*frac);br=frac==1.0
        S.append(f'<circle class="rr" style="--o0:{0.5 if br else 0.28};--o1:{0.8 if br else 0.5};animation-delay:{k*0.6:.1f}s" cx="{F[0]}" cy="{F[1]}" r="{rr}" fill="none" stroke="{t["bright"] if br else t["line"]}" stroke-width="{1.6 if br else 1}"/>')
    for a in range(0,360,45):
        p=P(F,R,a);S.append(f'<line x1="{F[0]}" y1="{F[1]}" x2="{p[0]}" y2="{p[1]}" stroke="{t["line"]}" stroke-width="1" opacity="0.16"/>')
    for a in range(0,360,15):
        big=a%90==0;p1=P(F,R-(12 if big else 6),a);p2=P(F,R,a)
        S.append(f'<line x1="{p1[0]}" y1="{p1[1]}" x2="{p2[0]}" y2="{p2[1]}" stroke="{t["mist"]}" stroke-width="{1.4 if big else 1}" opacity="{0.6 if big else 0.32}"/>')
    S.append('<g>')
    NS=10
    for k in range(NS):
        S.append(f'<path d="{sector(F,R,-(k+1)*11,-k*11)}" fill="{t["radar"]}" opacity="{(0.32 if dark else 0.17)*(1-k/NS):.3f}"/>')
    lead=P(F,R,0)
    for swd,op in ((10,0.06),(5,0.14),(2,0.85)):
        S.append(f'<line x1="{F[0]}" y1="{F[1]}" x2="{lead[0]}" y2="{lead[1]}" stroke="{t["radar"]}" stroke-width="{swd}" opacity="{op}"/>')
    S.append(f'<animateTransform attributeName="transform" type="rotate" from="0 {F[0]} {F[1]}" to="360 {F[0]} {F[1]}" dur="{period}s" repeatCount="indefinite"/></g>')
    S.append(f'<circle cx="{F[0]}" cy="{F[1]}" r="4" fill="{t["radar"]}"/><circle cx="{F[0]}" cy="{F[1]}" r="9" fill="none" stroke="{t["radar"]}" stroke-width="1" opacity="0.5"/>')
    for sx,sy,lab,active in contacts:
        brg=(math.degrees(math.atan2(sy-F[1],sx-F[0])))%360; delay=period*brg/360; c=t['coral'] if active else t['radar']
        S.append(f'<circle class="ping" style="animation:ping {period}s ease-out infinite;animation-delay:{delay:.2f}s" cx="{sx}" cy="{sy}" r="10" fill="none" stroke="{c}" stroke-width="1.5"/>')
        S.append(f'<circle cx="{sx}" cy="{sy}" r="13" fill="url(#{"cg" if active else "bgl"})" style="animation:blip {period}s linear infinite;animation-delay:{delay:.2f}s"/>')
        S.append(f'<path d="M{sx-9},{sy} h6 M{sx+3},{sy} h6 M{sx},{sy-9} v6 M{sx},{sy+3} v6" stroke="{c}" stroke-width="1.1" opacity="0.8"/><circle cx="{sx}" cy="{sy}" r="3" fill="{c}"/>')
        brk=f'M{sx-15},{sy-15} h7 M{sx-15},{sy-15} v7 M{sx+15},{sy-15} h-7 M{sx+15},{sy-15} v7 M{sx-15},{sy+15} h7 M{sx-15},{sy+15} v-7 M{sx+15},{sy+15} h-7 M{sx+15},{sy+15} v-7'
        if active:
            S.append(f'<g><path d="{brk}" stroke="{c}" stroke-width="1.6" fill="none"/><animateTransform attributeName="transform" type="rotate" from="0 {sx} {sy}" to="360 {sx} {sy}" dur="6s" repeatCount="indefinite"/></g>')
        else:
            S.append(f'<g class="acq" opacity="0" style="animation:acq {period}s ease-out infinite;animation-delay:{delay:.2f}s"><path d="{brk}" stroke="{c}" stroke-width="1.6" fill="none"/></g>')
    S.append('</g>')
    # contact labels (auto-offset outward from scope centre)
    for sx,sy,lab,active in contacts:
        brg=math.atan2(sy-F[1],sx-F[0]); lx=sx+math.cos(brg)*26; ly=sy+math.sin(brg)*26+4
        anchor='end' if math.cos(brg)<-0.2 else 'start'; c=t['coral'] if active else t['faint']
        p,_=text_paths(lab,MONO_B,10,lx,ly,c,letterspace_px=1.4,anchor=anchor)
        S.append(p if active else f'<g class="lab" style="animation:flare {period}s ease-out infinite;animation-delay:{period*(math.degrees(brg)%360)/360:.2f}s">{p}</g>')
    S.append(f'<circle cx="{F[0]}" cy="{F[1]}" r="{R}" fill="none" stroke="{t["glow"]}" stroke-width="1.4" opacity="{0.55 if dark else 0.4}"/>')
    bb=R+16
    for cx,cy,sxn,syn in [(F[0]-bb,F[1]-bb,1,1),(F[0]+bb,F[1]-bb,-1,1),(F[0]-bb,F[1]+bb,1,-1),(F[0]+bb,F[1]+bb,-1,-1)]:
        S.append(f'<path d="M{cx},{cy+syn*16} V{cy} H{cx+sxn*16}" stroke="{t["glow"]}" stroke-width="1.4" fill="none" opacity="0.4"/>')
    S.append(f'<rect width="{W}" height="{H}" fill="url(#lf)"/>')
    S.append(f'<path d="M31,40 h18 M40,31 v18" stroke="{t["mist"]}" stroke-width="1.2" opacity="0.5"/>')
    p,_=text_paths(cfg['hud_label'],MONO_B,13,W-240,35,t['radar'],letterspace_px=2.6);S.append(p)
    if cfg['coords']:
        p,_=text_paths(f"{cfg['coords']} · CONTACTS {len(contacts):02d}",MONO_R,11.5,W-40,55,t['faint'],letterspace_px=1.2,anchor='end');S.append(p)
    if cfg['tracked']:
        p,_=text_paths('TRACKING',MONO_R,11.5,W-240,73,t['faint'],letterspace_px=1.2);S.append(p)
        _,wt=text_paths('TRACKING ',MONO_R,11.5,0,0,'#000',letterspace_px=1.2)
        S.append(f'<path d="M{W-240+wt+2},68 l8,5 l-8,5" fill="none" stroke="{t["coral"]}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>')
        p,_=text_paths(cfg['tracked'],MONO_B,11.5,W-240+wt+16,73,t['coral'],letterspace_px=1.4);S.append(p)
    x0=84
    p,_=text_paths(cfg['eyebrow'],MONO_B,15,x0,150,t['glow'],letterspace_px=3.4);S.append(p)
    ws=94; wy=250
    wm,wmw=text_paths(cfg['name'],SANS_B,ws,x0,wy,t['ink'],letterspace_px=-3.2,glyph_wrap=lambda i:f'class="ty" style="animation-delay:{0.45+i*0.055:.2f}s"');S.append(wm)
    S.append(f'<rect class="caret" x="{x0+wmw+10:.1f}" y="{wy-ws*0.72:.1f}" width="6" height="{ws*0.78:.1f}" rx="1.5" fill="{t["coral"]}"/>')
    for i,line in enumerate(cfg['tagline']):
        p,_=text_paths(line,SANS_R,20,x0,302+i*27,t['mist']);S.append(p)
    S.append(f'<rect x="{x0}" y="364" width="22" height="2.4" fill="{t["coral"]}"/>')
    p,_=text_paths(cfg['meta'],MONO_B,13.5,x0+36,370,t['faint'],letterspace_px=2);S.append(p)
    S.append(f'<rect width="{W}" height="{H}" filter="url(#grain)" opacity="{t["grain"]}"/></svg>')
    return ''.join(S)

if __name__=='__main__':
    os.makedirs(CONFIG['outdir'], exist_ok=True)
    import xml.dom.minidom as m
    for th in CONFIG['themes']:
        svg=build(th, CONFIG); m.parseString(svg.encode('utf-8'))
        open(f"{CONFIG['outdir']}/hero-{th}.svg",'w',encoding='utf-8').write(svg)
        print(f"  out/hero-{th}.svg  ({len(svg)//1024} KB)")
    print("done — drop the SVGs in your repo and reference them from README.md with a <picture> tag.")
