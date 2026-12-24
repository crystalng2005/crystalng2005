"""Draws the fixed artwork: project cards, article scroll and tech stack. Run by hand after editing."""
from art import DOG, ROOT, SKY, T, both, seal, fret, head, pen, svg, text, width


def frame(c, h):
    """Card border with lattice at the top corners."""
    s = f'<rect x="3" y="3" width="594" height="{h - 6}" rx="4" fill="none" stroke="{c["line"]}" stroke-width="2.500"/>'
    corner = "M12 44V12H44M12 32H32V12M22 32V22H32"
    for t in ("translate(0 0)", "translate(600 0) scale(-1 1)"):
        s += f'<path transform="{t}" d="{corner}" fill="none" stroke="{c["line"]}" stroke-width="2.500"/>'
    return s


def foot(c, name, lines, tags):
    s = text(36, 268, name, 32, c["ink"], "serif")
    for i, l in enumerate(lines):
        s += text(36, 304 + i * 29, l, 22, c["sub"])
    return s + text(36, 316 + len(lines) * 29, tags, 19.5, c["acc"], "600")


def ubiascv(c):
    css = (".sc{animation:sc 7s ease-in-out infinite alternate}@keyframes sc{from{transform:translateX(0)}to{transform:translateX(150px)}}"
           ".sq{stroke-dasharray:90;animation:sq 7s linear infinite alternate}@keyframes sq{0%,15%{stroke-dashoffset:90}55%,100%{stroke-dashoffset:0}}")
    ink, pl = f'fill="none" stroke="{c["ink"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"', f'stroke="{c["pl"]}" stroke-width="6"'
    s = f'<g transform="translate(150 96) scale(.62)">{head(c)}</g>'
    # the CV, held up in front of the shih tzu's chin
    s += f'<g {ink}><path fill="{c["bg"]}" d="M88 146H212V226H88z"/><circle cx="110" cy="168" r="9"/><path {pl} d="M130 164H190M130 176H168M102 196H196M102 210H180"/></g>'
    for x in (96, 204):
        s += f'<ellipse cx="{x}" cy="150" rx="13" ry="10" fill="{c["fur"]}" {pen(c, 2.6)}/>'
    s += f'<g {ink}><path stroke="{c["line"]}" d="M246 128C258 122 270 122 284 127M274 117L285 127L273 135"/>'
    s += f'<g transform="translate(312 44)"><path d="M4 0H206Q212 0 212 6V140Q212 146 206 146H62L36 172V146H6Q0 146 0 140V6Q0 0 6 0z"/><path {pl} d="M22 30H186M22 60H160M22 90H190M22 118H130"/>'
    s += "".join(f'<path class="sq" stroke="{c["acc"]}" style="animation-delay:-{d}s" d="M{x} {y}q6-7 12 0t12 0t12 0t12 0t12 0"/>' for x, y, d in ((84, 41, 0), (32, 71, .4), (112, 101, .8))) + "</g>"
    s += f'<g class="sc"><g transform="translate(352 140)"><circle r="27" fill="{c["bg"]}" fill-opacity=".3" stroke-width="4"/><path stroke-width="8" d="M20 20L42 42"/></g></g></g>'
    return svg(600, 430, "UBiasCV: flags gender bias in AI-generated CV feedback", css, frame(c, 430) + s + foot(c, "UBiasCV", ["Flags gender bias in AI-generated CV feedback.", "I was in charge of the rule-based algorithm.", "Backed by IBM & Lenovo for the RAIC."], "Python, FastAPI, React, TypeScript"))


def heat(v):
    """Pale gold to vermilion."""
    a, b, m = (250, 236, 205), (192, 57, 43), (226, 160, 70)
    p, q, t = (a, m, v * 2) if v < .5 else (m, b, v * 2 - 1)
    return "#" + "".join(f"{round(i + (j - i) * t):02x}" for i, j in zip(p, q))


def dissertation(c):
    css = (".th{stroke-dasharray:14 12;animation:th 1.4s linear infinite}@keyframes th{to{stroke-dashoffset:-26}}"
           ".hot{animation:ho 4s ease-in-out infinite alternate}@keyframes ho{from{opacity:.72}to{opacity:1}}"
           ".sh{animation:sh 5s ease-in-out infinite}@keyframes sh{0%,18%{transform:translateY(0)}40%,100%{transform:translateY(-15px)}}")
    # an old brass lock springing open: the GIL
    s = f'<g transform="translate(94 134)" {pen(c, 3)}><path class="sh" d="M-24-14V-40C-24-66 24-66 24-40V-14" fill="none" stroke="{c["ink"]}" stroke-width="9"/><rect x="-38" y="-14" width="76" height="58" rx="6" fill="{c["gold"]}"/>{text(0, 25, "GIL", 27, c["o"], "serif", True)}</g>'
    # four threads running at once, each into its own band of the heat grid
    n, m, u = 8, 12, 20
    x0, y0 = 316, 46
    for i, col in enumerate((c["red"], c["gold"], c["jade"], c["tan"])):
        y = y0 + (2 * i + 1) * u
        s += f'<path class="th" d="M146 146C196 146 206 {y} 252 {y}H{x0 - 14}" fill="none" stroke="{col}" stroke-width="5"/><path d="M{x0 - 16} {y - 7}L{x0 - 6} {y}L{x0 - 16} {y + 7}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    for r in range(n):
        for k in range(m):
            v = max(0, 1 - (((k - 5.5) / 6.4) ** 2 + ((r - 3.5) / 4.6) ** 2) ** .5)
            s += f'<rect class="hot" style="animation-delay:-{(r // 2) * 1.0:.1f}s" x="{x0 + k * u}" y="{y0 + r * u}" width="{u - 1.5}" height="{u - 1.5}" fill="{heat(v)}"/>'
    for i in range(5):
        s += f'<path d="M{x0 - 3} {y0 + i * 2 * u - .7}H{x0 + m * u + 1}" stroke="{c["ink"]}" stroke-width="{3 if i in (0, 4) else 2}"/>'
    s += f'<path d="M{x0 - 2} {y0}V{y0 + n * u}M{x0 + m * u} {y0}V{y0 + n * u}" stroke="{c["ink"]}" stroke-width="3"/>'
    return svg(600, 430, "Bypassing the GIL: my third year dissertation on parallel Python", css, frame(c, 430) + s + foot(c, "Bypassing the GIL", ["My dissertation: making Python threads truly run", "in parallel for scientific computing, tested on", "a 2D heat equation solver."], "Python 3.14, NumPy, MPI, Slurm"))


def waves(x0, x1, y, r, c, fill, cls):
    """A row of layered sea-wave scales, as on palace robes."""
    s = ""
    for i in range(int((x1 - x0) / (2 * r)) + 3):
        x = x0 + (i - 1) * 2 * r
        s += f'<path d="M{x - r} {y}A{r} {r} 0 0 1 {x + r} {y}V{y + 90}H{x - r}z" fill="{fill}" {pen(c, 2.6)}/><path d="M{x - r * .66:.1f} {y}A{r * .66:.1f} {r * .66:.1f} 0 0 1 {x + r * .66:.1f} {y}M{x - r * .32:.1f} {y}A{r * .32:.1f} {r * .32:.1f} 0 0 1 {x + r * .32:.1f} {y}" fill="none" stroke="#fffaf0" stroke-width="2.600"/>'
    return f'<g class="{cls}">{s}</g>'


def vessel(c, part, phone=False):
    """Former internship: an autonomous vessel under way, beneath the same sky as the banner. Drawn by live.py."""
    sky, low, hill, orb, _ = SKY[part]
    css = (".w1{animation:w1 7s linear infinite}@keyframes w1{to{transform:translateX(-56px)}}.w2{animation:w2 10s linear infinite}@keyframes w2{to{transform:translateX(56px)}}"
           ".bob{transform-origin:900px 170px;animation:bo 3.4s ease-in-out infinite alternate}@keyframes bo{from{transform:translateY(4px) rotate(-1.6deg)}to{transform:translateY(-4px) rotate(1.6deg)}}"
           ".ping{animation:pi 3s ease-out infinite}@keyframes pi{0%{opacity:0}25%{opacity:1}100%{opacity:0}}")
    dark = part == "night"
    s = '<defs><clipPath id="sea"><rect x="640" y="6" width="554" height="248" rx="3"/></clipPath></defs><g clip-path="url(#sea)">'
    s += f'<rect x="640" y="0" width="560" height="260" fill="{sky}"/><rect x="640" y="120" width="560" height="140" fill="{low}"/><circle cx="1096" cy="{70 if part in ("day", "night") else 126}" r="30" fill="{orb}"/><path d="M640 190C700 140 750 150 800 176C880 134 960 146 1020 172C1080 146 1140 146 1200 168V260H640z" fill="{hill}"/>'
    if dark:
        s += '<g fill="#f7ecc6">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in ((676, 40, 2), (720, 88, 1.6), (770, 30, 2.4), (960, 34, 2), (1010, 84, 1.6), (1040, 28, 2.2), (1160, 44, 1.8), (1170, 108, 2.2))) + "</g>"
    s += waves(640, 1200, 196, 28, c, "#2f7466", "w2")
    s += f'<g class="bob" {pen(c)}><path fill="{c["red"]}" d="M742 158H1064C1056 184 1040 204 1018 216H792C768 204 752 184 742 158z"/><path d="M750 174H1058" stroke="{c["gold"]}" stroke-width="5"/>'
    s += f'<path fill="{c["fur"]}" d="M800 158V122H930V158zM822 122V94H904V122z"/><path fill="{c["o"]}" stroke="none" d="M832 102H894V112H832z"/><path d="M814 140h.1M838 140h.1M862 140h.1M886 140h.1M910 140h.1" stroke="{c["jade"]}" stroke-width="11"/>'
    s += f'<path fill="{c["gold"]}" d="M950 158V134H990V158zM994 158V134H1034V158z"/><path d="M864 94V56M852 70H876" stroke="{c["o"] if not dark else "#cfc4ba"}" stroke-width="4"/><circle cx="864" cy="52" r="7" fill="{c["gold"]}"/></g>'
    for i, r in enumerate((26, 44, 62)):
        for m in (-1, 1):
            s += f'<path class="ping" style="animation-delay:{i * .35 - 3:.2f}s" d="M{864 + m * r * .82:.1f} {52 - r * .57:.1f}A{r} {r} 0 0 {1 if m > 0 else 0} {864 + m * r * .82:.1f} {52 + r * .57:.1f}" fill="none" stroke="{c["acc"]}" stroke-width="4" stroke-linecap="round"/>'
    s += waves(640, 1200, 236, 28, c, c["jade"], "w1") + "</g>"
    title = "Former Intern at WMG: developed an autonomous vessel simulation in C++ and Unreal Engine to test marine regulatory compliance"
    corner = f'<path d="M12 44V12H44M12 32H32V12M22 32V22H32" fill="none" stroke="{c["line"]}" stroke-width="2.500"/>'
    if phone:
        s = f'<g transform="translate(-683.200 -3) scale(1.072)">{s}</g><path d="M3 270H597" stroke="{c["line"]}" stroke-width="2.500"/><rect x="3" y="3" width="594" height="494" rx="4" fill="none" stroke="{c["line"]}" stroke-width="2.500"/>'
        s += text(32, 326, "Autonomous vessel simulation", 33.5, c["ink"], "serif") + text(32, 366, "Former Intern, WMG", 27, c["ink"], "600")
        s += text(32, 404, "Built to test whether vessels comply with", 27, c["sub"]) + text(32, 438, "marine regulations.", 27, c["sub"]) + text(32, 476, "C++, Unreal Engine", 24, c["acc"], "600")
        return svg(600, 500, title, css, s)
    s += f'<path d="M640 4V256" stroke="{c["line"]}" stroke-width="2.500"/><rect x="3" y="3" width="1194" height="254" rx="4" fill="none" stroke="{c["line"]}" stroke-width="2.500"/>' + corner
    s += text(52, 92, "Autonomous vessel simulation", 34, c["ink"], "serif") + text(52, 128, "Former Intern, WMG", 23, c["ink"], "600")
    s += text(52, 162, "Built to test whether vessels comply with", 23, c["sub"]) + text(52, 192, "marine regulations.", 23, c["sub"]) + text(52, 228, "C++, Unreal Engine", 20, c["acc"], "600")
    return svg(1200, 260, title, css, s)


def scroll(c, phone=False):
    """A handscroll linking to the TopUniversities story."""
    W, H = (600, 244) if phone else (1200, 160)
    css = ".go{animation:go 1.6s ease-in-out infinite alternate}@keyframes go{to{transform:translateX(9px)}}"
    s = f'<rect x="40" y="18" width="{W - 80}" height="{H - 36}" fill="{"#fbf3e2" if c["bg"] == "#ffffff" else "#211b18"}" stroke="{c["line"]}" stroke-width="2.500"/><path d="M62 30H{W - 62}M62 {H - 30}H{W - 62}" stroke="{c["line"]}" stroke-width="2"/>'
    for x in (30, W - 30):
        s += f'<rect x="{x - 15}" y="10" width="30" height="{H - 20}" rx="5" fill="{c["red"]}" {pen(c)}/><rect x="{x - 9}" y="1" width="18" height="10" rx="3" fill="{c["gold"]}" {pen(c, 2.6)}/><rect x="{x - 9}" y="{H - 11}" width="18" height="10" rx="3" fill="{c["gold"]}" {pen(c, 2.6)}/>'
    if phone:
        s += text(70, 84, "UBiasCV on TopUniversities", 31, c["ink"], "serif") + text(70, 128, "Read the story of building a tool", 27, c["sub"]) + text(70, 162, "to catch gender bias in AI", 27, c["sub"]) + text(70, 194, "career advice", 27, c["sub"])
        at = "translate(-606 90)"
    else:
        s += text(86, 70, "UBiasCV on TopUniversities", 34, c["ink"], "serif") + text(86, 108, "Read the story of building a tool to catch gender bias in AI career advice", 25, c["sub"])
        at = "translate(0 0)"
    s += f'<g transform="{at}"><g class="go"><path d="M1056 80H1108M1090 62L1109 80L1090 98" fill="none" stroke="{c["acc"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g></g>'
    return svg(W, H, "Read the UBiasCV story on TopUniversities", css, s)


def tech(c, phone=False):
    """Palace name tablets hanging from a beam; two beams on phones."""
    names = ["Python", "Java", "C++", "Haskell", "Git", "Linux", "LaTeX", "Parallelism"]
    css = ".sway{animation:sw 4s ease-in-out infinite alternate}@keyframes sw{from{transform:rotate(-2.2deg)}to{transform:rotate(2.2deg)}}"
    W, rows, size = (600, (names[:4], names[4:]), 30) if phone else (1200, (names,), 25)
    s = ""
    for j, row in enumerate(rows):
        s += f'<g transform="translate(0 {j * 160})"><rect x="6" y="6" width="{W - 12}" height="30" rx="4" fill="{c["jade"]}" {pen(c)}/>' + fret(24, 13, W // 24 - 2, 4, c["gold"], 2.5)
        w = [width(n, size, "600") + (32 if phone else 38) for n in row]
        gap, x = (W - 12 - sum(w)) / (len(w) + 1), 6
        for i, (n, v) in enumerate(zip(row, w)):
            x += gap
            s += f'<g transform="translate({x + v / 2:.1f} 36)"><g class="sway" style="animation-delay:-{(i + 4 * j) * .9:.1f}s"><path d="M{-v / 2 + 16:.1f} 0V24M{v / 2 - 16:.1f} 0V24" stroke="{c["line"]}" stroke-width="3"/><rect x="{-v / 2:.1f}" y="24" width="{v:.1f}" height="54" rx="5" fill="{c["red"]}" {pen(c)}/><rect x="{-v / 2 + 5:.1f}" y="29" width="{v - 10:.1f}" height="44" rx="2" fill="none" stroke="{c["gold"]}" stroke-width="2"/>{text(0, 60, n, size, "#fff6e4", "600", True)}<path d="M0 78V90M-5 90V108M0 90V113M5 90V108" stroke="{c["line"]}" stroke-width="3" stroke-linecap="round"/></g></g>'
            x += v
        s += "</g>"
    return svg(W, 156 + 160 * (len(rows) - 1), "Tech stack: " + ", ".join(names), css, s)


ICONS = {
    "projects": '<path d="M-15-12H13V12H-15zM-15-12C-22-12-22-4-15-4M13 12C20 12 20 4 13 4M-8-4H6M-8 3H2"/>',
    "experience": '<path d="M0-16V14M-9-7H9M-17 2C-16 12-8 16 0 16C8 16 16 12 17 2"/><circle cy="-18" r="3.500"/>',
    "tech": '<path d="M-13-16H13V6H-13zM-7-16V-21M7-16V-21M0 6V17M-5 6V13M5 6V13M-6-5H6"/>',
    "community": '<path d="M-20-4C-14-5-10-9-8-14H8C10-9 14-5 20-4zM-13-4V14M13-4V14M-18 14H18M-4 14V3H4V14"/>',
    "activity": '<path d="M0-3C-4-18 4-18 0-3C10-15 16-9 0-3C15-3 13 5 0-3C8 9 0 13 0-3C0 13-8 9 0-3C-13 5-15-3 0-3C-16-9-10-15 0-3M0 9V19"/>',
}


def heading(key, title, place):
    """Section heading between gold rules that end in cloud curls."""
    def make(c, phone=False):
        if phone:
            w, p = width(title, 50, "serif"), width(place, 27, "600") / 2 + 22
            s = f'<g transform="translate({300 - w / 2 - 14:.1f} 42) scale(1.2)" fill="none" stroke="{c["acc"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{ICONS[key]}</g>'
            s += text(300 - w / 2 + 26, 60, title, 50, c["ink"], "serif") + text(300, 104, place, 27, c["acc"], "600", True)
            return svg(600, 124, title, "", s + f'<path d="M20 95H{300 - p:.1f}M{300 + p:.1f} 95H580" stroke="{c["line"]}" stroke-width="3" stroke-linecap="round"/>')
        w = width(title, 42, "serif")
        s = f'<g transform="translate({600 - w / 2 - 18:.1f} 40)" fill="none" stroke="{c["acc"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{ICONS[key]}</g>'
        s += text(600 - w / 2 + 22, 54, title, 42, c["ink"], "serif") + text(600, 86, place, 21, c["acc"], "600", True)
        e = w / 2 + 62
        rule = f'<path d="M-590 40H{-e - 30:.1f}C{-e - 6:.1f} 40 {-e:.1f} 20 {-e - 16:.1f} 18C{-e - 30:.1f} 17 {-e - 30:.1f} 34 {-e - 18:.1f} 32M{-e - 60:.1f} 40C{-e - 46:.1f} 40 {-e - 40:.1f} 56 {-e - 52:.1f} 57C{-e - 62:.1f} 58 {-e - 62:.1f} 47 {-e - 54:.1f} 48" fill="none" stroke="{c["line"]}" stroke-width="3" stroke-linecap="round"/>'
        return svg(1200, 100, title, "", s + f'<g transform="translate(600 0)">{both(rule)}</g>')
    return make


def decrees(c, phone=False):
    """Community roles as three hanging royal decrees."""
    roles = [("Secretary", ["and Gender Inclusivity", "Officer"], "UWCS"), ("Ambassador", ["Department of", "Computer Science"], "DCS"), ("Scholar Ambassador", ["at the University", "of Warwick"], "Warwick")]
    css = ".tas{animation:ts 3.8s ease-in-out infinite alternate}@keyframes ts{from{transform:rotate(-5deg)}to{transform:rotate(5deg)}}"
    dark, s = c["bg"] != "#ffffff", ""
    paper = "#211b18" if dark else "#fbf3e2"
    names = "Secretary and Gender Inclusivity Officer of UWCS; Department of Computer Science Ambassador; University of Warwick Scholar Ambassador"
    if phone:
        for i, (title, lines, where) in enumerate(roles):
            s += f'<g transform="translate(0 {i * 206})"><rect x="26" y="20" width="548" height="164" fill="{paper}" stroke="{c["line"]}" stroke-width="2.500"/><rect x="38" y="38" width="524" height="128" fill="none" stroke="{c["line"]}" stroke-width="2"/>'
            for y in (8, 176):
                s += f'<rect x="14" y="{y}" width="572" height="20" rx="4" fill="{c["red"]}" {pen(c)}/><rect x="4" y="{y + 3}" width="12" height="14" rx="3" fill="{c["gold"]}" {pen(c, 2.6)}/><rect x="584" y="{y + 3}" width="12" height="14" rx="3" fill="{c["gold"]}" {pen(c, 2.6)}/>'
            s += text(56, 82, title, 38, c["ink"], "serif") + text(56, 118, " ".join(lines), 25.5, c["sub"]) + text(56, 152, where, 26, c["acc"], "600") + seal(488, 70, 60, c) + "</g>"
        return svg(600, 612, names, "", s)
    for i, (title, lines, where) in enumerate(roles):
        x = 24 + i * 392
        s += f'<g transform="translate({x} 0)"><path d="M184 8L70 40M184 8L298 40" stroke="{c["line"]}" stroke-width="3"/><circle cx="184" cy="8" r="5" fill="{c["gold"]}" {pen(c, 2.5)}/>'
        s += f'<rect x="18" y="46" width="332" height="262" fill="{paper}" stroke="{c["line"]}" stroke-width="2.500"/><rect x="30" y="64" width="308" height="226" fill="none" stroke="{c["line"]}" stroke-width="2"/>'
        for y in (36, 298):
            s += f'<rect x="8" y="{y}" width="352" height="20" rx="4" fill="{c["red"]}" {pen(c)}/><rect x="-2" y="{y + 3}" width="12" height="14" rx="3" fill="{c["gold"]}" {pen(c, 2.6)}/><rect x="358" y="{y + 3}" width="12" height="14" rx="3" fill="{c["gold"]}" {pen(c, 2.6)}/>'
        s += text(184, 116, title, 31 if len(title) < 12 else 26, c["ink"], "serif", True)
        for j, l in enumerate(lines):
            s += text(184, 152 + j * 30, l, 23.5, c["sub"], "400", True)
        s += text(52, 262, where, 24, c["acc"], "600") + seal(266, 220, 56, c)
        for t in (4, 364):
            s += f'<g transform="translate({t} 314)"><path class="tas" d="M0 0V14M-4 14V34M0 14V38M4 14V34" stroke="{c["line"]}" stroke-width="3" stroke-linecap="round"/></g>'
        s += "</g>"
    return svg(1200, 360, names, css, s)


def plaque(label, phone=False, gold=False):
    """A button: lacquer with a contrasting rim and notched corners. Gold and wider for the palace."""
    c, W, H, size = (DOG, 300, 110, 48) if phone else (DOG, 330, 84, 31)
    W = W + (160 if phone else 90) if gold else W
    face, rim, ink = (c["gold"], c["red"], c["o"]) if gold else (c["red"], c["gold"], "#fff6e4")
    edge = lambda m, r: f"M{m + r} {m}H{W - m - r}A{r} {r} 0 0 0 {W - m} {m + r}V{H - m - r}A{r} {r} 0 0 0 {W - m - r} {H - m}H{m + r}A{r} {r} 0 0 0 {m} {H - m - r}V{m + r}A{r} {r} 0 0 0 {m + r} {m}z"
    return svg(W, H, label, "", f'<path d="{edge(4, 14)}" fill="{face}" {pen(c)}/><path d="{edge(11, 14)}" fill="none" stroke="{rim}" stroke-width="2.500"/>' + text(W / 2, H / 2 + size * .34, label, size, ink, "serif", True))


HEADINGS = [("projects", "Projects", "The Study"), ("experience", "Experience", "The Harbour"), ("tech", "Tech Stack", "The Workshop"), ("community", "Community", "The Great Hall"), ("activity", "GitHub Activity", "The Garden")]


if __name__ == "__main__":
    wide = [("scroll", scroll), ("tech", tech), ("decrees", decrees), *((f"head-{k}", heading(k, t, p)) for k, t, p in HEADINGS)]
    for theme, colours in T.items():
        art = {"card-ubiascv": ubiascv(colours), "card-dissertation": dissertation(colours)}
        for name, make in wide:
            art[name], art[f"{name}-phone"] = make(colours), make(colours, True)
        for name, drawing in art.items():
            (ROOT / f"assets/{name}-{theme}.svg").write_text(drawing, encoding="utf-8")
    for label in ("LinkedIn", "Email", "Projects"):
        for size, phone in (("", False), ("-phone", True)):
            (ROOT / f"assets/button-{label.lower()}{size}.svg").write_text(plaque(label, phone), encoding="utf-8")
    for size, phone in (("", False), ("-phone", True)):
        (ROOT / f"assets/button-palace{size}.svg").write_text(plaque("Enter the palace", phone, True), encoding="utf-8")
