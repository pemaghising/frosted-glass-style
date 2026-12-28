# /// script
# requires-python = ">=3.10"
# dependencies = ["resvg-py"]
# ///
"""Frosted glass icons: one solid brand-colour object behind one frosted glass pane. Mac and Windows.
uv run --script icons.py --color "#2563eb" --out <folder> [--size 512] [--svg] [--sheet] [name ...]     no names = all; --list shows the names"""
import argparse, base64, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from palette import shift, readable, rgb

# ---- shapes, 120 x 120 grid. The hex values are the emerald original; build() turns them into the brand colour ----
def rr(x,y,w,h,r): return f'M{x+r},{y} H{x+w-r} A{r},{r} 0 0 1 {x+w},{y+r} V{y+h-r} A{r},{r} 0 0 1 {x+w-r},{y+h} H{x+r} A{r},{r} 0 0 1 {x},{y+h-r} V{y+r} A{r},{r} 0 0 1 {x+r},{y} Z'
line=lambda d,w=4.5,c='#038e43',o=1:f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{o}"/>'
NIB='M-3,-52 Q0,-55 3,-52 L25,-8 Q27,-4 26,0 L18,26 H-18 L-26,0 Q-27,-4 -25,-8 Z'
CYL='M40,20 A32,12 0 0 1 104,20 V74 A32,12 0 0 1 40,74 Z'
SH='M56,8 C68,17 82,21 98,21 V54 C98,79 80,95 56,104 C32,95 14,79 14,54 V21 C30,21 44,17 56,8 Z'
CLOUD='M30,108 A21,21 0 0 1 28,66 A26,26 0 0 1 77,60 A24,24 0 0 1 84,108 Z'
ci=lambda x,y,r:f'M{x-r},{y} A{r},{r} 0 1 1 {x+r},{y} A{r},{r} 0 1 1 {x-r},{y} Z'
STAR='M'+' L'.join(f'{70+q*math.sin(i*math.pi/5):.1f},{52-q*math.cos(i*math.pi/5):.1f}' for i in range(10) for q in [42 if i%2==0 else 21])+' Z'
# name: (emerald object, details on it, glass pane, details on the pane)
I={'design':(f'<g transform="translate(70,46) rotate(225)"><path d="{NIB}"/><path d="{rr(-20,31,40,14,5)}"/></g>',f'<g transform="translate(70,46) rotate(225)">{line("M0,-46 V-6",3.5,"#fff",.9)}<circle cy="0" r="6.5" fill="#fff" opacity=".95"/></g>',rr(10,50,62,60,15),line('M24,92 C32,66 46,102 58,72')+'<circle cx="24" cy="92" r="5" fill="#038e43"/><circle cx="58" cy="72" r="5" fill="#038e43"/>'),
 'app':(f'<path d="{rr(54,8,52,96,13)}"/>',line('M73,19 H87',4,'#fff',.9),rr(10,42,72,62,14),'<circle cx="24" cy="56" r="3.6" fill="#038e43"/><circle cx="35" cy="56" r="3.6" fill="#038e43" opacity=".45"/>'+line('M36,73 L26,82 L36,91 M56,73 L66,82 L56,91')),
 'data':(f'<path d="{CYL}"/>','<ellipse cx="72" cy="20" rx="32" ry="12" fill="#4cc288"/>'+line('M40,42 A32,12 0 0 0 104,42',3.5,'#fff',.75),CLOUD,line('M54,97 V78 M45,86 L54,77 L63,86')),
 'datapipe':(f'<path d="{CYL}"/>','<ellipse cx="72" cy="20" rx="32" ry="12" fill="#4cc288"/>'+line('M40,42 A32,12 0 0 0 104,42',3.5,'#fff',.75),rr(8,52,66,54,14),line('M24,68 H40 Q46,68 46,74 V84 Q46,90 52,90 H58 M24,90 H52',4.5)+'<circle cx="22" cy="68" r="6" fill="#038e43"/><circle cx="22" cy="90" r="6" fill="#038e43"/><circle cx="60" cy="90" r="6" fill="#038e43"/>'),
 'talent':('<circle cx="72" cy="30" r="21"/><path d="M34,98 C34,70 50,58 72,58 C94,58 110,70 110,98 Q110,104 104,104 H40 Q34,104 34,98 Z"/>','',ci(40,76,28),line('M28,77 L37,86 L53,68',5.5)),
 'shortage':('<circle cx="72" cy="30" r="21"/><path d="M34,98 C34,70 50,58 72,58 C94,58 110,70 110,98 Q110,104 104,104 H40 Q34,104 34,98 Z"/>','',ci(40,76,28),line('M31,69 A9,9 0 1 1 44,77 Q40,79 40,83',5.5)+'<circle cx="40" cy="92" r="3.4" fill="#038e43"/>'),
 'method':(f'<path d="{rr(40,14,66,90,13)}"/>',f'<path d="{rr(58,7,30,15,6)}" fill="#4cc288"/>'+line('M80,40 H92 M80,56 H92',4,'#fff',.8),rr(10,42,62,62,15),line('M22,61 L27,66 L35,56 M22,85 L27,90 L35,80',4.5)+line('M44,62 H59 M44,86 H59',4.5,o=.5)),
 'culture':(f'<path d="{STAR}" stroke="url(#g)" stroke-width="9" stroke-linejoin="round"/>','',ci(38,78,27),line('M38,92 V65 M27,75 L38,64 L49,75',5.5)),
 'ai':(f'<path d="{rr(44,16,56,56,13)}"/><path d="M58,16 V6 M72,16 V6 M86,16 V6 M100,30 H110 M100,44 H110 M100,58 H110 M86,72 V82" stroke="#038e43" stroke-width="5" stroke-linecap="round"/>','',rr(10,42,62,62,15),'<path d="M38,52 Q41,71 58,74 Q41,77 38,96 Q35,77 18,74 Q35,71 38,52 Z" fill="#038e43"/><path d="M59,52 Q60,58 66,59 Q60,60 59,66 Q58,60 52,59 Q58,58 59,52 Z" fill="#038e43" opacity=".55"/>'),
 'idea':('<path d="M74,6 A34,34 0 0 1 94,67 C90,71 89,75 89,80 H59 C59,75 58,71 54,67 A34,34 0 0 1 74,6 Z"/><path d="%s"/>'%rr(60,86,28,12,6),line('M78,20 A21,21 0 0 1 94,38',4,'#fff',.7),ci(38,78,27),line('M38,62 V79 L49,86',5)),
 'speed':('<g transform="translate(72,46) rotate(45)"><path d="M0,-50 C17,-36 22,-18 20,4 L17,24 H-17 L-20,4 C-22,-18 -17,-36 0,-50 Z"/><path d="M-19,2 L-36,20 L-34,36 L-15,24 Z M19,2 L36,20 L34,36 L15,24 Z"/></g>','<g transform="translate(72,46) rotate(45)"><circle cy="-15" r="7.5" fill="#fff" opacity=".95"/></g>',rr(10,46,58,58,15),line('M25,63 L37,75 L25,87 M41,63 L53,75 L41,87',5)),
 'ops':('<path d="M46,76 A24,24 0 0 1 45,29 A30,30 0 0 1 100,30 A23,23 0 0 1 96,76 Z"/>','',ci(42,76,28),'<circle cx="42" cy="76" r="10" fill="none" stroke="#038e43" stroke-width="5"/>'+''.join(f'<path d="M42,62 V58" transform="rotate({q} 42 76)" stroke="#038e43" stroke-width="6" stroke-linecap="round"/>' for q in range(0,360,45))),
 'opsgear':('<path d="M46,76 A24,24 0 0 1 45,29 A30,30 0 0 1 100,30 A23,23 0 0 1 96,76 Z"/>','',ci(42,76,28),'<path d="M38.4,63.0 L38.7,56.8 L45.3,56.8 L45.6,63.0 L48.7,64.3 L53.3,60.1 L57.9,64.7 L53.7,69.3 L55.0,72.4 L61.2,72.7 L61.2,79.3 L55.0,79.6 L53.7,82.7 L57.9,87.3 L53.3,91.9 L48.7,87.7 L45.6,89.0 L45.3,95.2 L38.7,95.2 L38.4,89.0 L35.3,87.7 L30.7,91.9 L26.1,87.3 L30.3,82.7 L29.0,79.6 L22.8,79.3 L22.8,72.7 L29.0,72.4 L30.3,69.3 L26.1,64.7 L30.7,60.1 L35.3,64.3 Z M36,76 a6,6 0 1 0 12,0 a6,6 0 1 0 -12,0 Z" fill="#038e43" fill-rule="evenodd" stroke="#038e43" stroke-width="2" stroke-linejoin="round"/>'),
 'feedback':(f'<path d="{rr(40,44,18,56,6)}"/><path d="{rr(65,26,18,74,6)}"/><path d="{rr(90,8,18,92,6)}"/>','','M23,44 H63 A13,13 0 0 1 76,57 V79 A13,13 0 0 1 63,92 H40 L27,105 Q24,107 24,103 V92 H23 A13,13 0 0 1 10,79 V57 A13,13 0 0 1 23,44 Z',line('M26,61 H60 M26,75 H47',6)),
 'team':('<circle cx="42" cy="25" r="16"/><path d="M14,76 C14,56 26,46 42,46 C58,46 70,56 70,76 Q70,81 65,81 H19 Q14,81 14,76 Z"/><circle cx="88" cy="25" r="16"/><path d="M60,76 C60,56 72,46 88,46 C104,46 116,56 116,76 Q116,81 111,81 H65 Q60,81 60,76 Z"/>','',rr(33,46,64,62,17),'<circle cx="65" cy="67" r="9.5" fill="#038e43"/><path d="M46,97 C46,86 54,81 65,81 C76,81 84,86 84,97 Q84,99 82,99 H48 Q46,99 46,97 Z" fill="#038e43"/>'),
 'layers':('<path d="M60,46 L107,70 Q112,73 107,76 L64,98 Q60,100 56,98 L13,76 Q8,73 13,70 Z" transform="translate(0,9)" fill="#026b32"/><path d="M60,46 L107,70 Q112,73 107,76 L64,98 Q60,100 56,98 L13,76 Q8,73 13,70 Z" transform="translate(0,-16)" fill="#12a05a"/>','','M56,11 Q60,9 64,11 L108,34 Q113,37 108,40 L64,63 Q60,65 56,63 L12,40 Q7,37 12,34 Z','<path d="M60,21 Q63,34 80,37 Q63,40 60,53 Q57,40 40,37 Q57,34 60,21 Z" fill="#038e43"/>'),
 'timeline':(f'<path d="{rr(34,16,74,74,14)}"/><path d="{rr(48,6,9,20,4.5)}"/><path d="{rr(85,6,9,20,4.5)}"/>',line('M46,38 H96',4,'#fff',.8),rr(10,54,72,50,15),line('M22,79 H70',4,o=.45)+'<circle cx="25" cy="79" r="6" fill="#038e43"/><circle cx="46" cy="79" r="6" fill="#038e43"/><circle cx="67" cy="79" r="6" fill="#038e43"/>'),
 'copilot':('<path d="M52,10 H96 A14,14 0 0 1 110,24 V60 A14,14 0 0 1 96,74 H94 V86 Q94,91 90,88 L74,74 H52 A14,14 0 0 1 38,60 V24 A14,14 0 0 1 52,10 Z"/>',line('M56,30 H92',4.5,'#fff',.85),rr(10,44,60,60,16),'<path d="M40,54 Q43,71 60,74 Q43,77 40,94 Q37,77 20,74 Q37,71 40,54 Z" fill="#038e43"/>'),
 'quality':(f'<path d="M54,58 L46,106 L72,92 L98,106 L90,58 Z" stroke="url(#g)" stroke-width="5" stroke-linejoin="round"/><path d="{ci(72,40,34)}"/>','<path d="M72,20 L78,33 L92,35 L82,45 L84.500,59 L72,52 L59.500,59 L62,45 L52,35 L66,33 Z" fill="#fff" opacity=".95" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>',rr(8,58,50,50,14),line('M21,84 L30,93 L46,74',6)),
 'flexible':(f'<path d="{rr(42,10,66,66,18)}"/>',line('M58,30 H92 M82,20 L92,30 L82,40',5,'#fff',.95),rr(10,46,62,60,15),line('M57,66 H25 M34,57 L25,66 L34,75',5)+line('M25,88 H57 M48,79 L57,88 L48,97',5,o=.5)),
 'cost':(f'<path d="{ci(70,46,40)}"/>',f'<path d="{ci(70,46,30)}" fill="none" stroke="#fff" stroke-width="3" opacity=".5"/>'+line('M82,34 C79,29 74,28 70,28 C63,28 58,31 58,37 C58,49 83,43 83,55 C83,61 77,64 70,64 C64,64 59,62 57,57 M70,22 V28 M70,64 V70',5,'#fff',.95),rr(10,58,50,50,14),line('M35,70 V95 M24,85 L35,96 L46,85',5.5)),
 'globe':(f'<path d="{ci(70,46,40)}"/>',line('M30,46 H110 M70,6 V86 M70,6 C48,26 48,66 70,86 M70,6 C92,26 92,66 70,86',3.2,'#fff',.6),rr(8,56,52,52,14),'<path d="M34,99 C27,90 21,84 21,76.500 A13,13 0 0 1 47,76.500 C47,84 41,90 34,99 Z M34,71.500 A5,5 0 1 0 34,81.500 A5,5 0 1 0 34,71.500 Z" fill="#038e43" fill-rule="evenodd"/>'),
 'code':(f'<path d="{rr(30,12,80,72,13)}"/>','<circle cx="44" cy="26" r="3.6" fill="#fff"/><circle cx="56" cy="26" r="3.6" fill="#fff" opacity=".6"/>'+line('M30,38 H110',2.5,'#fff',.45),rr(8,46,68,60,15),line('M29,64 L18,76 L29,88 M55,64 L66,76 L55,88',5)+line('M46,62 L38,90',4.5,o=.55)),
 'health':(f'<path d="M58,8 H86 Q91,8 91,13 V29 H107 Q112,29 112,34 V62 Q112,67 107,67 H91 V83 Q91,88 86,88 H58 Q53,88 53,83 V67 H37 Q32,67 32,62 V34 Q32,29 37,29 H53 V13 Q53,8 58,8 Z"/>','',rr(8,52,66,54,15),line('M18,80 H29 L36,66 L46,94 L53,80 H64',5)),
 'bulb':('<path d="M74,6 A34,34 0 0 1 94,67 C90,71 89,75 89,80 H59 C59,75 58,71 54,67 A34,34 0 0 1 74,6 Z"/><path d="%s"/>'%rr(60,86,28,12,6),line('M78,20 A21,21 0 0 1 94,38',4,'#fff',.7),ci(38,78,27),line('M38,92 V65 M27,75 L38,64 L49,75',5.5)),
 'aiidea':('<path d="M74,6 A34,34 0 0 1 94,67 C90,71 89,75 89,80 H59 C59,75 58,71 54,67 A34,34 0 0 1 74,6 Z"/><path d="%s"/>'%rr(60,86,28,12,6),line('M78,20 A21,21 0 0 1 94,38',4,'#fff',.7),ci(38,78,27),'<path d="M38,59 C40,71 45,76 57,78 C45,80 40,85 38,97 C36,85 31,80 19,78 C31,76 36,71 38,59 Z" fill="#038e43"/>'),
 'agile':(''.join(f'<g transform="rotate({q} 68 48)"><path d="M28,48 A40,40 0 0 1 91,15" fill="none" stroke="#038e43" stroke-width="14" stroke-linecap="round"/><path d="M84,-2 L110,19 L80,32 Z" stroke="#038e43" stroke-width="4" stroke-linejoin="round"/></g>' for q in(0,180)),'',rr(8,54,54,52,15),line('M22,81 L32,91 L49,70',6)),
 'remote':(f'<path d="{rr(34,10,76,56,12)}"/><path d="{rr(24,72,96,13,6.5)}"/>',line('M50,28 H82',4.5,'#fff',.85),'M23,44 H63 A13,13 0 0 1 76,57 V79 A13,13 0 0 1 63,92 H40 L27,105 Q24,107 24,103 V92 H23 A13,13 0 0 1 10,79 V57 A13,13 0 0 1 23,44 Z','<circle cx="27" cy="68" r="5" fill="#038e43"/><circle cx="43" cy="68" r="5" fill="#038e43"/><circle cx="59" cy="68" r="5" fill="#038e43"/>'),
 'voice':(f'<path d="{rr(56,6,32,58,16)}"/>'+'<path d="M44,44 A28,28 0 0 0 100,44 M72,72 V92 M56,96 H88" fill="none" stroke="#038e43" stroke-width="7" stroke-linecap="round"/>',line('M66,24 H78 M66,36 H78',4,'#fff',.8),rr(8,52,62,54,15),line('M20,75 V83 M30,67 V91 M40,72 V86 M50,64 V94 M59,75 V83',5)),
 'agent':(f'<path d="{rr(38,22,70,60,17)}"/><path d="M73,22 V10" stroke="#038e43" stroke-width="5.500"/><circle cx="73" cy="9" r="7"/><path d="{rr(110,42,8,22,4)}"/>','<circle cx="62" cy="46" r="6.500" fill="#fff" opacity=".95"/><circle cx="88" cy="46" r="6.500" fill="#fff" opacity=".95"/>',rr(8,58,56,50,15),line('M22,84 L32,94 L50,74',6)),
 'scan':(f'<path d="{ci(72,46,40)}"/>',line('M32,46 H112 M72,6 V86 M72,6 C50,26 50,66 72,86 M72,6 C94,26 94,66 72,86',3.2,'#fff',.6),rr(8,50,58,56,15),'<circle cx="34" cy="75" r="13" fill="none" stroke="#038e43" stroke-width="5.500"/>'+line('M44,85 L54,95',6)),
 'consult':('<path d="M52,8 H98 A14,14 0 0 1 112,22 V54 A14,14 0 0 1 98,68 H96 V80 Q96,85 92,82 L76,68 H52 A14,14 0 0 1 38,54 V22 A14,14 0 0 1 52,8 Z"/>',line('M56,28 H94 M56,44 H80',4.5,'#fff',.85),'M23,46 H63 A13,13 0 0 1 76,59 V81 A13,13 0 0 1 63,94 H40 L27,107 Q24,109 24,105 V94 H23 A13,13 0 0 1 10,81 V59 A13,13 0 0 1 23,46 Z',line('M28,70 L38,80 L57,61',6)),
 'target':(f'<path d="{ci(70,46,40)}"/>',f'<path d="{ci(70,46,26)}" fill="none" stroke="#fff" stroke-width="4" opacity=".7"/><path d="{ci(70,46,10)}" fill="#fff" opacity=".95"/>',rr(8,54,56,52,15),'<circle cx="33" cy="77" r="12" fill="none" stroke="#038e43" stroke-width="5.500"/>'+line('M42,86 L52,96',6)),
 'chart':(f'<path d="{rr(38,46,19,54,6)}"/><path d="{rr(64,26,19,74,6)}"/><path d="{rr(90,6,19,94,6)}"/>','',rr(8,56,54,50,15),line('M21,81 L31,91 L49,71',6)),
 'fund':(f'<path d="{ci(70,46,40)}"/>',f'<path d="{ci(70,46,30)}" fill="none" stroke="#fff" stroke-width="3" opacity=".5"/>'+line('M82,34 C79,29 74,28 70,28 C63,28 58,31 58,37 C58,49 83,43 83,55 C83,61 77,64 70,64 C64,64 59,62 57,57 M70,22 V28 M70,64 V70',5,'#fff',.95),rr(10,58,50,50,14),line('M35,71 V95 M23,83 H47',6)),
 'security':(f'<path d="{SH}"/>',line('M30,34 C40,33 48,30 56,26',4,'#fff',.55),rr(50,54,60,56,18),line('M67,83 L76,92 L94,73',6))}
TONES = ('#1fb068', '#038e43', '#026b32', '#4cc288', '#17a45c', '#12a05a', '#eefaf3', '#e4f6ec', '#9fd8b9', '#0b5a33')
def build(name, brand):
    back, on, pane, mark = I[name]; new = {t: shift(t, brand) for t in TONES}; new['#038e43'] = brand
    ink = readable(brand, new['#eefaf3'])
    def paint(s, main=brand):
        s = s.replace('#038e43', '@main')
        for t, v in new.items(): s = s.replace(t, v)
        return s.replace('@main', main)
    out = f'''<svg xmlns="http://www.w3.org/2000/svg" width="134" height="134" viewBox="-6 -8 134 134"><defs>
<linearGradient id="g" gradientUnits="userSpaceOnUse" x1="30" y1="5" x2="90" y2="110"><stop offset="0" stop-color="#1fb068"/><stop offset=".55" stop-color="#038e43"/><stop offset="1" stop-color="#026b32"/></linearGradient>
<linearGradient id="p" gradientUnits="userSpaceOnUse" x1="10" y1="42" x2="80" y2="112"><stop offset="0" stop-color="#fff" stop-opacity=".82"/><stop offset="1" stop-color="#e4f6ec" stop-opacity=".5"/></linearGradient>
<linearGradient id="r" gradientUnits="userSpaceOnUse" x1="10" y1="42" x2="90" y2="112"><stop offset="0" stop-color="#fff"/><stop offset=".5" stop-color="#fff" stop-opacity=".75"/><stop offset="1" stop-color="#9fd8b9"/></linearGradient>
<filter id="b" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="6"/></filter><filter id="s" x="-40%" y="-40%" width="180%" height="190%"><feDropShadow dx="0" dy="5" stdDeviation="5" flood-color="#0b5a33" flood-opacity=".22"/></filter>
<clipPath id="c"><path d="{pane}"/></clipPath></defs>
<g fill="url(#g)">{back}</g>{on}
<path d="{pane}" fill="#eefaf3" filter="url(#s)"/><g clip-path="url(#c)"><g fill="#17a45c" filter="url(#b)">{back}</g></g>
<path d="{pane}" fill="url(#p)" stroke="url(#r)" stroke-width="2"/>@mark</svg>'''
    out = paint(out).replace('@mark', paint(mark, ink))
    for i in 'gprbsc': out = out.replace(f'id="{i}"', f'id="{name}-{i}"').replace(f'url(#{i})', f'url(#{name}-{i})')   # own ids, so many icons can sit inline on one web page
    return out

def png(svg, size):
    import resvg_py
    d = resvg_py.svg_to_bytes(svg_string=svg, width=size, height=size); return bytes(d)

if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('names', nargs='*'); a.add_argument('--color', default='#038e43'); a.add_argument('--out', default='glass-icons')
    a.add_argument('--size', type=int, default=512); a.add_argument('--svg', action='store_true', help='also write SVG files'); a.add_argument('--sheet', action='store_true', help='also write sheet.png with all icons'); a.add_argument('--list', action='store_true'); a = a.parse_args()
    if a.list: print(' '.join(I)); sys.exit()
    bad = [n for n in a.names if n not in I]
    if bad: sys.exit(f'no such icon: {", ".join(bad)}. Names: {" ".join(I)}')
    brand = '#' + ''.join(f'{round(c * 255):02x}' for c in rgb(a.color)); names = a.names or list(I); os.makedirs(a.out, exist_ok=True)
    for n in names:
        s = build(n, brand); open(os.path.join(a.out, n + '.png'), 'wb').write(png(s, a.size))
        if a.svg: open(os.path.join(a.out, n + '.svg'), 'w', encoding='utf8').write(s)
    if a.sheet:
        cols = min(9, len(names)); rows = -(-len(names) // cols)
        cell = ''.join(f'<image x="{i % cols * 160 + 12}" y="{i // cols * 160 + 12}" width="136" height="136" href="data:image/png;base64,{base64.b64encode(png(build(n, brand), 272)).decode()}"/>' for i, n in enumerate(names))
        s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{cols * 160}" height="{rows * 160}"><rect width="100%" height="100%" fill="#fff"/>{cell}</svg>'
        open(os.path.join(a.out, 'sheet.png'), 'wb').write(png(s, None))
    print(f'{len(names)} icons in {brand} -> {a.out}')
