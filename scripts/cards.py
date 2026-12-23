"""Draws the fixed artwork: project cards, article scroll and tech stack. Run by hand after editing."""
from art import ROOT, T, both, fret, head, pen, svg, text, width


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


def vessel(c):
    """Former internship: an autonomous vessel under way."""
    css = (".w1{animation:w1 7s linear infinite}@keyframes w1{to{transform:translateX(-56px)}}.w2{animation:w2 10s linear infinite}@keyframes w2{to{transform:translateX(56px)}}"
           ".bob{transform-origin:900px 170px;animation:bo 3.4s ease-in-out infinite alternate}@keyframes bo{from{transform:translateY(4px) rotate(-1.6deg)}to{transform:translateY(-4px) rotate(1.6deg)}}"
           ".ping{animation:pi 3s ease-out infinite}@keyframes pi{0%{opacity:0}25%{opacity:1}100%{opacity:0}}")
    dark = c["bg"] != "#ffffff"
    s = '<defs><clipPath id="sea"><rect x="640" y="6" width="554" height="248" rx="3"/></clipPath></defs><g clip-path="url(#sea)">'
    s += f'<rect x="640" y="0" width="560" height="260" fill="{"#1d2a4a" if dark else "#e4f0ee"}"/><circle cx="1096" cy="70" r="30" fill="{"#f7ecc6" if dark else "#f3c45a"}"/>'
    s += waves(640, 1200, 196, 28, c, "#2f7466", "w2")
    s += f'<g class="bob" {pen(c)}><path fill="{c["red"]}" d="M742 158H1064C1056 184 1040 204 1018 216H792C768 204 752 184 742 158z"/><path d="M750 174H1058" stroke="{c["gold"]}" stroke-width="5"/>'
    s += f'<path fill="{c["fur"]}" d="M800 158V122H930V158zM822 122V94H904V122z"/><path fill="{c["o"]}" stroke="none" d="M832 102H894V112H832z"/><path d="M814 140h.1M838 140h.1M862 140h.1M886 140h.1M910 140h.1" stroke="{c["jade"]}" stroke-width="11"/>'
    s += f'<path fill="{c["gold"]}" d="M950 158V134H990V158zM994 158V134H1034V158z"/><path d="M864 94V56M852 70H876" stroke="{c["o"] if not dark else "#cfc4ba"}" stroke-width="4"/><circle cx="864" cy="52" r="7" fill="{c["gold"]}"/></g>'
    for i, r in enumerate((26, 44, 62)):
        for m in (-1, 1):
            s += f'<path class="ping" style="animation-delay:{i * .35 - 3:.2f}s" d="M{864 + m * r * .82:.1f} {52 - r * .57:.1f}A{r} {r} 0 0 {1 if m > 0 else 0} {864 + m * r * .82:.1f} {52 + r * .57:.1f}" fill="none" stroke="{c["acc"]}" stroke-width="4" stroke-linecap="round"/>'
    s += waves(640, 1200, 236, 28, c, c["jade"], "w1") + f'</g><path d="M640 4V256" stroke="{c["line"]}" stroke-width="2.500"/>'
    s += f'<rect x="3" y="3" width="1194" height="254" rx="4" fill="none" stroke="{c["line"]}" stroke-width="2.500"/><path d="M12 44V12H44M12 32H32V12M22 32V22H32" fill="none" stroke="{c["line"]}" stroke-width="2.500"/>'
    s += text(52, 92, "Autonomous vessel simulation", 34, c["ink"], "serif") + text(52, 128, "Former Intern, WMG", 23, c["ink"], "600")
    s += text(52, 162, "Built to test whether vessels comply with", 23, c["sub"]) + text(52, 192, "marine regulations.", 23, c["sub"]) + text(52, 228, "C++, Unreal Engine", 20, c["acc"], "600")
    return svg(1200, 260, "Former Intern at WMG: developed an autonomous vessel simulation in C++ and Unreal Engine to test marine regulatory compliance", css, s)


def scroll(c):
    """A handscroll linking to the TopUniversities story."""
    css = ".go{animation:go 1.6s ease-in-out infinite alternate}@keyframes go{to{transform:translateX(9px)}}"
    s = f'<rect x="40" y="18" width="1120" height="124" fill="{"#fbf3e2" if c["bg"] == "#ffffff" else "#211b18"}" stroke="{c["line"]}" stroke-width="2.500"/><path d="M62 30H1138M62 130H1138" stroke="{c["line"]}" stroke-width="2"/>'
    for x in (30, 1170):
        s += f'<rect x="{x - 15}" y="10" width="30" height="140" rx="5" fill="{c["red"]}" {pen(c)}/><rect x="{x - 9}" y="1" width="18" height="10" rx="3" fill="{c["gold"]}" {pen(c, 2.6)}/><rect x="{x - 9}" y="149" width="18" height="10" rx="3" fill="{c["gold"]}" {pen(c, 2.6)}/>'
    s += text(86, 70, "UBiasCV on TopUniversities", 34, c["ink"], "serif") + text(86, 108, "Read the story of building a tool to catch gender bias in AI career advice", 25, c["sub"])
    s += f'<g class="go"><path d="M1056 80H1108M1090 62L1109 80L1090 98" fill="none" stroke="{c["acc"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g>'
    return svg(1200, 160, "Read the UBiasCV story on TopUniversities", css, s)


def tech(c):
    """Palace name tablets hanging from a beam."""
    names = ["Python", "Java", "C++", "Haskell", "Git", "Linux", "LaTeX", "Parallelism"]
    css = ".sway{animation:sw 4s ease-in-out infinite alternate}@keyframes sw{from{transform:rotate(-2.2deg)}to{transform:rotate(2.2deg)}}"
    s = f'<rect x="6" y="6" width="1188" height="30" rx="4" fill="{c["jade"]}" {pen(c)}/>' + fret(24, 13, 48, 4, c["gold"], 2.5)
    w = [width(n, 25, "600") + 38 for n in names]
    gap, x = (1188 - sum(w)) / (len(w) + 1), 6
    for i, (n, v) in enumerate(zip(names, w)):
        x += gap
        s += f'<g transform="translate({x + v / 2:.1f} 36)"><g class="sway" style="animation-delay:-{i * .9:.1f}s"><path d="M{-v / 2 + 16:.1f} 0V24M{v / 2 - 16:.1f} 0V24" stroke="{c["line"]}" stroke-width="3"/><rect x="{-v / 2:.1f}" y="24" width="{v:.1f}" height="54" rx="5" fill="{c["red"]}" {pen(c)}/><rect x="{-v / 2 + 5:.1f}" y="29" width="{v - 10:.1f}" height="44" rx="2" fill="none" stroke="{c["gold"]}" stroke-width="2"/>{text(0, 60, n, 25, "#fff6e4", "600", True)}<path d="M0 78V90M-5 90V108M0 90V113M5 90V108" stroke="{c["line"]}" stroke-width="3" stroke-linecap="round"/></g></g>'
        x += v
    return svg(1200, 156, "Tech stack: " + ", ".join(names), css, s)


if __name__ == "__main__":
    for theme, colours in T.items():
        for name, make in (("card-ubiascv", ubiascv), ("card-dissertation", dissertation), ("card-wmg", vessel), ("scroll", scroll), ("tech", tech)):
            (ROOT / f"assets/{name}-{theme}.svg").write_text(make(colours), encoding="utf-8")
