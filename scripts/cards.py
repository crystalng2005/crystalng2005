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
    return s + text(36, 374, tags, 19.5, c["acc"], "600")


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
    return svg(600, 400, "UBiasCV: flags gender bias in AI-generated CV feedback", css, frame(c, 400) + s + foot(c, "UBiasCV", ["Flags gender bias in AI-generated CV feedback.", "Backed by IBM & Lenovo for the RAIC."], "Python, FastAPI, React, TypeScript"))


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
    return svg(600, 400, "Bypassing the GIL: my third year dissertation on parallel Python", css, frame(c, 400) + s + foot(c, "Bypassing the GIL", ["My dissertation: making Python threads truly run", "in parallel for scientific computing."], "Python 3.14, NumPy, MPI, Slurm"))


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
        for name, make in (("card-ubiascv", ubiascv), ("card-dissertation", dissertation), ("scroll", scroll), ("tech", tech)):
            (ROOT / f"assets/{name}-{theme}.svg").write_text(make(colours), encoding="utf-8")
