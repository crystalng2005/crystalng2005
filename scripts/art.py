"""Shared drawing helpers: palette, lettering and the shih tzu.

The shih tzu is Crystal's own: white and cream, a round teddy-bear head, ears fading to
grey, a button nose, an underbite smile and a short fluffy trim.

Standard library only. Lettering uses outlines from Young Serif and Bricolage
Grotesque (see FONT-LICENSE.txt), so it looks the same on every device.
"""
import html
import json
import math
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONT = json.loads((ROOT / "scripts/glyphs.json").read_text(encoding="utf-8"))

DOG = dict(o="#2a1d1a", fur="#fffdf8", shade="#e9dccb", tan="#d09a5b", tand="#a56f38", cream="#ead7b8", beige="#e5d8c8", tip="#5d5350", hair="#bfae9c",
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
# every so often the underbite smile opens into a pant
BLINK += ".pant{opacity:0;animation:pant 11s step-end infinite}.grin{animation:grin 11s step-end infinite}@keyframes pant{0%{opacity:0}58%{opacity:1}92%{opacity:0}}@keyframes grin{0%{opacity:1}58%{opacity:0}92%{opacity:1}}"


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


def both(s):
    return s + f'<g transform="scale(-1 1)">{s}</g>'


def bloom(x, y, k, petal, heart):
    """A peony."""
    s = "".join(f'<ellipse cy="-9" rx="7.500" ry="9" transform="rotate({i * 60})" fill="{petal}"/>' for i in range(6))
    return f'<g transform="translate({x} {y}) scale({k})" stroke="#2a1d1a" stroke-width="2">{s}<circle r="6" fill="{heart}"/></g>'


def headwear(c, level):
    """A tiny crown at every rank, until 30 days earns the imperial one. None leaves him bareheaded."""
    if level is None:
        return ""
    if level == 4:
        return (f'<path fill="{c["gold"]}" d="M-50-48L-60-92L-36-76L-24-108L0-82L24-108L36-76L60-92L50-48C28-62-28-62-50-48z"/><path stroke="{c["red"]}" stroke-width="4" d="M-47-60C-26-73 26-73 47-60"/>'
                + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c["red"]}"/>' for x, y, r in ((-60, -95, 6), (-24, -111, 7), (24, -111, 7), (60, -95, 6)))
                + f'<circle cy="-84" r="9" fill="{c["jade"]}"/>' + both(f'<path stroke="{c["gold"]}" stroke-width="3" d="M-58-86V-54"/><circle cx="-58" cy="-50" r="4.500" fill="{c["red"]}" stroke-width="2"/>'))
    return (f'<g transform="translate(6 -66) rotate(7)" stroke-width="2.600"><path fill="{c["gold"]}" d="M-25 4L-30-25L-14-13L0-34L14-13L30-25L25 4C10 9-10 9-25 4z"/><path stroke="{c["red"]}" stroke-width="3.400" d="M-23-3C-9 2 9 2 23-3"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="{c["red"]}" stroke-width="2"/>' for x, y in ((-30, -27), (0, -36), (30, -27))) + f'<circle cy="-11" r="4.500" fill="{c["jade"]}" stroke-width="2"/></g>')


def fluff(cx, cy, rx, ry, n, depth, start=-90.0, end=90.0):
    """Path pieces along an ellipse in degrees, broken into soft tufts that droop."""
    size, d = (.75, 1.1, .6, 1.0, .85, .5, 1.15, .7), ""
    at = lambda a: (cx + rx * math.cos(a), cy + ry * math.sin(a))
    for i in range(n):
        a, b = (math.radians(start + (end - start) * (i + k) / n) for k in (0, 1))
        m, k = (a + b) / 2, depth * size[i % 8]
        (x1, y1), (xm, ym), (x2, y2) = at(a), at(m), at(b)
        tx, ty = x2 + math.cos(b) * k * .7, y2 + math.sin(b) * k * .7 + k * .6
        d += f"Q{xm + math.cos(m) * k * .55:.1f} {ym + math.sin(m) * k * .55:.1f} {tx:.1f} {ty:.1f}Q{(x2 + tx) / 2 - math.cos(b) * 2:.1f} {(y2 + ty) / 2:.1f} {x2:.1f} {y2:.1f}"
    return d


def head(c, asleep=False, level=0, pant=None, hat=None, plead=False):
    """Front view, centred between the eyes. pant: True tongue out, False smiling, None now and then.

    hat replaces the headwear for his rank; plead gives him big hungry puppy eyes."""
    tip, hair = c["tip"], c["hair"]
    s = (f'<defs><linearGradient id="ear" x1="0" y1="0" x2="0" y2="1"><stop offset=".25" stop-color="{c["cream"]}"/><stop offset=".62" stop-color="#a99a8a"/><stop offset=".95" stop-color="{tip}"/></linearGradient>'
         f'<radialGradient id="eye"><stop offset=".2" stop-color="#c9b6a2"/><stop offset=".62" stop-color="{c["beige"]}"/><stop offset="1" stop-color="{c["beige"]}" stop-opacity="0"/></radialGradient></defs><g fill="none" {pen(c)}>')
    # ears hang from the sides, half lost in the cheeks, cream fading to grey
    s += both(f'<path fill="url(#ear)" d="M-56-54C-78-60-96-44-103-20C-108 0-109 20-113 38C-109 39-106 38-104 36C-105 45-107 52-111 58C-104 58-99 55-96 51C-96 59-97 65-100 71C-92 69-87 64-84 58C-82 64-81 68-82 73C-72 66-66 54-64 40L-50 0z"/><path stroke="{tip}" stroke-width="2" opacity=".55" d="M-88-34C-95-16-97 6-99 28M-94 12C-95 26-94 36-93 44M-85 22C-86 36-85 44-83 52"/>')
    # one big round ball of fluff, a little wispy on top
    ball = fluff(0, 3, 82, 73, 15, 10)
    s += both(f'<path fill="{c["fur"]}" d="M0-70{ball}L0 76z"/>') + f'<path fill="{c["fur"]}" stroke="none" d="M-5-68H5V76L0 82L-5 76z"/>'
    s += f'<path fill="{c["fur"]}" d="M-36-61C-38-67-43-72-49-74C-38-77-28-75-22-70C-23-76-27-81-32-84C-20-85-11-80-6-73C-5-80 0-88 8-92C6-85 8-78 11-72C16-78 24-81 32-80C27-76 25-72 27-67C34-71 41-71 47-69C41-67 38-64 36-60"/><path fill="{c["fur"]}" stroke="none" d="M-41-59C-28-75 26-75 41-58V-46H-41z"/>'
    # beige smudges round the eyes and down the cheeks
    s += both('<g fill="url(#eye)" stroke="none"><ellipse cx="-35" cy="-3" rx="35" ry="38"/><ellipse cx="-58" cy="26" rx="21" ry="32" opacity=".8"/></g>')
    # the lie of the coat: up and out from the nose, down the cheeks
    s += both(f'<path stroke="{hair}" stroke-width="2" d="M-9-28C-11-38-15-47-21-54M-19-26C-24-35-31-42-39-47M-31-24C-38-30-46-34-55-35M-3-34C-4-42-5-48-8-55M-53-12C-59-10-65-5-69 2M-57 4C-63 10-67 17-69 25M-55 22C-59 30-61 37-61 45M-45 38C-47 45-47 51-45 57M-30 52C-31 58-30 62-28 66"/>')
    # wide-set dark eyes
    if asleep:
        s += both('<path stroke-width="4" d="M-46-1C-41 8-28 8-22 1"/>')
    elif plead:
        s += both('<g transform="translate(-35 0)"><g class="bl"><circle r="19" fill="#17100e" stroke="#4a3830" stroke-width="2"/><path d="M-12 9A15 15 0 0 0 12 9" stroke="#7d5746" stroke-width="3.400"/></g></g><path stroke-width="3.600" d="M-50-27C-42-34-33-37-24-37"/>')
        s += '<g fill="#fff" stroke="none" class="bl"><circle cx="-29" cy="-7" r="6.500"/><circle cx="41" cy="-7" r="6.500"/><circle cx="-43" cy="5" r="3.200"/><circle cx="27" cy="5" r="3.200"/><circle cx="-31" cy="9" r="2"/><circle cx="39" cy="9" r="2"/></g>'
    else:
        s += both(f'<g transform="translate(-34-2)"><g class="bl"><circle r="14.500" fill="#17100e" stroke="#4a3830" stroke-width="2"/><path d="M-8 7A11 11 0 0 0 8 7" stroke="#6b4a3a" stroke-width="2.400"/></g></g>')
        s += '<g fill="#fff" stroke="none" class="bl"><circle cx="-29" cy="-7.500" r="4.600"/><circle cx="39" cy="-7.500" r="4.600"/><circle cx="-40" cy="2.500" r="2"/><circle cx="29" cy="2.500" r="2"/></g>'
    # puffy white muzzle, no hard edge
    s += both(f'<path fill="{c["fur"]}" stroke="none" d="M2-8C-8-12-15-6-19 4C-32 6-44 16-50 29C-46 29-43 29-41 28C-43 34-46 39-50 43C-43 44-37 42-33 39C-33 44-35 48-37 52C-29 51-22 47-17 42L2 44z"/>'
              f'<path stroke="{hair}" stroke-width="2.400" d="M-42 17C-46 21-48 25-50 29C-46 29-43 29-41 28C-43 34-46 39-50 43C-43 44-37 42-33 39C-33 44-35 48-37 52C-29 51-23 48-18 43M-20 22C-26 25-31 29-34 34M-17 30C-20 33-23 36-25 40M-5-3C-7-9-10-13-14-16"/>')
    # his signature: a closed underbite, bottom teeth resting on a dark lip
    smile = (f'<path fill="{c["o"]}" stroke-width="2.600" d="M-21 42C-12 46 12 46 21 42C22 51 14 58 0 58C-14 58-22 51-21 42z"/>'
             '<path fill="#fff" stroke="none" d="M-16 45C-8 47.500 8 47.500 16 45Q15.500 49.500 12.500 49.500T8 50Q7 52 4.500 51.500T0 51Q-2 52.500-4.500 51.500T-8 50Q-10 50.500-12.500 49.500T-16 45z"/>')
    # and the open one, tongue out
    laugh = (f'<path fill="{c["o"]}" stroke-width="2.600" d="M-27 37C-12 44 12 44 27 37C25 55 15 68 0 68C-15 68-25 55-27 37z"/><path fill="#fff" stroke="none" d="M-22 43L-17.500 43.500L-17 51zM22 43L17.500 43.500L17 51z"/>'
             '<path fill="#ee8d9c" stroke-width="2.400" d="M-12 46C-16 60-17 72-13 78C-7 83 7 83 13 78C17 72 16 60 12 46C5 43-5 43-12 46z"/><path stroke="#c9647a" stroke-width="2.200" d="M0 47V67"/>')
    if plead:
        s += '<path stroke-width="3" d="M-9 53C-4 48 4 48 9 53"/>'
    elif asleep or pant is False:
        s += smile
    elif pant:
        s += laugh
    else:
        s += f'<g class="grin">{smile}</g><g class="pant" opacity="0">{laugh}</g>'
    # upper lip and big button nose
    s += both(f'<path fill="{c["fur"]}" stroke="none" d="M1 26C-8 26-20 28-26 36C-20 42-8 45 1 40z"/><path stroke-width="2.600" d="M0 36C-4 43-17 45-26 38"/>')
    s += '<path d="M0 30V37"/><path fill="#17100e" d="M-17 14C-15 4 15 4 17 14C19 24 9 32 0 32C-9 32-19 24-17 14z"/><path stroke="#857974" stroke-width="3" d="M-8 11.500C-3 9.500 2 9.500 6 11"/><path stroke="#4b3f3c" stroke-width="2.600" d="M-9 21C-8 25-5 26-3 24.500M9 21C8 25 5 26 3 24.500"/>'
    return s + (headwear(c, level) if hat is None else hat) + "</g>"


def tail(c, cls="tail"):
    """A white plume curling up and over the back; root at (0,0)."""
    return (f'<g class="{cls}"><path fill="{c["fur"]}" d="M-10 8C6-4 10-20 2-34C-6-42-18-42-28-36C-30-44-28-50-24-55C-32-56-38-54-43-49C-42-68-24-80-4-78C4-84 14-84 22-80C20-77 20-75 20-73C30-72 38-66 42-58C39-57 37-56 36-54C44-44 46-32 42-20C40-22 38-22 36-22C36-10 30 4 18 12C10 18 0 18-10 8z"/>'
            f'<path fill="none" stroke="{c["hair"]}" stroke-width="2.4" d="M12 6C24-8 26-26 18-42M20 2C32-12 34-30 27-46M8-54C0-64-10-66-22-64"/></g>')


def body(c, level=0):
    """Front view, sitting, without the head. Face goes at (0,0), floor at y=226."""
    s = f'<g fill="none" {pen(c)}><g transform="translate(74 172) scale(1.1)">{tail(c)}</g>'
    fur, hair = c["fur"], c["hair"]
    # haunches, each with a furry back paw
    s += both(f'<path fill="{fur}" d="M44 136{fluff(56, 176, 46, 40, 7, 10, -100, 42)}L86 222H30z"/>')
    s += both(f'<path fill="{fur}" d="M-56 227H-92C-107 227-110 211-99 206C-90 200-70 200-60 208C-52 214-49 227-56 227z"/><path stroke-width="2.400" d="M-90 217v8M-79 216v9"/>')
    # deep, fluffy chest
    s += both(f'<path fill="{fur}" d="M0 60H40{fluff(4, 128, 62, 64, 9, 9, -50, 62)}L0 196z"/>') + f'<path fill="{fur}" stroke="none" d="M-34 60H34L28 200H-28z"/>'
    # short front legs in fluffy trousers
    s += both(f'<path fill="{fur}" d="M-8 146C-5 166-5 186-7 204C-1 209 1 227-12 227H-39C-52 227-55 212-46 206C-51 206-55 205-59 202C-55 200-53 197-52 194C-56 193-59 191-62 188C-57 185-54 180-54 174C-57 173-60 171-62 168C-56 164-52 156-50 146"/><path stroke-width="2.400" d="M-35 218v8M-23 218v8"/>')
    s += both(f'<path stroke="{hair}" stroke-width="2.200" d="M-34 118C-33 125-29 130-24 133M-14 126C-13 133-8 138-2 140M-44 136C-44 142-42 147-39 150M-20 148C-19 154-16 158-12 160M-38 172C-38 179-36 184-33 188M-24 184C-23 190-21 193-18 196M-76 158C-81 165-84 172-85 180M-70 176C-74 182-76 187-76 193"/>')
    if level >= 2:
        cloth, trim = {2: (c["jade"], c["gold"]), 3: ("#34508a", c["gold"]), 4: ("#f0bf3f", c["red"])}[level]
        s += both(f'<path fill="{cloth}" d="M-52 58C-84 98-104 146-112 {186 if level == 2 else 204}C-86 {196 if level == 2 else 214}-56 {198 if level == 2 else 216}-28 {190 if level == 2 else 210}C-26 160-16 124 0 104V70z"/><path stroke="{trim}" stroke-width="6" d="M-107 {180 if level == 2 else 197}C-84 {189 if level == 2 else 206}-56 {191 if level == 2 else 208}-31 {184 if level == 2 else 203}C-29 160-18 128-2 110"/>')
        if level >= 3:
            s += both(f'<path stroke="{trim}" stroke-width="3" d="M-82 168C-92 168-92 154-82 154C-80 144-64 144-62 154C-52 154-52 168-62 168zM-76 162C-76 156-68 156-68 161"/>')
    if level >= 2:
        s += both(f'<path fill="{c["fur"]}" d="M-14 227H-40C-52 227-54 214-46 208C-38 202-18 202-10 208C-3 214-4 227-14 227z"/><path stroke-width="2.4" d="M-35 217v8M-23 217v8"/>')
    s += f'<path stroke="{c["red"]}" stroke-width="8" d="M-48 84C-22 106 22 106 48 84"/><circle cy="112" r="13" fill="{c["gold"]}"/><circle cy="112" r="5" fill="{c["jade"]}" stroke-width="2"/></g>'
    return s


def seated(c, level=0):
    return body(c, level) + head(c, level=level)


def leg(c, x, y):
    """One fluffy leg in side view, foot on y=171."""
    return f'<path fill="{c["fur"]}" d="M{x - 2} {y}C{x - 3} 138 {x - 4} 143 {x - 7} 147C{x - 4} 148 {x - 2} 149 {x} 149C{x - 1} 153 {x - 3} 156 {x - 6} 158C{x - 3} 160 {x - 1} 160 {x + 1} 160C{x - 4} 165 {x - 1} 171 {x + 6} 171H{x + 28}C{x + 38} 171 {x + 39} 161 {x + 33} 158C{x + 36} 157 {x + 38} 155 {x + 39} 152C{x + 36} 151 {x + 35} 148 {x + 35} 145V{y}"/><path fill="none" stroke-width="2.200" d="M{x + 12} 164v5M{x + 21} 164v5"/>'


def coat(c, top, legs=True):
    """Side view of the short, fluffy body; lying down when legs is False."""
    floor, x, belly = 150 if legs else 164, 304.0, ""
    s = leg(c, 172, 128) + leg(c, 238, 128) if legs else ""
    for i in range(11):  # ragged belly line, right to left
        k = (5, 3, 6.5, 4, 6)[i % 5]
        belly += f"Q{x - 4:.0f} {floor + k * .3:.0f} {x - 12:.0f} {floor + k - 4}Q{x - 11:.0f} {floor - 5} {x - 16:.0f} {floor - 6}"
        x -= 16
    s += (f'<path fill="{c["fur"]}" d="M130 {top + 14}C160 {top - 6} 246 {top - 10} 284 {top + 4}C292 {top + 7} 298 {top + 11} 305 {top + 11}C304 {top + 14} 304 {top + 16} 303 {top + 18}C309 {top + 23} 314 {top + 25} 321 {top + 25}C318 {top + 29} 316 {top + 32} 314 {top + 35}C316 {top + 41} 320 {top + 44} 324 {top + 46}C318 {top + 50} 312 {floor - 8} 304 {floor - 6}{belly}z"/>'
          f'<path fill="{c["cream"]}" stroke="none" opacity=".85" d="M190 {top - 1}C224 {top - 5.5} 262 {top - 4} 283 {top + 5.5}C292 {top + 10} 298 {top + 18} 300 {top + 26}Q290 {top + 22} 284 {top + 30}Q280 {top + 22} 270 {top + 32}Q266 {top + 22} 254 {top + 30}Q250 {top + 20} 238 {top + 28}Q234 {top + 17} 222 {top + 22}Q208 {top + 16} 190 {top - 1}z"/>'
          f'<path fill="none" stroke="{c["hair"]}" stroke-width="2.200" d="M196 {top + 30}q4 8 12 10M224 {top + 40}q4 7 11 9M256 {top + 42}q4 7 11 8M286 {top + 38}q3 7 9 9M178 {top + 44}q4 6 10 8M210 {top + 8}q8 1 14 6M246 {top + 7}q8 2 13 7"/>')
    if legs:
        return s + leg(c, 134, 130) + leg(c, 270, 130)
    # stretched out: front paws forward, a back paw behind
    return s + f'<path fill="{c["fur"]}" d="M284 166C278 154 290 148 306 150C326 150 340 154 340 160C340 166 334 167 326 167z"/><path fill="{c["fur"]}" d="M44 167C32 166 32 149 46 148C80 143 130 142 160 148V163C140 168 80 167 44 167z"/><path fill="none" stroke-width="2.200" d="M50 158v7M61 158v7M322 156v8"/>'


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


def side(c, robe, face):
    """Walking to the left, feet at y=171."""
    return (f'<g transform="translate(20 0) scale(.86 1)" {pen(c, 2.6)}><g transform="translate(288 100) scale(-1.05 .95)">{tail(c)}</g>{coat(c, 88)}{robe}</g>'
            f'<g class="hd"><g transform="translate(118 88) scale(.72)">{face}</g></g>')


def toy(c):
    """His brown and red rope toy, centred on (0,0)."""
    return f'<g {pen(c, 2.6)}>{both(f'<path fill="#dfe0e8" d="M-40-4C-48-20-62-28-78-26C-75-22-76-20-80-19C-77-16-78-13-83-11C-79-9-79-6-83-2C-78-2-77 1-79 5C-66 8-50 8-40 4z"/><path fill="none" stroke="#a3a7b7" stroke-width="2" d="M-46-6C-54-14-62-18-71-19M-47-2C-57-7-65-9-74-9M-47 2C-56 0-64 0-72 1"/><path fill="#eceef3" d="M-31-11C-42-14-49-6-45 1C-49 8-41 15-31 11z"/><path fill="none" stroke-width="2" d="M-45 1C-40-1-36-1-32 1"/>')}<path fill="#c08646" d="M-31-20C-14-17 14-17 31-20C34-8 34 8 31 20C14 17-14 17-31 20C-34 8-34-8-31-20z"/><path fill="none" stroke="{c["red"]}" stroke-width="6" d="M-27-17C-29-6-29 6-27 17M27-17C29-6 29 6 27 17"/></g>'


def playing(c, level=0):
    css = BLINK + (".tail{animation:ta .5s ease-in-out infinite alternate}@keyframes ta{from{transform:rotate(-6deg)}to{transform:rotate(12deg)}}"
                   ".hd{transform-origin:116px 120px;animation:hd 1.1s ease-in-out infinite alternate}@keyframes hd{from{transform:rotate(-4deg)}to{transform:rotate(4deg)}}"
                   ".ball{animation:ba .6s cubic-bezier(.2,.6,.4,1) infinite alternate}@keyframes ba{to{transform:translateY(-46px)}}")
    s = side(c, cloak(c, level, 88), head(c, level=level, pant=True))
    return css, s + f'<g class="ball"><g transform="translate(24 153) rotate(-8) scale(.5)">{toy(c)}</g></g>'


def sleeping(c, level=0, hat=None):
    css = (".br{transform-origin:220px 170px;animation:br 3.4s ease-in-out infinite alternate}@keyframes br{to{transform:scaleY(1.04)}}"
           ".z{animation:z 5s linear infinite;opacity:0}@keyframes z{0%{transform:translate(0,14px);opacity:0}25%,60%{opacity:1}100%{transform:translate(12px,-22px);opacity:0}}")
    s = f'<g {pen(c, 2.6)}><g class="br"><g transform="translate(292 122) scale(-.8 .8) rotate(-24)">{tail(c, "")}</g><g transform="translate(0 6)">{coat(c, 100, False)}{cloak(c, level, 100)}</g></g></g>'
    s += f'<g transform="translate(112 102) rotate(-4) scale(.68)">{head(c, True, level, hat=hat)}</g>'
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
