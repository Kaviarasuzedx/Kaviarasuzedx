"""Generates the animated black & gold SVG assets for the profile README.
Pure SVG + CSS animation: works on GitHub (no JavaScript). Run: python build_design.py
"""
import html, math, pathlib, textwrap

OUT = pathlib.Path(__file__).resolve().parent / "assets"
OUT.mkdir(exist_ok=True)

INK = "#0a0907"; INK2 = "#16120b"; LINE = "#3a2f1b"; LINE2 = "#2a2216"
GOLD = "#e5c477"; GOLD2 = "#d4af66"; DEEP = "#b48b42"
CREAM = "#f5ecdb"; MUTE = "#b9ad97"; SOFT = "#d9cfba"

def esc(s): return html.escape(s, quote=False)
def q(s): return html.escape(s, quote=True)

BASE_CSS = f"""
.serif{{font-family:Georgia,'Times New Roman',serif}}
.sans{{font-family:'Segoe UI',-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif}}
.mono{{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}}
.fb{{transform-box:fill-box;transform-origin:center}}
.fl{{transform-box:fill-box;transform-origin:left center}}
@keyframes rise{{from{{opacity:0;transform:translateY(12px)}}to{{opacity:1;transform:none}}}}
@keyframes drawline{{from{{stroke-dasharray:100;stroke-dashoffset:100}}to{{stroke-dasharray:100;stroke-dashoffset:0}}}}
@keyframes blink{{0%,49%{{opacity:1}}50%,100%{{opacity:0}}}}
@keyframes ping{{0%{{opacity:.8;transform:scale(1)}}100%{{opacity:0;transform:scale(2.8)}}}}
"""

def svg(w, h, body, defs="", css="", title="", reduced=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{q(title)}"><title>{esc(title)}</title><defs>{defs}</defs>'
            f'<style>{BASE_CSS}{css}@media (prefers-reduced-motion: reduce){{*{{animation:none!important}}{reduced}}}</style>{body}</svg>')

def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")
    print("wrote", name, len(content), "bytes")

def card_defs(id="cg"):
    return (f'<linearGradient id="{id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1b160d"/>'
            f'<stop offset="1" stop-color="{INK}"/></linearGradient>'
            f'<linearGradient id="gold" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{DEEP}"/>'
            f'<stop offset="1" stop-color="{GOLD}"/></linearGradient>')

# ---------------------------------------------------------------- HERO
def hero():
    W, H = 900, 340
    css = f"""
    .rise{{animation:rise 1s cubic-bezier(.2,.7,.2,1) both}}
    .role{{opacity:0;animation:role 12s infinite}}
    @keyframes role{{0%{{opacity:0;transform:translateY(10px)}}4%{{opacity:1;transform:none}}22%{{opacity:1;transform:none}}26%{{opacity:0;transform:translateY(-10px)}}100%{{opacity:0}}}}
    .shine{{animation:shine 6s ease-in-out 1.8s infinite}}
    @keyframes shine{{0%{{transform:translateX(0)}}45%,100%{{transform:translateX(640px)}}}}
    .pulse{{opacity:0;fill:none;stroke:#fff1c4;stroke-width:2;stroke-linecap:round;stroke-dasharray:14 86;animation:pulse 3.6s linear infinite}}
    @keyframes pulse{{0%{{stroke-dashoffset:14;opacity:0}}1%{{opacity:1}}19%{{stroke-dashoffset:-86;opacity:1}}20%,100%{{opacity:0}}}}
    .flash{{opacity:0;fill:none;stroke:{GOLD};stroke-width:1.5;animation:flash 3.6s ease-out infinite}}
    @keyframes flash{{0%{{opacity:0;transform:scale(1)}}1%{{opacity:.95}}20%{{opacity:0;transform:scale(2.8)}}100%{{opacity:0}}}}
    .spin{{animation:spin 70s linear infinite}}
    @keyframes spin{{to{{transform:rotate(360deg)}}}}
    .dot{{animation:ping 2.4s ease-out infinite}}
    .chip{{opacity:0;animation:rise .8s ease-out both}}
    .draw{{animation:drawline 1.8s ease-out .2s both}}
    .spark{{opacity:0;animation:spark 7s ease-in-out 2s infinite}}
    @keyframes spark{{0%{{opacity:0;transform:translateX(0)}}6%{{opacity:1}}60%{{opacity:1;transform:translateX(804px)}}66%,100%{{opacity:0;transform:translateX(804px)}}}}
    """
    reduced = ".role{opacity:0}.role.r0{opacity:1}.chip{opacity:1}.pulse,.flash,.spark{opacity:0}"
    defs = (f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1c170e"/><stop offset="1" stop-color="{INK}"/></linearGradient>'
            f'<radialGradient id="halo" cx="845" cy="170" r="260" gradientUnits="userSpaceOnUse"><stop stop-color="{DEEP}" stop-opacity=".34"/><stop offset="1" stop-color="{DEEP}" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="foil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7e3ab"/><stop offset=".55" stop-color="{GOLD}"/><stop offset="1" stop-color="{DEEP}"/></linearGradient>'
            f'<linearGradient id="hl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".85"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
            f'<linearGradient id="ln" gradientUnits="userSpaceOnUse" x1="48" y1="0" x2="852" y2="0"><stop offset="0" stop-color="{GOLD}"/><stop offset=".6" stop-color="{DEEP}" stop-opacity=".5"/><stop offset="1" stop-color="{DEEP}" stop-opacity="0"/></linearGradient>'
            f'<pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="{DEEP}" fill-opacity=".16"/></pattern>'
            f'<clipPath id="nm"><text x="46" y="160" class="serif" font-size="72" font-weight="700" letter-spacing="-1">Kaviarasu K</text></clipPath>')
    b = [f'<rect width="{W}" height="{H}" rx="16" fill="url(#bg)"/><rect width="{W}" height="{H}" rx="16" fill="url(#dots)"/>'
         f'<rect width="{W}" height="{H}" rx="16" fill="url(#halo)"/>'
         f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="none" stroke="{LINE}"/>']
    # status pill
    b.append(f'<g class="rise" style="animation-delay:.1s"><rect x="48" y="40" width="372" height="30" rx="15" fill="none" stroke="{LINE}"/>'
             f'<circle cx="66" cy="55" r="3.5" fill="{GOLD}"/><circle cx="66" cy="55" r="3.5" fill="none" stroke="{GOLD}" class="fb dot"/>'
             f'<text x="82" y="59.5" class="sans" font-size="13" fill="{MUTE}">Based in Puducherry, India. Open to global remote work.</text></g>')
    # name
    b.append(f'<text x="46" y="160" class="serif rise" style="animation-delay:.3s" font-size="72" font-weight="700" letter-spacing="-1" fill="url(#foil)">Kaviarasu K</text>')
    b.append(f'<g clip-path="url(#nm)"><polygon class="shine" points="-70,70 -10,70 -50,175 -110,175" fill="url(#hl)"/></g>')
    # roles
    roles = ["AI Trainer", "LLM Evaluator", "Full-Stack AI Engineer", "Video Editor & AI Creative Specialist"]
    b.append(f'<rect x="48" y="187" width="3" height="28" rx="1.5" fill="{GOLD}" class="rise" style="animation-delay:.9s"/>')
    for i, r in enumerate(roles):
        b.append(f'<text x="64" y="209" class="sans role r{i}" style="animation-delay:{1.2+3*i}s" font-size="23" fill="{CREAM}" font-weight="300" letter-spacing=".3">{esc(r)}</text>')
    # focus chips
    chips = ["LLM evaluation", "Computer vision", "Full-stack AI", "Video and motion"]
    x = 48
    for i, c in enumerate(chips):
        w = int(len(c) * 6.5 + 24)
        b.append(f'<g class="chip" style="animation-delay:{1.1+i*.18}s"><rect x="{x}" y="244" width="{w}" height="28" rx="14" fill="none" stroke="{LINE}"/>'
                 f'<text x="{x+w/2}" y="262.5" text-anchor="middle" class="sans" font-size="12.5" fill="{GOLD2}">{c}</text></g>')
        x += w + 10
    # neural net
    layers = [(600, [126, 180, 234]), (680, [88, 134, 180, 226, 272]), (765, [111, 157, 203, 249]), (845, [180])]
    P = lambda l, n: (layers[l][0], layers[l][1][n])
    b.append(f'<circle cx="845" cy="180" r="112" fill="none" stroke="{GOLD}" stroke-opacity=".18" stroke-dasharray="2 7" class="fb spin"/>')
    b.append(f'<circle cx="845" cy="180" r="70" fill="none" stroke="{GOLD}" stroke-opacity=".12"/>')
    for l in range(3):
        for y1 in layers[l][1]:
            for y2 in layers[l + 1][1]:
                b.append(f'<line x1="{layers[l][0]}" y1="{y1}" x2="{layers[l+1][0]}" y2="{y2}" stroke="{GOLD}" stroke-opacity=".17" stroke-width=".8"/>')
    def seg(a, c, delay):
        (x1, y1), (x2, y2) = a, c
        return f'<line class="pulse" pathLength="100" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" style="animation-delay:{delay:.2f}s"/>'
    for off, path in ((0, [(0, 0), (1, 1), (2, 1), (3, 0)]), (1.8, [(0, 2), (1, 3), (2, 2), (3, 0)])):
        for k in range(3):
            b.append(seg(P(*path[k]), P(*path[k + 1]), off + .72 * k + 2.0))
    for off in (2.0 + 2.16, 2.0 + 3.96):
        b.append(f'<circle class="flash fb" cx="845" cy="180" r="14" style="animation-delay:{off:.2f}s"/>')
    for l in range(3):
        for y in layers[l][1]:
            b.append(f'<circle cx="{layers[l][0]}" cy="{y}" r="4.6" fill="{INK}" stroke="{GOLD2}" stroke-width="1.3"/>')
    b.append(f'<circle cx="845" cy="180" r="15" fill="{GOLD}"/><path d="M838 180l5 5 10-11" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>')
    # line
    b.append(f'<line class="draw" pathLength="100" x1="48" y1="304" x2="852" y2="304" stroke="url(#ln)" stroke-width="1.5"/>')
    b.append(f'<circle class="spark" cx="48" cy="304" r="3" fill="#fff1c4"/>')
    return svg(W, H, "".join(b), defs, css, "Kaviarasu K. AI Trainer, LLM Evaluator, Full-Stack AI Engineer, Video Editor and AI Creative Specialist", reduced)

# ---------------------------------------------------------------- SECTION BANNERS
def banner(i, title):
    W, H = 900, 72
    d = i * 0.6
    css = f"""
    .bar{{animation:grow .8s ease-out both}}
    @keyframes grow{{from{{transform:scaleY(0)}}to{{transform:scaleY(1)}}}}
    .t{{animation:rise .9s ease-out both}}
    .draw{{animation:drawline 1.4s ease-out .2s both}}
    .sp{{opacity:0;animation:sp 6s ease-in-out {1.5+d:.1f}s infinite}}
    @keyframes sp{{0%{{opacity:0;transform:translateX(0)}}6%{{opacity:1}}58%{{opacity:1;transform:translateX(828px)}}64%,100%{{opacity:0;transform:translateX(828px)}}}}
    """
    defs = (f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1a150c"/><stop offset="1" stop-color="{INK}"/></linearGradient>'
            f'<linearGradient id="ln" gradientUnits="userSpaceOnUse" x1="46" y1="0" x2="874" y2="0"><stop offset="0" stop-color="{GOLD}"/><stop offset=".5" stop-color="{DEEP}" stop-opacity=".5"/><stop offset="1" stop-color="{DEEP}" stop-opacity="0"/></linearGradient>')
    b = (f'<rect width="{W}" height="{H}" rx="12" fill="url(#bg)"/><rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="none" stroke="{LINE2}"/>'
         f'<rect class="bar fb" x="24" y="16" width="4" height="30" rx="2" fill="{GOLD}"/>'
         f'<text class="t serif" x="46" y="42" font-size="28" fill="{CREAM}" font-weight="700" letter-spacing=".2">{esc(title)}</text>'
         f'<line class="draw" pathLength="100" x1="46" y1="58" x2="874" y2="58" stroke="url(#ln)" stroke-width="1.2"/>'
         f'<g class="sp"><circle cx="46" cy="58" r="8" fill="{GOLD}" fill-opacity=".22"/><circle cx="46" cy="58" r="2.6" fill="#fff1c4"/></g>')
    return svg(W, H, b, defs, css, title, ".sp{opacity:0}")

SECTIONS = ["About me", "Areas of expertise", "Selected projects", "Technology stack",
            "Education and certifications", "Currently exploring", "GitHub activity", "Let's collaborate"]

# ---------------------------------------------------------------- MODULE CARDS
def module_shell(title_lines, sub, icon, css, label):
    W, H = 440, 200
    t = "".join(f'<text x="24" y="{78+i*27}" class="serif" font-size="23" font-weight="700" fill="{CREAM}">{esc(l)}</text>' for i, l in enumerate(title_lines))
    y_sub = 78 + len(title_lines) * 27 + 8
    b = (f'<rect width="{W}" height="{H}" rx="14" fill="url(#cg)"/><rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="{LINE}"/>'
         f'<rect x="24" y="30" width="28" height="3" rx="1.5" fill="{GOLD}"/>'
         f'{t}<text x="24" y="{y_sub+4}" class="sans" font-size="13" fill="{GOLD2}">{esc(sub)}</text>'
         f'<g transform="translate(252 30)">{icon}</g>')
    return svg(W, H, b, card_defs(), css, label)

def mod1():
    rows = [6, 52, 98]; widths = [62, 118, 88]; letters = "ABC"
    ic = ""
    for i, (y, w) in enumerate(zip(rows, widths)):
        ic += (f'<rect x="0" y="{y}" width="160" height="36" rx="9" fill="#120f09" stroke="{LINE2}"/>'
               f'<circle cx="19" cy="{y+18}" r="9" fill="none" stroke="{LINE}"/><text x="19" y="{y+22}" text-anchor="middle" class="sans" font-size="11" fill="{MUTE}">{letters[i]}</text>'
               f'<rect x="36" y="{y+14}" width="{w*0.62:.0f}" height="8" rx="4" fill="url(#gold)" fill-opacity=".55"/>'
               f'<g class="hl" style="animation-delay:{i*2}s"><rect x="0" y="{y}" width="160" height="36" rx="9" fill="{GOLD}" fill-opacity=".08" stroke="{GOLD}"/>'
               f'<path d="M128 {y+18}l6 6 11-13" fill="none" stroke="{GOLD}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></g>')
    css = ".hl{opacity:0;animation:hl 6s ease-in-out infinite}@keyframes hl{0%{opacity:0}6%{opacity:1}30%{opacity:1}38%{opacity:0}100%{opacity:0}}"
    return module_shell(["AI Training", "& Evaluation"], "RLHF, SFT and RAG", ic, css, "AI Training and Evaluation")

def mod2():
    ic = (f'<g class="sway"><rect x="18" y="28" width="124" height="104" rx="6" fill="{GOLD}" fill-opacity=".04" stroke="{GOLD}" stroke-opacity=".55"/>'
          f'<circle cx="80" cy="68" r="17" fill="#6f5a33"/><path d="M42 128C42 96 118 96 118 128Z" fill="#6f5a33"/>'
          f'<rect class="scan" x="19" y="28" width="122" height="3" fill="{GOLD}"/>'
          f'<path d="M18 40V28h12M130 28h12v12M142 120v12h-12M30 132H18v-12" fill="none" stroke="{GOLD}" stroke-width="2.6" stroke-linecap="round"/>'
          f'<rect x="18" y="8" width="82" height="18" rx="4" fill="{GOLD}"/><text x="25" y="21" class="sans" font-size="10.5" font-weight="700" fill="{INK}">person 0.97</text></g>')
    css = (".sway{animation:sway 4s ease-in-out infinite alternate}@keyframes sway{from{transform:translateX(-5px)}to{transform:translateX(5px)}}"
           ".scan{animation:scan 2.8s ease-in-out infinite alternate}@keyframes scan{from{transform:translateY(0);opacity:.9}to{transform:translateY(98px);opacity:.9}}")
    return module_shell(["Computer Vision", "& Data"], "Annotation, tracking and QA", ic, css, "Computer Vision and Data")

def mod3():
    ln = [(16, 70), (30, 96), (30, 58), (16, 84)]
    ic = (f'<rect x="0" y="6" width="160" height="128" rx="10" fill="#0f0d09" stroke="{LINE}"/>'
          f'<circle cx="14" cy="20" r="3" fill="{GOLD}"/><circle cx="26" cy="20" r="3" fill="{DEEP}"/><circle cx="38" cy="20" r="3" fill="{LINE}"/>')
    for i, (x, w) in enumerate(ln):
        y = 44 + i * 20
        ic += f'<rect class="ln fl" style="animation-delay:{i*.7}s" x="{x}" y="{y}" width="{w}" height="8" rx="4" fill="{GOLD if i%2==0 else SOFT}" fill-opacity="{.9 if i%2==0 else .45}"/>'
    ic += f'<rect x="106" y="102" width="7" height="14" rx="1.5" fill="{GOLD}" style="animation:blink 1s steps(1) infinite"/>'
    css = ".ln{animation:type 7s ease-out infinite}@keyframes type{0%{transform:scaleX(0)}10%{transform:scaleX(1)}88%{transform:scaleX(1);opacity:1}96%,100%{transform:scaleX(1);opacity:0}}"
    return module_shell(["Full-Stack", "Engineering"], "FastAPI, React and Docker", ic, css, "Full-Stack Engineering")

def mod4():
    ic = (f'<rect x="0" y="6" width="160" height="128" rx="10" fill="#0f0d09" stroke="{LINE}"/>')
    clips = [(10, 28, 62, GOLD, .85), (78, 28, 44, DEEP, .75), (28, 56, 52, GOLD, .5), (86, 56, 62, SOFT, .35)]
    for x, y, w, c, o in clips:
        ic += f'<rect x="{x}" y="{y}" width="{w}" height="22" rx="5" fill="{c}" fill-opacity="{o}"/>'
    hs = [6, 14, 9, 20, 12, 8, 18, 22, 11, 16, 7, 19, 13, 9, 21, 15, 10, 17, 8, 14, 20, 11, 7, 16, 12, 18, 9, 13]
    for i, h in enumerate(hs):
        ic += f'<rect x="{10+i*5}" y="{108-h/2:.1f}" width="3" height="{h}" rx="1.5" fill="{GOLD2}" fill-opacity=".6"/>'
    ic += (f'<g class="ph"><line x1="0" y1="18" x2="0" y2="126" stroke="#fff1c4" stroke-width="1.6"/><path d="M-5 14h10l-5 8z" fill="#fff1c4"/></g>')
    css = ".ph{animation:ph 6s linear infinite}@keyframes ph{from{transform:translateX(10px)}to{transform:translateX(150px)}}"
    return module_shell(["Creative &", "Multimodal"], "Editing, motion and AI video", ic, css, "Creative and Multimodal production")

# ---------------------------------------------------------------- PROJECT CARDS
def project(n, title, desc, tags, icon, css, alt):
    W, H = 900, 204
    lines = textwrap.wrap(desc, 92)
    d = "".join(f'<text x="180" y="{86+i*19}" class="sans" font-size="13.5" fill="{SOFT}">{esc(l)}</text>' for i, l in enumerate(lines))
    chips = ""; x = 180
    for t in tags:
        w = int(len(t) * 7.2 + 24)
        chips += (f'<rect x="{x}" y="160" width="{w}" height="24" rx="12" fill="none" stroke="{LINE}"/>'
                  f'<text x="{x+w/2}" y="176" text-anchor="middle" class="sans" font-size="12" fill="{GOLD2}">{esc(t)}</text>')
        x += w + 8
    b = (f'<rect width="{W}" height="{H}" rx="14" fill="url(#cg)"/><rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="{LINE}"/>'
         f'<rect x="28" y="28" width="124" height="148" rx="10" fill="#0e0c08" stroke="{LINE2}"/>'
         f'<g transform="translate(30 30)">{icon}</g>'
         f'<text x="180" y="58" class="serif" font-size="22" font-weight="700" fill="{CREAM}">{esc(title)}</text>{d}{chips}')
    return svg(W, H, b, card_defs(), css, alt)

def p1():
    ic = ""
    for r in range(6):
        for c in range(5):
            ic += f'<circle cx="{22+c*20}" cy="{22+r*20}" r="3.2" fill="{GOLD}" fill-opacity=".5"/>'
    for i, (x, y) in enumerate([(12, 12), (74, 32), (32, 72), (74, 92)]):
        ic += (f'<g class="bx" style="animation-delay:{i*.8}s"><rect x="{x}" y="{y}" width="36" height="36" rx="3" fill="none" stroke="{GOLD}" stroke-width="1.6"/>'
               f'<path d="M{x} {y+8}V{y}h8" fill="none" stroke="{GOLD}" stroke-width="2.6"/></g>')
    css = ".bx{opacity:0;animation:bx 3.6s ease-in-out infinite}@keyframes bx{0%{opacity:0}12%{opacity:1}55%{opacity:1}72%,100%{opacity:0}}"
    return ic, css

def p2():
    ic = ""
    for r in range(6):
        for c in range(6):
            o = .18 + .72 * ((c + (5 - r)) / 10) * (0.75 + 0.25 * math.sin(r * 2.1 + c * 1.3))
            ic += f'<rect class="cl" x="{4+c*19}" y="{14+r*19}" width="16" height="16" rx="3" fill="{GOLD}" style="--o:{o:.2f};opacity:{o:.2f};animation-delay:{((r*7+c*3)%11)*.3:.1f}s"/>'
    css = ".cl{animation:cl 3.4s ease-in-out infinite}@keyframes cl{0%,100%{opacity:var(--o)}50%{opacity:calc(var(--o)*.4)}}"
    return ic, css

def p3():
    ic = f'<text x="10" y="28" class="mono" font-size="22" fill="{GOLD}">{{</text><text x="10" y="138" class="mono" font-size="22" fill="{GOLD}">}}</text>'
    for i, (kw, vw) in enumerate([(30, 46), (38, 34), (26, 50), (34, 40)]):
        y = 42 + i * 22
        ic += (f'<g class="kv fl" style="animation-delay:{i*.6}s"><rect x="22" y="{y}" width="{kw}" height="7" rx="3.5" fill="{SOFT}" fill-opacity=".5"/>'
               f'<rect x="{22+kw+8}" y="{y}" width="{vw}" height="7" rx="3.5" fill="{GOLD}" fill-opacity=".85"/></g>')
    css = ".kv{animation:kv 6s ease-out infinite}@keyframes kv{0%{opacity:0;transform:translateX(-10px)}10%{opacity:1;transform:none}85%{opacity:1}95%,100%{opacity:0}}"
    return ic, css

def p4():
    ic = (f'<rect x="8" y="22" width="104" height="66" rx="9" fill="none" stroke="{GOLD2}" stroke-opacity=".7" stroke-width="1.6"/>'
          f'<circle class="ring fb" cx="60" cy="55" r="16" fill="none" stroke="{GOLD}" stroke-width="1.5"/>'
          f'<path d="M54 44l17 11-17 11z" fill="{GOLD}"/>'
          f'<rect x="8" y="108" width="104" height="6" rx="3" fill="{LINE}"/>'
          f'<rect class="prog fl" x="8" y="108" width="104" height="6" rx="3" fill="url(#gold)"/>'
          f'<circle class="head" cx="8" cy="111" r="5" fill="#fff1c4"/>')
    css = (".ring{animation:ping 2.2s ease-out infinite}.prog{animation:prog 6s linear infinite}@keyframes prog{from{transform:scaleX(0)}to{transform:scaleX(1)}}"
           ".head{animation:head 6s linear infinite}@keyframes head{from{transform:translateX(0)}to{transform:translateX(104px)}}")
    return ic, css

PROJECTS = [
    ("AI Crowd Estimation & CV Annotation Pipeline",
     "Annotated and quality-checked high-density image and video datasets for crowd counting using YOLO11 and CSRNet. Audited occlusion, low-light and camera-angle edge cases, and built a FastAPI dashboard with live inference, density maps and human-in-the-loop verification.",
     ["Python", "YOLO11", "CSRNet", "Roboflow", "FastAPI"], p1),
    ("Soil Health Monitoring & RAG Agronomic Assistant",
     "Built a RAG conversational assistant for agricultural diagnostics, with prompt tuning, context-chunk optimization and response grading. Processed NDVI satellite imagery through Google Earth Engine and automated PDF reporting in a React and FastAPI application.",
     ["Python", "React", "FastAPI", "RAG", "Google Earth Engine"], p2),
    ("NLP Product Attribute Extraction Engine",
     "Developed a pipeline that converts unstructured product titles and descriptions into standardized JSON attribute-value schemas, with validation and consistency checks for brand, material, dimensions and category.",
     ["Python", "NLP", "Pandas", "FastAPI"], p3),
    ("Multimodal Video, Motion & UI/UX Production",
     "Produced AI demo reels and product videos using frame-accurate editing, keyframe animation, motion callouts and audio cleanup. Created Figma wireframes and visual diagrams to communicate complex AI architectures.",
     ["Premiere Pro", "After Effects", "Figma"], p4),
]

# ---------------------------------------------------------------- TOOLS TICKER
def ticker():
    rows = [("AI video generation", ["Kling AI", "Runway", "Seedance", "Google Flow", "Higgsfield", "Adobe Firefly"]),
            ("Image generation", ["Adobe Firefly", "ChatGPT Images", "Nano Banana"]),
            ("AI audio", ["ElevenLabs", "Adobe Podcast"]),
            ("AI post-production", ["Autodesk Flow Studio"]),
            ("Annotation and vision", ["CVAT", "Label Studio", "Labelbox", "Roboflow", "Encord", "OpenCV"]),
            ("Workflows and automation", ["FFmpeg", "Hugging Face", "ComfyUI", "Python"])]
    speeds = [34, 26, 22, 24, 36, 30]
    X0, ZW = 230, 650
    RH = 46; H = 20 + RH * len(rows)
    css = ""; body = ""
    defs = (f'<linearGradient id="fadeL"><stop offset="0" stop-color="#0d0b08"/><stop offset="1" stop-color="#0d0b08" stop-opacity="0"/></linearGradient>'
            f'<linearGradient id="fadeR"><stop offset="0" stop-color="#0d0b08" stop-opacity="0"/><stop offset="1" stop-color="#0d0b08"/></linearGradient>'
            f'<clipPath id="zone"><rect x="{X0}" y="0" width="{ZW}" height="{H}"/></clipPath>')
    body += f'<rect width="900" height="{H}" rx="14" fill="#0d0b08"/><rect x=".5" y=".5" width="899" height="{H-1}" rx="14" fill="none" stroke="{LINE}"/>'
    body += f'<line x1="{X0-12}" y1="16" x2="{X0-12}" y2="{H-16}" stroke="{LINE}"/>'
    marq = ""
    for i, (label, items) in enumerate(rows):
        y = 14 + i * RH
        body += f'<text x="24" y="{y+21}" class="sans" font-size="12.5" font-weight="600" fill="{GOLD2}">{esc(label)}</text>'
        widths = [int(len(t) * 7.6 + 32) for t in items]
        W = sum(w + 30 for w in widths)
        n = math.ceil(ZW / W) + 1
        g = ""; x = X0
        for _ in range(n):
            for t, w in zip(items, widths):
                g += (f'<rect x="{x}" y="{y}" width="{w}" height="32" rx="16" fill="{INK2}" stroke="{LINE}"/>'
                      f'<text x="{x+w/2}" y="{y+21}" text-anchor="middle" class="sans" font-size="13.5" fill="{CREAM}">{esc(t)}</text>'
                      f'<path d="M{x+w+15} {y+10}l5 6-5 6-5-6z" fill="{GOLD}" fill-opacity=".7"/>')
                x += w + 30
        direction = "reverse" if i % 2 else "normal"
        css += f".m{i}{{animation:mq{i} {W/speeds[i]:.1f}s linear infinite {direction}}}@keyframes mq{i}{{from{{transform:translateX(0)}}to{{transform:translateX(-{W}px)}}}}"
        marq += f'<g class="m{i}">{g}</g>'
    body += f'<g clip-path="url(#zone)">{marq}</g>'
    body += f'<rect x="{X0}" y="0" width="70" height="{H}" fill="url(#fadeL)"/><rect x="{X0+ZW-70}" y="0" width="70" height="{H}" fill="url(#fadeR)"/>'
    return svg(900, H, body, defs, css, "AI and creative tools in six scrolling rows: video, image, audio, post-production, annotation and workflow tools")

# ---------------------------------------------------------------- EDUCATION
def education():
    W, H = 900, 306
    css = (".arc{animation:arc 2s ease-out .4s both}@keyframes arc{from{stroke-dashoffset:var(--c)}to{stroke-dashoffset:var(--o)}}"
           ".chk{stroke-dasharray:30;animation:chk .7s ease-out both}@keyframes chk{from{stroke-dashoffset:30}to{stroke-dashoffset:0}}")
    items = [(0, "B.Tech", "Computer Science & Engineering", "Manakula Vinayagar Institute of Technology", "2023–2026", .815, "8.15", "CGPA / 10"),
             (456, "Diploma", "Computer Science & Engineering", "Sri Manakula Vinayagar Polytechnic College", "2020–2023", .88, "88%", "score")]
    b = ""
    for x, deg, sub, inst, yrs, frac, big, small in items:
        C = 2 * math.pi * 38
        b += (f'<g transform="translate({x} 0)"><rect x="0" y="0" width="444" height="190" rx="14" fill="url(#cg)"/><rect x=".5" y=".5" width="443" height="189" rx="14" fill="none" stroke="{LINE}"/>'
              f'<text x="24" y="52" class="serif" font-size="26" font-weight="700" fill="{CREAM}">{deg}</text>'
              f'<text x="24" y="80" class="sans" font-size="13.5" fill="{SOFT}">{esc(sub)}</text>'
              f'<text x="24" y="102" class="sans" font-size="12.5" fill="{MUTE}">{esc(inst)}</text>'
              f'<rect x="24" y="130" width="94" height="26" rx="13" fill="none" stroke="{LINE}"/><text x="71" y="147.5" text-anchor="middle" class="sans" font-size="12.5" fill="{GOLD2}">{yrs}</text>'
              f'<circle cx="366" cy="82" r="38" fill="none" stroke="{LINE}" stroke-width="6"/>'
              f'<circle class="arc fb" cx="366" cy="82" r="38" fill="none" stroke="{GOLD}" stroke-width="6" stroke-linecap="round" stroke-dasharray="{C:.1f}" style="--c:{C:.1f};--o:{C*(1-frac):.1f};stroke-dashoffset:{C*(1-frac):.1f};transform:rotate(-90deg)"/>'
              f'<text x="366" y="88" text-anchor="middle" class="serif" font-size="22" font-weight="700" fill="{GOLD}">{big}</text>'
              f'<text x="366" y="146" text-anchor="middle" class="sans" font-size="12" fill="{MUTE}">{small}</text></g>')
    certs = [("IBM SkillsBuild", ["Data Science: Python", "and ML workflows"]),
             ("MongoDB", ["Schema design, CRUD and", "aggregation pipelines"]),
             ("VEI Technology", ["UI/UX design", "and prototyping"])]
    for i, (n, ls) in enumerate(certs):
        x = 0 + i * 304; y = 210
        b += (f'<g transform="translate({x} {y})"><rect x="0" y="0" width="292" height="84" rx="14" fill="url(#cg)"/><rect x=".5" y=".5" width="291" height="83" rx="14" fill="none" stroke="{LINE}"/>'
              f'<circle cx="34" cy="42" r="16" fill="none" stroke="{GOLD}" stroke-opacity=".5"/>'
              f'<path class="chk" style="animation-delay:{.8+i*.35}s" d="M26 42l6 6 11-13" fill="none" stroke="{GOLD}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
              f'<text x="62" y="32" class="sans" font-size="14.5" font-weight="700" fill="{CREAM}">{esc(n)}</text>'
              f'<text x="62" y="52" class="sans" font-size="12.5" fill="{MUTE}">{esc(ls[0])}</text><text x="62" y="68" class="sans" font-size="12.5" fill="{MUTE}">{esc(ls[1])}</text></g>')
    # cards need offset: first at x=0 (width 420 -> but grid 2x; place 2nd at 456 shifts)  -> normalise
    return svg(W, H, b, card_defs(), css,
               "Education: B.Tech Computer Science 2023 to 2026 CGPA 8.15 out of 10; Diploma Computer Science 2020 to 2023, 88 percent. Certifications: IBM SkillsBuild, MongoDB, VEI Technology")

# ---------------------------------------------------------------- EXPLORING
def exploring():
    W, H = 900, 140
    cols = [("AI", ["Advanced AI agents", "LLMs and RAG"]), ("Infrastructure", ["AWS and GCP", "Docker, DevOps, CI/CD"]), ("Engineering", ["System design", "Scalable architectures"])]
    css = ".live{animation:ping 2.6s ease-out infinite}.fl2{animation:fl2 5s ease-in-out infinite alternate}@keyframes fl2{from{transform:translateY(0)}to{transform:translateY(-5px)}}"
    b = ""
    for i, (t, ls) in enumerate(cols):
        x = i * 304
        b += (f'<g class="fl2" style="animation-delay:{i*.8}s"><rect x="{x}" y="6" width="292" height="122" rx="14" fill="url(#cg)"/><rect x="{x+.5}" y="6.5" width="291" height="121" rx="14" fill="none" stroke="{LINE}"/>'
              f'<text x="{x+24}" y="46" class="serif" font-size="21" font-weight="700" fill="{CREAM}">{t}</text>'
              f'<circle cx="{x+264}" cy="40" r="4" fill="{GOLD}"/><circle class="live fb" style="animation-delay:{i*.7}s" cx="{x+264}" cy="40" r="4" fill="none" stroke="{GOLD}"/>'
              f'<rect x="{x+24}" y="60" width="28" height="2.5" rx="1.2" fill="{GOLD}"/>'
              f'<text x="{x+24}" y="86" class="sans" font-size="14" fill="{SOFT}">{esc(ls[0])}</text><text x="{x+24}" y="108" class="sans" font-size="14" fill="{SOFT}">{esc(ls[1])}</text></g>')
    return svg(W, H, b, card_defs(), css, "Currently exploring: advanced AI agents, LLMs and RAG; AWS, GCP, Docker, DevOps and CI/CD; system design and scalable architectures", ".fl2{transform:none}")

# ---------------------------------------------------------------- FOOTER
def footer():
    W, H = 900, 210
    lines = ["Building intelligent systems.", "Evaluating AI.", "Creating visual experiences."]
    css = "".join(f".f{i}{{fill:{CREAM};fill-opacity:.32;animation:f 9s ease-in-out infinite;animation-delay:{i*3}s}}" for i in range(3))
    css += f"@keyframes f{{0%{{fill:{CREAM};fill-opacity:.32}}6%,30%{{fill:{GOLD};fill-opacity:1}}38%,100%{{fill:{CREAM};fill-opacity:.32}}}}"
    css += ".mk{opacity:0;animation:mk 9s ease-in-out infinite}@keyframes mk{0%{opacity:0;transform:translateX(-8px)}6%,30%{opacity:1;transform:none}38%,100%{opacity:0}}"
    defs = (f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1c170e"/><stop offset="1" stop-color="{INK}"/></linearGradient>'
            f'<radialGradient id="halo" cx="450" cy="105" r="320" gradientUnits="userSpaceOnUse"><stop stop-color="{DEEP}" stop-opacity=".25"/><stop offset="1" stop-color="{DEEP}" stop-opacity="0"/></radialGradient>')
    b = (f'<rect width="{W}" height="{H}" rx="16" fill="url(#bg)"/><rect width="{W}" height="{H}" rx="16" fill="url(#halo)"/><rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="none" stroke="{LINE}"/>')
    for i, l in enumerate(lines):
        y = 66 + i * 44
        b += (f'<path class="mk" style="animation-delay:{i*3}s" d="M250 {y-14}l9 8-9 8" fill="none" stroke="{GOLD}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
              f'<text class="serif f{i}" x="276" y="{y}" font-size="32" font-style="italic" font-weight="700">{esc(l)}</text>')
    return svg(W, H, b, defs, css, "Building intelligent systems. Evaluating AI. Creating visual experiences.", ".mk{opacity:0}.f0,.f1,.f2{fill-opacity:1}")

if __name__ == "__main__":
    write("hero.svg", hero())
    for i, t in enumerate(SECTIONS, 1):
        write(f"section-{i}.svg", banner(i, t))
    for i, fn in enumerate([mod1, mod2, mod3, mod4], 1):
        write(f"module-{i}.svg", fn())
    for i, (t, d, tags, fn) in enumerate(PROJECTS, 1):
        ic, css = fn()
        write(f"project-{i}.svg", project(i, t, d, tags, ic, css, f"{t}. {d}"))
    write("tools-ticker.svg", ticker())
    write("education.svg", education())
    write("exploring.svg", exploring())
    write("footer.svg", footer())
