"""Shared drawing helpers: palette, lettering and the shih tzu.

The shih tzu is Crystal's own: white and cream, charcoal-tipped ears, a wispy crown,
a button nose, an underbite and a short fluffy trim.

Standard library only. Lettering uses outlines from Young Serif and Bricolage
Grotesque (see FONT-LICENSE.txt), so it looks the same on every device.
"""
import html
import json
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
    """Front view, centred between the eyes."""
    s = f'<g fill="none" {pen(c)}>'
    # wisps that never lie flat
    s += f'<path fill="{c["fur"]}" d="M-40-60C-46-68-52-72-59-74C-48-79-38-78-31-73C-33-81-38-87-45-91C-31-92-20-86-14-77C-14-87-17-95-23-101C-10-99-2-90 1-79C5-91 13-100 24-104C19-96 17-88 18-79C26-85 36-87 46-85C39-81 35-77 33-71C41-73 50-72 57-68C49-67 44-64 40-60z"/>'
    # round fluffy head
    s += (f'<path fill="{c["fur"]}" d="M0-76C-38-78-66-54-70-18C-72 4-74 20-80 33C-75 35-70 35-66 33C-67 43-70 51-75 57C-67 58-60 56-54 52C-53 61-55 68-58 74C-49 74-41 70-35 64C-32 72-31 78-32 84C-23 81-16 76-11 71C-8 77-4 82 0 86'
          'C4 82 8 77 11 71C16 76 23 81 32 84C31 78 32 72 35 64C41 70 49 74 58 74C55 68 53 61 54 52C60 56 67 58 75 57C70 51 67 43 66 33C70 35 75 35 80 33C74 20 72 4 70-18C66-54 38-78 0-76z"/>')
    # let the crown run into the head without a line between them
    s += f'<path fill="{c["fur"]}" stroke="none" d="M-37-58C-28-74 28-74 37-58C32-84 18-84 0-82C-18-84-32-84-37-58z"/>'
    # soft beige over the brows and temples, leaving a white blaze and muzzle
    s += both(f'<path fill="{c["beige"]}" stroke="none" d="M-12-62C-36-68-60-48-66-20C-68-6-67 4-64 14C-58 8-54 18-48 9C-44 16-40 12-36 8C-32 6-26 4-18 0C-8-18-5-42-12-62z"/>')
    s += both(f'<path stroke="{c["hair"]}" stroke-width="2.2" d="M-20-52C-28-48-35-42-39-34M-10-46C-14-40-17-34-19-27M-48-34C-52-28-54-22-55-15"/>')
    # floppy cream ears with charcoal tips
    s += both(f'<g transform="translate(-5 11) scale(.95 .9)"><path fill="{c["cream"]}" d="M-36-68C-62-76-84-54-92-22C-97 0-99 20-104 40C-98 41-94 40-90 37C-91 47-94 55-99 62C-90 62-83 57-78 50C-76 57-76 62-78 68C-68 60-62 48-61 34C-60 16-60 0-56-18C-52-38-45-54-36-68z"/>'
              f'<path fill="{c["tip"]}" stroke="none" d="M-100 24C-96 20-94 24-92 28C-90 20-86 18-84 27C-81 19-76 18-74 27C-71 20-67 18-61.500 26C-61.500 46-67 59-77 66C-75 60-76 54-78 48.500C-83 55-89 60-96 60.500C-92 54-90 46-89 35C-94 38.500-98 39.500-102 39C-101 34-100.500 29-100 24z"/>'
              f'<path stroke="{c["hair"]}" stroke-width="2.2" d="M-62-50C-74-36-80-18-83 6M-54-44C-64-26-68-8-70 14"/></g>')
    if asleep:
        s += both('<path stroke-width="3.800" d="M-44 0C-38 8-25 8-19 1"/>')
    else:
        s += both(f'<g transform="translate(-31-2)"><g class="bl"><circle r="13.500" fill="#1c1513" stroke="none"/><path d="M-8.500 6.500A11 11 0 0 0 8.500 6.500" stroke="#5b3d30" stroke-width="2.600"/></g></g>')
        s += '<g fill="#fff" stroke="none" class="bl"><circle cx="-27" cy="-7" r="4.600"/><circle cx="35" cy="-7" r="4.600"/><circle cx="-36" cy="3" r="2"/><circle cx="26" cy="3" r="2"/></g>'
    # underbite: dark lip, two small lower teeth and, when awake, the tongue
    if asleep:
        s += f'<path fill="{c["o"]}" stroke-width="2.600" d="M-15 41C-7 45 7 45 15 41C12 51 6 54 0 54C-6 54-12 51-15 41z"/><path fill="#fff" stroke="none" d="M-9 50L-7 43.500L-3.500 52zM9 50L7 43.500L3.500 52z"/>'
    else:
        s += f'<path fill="{c["o"]}" stroke-width="3" d="M-21 36C-9 42 9 42 21 36C21 52 12 60 0 60C-12 60-21 52-21 36z"/><path fill="#f08a98" stroke-width="2.600" d="M-12 45C-13 62-9 74 0 74C9 74 13 62 12 45C5 42-5 42-12 45z"/><path stroke="#cf6377" stroke-width="2.400" d="M0 47V62"/><path fill="#fff" stroke="none" d="M-18.500 51L-16 43L-13 54zM18.500 51L16 43L13 54z"/>'
    # short, fluffy muzzle fanning out from the nose
    s += both(f'<path fill="{c["fur"]}" stroke="none" d="M0 4C-10-6-24-2-34 12C-44 20-50 30-54 42C-46 42-40 40-35 37C-35 43-37 48-40 53C-30 52-22 47-17 42C-10 43-3 41 0 36z"/><path stroke-width="2.600" d="M0 33C-3 40-10 43-17 42C-22 47-30 52-40 53C-37 48-35 43-35 37C-40 40-46 42-54 42C-51 33-47 26-42 20"/><path stroke="{c["hair"]}" stroke-width="2" d="M-19 26C-24 31-29 34-35 36M-14 32C-17 36-20 39-24 41M-6-6C-8-12-12-17-17-20M-2-8C-3-16-5-22-9-27"/>')
    s += f'<path d="M0 26V35"/><path fill="#1c1513" d="M-16 11C-13 2 13 2 16 11C18 21 8 28 0 28C-8 28-18 21-16 11z"/><path stroke="#8b7f7b" stroke-width="3" d="M-7 9C-3 7 1 7 5 8.500"/><path stroke="#4b3f3c" stroke-width="2.600" d="M-8 18C-7 21-5 22-3 21M8 18C7 21 5 22 3 21"/>'
    return s + headwear(c, level) + "</g>"


def tail(c, cls="tail"):
    """A white plume curling up and over the back; root at (0,0)."""
    return (f'<g class="{cls}"><path fill="{c["fur"]}" d="M-10 8C6-4 10-20 2-34C-6-42-18-42-28-36C-30-44-28-50-24-55C-32-56-38-54-43-49C-42-68-24-80-4-78C4-84 14-84 22-80C20-77 20-75 20-73C30-72 38-66 42-58C39-57 37-56 36-54C44-44 46-32 42-20C40-22 38-22 36-22C36-10 30 4 18 12C10 18 0 18-10 8z"/>'
            f'<path fill="none" stroke="{c["hair"]}" stroke-width="2.4" d="M12 6C24-8 26-26 18-42M20 2C32-12 34-30 27-46M8-54C0-64-10-66-22-64"/></g>')


def seated(c, level=0):
    """Front view, sitting. Face at (0,0), floor at y=226."""
    s = f'<g fill="none" {pen(c)}><g transform="translate(74 172) scale(1.1)">{tail(c)}</g>'
    # haunches and back paws
    s += both(f'<path fill="{c["fur"]}" d="M-46 128C-78 136-98 164-98 192C-102 196-105 199-109 201C-105 205-100 206-96 206C-98 216-92 226-80 226H-34V140z"/><path fill="{c["fur"]}" d="M-60 226H-98C-110 226-112 210-101 206C-92 200-72 200-62 208C-54 214-52 226-60 226z"/><path stroke-width="2.4" d="M-93 216v8M-82 215v9"/>')
    # chest
    s += f'<path fill="{c["fur"]}" d="M-46 50C-60 84-64 120-58 156C-54 176-46 190-36 196H36C46 190 54 176 58 156C64 120 60 84 46 50z"/>'
    # front legs
    s += both(f'<path fill="{c["fur"]}" d="M-50 132C-54 158-54 180-52 200C-56 203-58 205-61 206C-58 209-55 210-52 210C-54 220-48 227-38 227H-14C-4 227-1 217-6 210C-4 186-4 164-8 142"/><path stroke-width="2.4" d="M-37 217v8M-25 217v8"/>')
    s += f'<path stroke="{c["hair"]}" stroke-width="2.4" d="M-30 116C-28 122-24 127-19 130M30 116C28 122 24 127 19 130M-10 128C-7 134-3 138 0 140C3 138 7 134 10 128M-40 160C-39 167-37 172-34 176M40 160C39 167 37 172 34 176M-78 166C-82 172-84 178-85 184M78 166C82 172 84 178 85 184"/>'
    if level >= 2:
        cloth, trim = {2: (c["jade"], c["gold"]), 3: ("#34508a", c["gold"]), 4: ("#f0bf3f", c["red"])}[level]
        s += both(f'<path fill="{cloth}" d="M-52 58C-84 98-104 146-112 {186 if level == 2 else 204}C-86 {196 if level == 2 else 214}-56 {198 if level == 2 else 216}-28 {190 if level == 2 else 210}C-26 160-16 124 0 104V70z"/><path stroke="{trim}" stroke-width="6" d="M-107 {180 if level == 2 else 197}C-84 {189 if level == 2 else 206}-56 {191 if level == 2 else 208}-31 {184 if level == 2 else 203}C-29 160-18 128-2 110"/>')
        if level >= 3:
            s += both(f'<path stroke="{trim}" stroke-width="3" d="M-82 168C-92 168-92 154-82 154C-80 144-64 144-62 154C-52 154-52 168-62 168zM-76 162C-76 156-68 156-68 161"/>')
    if level >= 2:
        s += both(f'<path fill="{c["fur"]}" d="M-14 227H-40C-52 227-54 214-46 208C-38 202-18 202-10 208C-3 214-4 227-14 227z"/><path stroke-width="2.4" d="M-35 217v8M-23 217v8"/>')
    s += f'<path stroke="{c["red"]}" stroke-width="8" d="M-48 84C-22 106 22 106 48 84"/><circle cy="112" r="13" fill="{c["gold"]}"/><circle cy="112" r="5" fill="{c["jade"]}" stroke-width="2"/></g>'
    return s + head(c, level=level)


def leg(c, x, y):
    """One chunky leg in side view, foot on y=170."""
    return f'<path fill="{c["fur"]}" d="M{x} {y}C{x - 2} 140 {x - 1} 150 {x} 156C{x - 3} 158 {x - 5} 160 {x - 7} 160C{x - 5} 163 {x - 3} 164 {x} 164C{x} 168 {x + 3} 171 {x + 8} 171H{x + 28}C{x + 37} 171 {x + 38} 160 {x + 31} 157C{x + 31} 148 {x + 32} 140 {x + 33} {y}"/><path fill="none" stroke-width="2.200" d="M{x + 14} 164v5M{x + 23} 164v5"/>'


def coat(c, top, legs=True):
    """Side view of the short, fluffy body; lying down when legs is False."""
    floor = 150 if legs else 164
    s = leg(c, 168, 128) + leg(c, 242, 128) if legs else ""
    s += (f'<path fill="{c["fur"]}" d="M130 {top + 14}C160 {top - 4} 250 {top - 8} 284 {top + 4}C306 {top + 14} 316 {top + 34} 314 {floor - 18}C318 {floor - 14} 321 {floor - 12} 325 {floor - 11}C320 {floor - 7} 315 {floor - 5} 310 {floor - 5}'
          f'C300 {floor + 2} 286 {floor + 2} 278 {floor - 3}C270 {floor + 3} 256 {floor + 3} 249 {floor - 3}C240 {floor + 3} 226 {floor + 3} 219 {floor - 3}C210 {floor + 3} 196 {floor + 3} 189 {floor - 3}C178 {floor + 2} 150 {floor + 2} 128 {floor - 6}z"/>'
          f'<path fill="{c["cream"]}" stroke="none" d="M182 {top + 1}C222 {top - 5} 262 {top - 5} 284 {top + 5.5}C296 {top + 12} 303 {top + 20} 306 {top + 28}C296 {top + 24} 290 {top + 30} 282 {top + 26}C272 {top + 32} 262 {top + 24} 252 {top + 28}C240 {top + 30} 230 {top + 22} 220 {top + 24}C204 {top + 22} 190 {top + 14} 182 {top + 1}z"/>'
          f'<path fill="none" stroke="{c["hair"]}" stroke-width="2.300" d="M206 {top + 38}q5 7 12 9M250 {top + 40}q5 7 12 9M284 {top + 40}q3 7 9 9M176 {top + 32}q5 7 12 9"/>')
    if legs:
        return s + leg(c, 134, 132) + leg(c, 272, 132)
    # stretched out: front paws forward, a back paw behind
    return s + f'<path fill="{c["fur"]}" d="M284 166C278 154 290 148 306 150C326 150 340 154 340 160C340 166 334 167 326 167z"/><path fill="{c["fur"]}" d="M58 166C46 165 46 149 60 148C90 144 130 142 160 148V163C140 168 90 166 58 166z"/><path fill="none" stroke-width="2.200" d="M64 157v7M75 157v7M322 156v8"/>'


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
                   ".ball{animation:ba .6s cubic-bezier(.2,.6,.4,1) infinite alternate}@keyframes ba{to{transform:translateY(-46px)}}")
    s = f'<g {pen(c, 2.6)}><g transform="translate(290 100) scale(-.95 .95)">{tail(c)}</g>'
    s += coat(c, 88) + cloak(c, level, 88) + f'</g><g class="hd"><g transform="translate(112 84) scale(.72)">{head(c, level=level)}</g></g>'
    # the brown and red rope toy
    s += f'<g class="ball"><g transform="translate(19 158) rotate(-10) scale(.56)" {pen(c, 2.6)}><path fill="#d9dbe4" d="M-32-5C-40-14-48-17-56-15C-53-11-53-9-59-7C-55-4-55-1-60 2C-54 4-53 7-55 12C-46 13-38 9-32 5zM32-5C40-14 48-17 56-15C53-11 53-9 59-7C55-4 55-1 60 2C54 4 53 7 55 12C46 13 38 9 32 5z"/><path fill="none" stroke="#9a9fb0" stroke-width="2" d="M-37-3L-51-8M-37 3L-50 5M37-3L51-8M37 3L50 5"/><ellipse cx="-30" rx="7" ry="9" fill="#d9dbe4"/><ellipse cx="30" rx="7" ry="9" fill="#d9dbe4"/><rect x="-25" y="-15" width="50" height="30" rx="7" fill="#b97a3d"/><path fill="none" stroke="{c["red"]}" stroke-width="5" d="M-20-12V12M20-12V12"/></g></g>'
    return css, s


def sleeping(c, level=0):
    css = (".br{transform-origin:220px 170px;animation:br 3.4s ease-in-out infinite alternate}@keyframes br{to{transform:scaleY(1.04)}}"
           ".z{animation:z 5s linear infinite;opacity:0}@keyframes z{0%{transform:translate(0,14px);opacity:0}25%,60%{opacity:1}100%{transform:translate(12px,-22px);opacity:0}}")
    s = f'<g {pen(c, 2.6)}><g class="br"><g transform="translate(292 122) scale(-.8 .8) rotate(-24)">{tail(c, "")}</g><g transform="translate(0 6)">{coat(c, 100, False)}{cloak(c, level, 100)}</g></g></g>'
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
