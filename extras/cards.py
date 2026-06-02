import math, glob, sys, html
sys.path.insert(0,'/tmp/gh')
from typeset import text_paths
def ff(*n):
    for x in n:
        h=glob.glob(f'/usr/share/fonts/**/{x}',recursive=True)
        if h:return h[0]
SANS_B=ff('LiberationSans-Bold.ttf');SANS_R=ff('LiberationSans-Regular.ttf')
MONO_R=ff('LiberationMono-Regular.ttf');MONO_B=ff('LiberationMono-Bold.ttf')
CW,CH=600,196
INK='#F6F1E6';MIST='#AEB6D4';FAINT='#737EA6'

def signal_glyph(cx,cy,accent,arcs=3,seed=0):
    r=24
    g=[f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{accent}" stroke-width="1.3" opacity="0.5"/>',
       f'<circle cx="{cx}" cy="{cy}" r="{r*0.58:.1f}" fill="none" stroke="{accent}" stroke-width="1" opacity="0.3"/>',
       f'<line x1="{cx-r}" y1="{cy}" x2="{cx+r}" y2="{cy}" stroke="{accent}" stroke-width="1" opacity="0.16"/>',
       f'<line x1="{cx}" y1="{cy-r}" x2="{cx}" y2="{cy+r}" stroke="{accent}" stroke-width="1" opacity="0.16"/>',
       f'<g><path d="M{cx},{cy} L{cx+r},{cy} A{r},{r} 0 0 1 {cx+r*0.72:.1f},{cy+r*0.72:.1f} Z" fill="{accent}" opacity="0.20"/>'
       f'<line x1="{cx}" y1="{cy}" x2="{cx+r}" y2="{cy}" stroke="{accent}" stroke-width="1.5" opacity="0.7"/>'
       f'<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="4.5s" repeatCount="indefinite"/></g>',
       f'<circle cx="{cx+r*0.5:.1f}" cy="{cy-r*0.42:.1f}" r="2.6" fill="{accent}"><animate attributeName="opacity" values="0.15;1;0.15" dur="4.5s" repeatCount="indefinite"/></circle>',
       f'<circle cx="{cx}" cy="{cy}" r="2" fill="{accent}"/>']
    return ''.join(g)

def card(slug,name,tag,desc,domain,status,statcol,accent):
    aria=html.escape(f"{name} — {desc} ({status})", quote=True)
    S=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{CW}" height="{CH}" viewBox="0 0 {CW} {CH}" font-family="Liberation Sans,Arial,sans-serif" role="img" aria-label="{aria}">']
    S.append('<defs>')
    S.append(f'<linearGradient id="p{slug}" x1="0" y1="0" x2="0.4" y2="1"><stop offset="0" stop-color="#11183A"/><stop offset="1" stop-color="#0A0E1C"/></linearGradient>')
    S.append(f'<radialGradient id="gl{slug}" cx="0.82" cy="0.5" r="0.5"><stop offset="0" stop-color="{accent}" stop-opacity="0.20"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient>')
    S.append(f'<radialGradient id="sd{slug}" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{statcol}"/><stop offset="0.5" stop-color="{statcol}" stop-opacity="0.45"/><stop offset="1" stop-color="{statcol}" stop-opacity="0"/></radialGradient>')
    S.append(f'<clipPath id="cl{slug}"><rect x="3" y="3" width="{CW-6}" height="{CH-6}" rx="20"/></clipPath>')
    S.append('</defs>')
    S.append(f'<style>@keyframes bl{slug}{{0%,100%{{opacity:1}}50%{{opacity:.45}}}}.sd{slug}{{animation:bl{slug} 3.2s ease-in-out infinite}}@keyframes rg{slug}{{0%{{opacity:.15}}50%{{opacity:.5}}100%{{opacity:.15}}}}</style>')
    S.append(f'<g clip-path="url(#cl{slug})">')
    S.append(f'<rect x="3" y="3" width="{CW-6}" height="{CH-6}" rx="20" fill="url(#p{slug})"/>')
    S.append(f'<rect x="3" y="3" width="{CW-6}" height="{CH-6}" fill="url(#gl{slug})"/>')
    # faint contour texture
    for j,yy in enumerate((150,168,186)):
        d='M0,%d '%yy+' '.join('L%d,%.1f'%(x,yy+8*math.sin(x*0.02+j)) for x in range(0,CW+1,12))
        S.append(f'<path d="{d}" fill="none" stroke="{accent}" stroke-width="1" opacity="0.10"/>')
    S.append('</g>')
    S.append(f'<rect x="3" y="3" width="{CW-6}" height="{CH-6}" rx="20" fill="none" stroke="{accent}" stroke-width="1.2" opacity="0.32"/>')
    # status
    S.append(f'<circle class="sd{slug}" cx="34" cy="40" r="11" fill="url(#sd{slug})"/><circle cx="34" cy="40" r="4.5" fill="{statcol}"/>')
    p,_=text_paths(status,MONO_B,12.5,52,45,statcol,letterspace_px=2);S.append(p)
    # index tag top-right
    p,_=text_paths(tag,MONO_R,12.5,CW-30,45,FAINT,letterspace_px=2,anchor='end');S.append(p)
    # glyph
    S.append(signal_glyph(CW-92,104,accent,arcs=3,seed=(hash(slug)%4)))
    # name
    p,_=text_paths(name,SANS_B,33,32,112,INK,letterspace_px=-1.2);S.append(p)
    # desc
    p,_=text_paths(desc,SANS_R,15.5,32,142,MIST);S.append(p)
    # domain
    S.append(f'<rect x="32" y="160" width="14" height="2" fill="{accent}"/>')
    p,_=text_paths(domain,MONO_B,13.5,54,166,accent,letterspace_px=0.6);S.append(p)
    S.append('</svg>')
    return ''.join(S)

DATA=[
 ('cura','Cura','LIVE · SaaS','AI front desk for dental practices','curadental.co','LIVE','#36C28B','#5965FF'),
 ('letschat','Let’s Chat','LIVE · studio','Custom AI phone agents — built & run','letschatmarketing.com','LIVE','#36C28B','#FF6A3D'),
 ('drco','davidrussell.co','LIVE · umbrella','Writing, ventures & work-with-me','davidrussell.co','LIVE','#36C28B','#8C97FF'),
 ('scamcapital','ScamCapital','LIVE · SEO','Scam-report authority directory','scamcapital.com','LIVE','#36C28B','#E0B341'),
 ('computerinput','Computer Input','LIVE · client','Family cabling co. since 1986 — marketing','computerinput.com','LIVE','#36C28B','#E5707A'),
]
import cairosvg
sheet=['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">'%(CW,CH*len(DATA)+10*(len(DATA)-1),CW,CH*len(DATA)+10*(len(DATA)-1))]
sheet.append('<rect width="100%" height="100%" fill="#05060c"/>')
yoff=0
for d in DATA:
    svg=card(*d);open(f'/tmp/gh/card-{d[0]}.svg','w').write(svg)
    cairosvg.svg2png(url=f'/tmp/gh/card-{d[0]}.svg',write_to=f'/tmp/gh/card-{d[0]}.png',output_width=CW,output_height=CH)
    inner=svg[svg.index('>',svg.index('<svg'))+1:svg.rindex('</svg>')]
    sheet.append(f'<g transform="translate(0,{yoff})">{inner}</g>');yoff+=CH+10
sheet.append('</svg>')
open('/tmp/gh/cards-sheet.svg','w').write(''.join(sheet))
cairosvg.svg2png(url='/tmp/gh/cards-sheet.svg',write_to='/tmp/gh/cards-sheet.png',output_width=CW)
print('cards done')
