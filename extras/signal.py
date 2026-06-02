import math, glob, sys
sys.path.insert(0,'/tmp/gh')
from typeset import text_paths
def ff(*n):
    for x in n:
        h=glob.glob(f'/usr/share/fonts/**/{x}',recursive=True)
        if h:return h[0]
SANS_B=ff('LiberationSans-Bold.ttf');SANS_R=ff('LiberationSans-Regular.ttf')
MONO_R=ff('LiberationMono-Regular.ttf');MONO_B=ff('LiberationMono-Bold.ttf')
INK='#F6F1E6';MIST='#AAB2D2';FAINT='#6B76A0';COBALT='#2f2bf0';GLOW='#8E99FF';CORAL='#FF6A3D';LINE='#3742B5';GREEN='#36C28B'
W,H=1280,182

def scope_wave(x0,x1,yc,amp,dx=6):
    p=[];x=x0
    while x<=x1:
        u=(x-x0)
        y=yc+amp*(0.6*math.sin(u*0.05)+0.3*math.sin(u*0.13+1.0)+0.18*math.sin(u*0.31+2.0))*math.exp(-((u-(x1-x0)/2)**2)/(2*((x1-x0)*0.42)**2)+0.0)
        p.append(f'{x:.0f},{y:.1f}');x+=dx
    return 'M'+' L'.join(p)

def build():
    S=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Liberation Sans,Arial,sans-serif" role="img" aria-label="Transmitting — always shipping. Tuning across live ventures: Cura, Let\'s Chat, davidrussell.co, ScamCapital, Computer Input.">']
    # defs
    S.append('<defs>')
    S.append('<linearGradient id="bgL" x1="0" y1="0" x2="0.3" y2="1"><stop offset="0" stop-color="#10173A"/><stop offset="0.6" stop-color="#0A0E1C"/><stop offset="1" stop-color="#080B16"/></linearGradient>')
    S.append(f'<linearGradient id="scan" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{GLOW}" stop-opacity="0"/><stop offset="0.5" stop-color="{GLOW}" stop-opacity="0.5"/><stop offset="1" stop-color="{GLOW}" stop-opacity="0"/></linearGradient>')
    S.append(f'<radialGradient id="pg" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{CORAL}"/><stop offset="0.5" stop-color="{CORAL}" stop-opacity="0.5"/><stop offset="1" stop-color="{CORAL}" stop-opacity="0"/></radialGradient>')
    S.append(f'<radialGradient id="gg" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{GREEN}"/><stop offset="0.5" stop-color="{GREEN}" stop-opacity="0.5"/><stop offset="1" stop-color="{GREEN}" stop-opacity="0"/></radialGradient>')
    S.append('<filter id="gr"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" stitchTiles="stitch" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.6 0"/></filter>')
    S.append('<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>')
    sx0,sx1,syc=404,1212,64
    S.append(f'<path id="wave" d="{scope_wave(sx0,sx1,syc,30)}" fill="none"/>')
    # tuner stations
    labels=['cura',"let’s chat",'davidrussell.co','scamcapital','computer input']
    xs=[round(452+i*(1180-452)/4) for i in range(5)]
    base=xs[0]
    # keyframes for indicator
    stops=[(0,0),(8,0),(20,1),(28,1),(40,2),(48,2),(60,3),(68,3),(80,4),(100,4)]
    kf=''.join(f'{pct}%{{transform:translateX({xs[idx]-base}px)}}' for pct,idx in stops)
    S.append('</defs>')
    S.append('<style>'
      f'@keyframes tune{{{kf}}}'
      '.ind{animation:tune 12s ease-in-out infinite alternate}'
      '@keyframes scanmove{0%{transform:translateX(-30%)}100%{transform:translateX(120%)}}'
      '.scan{animation:scanmove 6s linear infinite}'
      '@keyframes blip{0%,100%{opacity:.4}50%{opacity:1}}'
      '.live{animation:blip 2.4s ease-in-out infinite}'
      '@media(prefers-reduced-motion:reduce){.ind,.scan,.live{animation:none}}'
      '</style>')
    S.append(f'<rect width="{W}" height="{H}" rx="20" fill="url(#bgL)"/>')
    S.append(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="19" fill="none" stroke="{COBALT}" stroke-width="1.1" opacity="0.3"/>')
    # left block
    S.append(f'<circle class="live" cx="54" cy="46" r="11" fill="url(#gg)"/><circle cx="54" cy="46" r="4.5" fill="{GREEN}"/>')
    p,_=text_paths('TRANSMITTING',MONO_B,14,74,51,GLOW,letterspace_px=3);S.append(p)
    p,_=text_paths('always shipping',SANS_B,33,40,104,INK,letterspace_px=-1.2);S.append(p)
    p,_=text_paths('solo · south florida · evergreen',MONO_R,12.5,40,134,FAINT,letterspace_px=1);S.append(p)
    # divider
    S.append(f'<line x1="372" y1="34" x2="372" y2="148" stroke="{COBALT}" stroke-width="1" opacity="0.25"/>')
    # scope graticule
    S.append(f'<g stroke="{LINE}" stroke-width="1" opacity="0.18">')
    for gx in range(sx0,sx1+1,56): S.append(f'<line x1="{gx}" y1="30" x2="{gx}" y2="98"/>')
    for gy in (30,64,98): S.append(f'<line x1="{sx0}" y1="{gy}" x2="{sx1}" y2="{gy}"/>')
    S.append('</g>')
    # waveform glow + line
    S.append(f'<path d="{scope_wave(sx0,sx1,syc,30)}" fill="none" stroke="{GLOW}" stroke-width="3.4" opacity="0.28" filter="url(#soft)"/>')
    S.append(f'<path d="{scope_wave(sx0,sx1,syc,30)}" fill="none" stroke="{GLOW}" stroke-width="1.7"/>')
    # scrubber on wave
    S.append('<circle r="9" fill="url(#pg)"><animateMotion dur="6.5s" repeatCount="indefinite"><mpath href="#wave"/></animateMotion></circle>'
             f'<circle r="3" fill="{CORAL}"><animateMotion dur="6.5s" repeatCount="indefinite"><mpath href="#wave"/></animateMotion></circle>')
    # scan bar over scope
    S.append(f'<rect class="scan" x="{sx0}" y="30" width="120" height="68" fill="url(#scan)" opacity="0.5"/>')
    # tuner axis
    ay=150
    S.append(f'<line x1="{sx0}" y1="{ay}" x2="{sx1}" y2="{ay}" stroke="{COBALT}" stroke-width="1.4" opacity="0.5"/>')
    for x in range(sx0,sx1+1,26):
        S.append(f'<line x1="{x}" y1="{ay-4}" x2="{x}" y2="{ay+4}" stroke="{LINE}" stroke-width="1" opacity="0.4"/>')
    for lab,sxp in zip(labels,xs):
        S.append(f'<line x1="{sxp}" y1="{ay-8}" x2="{sxp}" y2="{ay+8}" stroke="{GLOW}" stroke-width="1.6" opacity="0.8"/>')
        S.append(f'<circle cx="{sxp}" cy="{ay-8}" r="2.4" fill="{GLOW}"/>')
        p,_=text_paths(lab,MONO_R,12.5,sxp,ay+26,MIST,letterspace_px=0.4,anchor='middle');S.append(p)
    # indicator (sweeps + locks)
    S.append(f'<g class="ind"><g transform="translate({base},{ay})"><path d="M0,-15 l7,-12 l-14,0 Z" fill="{CORAL}"/><line x1="0" y1="-15" x2="0" y2="16" stroke="{CORAL}" stroke-width="1.6"/></g></g>')
    S.append(f'<rect width="{W}" height="{H}" rx="20" filter="url(#gr)" opacity="0.04"/>')
    S.append('</svg>')
    return ''.join(S)

import cairosvg
open('/tmp/gh/signal.svg','w').write(build())
cairosvg.svg2png(url='/tmp/gh/signal.svg',write_to='/tmp/gh/signal.png',output_width=1280)
import xml.dom.minidom as m; m.parseString(open('/tmp/gh/signal.svg','rb').read()); print('signal ok')
