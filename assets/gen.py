"""Genera los SVG del README de perfil de devsaucedo — estilo terminal/HUD rojo.
Uso: python gen.py <carpeta_del_repo>"""
import os, sys, math

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
os.makedirs(f"{OUT}/assets", exist_ok=True)

RED = "#ff2d3d"
RED2 = "#8a0f1a"
RED3 = "#3a0a0f"
BG = "#0a0a0a"
PANEL = "#111111"
LINE = "#2a2a2a"
TXT = "#f2f2f2"
MUTED = "#7a7a7a"
SANS = "'Arial Black', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'DejaVu Sans Mono', monospace"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def write(name, svg):
    with open(f"{OUT}/assets/{name}", "w", encoding="utf-8") as f:
        f.write(svg)


def brackets(x, y, w, h, l=14, c=RED, sw=2):
    """Esquinas tipo HUD."""
    p = [f"M{x} {y+l} V{y} H{x+l}", f"M{x+w-l} {y} H{x+w} V{y+l}",
         f"M{x+w} {y+h-l} V{y+h} H{x+w-l}", f"M{x+l} {y+h} H{x} V{y+h-l}"]
    return "".join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}"/>' for d in p)


SCAN = f'''<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">
<rect width="4" height="2" fill="#ffffff" opacity="0.025"/></pattern>'''


def typed(id_, x, y, text, start, dur, size=14, fill=TXT, cw=None):
    """Texto que se 'escribe' con SMIL (funciona dentro de <img>)."""
    cw = cw or size * 0.6
    w = len(text) * cw + 4
    return (f'<clipPath id="{id_}"><rect x="{x}" y="{y-size}" height="{size*1.5}" width="0">'
            f'<animate attributeName="width" from="0" to="{w:.0f}" begin="{start}s" dur="{dur}s" fill="freeze" '
            f'calcMode="discrete" values="{";".join(f"{i*cw:.0f}" for i in range(len(text)+1))}"/></rect></clipPath>'
            f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" fill="{fill}" clip-path="url(#{id_})">{text}</text>')


# ================= HEADER =================
W, H = 900, 300
lines = [
    ("whoami", "David Saucedo  // saus"),
    ("role", "Software Engineer · AI Engineer"),
    ("stats", "4× hackathon winner · IPN · upiixIA"),
]
term = []
t = 1.2
for i, (cmd, out) in enumerate(lines):
    y = 196 + i * 26
    term.append(f'<text x="44" y="{y}" font-family="{MONO}" font-size="13" fill="{RED}">❯</text>')
    term.append(typed(f"c{i}", 62, y, cmd, t, 0.35, 13, MUTED))
    term.append(typed(f"o{i}", 62 + (len(cmd) + 2) * 7.8, y, esc(out), t + 0.45, 0.9, 13, TXT))
    t += 1.5
cursor_y = 196 + len(lines) * 26
term.append(f'<text x="44" y="{cursor_y}" font-family="{MONO}" font-size="13" fill="{RED}">❯</text>')
term.append(f'<rect x="62" y="{cursor_y-11}" width="8" height="14" fill="{RED}">'
            f'<animate attributeName="opacity" values="1;0" dur="1s" calcMode="discrete" repeatCount="indefinite"/></rect>')

# radar
cx, cy, R = 770, 150, 92
radar = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{RED2}" stroke-width="1"/>' for r in (R, R*0.66, R*0.33)]
radar += [f'<line x1="{cx-R}" y1="{cy}" x2="{cx+R}" y2="{cy}" stroke="{RED3}"/>',
          f'<line x1="{cx}" y1="{cy-R}" x2="{cx}" y2="{cy+R}" stroke="{RED3}"/>']
sweep = (f'<g><path d="M{cx} {cy} L{cx+R} {cy} A{R} {R} 0 0 0 {cx+R*math.cos(math.radians(-50)):.1f} '
         f'{cy+R*math.sin(math.radians(-50)):.1f} Z" fill="url(#sw)"/>'
         f'<line x1="{cx}" y1="{cy}" x2="{cx+R}" y2="{cy}" stroke="{RED}" stroke-width="2"/>'
         f'<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="4s" repeatCount="indefinite"/></g>')
blips = ""
for i, (a, d) in enumerate([(30, .7), (140, .45), (220, .8), (300, .3)]):
    bx, by = cx + R*d*math.cos(math.radians(a)), cy + R*d*math.sin(math.radians(a))
    blips += (f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="4" fill="{RED}">'
              f'<animate attributeName="opacity" values="0;1;0" dur="4s" begin="{a/360*4:.2f}s" repeatCount="indefinite"/></circle>')

header = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>{SCAN}
<linearGradient id="sw" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{RED}" stop-opacity=".45"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></linearGradient>
</defs>
<rect width="{W}" height="{H}" fill="{BG}"/>
<rect x="0" y="0" width="{W}" height="34" fill="{PANEL}"/>
<circle cx="22" cy="17" r="5" fill="{RED}"/><circle cx="40" cy="17" r="5" fill="{RED2}"/><circle cx="58" cy="17" r="5" fill="{RED3}"/>
<text x="{W/2}" y="21" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{MUTED}">saus@devsaucedo: ~</text>
<text x="{W-20}" y="21" text-anchor="end" font-family="{MONO}" font-size="11" fill="{RED}">● REC</text>

<g>
<text x="46" y="122" font-family="{SANS}" font-size="64" font-weight="900" fill="{RED}" opacity=".7" letter-spacing="-1">DAVID SAUCEDO
<animate attributeName="x" values="46;46;49;43;46;46" keyTimes="0;.9;.92;.94;.96;1" dur="5s" repeatCount="indefinite"/></text>
<text x="44" y="120" font-family="{SANS}" font-size="64" font-weight="900" fill="{TXT}" letter-spacing="-1">DAVID SAUCEDO</text>
</g>
<rect x="46" y="138" width="0" height="4" fill="{RED}"><animate attributeName="width" from="0" to="250" dur=".8s" begin=".3s" fill="freeze"/></rect>
<text x="306" y="143" font-family="{MONO}" font-size="11" fill="{MUTED}" letter-spacing="2">IPN · MÉXICO</text>
{"".join(term)}
{"".join(radar)}{sweep}{blips}
<text x="{cx}" y="{cy+R+24}" text-anchor="middle" font-family="{MONO}" font-size="10" fill="{RED}" letter-spacing="2">VISION · JETSON · YOLO</text>
{brackets(10, 44, W-20, H-54)}
<rect width="{W}" height="{H}" fill="url(#scan)"/>
</svg>'''
write("header.svg", header)

# ================= HACKATHONS (leaderboard) =================
hacks = [
    ("IBM Hackathon", "Lumivia", "Ciudades sustentables · YOLOv8 + watsonx en IBM Cloud"),
    ("SEDECO · Chilangatón", "coloníA", "Mapa geoespacial del comercio barrial en CDMX"),
    ("Hackathon ADA", "coloníA", "Rutas y datos de comercio local por colonia"),
    ("Secihti x CIDE", "ColonIA", "Equipo UpixIA · publicado por el IPN y La Jornada"),
]
RH = 64
HH = 70 + len(hacks) * RH + 20
rows = []
for i, (ev, proj, desc) in enumerate(hacks):
    y = 70 + i * RH
    d = 0.3 + i * 0.25
    rows.append(f'''<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="{d}s" dur=".4s" fill="freeze"/>
<rect x="30" y="{y}" width="840" height="{RH-10}" fill="{PANEL}"/>
<rect x="30" y="{y}" width="4" height="{RH-10}" fill="{RED}"/>
<text x="56" y="{y+34}" font-family="{MONO}" font-size="22" font-weight="700" fill="{RED}">#1</text>
<text x="120" y="{y+23}" font-family="{SANS}" font-size="17" font-weight="900" fill="{TXT}">{esc(proj.upper())}</text>
<text x="120" y="{y+42}" font-family="{MONO}" font-size="11.5" fill="{MUTED}">{esc(desc)}</text>
<text x="850" y="{y+23}" text-anchor="end" font-family="{MONO}" font-size="11" fill="{RED}" letter-spacing="1">{esc(ev.upper())}</text>
<rect x="650" y="{y+34}" width="200" height="6" fill="{RED3}"/>
<rect x="650" y="{y+34}" width="0" height="6" fill="{RED}"><animate attributeName="width" from="0" to="200" begin="{d+.2}s" dur=".9s" fill="freeze"/></rect>
</g>''')
hack_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{HH}" viewBox="0 0 900 {HH}">
<defs>{SCAN}</defs>
<rect width="900" height="{HH}" fill="{BG}"/>
<text x="30" y="42" font-family="{MONO}" font-size="12" fill="{RED}" letter-spacing="3">// LEADERBOARD</text>
<text x="870" y="42" text-anchor="end" font-family="{MONO}" font-size="12" fill="{MUTED}" letter-spacing="2">{len(hacks)} × 1.º LUGAR</text>
{"".join(rows)}
{brackets(10, 10, 880, HH-20)}
<rect width="900" height="{HH}" fill="url(#scan)"/>
</svg>'''
write("hackathons.svg", hack_svg)

# ================= STACK (spec sheet en columnas) =================
stack = [
    ("IA / VISIÓN", ["Python", "RAG", "YOLOv8", "IBM watsonx", "Ollama", "Groq", "Gemma", "Jetson Orin"]),
    ("BACKEND", ["Python", "Java", "Spring Boot", "Node.js", "Express", "REST APIs"]),
    ("FRONTEND", ["React", "JavaScript", "HTML / CSS"]),
    ("DATOS", ["PostgreSQL", "SQLite", "Supabase", "Power BI"]),
    ("CLOUD / OPS", ["AWS", "Azure", "Vercel", "IBM Cloud", "Git", "GitHub Actions", "Linux"]),
]
COLW = 168
SH = 70 + max(len(i) for _, i in stack) * 28 + 30
cols = []
for ci, (cat, items) in enumerate(stack):
    x = 30 + ci * COLW
    cols.append(f'<text x="{x}" y="58" font-family="{MONO}" font-size="11" font-weight="700" fill="{RED}" letter-spacing="2">{cat}</text>')
    cols.append(f'<rect x="{x}" y="66" width="{COLW-20}" height="2" fill="{RED2}"/>')
    for ii, it in enumerate(items):
        y = 96 + ii * 28
        d = ci * 0.15 + ii * 0.08
        cols.append(f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="{d:.2f}s" dur=".3s" fill="freeze"/>'
                    f'<rect x="{x}" y="{y-9}" width="6" height="6" fill="{RED}"/>'
                    f'<text x="{x+16}" y="{y-1}" font-family="{MONO}" font-size="13" fill="{TXT}">{esc(it)}</text></g>')
stack_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{SH}" viewBox="0 0 900 {SH}">
<defs>{SCAN}</defs>
<rect width="900" height="{SH}" fill="{BG}"/>
<text x="30" y="34" font-family="{MONO}" font-size="12" fill="{MUTED}" letter-spacing="3">// STACK</text>
{"".join(cols)}
{brackets(10, 10, 880, SH-20)}
<rect width="900" height="{SH}" fill="url(#scan)"/>
</svg>'''
write("stack.svg", stack_svg)

# ================= DIVISOR =================
div = f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="24" viewBox="0 0 900 24">
<rect width="900" height="24" fill="none"/>
<rect x="0" y="11" width="900" height="2" fill="{RED3}"/>
<rect x="0" y="11" width="120" height="2" fill="{RED}">
<animate attributeName="x" from="-120" to="900" dur="3s" repeatCount="indefinite"/></rect>
</svg>'''
write("divider.svg", div)
print("ok")
