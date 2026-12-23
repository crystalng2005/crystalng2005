"""Shared drawing helpers: palette, lettering and the shih tzu.

Standard library only. Lettering uses outlines from Young Serif and Bricolage
Grotesque (see FONT-LICENSE.txt), so it looks the same on every device.
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONT = json.loads((ROOT / "scripts/glyphs.json").read_text(encoding="utf-8"))

DOG = dict(o="#2a1d1a", fur="#fffdf8", shade="#e9dccb", tan="#d09a5b", tand="#a56f38",
           red="#c0392b", gold="#e2ad3b", jade="#4f9d86")
T = {
    "light": dict(DOG, bg="#ffffff", ink="#2a1d1a", sub="#6a5a54", ring="#cdbfb4", acc="#b3301f", line="#c8922a", pl="#d9cdc2"),
    "dark": dict(DOG, bg="#0d1117", ink="#f6efe6", sub="#b5aaa1", ring="#51494a", acc="#f0705c", line="#dba945", pl="#574d4c"),
}
SKY = {  # sky, lower sky, far hills, sun or moon, cloud
    "dawn": ("#f7d9c4", "#fbead9", "#dfae9f", "#f0935f", "#fff6ec"),
    "day": ("#cfe5ea", "#e9f3f1", "#a9c9c4", "#f3c45a", "#ffffff"),
    "dusk": ("#e9a57e", "#f6cf9f", "#b9736a", "#d9502f", "#fbe3c8"),
    "night": ("#1d2a4a", "#2c3b61", "#16203a", "#f7ecc6", "#4a5a85"),
}
CALM = "@media (prefers-reduced-motion:reduce){*{animation-play-state:paused!important}}"
BLINK = ".bl{animation:bl 5.5s linear infinite;animation-delay:-1s}@keyframes bl{0%,94%,100%{transform:scaleY(1)}97%{transform:scaleY(.08)}}"


def width(s, size, w="400"):
    f = FONT[w]
    return sum(f["glyphs"][ch][0] for ch in s) * size / f["upm"]


def text(x, y, s, size, fill, w="400", mid=False):
    f = FONT[w]
    k = size / f["upm"]
    if mid:
        x -= width(s, size, w) / 2
    out = ""
    for ch in s:
        adv, d = f["glyphs"][ch]
        if d:
            out += f'<path transform="translate({x:.1f} {y}) scale({k:.4f} -{k:.4f})" d="{d}"/>'
        x += adv * k
    return f'<g fill="{fill}">{out}</g>\n'


def svg(w, h, title, css, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">\n'
            f"<title>{html.escape(title)}</title>\n<style>{css}{CALM}</style>\n{body}\n</svg>\n")


def pen(c, w=3.0, key="o"):
    return f'stroke="{c[key]}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'


def locks(x0, y0, x1, y1, n, depth, lean=0.0):
    """Path commands for a hem of n tapered locks of hair from (x0,y0) to (x1,y1)."""
    out = ""
    for i in range(n):
        a, b = i / n, (i + 1) / n
        ax, ay, bx, by = x0 + (x1 - x0) * a, y0 + (y1 - y0) * a, x0 + (x1 - x0) * b, y0 + (y1 - y0) * b
        d = depth * (1 if i % 2 else 0.72)
        tx, ty = ax + (bx - ax) * (0.5 + lean), (ay + by) / 2 + d
        out += f"C{ax:.1f} {ay + d * .45:.1f} {tx - (bx - ax) * .1:.1f} {ty - d * .2:.1f} {tx:.1f} {ty:.1f}C{tx + (bx - ax) * .15:.1f} {ty - d * .3:.1f} {bx:.1f} {by + d * .35:.1f} {bx:.1f} {by:.1f}"
    return out


def both(s):
    return s + f'<g transform="scale(-1 1)">{s}</g>'


def bloom(x, y, k, petal, heart):
    """A peony."""
    s = "".join(f'<ellipse cy="-9" rx="7.500" ry="9" transform="rotate({i * 60})" fill="{petal}"/>' for i in range(6))
    return f'<g transform="translate({x} {y}) scale({k})" stroke="#2a1d1a" stroke-width="2">{s}<circle r="6" fill="{heart}"/></g>'


def headwear(c, level):
    """What each palace rank wears: ribbon, peony, helmet tassel, scholar's cap, golden crown."""
    if level == 1:
        return bloom(48, -52, 1.15, "#ee9fb0", c["gold"])
    if level == 2:
        return f'<path fill="{c["jade"]}" d="M-46-54C-30-66 30-66 46-54L43-43C26-54-26-54-43-43z"/><path fill="{c["gold"]}" d="M0-70L11-57L0-44L-11-57z"/><circle cy="-57" r="4" fill="{c["red"]}" stroke-width="2"/>'
    if level == 3:
        return (both('<path fill="#2f2a33" d="M-44-74C-66-84-94-84-112-76C-116-71-114-65-108-64C-90-68-68-66-46-62z"/>')
                + f'<path fill="#2f2a33" d="M-50-46C-54-72-46-84-32-88C-32-106-18-118 0-118C18-118 32-106 32-88C46-84 54-72 50-46C30-60-30-60-50-46z"/><path stroke="{c["gold"]}" stroke-width="3" d="M-32-86C-14-78 14-78 32-86M-47-56C-28-68 28-68 47-56"/><circle cy="-72" r="7.500" fill="{c["jade"]}" stroke="{c["gold"]}"/>')
    if level == 4:
        return (f'<path fill="{c["gold"]}" d="M-50-48L-60-92L-36-76L-24-108L0-82L24-108L36-76L60-92L50-48C28-62-28-62-50-48z"/><path stroke="{c["red"]}" stroke-width="4" d="M-47-60C-26-73 26-73 47-60"/>'
                + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c["red"]}"/>' for x, y, r in ((-60, -95, 6), (-24, -111, 7), (24, -111, 7), (60, -95, 6)))
                + f'<circle cy="-84" r="9" fill="{c["jade"]}"/>' + both(f'<path stroke="{c["gold"]}" stroke-width="3" d="M-58-86V-54"/><circle cx="-58" cy="-50" r="4.500" fill="{c["red"]}" stroke-width="2"/>'))
    return ""


def head(c, asleep=False, level=0):
    """Front view, centred on the face: topknot, flat muzzle, moustache, long ear hair."""
    s = f'<g fill="none" {pen(c)}>'
    # ear hair, falling well below the chin and merging with the cheeks
    s += both(f'<path fill="{c["tan"]}" d="M-26-60C-62-70-84-44-90-8C-94 24-96 52-106 80{locks(-106, 80, -48, 84, 4, 26, -.12)}C-46 50-44 20-40-10z"/>'
              f'<path stroke="{c["tand"]}" stroke-width="2.2" d="M-72-34C-82-4-82 38-90 78M-62-24C-70 10-70 48-74 88M-54 30C-56 52-57 70-60 90"/>')
    # broad round skull running straight into a long beard
    s += f'<path fill="{c["fur"]}" d="M0-68C-36-70-62-44-64-10C-65 14-62 36-54 56C-50 70-42 78-34 82C-30 80-28 78-26 76C-22 88-14 96-4 101C-3 97-2 94 0 91C2 94 3 97 4 101C14 96 22 88 26 76C28 78 30 80 34 82C42 78 50 70 54 56C62 36 65 14 64-10C62-44 36-70 0-68z"/>'
    # gold mask either side of a wide white blaze
    s += both(f'<path fill="{c["tan"]}" stroke="none" d="M-15-64C-42-60-61-40-62.500-10C-63 6-61 18-57 29C-45 30-30 24-21 10C-12-6-22-34-15-64z"/>')
    s += both(f'<path stroke="{c["tand"]}" stroke-width="2" d="M-26-54C-38-48-46-38-50-28M-24-42C-32-38-38-33-41-27"/>')
    # fur fanning upwards from the nose, the "chrysanthemum" face
    s += f'<g stroke="{c["tand"]}" stroke-width="2">' + both('<path d="M-3 0C-5-10-9-17-15-22M-2-4C-2-14-4-24-8-32"/>') + '<path d="M0-6V-36"/></g>'
    if asleep:
        s += both('<path stroke-width="3.6" d="M-43 0C-38 8-25 8-19 1"/>')
    else:
        s += both(f'<g transform="translate(-31-1)"><g class="bl"><circle r="14" fill="{c["o"]}" stroke="none"/><path d="M-9 7A12 12 0 0 0 9 7" stroke="#7a4a2a" stroke-width="3"/></g></g>')
        s += '<g fill="#fff" stroke="none" class="bl"><circle cx="-27" cy="-6" r="4.600"/><circle cx="35" cy="-6" r="4.600"/><circle cx="-36" cy="4" r="2"/><circle cx="26" cy="4" r="2"/></g>'
    if not asleep:
        s += '<path fill="#ec8f8f" stroke-width="2.6" d="M-8 34C-9 46-5 51 0 51C5 51 9 46 8 34z"/>'
    # moustache sweeping out and down from a very short muzzle
    s += both(f'<path fill="{c["fur"]}" d="M0 15C-10 9-26 11-35 22C-44 36-52 50-68 60C-56 63-48 61-42 57C-43 65-46 71-51 76C-38 74-30 66-25 57C-24 62-25 66-27 70C-14 62-5 50 0 36z"/><path stroke="{c["shade"]}" stroke-width="2.4" d="M-14 28C-22 40-32 50-42 56M-8 34C-12 44-18 52-25 58"/>')
    s += f'<path d="M0 20V35"/><path fill="{c["o"]}" d="M-12 9C-8 3 8 3 12 9C13 16 5 20 0 20C-5 20-13 16-12 9z"/><path stroke="#8d7a74" stroke-width="2.4" d="M-5 8.500C-2 7.500 1 7.500 4 8.500"/>'
    # topknot falling like a fountain, tied with a red ribbon
    s += f'<path fill="{c["fur"]}" d="M-8-66C-10-84-22-92-31-88C-38-85-41-78-42-68C-51-82-46-101-30-107C-24-117-8-120 0-114C8-120 24-117 30-107C46-101 51-82 42-68C41-78 38-85 31-88C22-92 10-84 8-66z"/>'
    s += f'<path stroke="{c["tan"]}" stroke-width="2.6" d="M-3-72C-5-90-16-101-30-98M3-72C5-90 16-101 30-98M0-74V-104"/>'
    s += both(f'<path fill="{c["red"]}" d="M0-68C-10-82-25-83-31-77C-33-69-31-61-27-56C-17-56-7-60 0-68z"/><path fill="{c["red"]}" stroke-width="2.4" d="M-3-64C-8-56-14-50-22-47L-15-45L-14-38C-7-45-2-54 0-63z"/>')
    s += f'<circle cy="-67" r="6.500" fill="{c["gold"]}"/>'
    return s + headwear(c, level) + "</g>"


def tail(c, cls="tail"):
    """A plume that rises and curls forward; root at (0,0)."""
    return (f'<g class="{cls}"><path fill="{c["fur"]}" d="M-10 6C10-6 16-26 6-42C-4-54-22-52-34-40C-34-52-30-60-24-66C-34-66-40-62-46-56C-42-76-20-90 4-84C14-90 24-88 30-84C27-81 26-78 26-75C44-60 48-36 38-18C44-18 48-20 51-23C48-4 32 14 8 20z"/>'
            f'<path fill="none" stroke="{c["tan"]}" stroke-width="3" d="M14 6C28-10 30-34 18-52C10-64-4-70-20-68M22 0C36-14 38-38 28-56"/></g>')


def seated(c, level=0):
    """Front view sitting, coat to the floor. Face at (0,0), floor at y=226."""
    s = f'<g fill="none" {pen(c)}><g transform="translate(82 150) scale(1.15)">{tail(c)}</g>'
    s += f'<path fill="{c["fur"]}" d="M-56 40C-88 90-108 150-114 206{locks(-114, 206, 114, 206, 11, 22)}C108 150 88 90 56 40z"/>'
    s += both(f'<path fill="{c["tan"]}" stroke="none" d="M-62 58C-88 100-104 150-110 200C-98 206-88 204-80 200C-82 160-74 110-50 84z"/><path stroke="{c["tand"]}" stroke-width="2.200" d="M-74 100C-88 136-94 168-97 198M-66 118C-76 148-82 176-84 200"/>')
    s += f'<path stroke="{c["shade"]}" stroke-width="3" d="M-40 120C-46 150-50 176-52 204M40 120C46 150 50 176 52 204M-16 134C-18 158-20 178-20 196M16 134C18 158 20 178 20 196"/>'
    if level >= 2:
        cloth, trim = {2: (c["jade"], c["gold"]), 3: ("#34508a", c["gold"]), 4: ("#f0bf3f", c["red"])}[level]
        s += both(f'<path fill="{cloth}" d="M-52 58C-84 98-104 146-112 {186 if level == 2 else 204}C-86 {196 if level == 2 else 214}-56 {198 if level == 2 else 216}-28 {190 if level == 2 else 210}C-26 160-16 124 0 104V70z"/><path stroke="{trim}" stroke-width="6" d="M-107 {180 if level == 2 else 197}C-84 {189 if level == 2 else 206}-56 {191 if level == 2 else 208}-31 {184 if level == 2 else 203}C-29 160-18 128-2 110"/>')
        if level >= 3:
            s += both(f'<path stroke="{trim}" stroke-width="3" d="M-82 168C-92 168-92 154-82 154C-80 144-64 144-62 154C-52 154-52 168-62 168zM-76 162C-76 156-68 156-68 161"/>')
    s += both(f'<path fill="{c["fur"]}" d="M-44 226C-52 226-55 214-48 207C-40 201-22 201-14 207C-7 214-10 226-18 226z"/><path stroke-width="2.4" d="M-36 217v8M-26 217v8"/>')
    s += f'<path stroke="{c["red"]}" stroke-width="8" d="M-46 92C-20 112 20 112 46 92"/><circle cy="118" r="13" fill="{c["gold"]}"/><circle cy="118" r="5" fill="{c["jade"]}" stroke-width="2"/></g>'
    return s + head(c, level=level)


def coat(c, top):
    """Side view of the long body with a floor-length skirt of hair."""
    return (f'<path fill="{c["fur"]}" d="M126 {top + 10}C160 {top - 6} 262 {top - 8} 296 {top + 8}C318 {top + 22} 322 {top + 44} 320 156{locks(320, 152, 118, 152, 10, 13)}C116 130 116 {top + 24} 126 {top + 10}z"/>'
            f'<path fill="{c["tan"]}" stroke="none" d="M196 {top - 1}C232 {top - 5} 272 {top - 3} 292 {top + 8}C304 {top + 20} 306 {top + 34} 302 {top + 44}C290 {top + 38} 284 {top + 46} 276 {top + 40}C266 {top + 48} 256 {top + 38} 246 {top + 42}C232 {top + 40} 214 {top + 32} 196 {top - 1}z"/>'
            f'<path fill="none" stroke="{c["shade"]}" stroke-width="2.800" d="M196 {top + 34}C198 {top + 46} 196 140 194 150M224 {top + 48}C226 138 224 146 222 152M252 {top + 52}C254 140 252 146 250 152M284 {top + 52}C288 140 286 146 285 152"/>')


def cloak(c, level, top):
    """Rank clothing in side view, over the coat."""
    if level < 2:
        return ""
    cloth, trim = {2: (c["jade"], c["gold"]), 3: ("#34508a", c["gold"]), 4: ("#f0bf3f", c["red"])}[level]
    hem = top + (36 if level == 2 else 54)
    s = f'<path fill="{cloth}" d="M140 {top + 3}C176 {top - 9} 246 {top - 10} 286 {top + 1}C296 {top + 18} 298 {hem - 12} 296 {hem}C250 {hem + 8} 186 {hem + 8} 138 {hem}z"/><path fill="none" stroke="{trim}" stroke-width="5" d="M291 {hem - 6}C248 {hem + 2} 188 {hem + 2} 142 {hem - 6}"/>'
    if level >= 3:
        for x in (206, 254):
            s += f'<path transform="translate({x} {top + 26})" fill="none" stroke="{trim}" stroke-width="2.600" d="M-12 8C-22 8-22-4-12-5C-10-15 8-15 10-5C20-4 20 8 10 8zM-6 3C-6-4 4-4 4 2"/>'
    return s


def playing(c, level=0):
    css = BLINK + (".tail{animation:ta .5s ease-in-out infinite alternate}@keyframes ta{from{transform:rotate(-6deg)}to{transform:rotate(12deg)}}"
                   ".hd{transform-origin:112px 120px;animation:hd 1.1s ease-in-out infinite alternate}@keyframes hd{from{transform:rotate(-4deg)}to{transform:rotate(4deg)}}"
                   ".ball{animation:ba .55s cubic-bezier(.2,.6,.4,1) infinite alternate}@keyframes ba{to{transform:translateY(-58px)}}")
    s = f'<g {pen(c, 2.6)}><g transform="translate(290 100) scale(-.95 .95)">{tail(c)}</g>'
    for x in (136, 172, 262, 294):
        s += f'<path fill="{c["fur"]}" d="M{x} 150V170H{x + 20}C{x + 27} 170 {x + 26} 160 {x + 19} 159V150z"/>'
    s += coat(c, 88) + cloak(c, level, 88) + f'</g><g class="hd"><g transform="translate(112 84) scale(.72)">{head(c, level=level)}</g></g>'
    s += f'<g class="ball"><circle cx="8" cy="156" r="14" fill="{c["red"]}" {pen(c, 2.6)}/><path d="M-4 150C4 152 10 160 11 169M8 142C10 148 15 152 21 153" fill="none" stroke="{c["gold"]}" stroke-width="3"/></g>'
    return css, s


def sleeping(c, level=0):
    css = (".br{transform-origin:220px 170px;animation:br 3.4s ease-in-out infinite alternate}@keyframes br{to{transform:scaleY(1.04)}}"
           ".z{animation:z 5s linear infinite;opacity:0}@keyframes z{0%{transform:translate(0,14px);opacity:0}25%,60%{opacity:1}100%{transform:translate(12px,-22px);opacity:0}}")
    s = f'<g {pen(c, 2.6)}><g class="br"><g transform="translate(292 122) scale(-.8 .8)">{tail(c, "")}</g><g transform="translate(0 6)">{coat(c, 100)}{cloak(c, level, 100)}</g></g></g>'
    s += f'<g transform="translate(112 100) rotate(-4) scale(.68)">{head(c, True, level)}</g>'
    for i, (x, y, z) in enumerate(((186, 60, 20), (206, 40, 26), (232, 20, 32))):
        s += f'<g class="z" style="animation-delay:{i * .7 - 3:.1f}s">{text(x, y, "z", z, c["acc"], "serif")}</g>'
    return css, s


def seal(x, y, size, c):
    """A red name seal with a paw print."""
    k = size / 60
    return (f'<g transform="translate({x} {y}) scale({k:.3f})"><rect width="60" height="60" rx="7" fill="{c["red"]}"/><rect x="5" y="5" width="50" height="50" rx="3" fill="none" stroke="#fffaf0" stroke-width="2.5"/>'
            '<g fill="#fffaf0"><path d="M30 29C38 29 44 38 42 44C40 49 34 46 30 46C26 46 20 49 18 44C16 38 22 29 30 29z"/><ellipse cx="17" cy="28" rx="4" ry="5.500"/><ellipse cx="25" cy="19" rx="4" ry="5.500"/><ellipse cx="35" cy="19" rx="4" ry="5.500"/><ellipse cx="43" cy="28" rx="4" ry="5.500"/></g></g>')


def fret(x, y, n, u, colour, sw=2.5):
    """A run of n square-spiral meander units, each 6u wide and 4u high."""
    d = "".join(f"M{x + i * 6 * u} {y + 4 * u}V{y}H{x + i * 6 * u + 5 * u}V{y + 3 * u}H{x + i * 6 * u + 2 * u}V{y + 1.6 * u}H{x + i * 6 * u + 3.4 * u}M{x + i * 6 * u} {y + 4 * u}H{x + (i + 1) * 6 * u}" for i in range(n))
    return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{sw}"/>'
