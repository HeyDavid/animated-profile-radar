from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
import re
_cache={}
def _load(fp):
    if fp not in _cache:
        f=TTFont(fp); _cache[fp]=(f,f.getGlyphSet(),f.getBestCmap(),f['head'].unitsPerEm,f['hmtx'])
    return _cache[fp]
def text_paths(text,font_path,size,x,y,fill,tracking=0.0,letterspace_px=None,anchor='start',glyph_wrap=None):
    """y=baseline. glyph_wrap: optional callable(glyph_index)->attr string; wraps each glyph path in <g attrs>."""
    font,gs,cmap,upm,hmtx=_load(font_path); sf=size/upm
    widths=[];ds=[]
    for ch in text:
        gn=cmap.get(ord(ch))
        if gn is None: widths.append(size*0.3); ds.append(None); continue
        pen=SVGPathPen(gs); gs[gn].draw(pen); ds.append(re.sub(r'-?\d+\.\d+', lambda m: str(round(float(m.group()))), pen.getCommands()))
        adv=hmtx[gn][0]*sf; ls=(letterspace_px if letterspace_px is not None else tracking*size)
        widths.append(adv+ls)
    total=sum(widths)
    if anchor=='middle': x-=total/2
    elif anchor=='end': x-=total
    out=[];cx=x;gi=0
    for ch,d,w in zip(text,ds,widths):
        if d:
            path=f'<path transform="translate({cx:.2f},{y:.2f}) scale({sf:.5f},{-sf:.5f})" d="{d}" fill="{fill}"/>'
            if glyph_wrap is not None:
                out.append(f'<g {glyph_wrap(gi)}>{path}</g>'); gi+=1
            else: out.append(path)
        cx+=w
    return ''.join(out),total
