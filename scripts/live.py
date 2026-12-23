"""Redraws the live parts of the README: palace banner, harbour, activity panel and closing wall.

Wide pieces also have a "-phone" version, 600 units across, so the lettering stays readable.

Palace: sky follows the time of day in Warwick, the tree follows the season, and
extra lanterns come out for Lunar New Year and the Mid-Autumn Festival.
Activity: 30 days of contributions, current streak and the palace rank it earns.
The shih tzu dresses for that rank in both.
Needs GITHUB_TOKEN; run by .github/workflows/activity.yml.
"""
import datetime as dt
import json
import os
import random
import urllib.request
from zoneinfo import ZoneInfo

from art import BLINK, DOG, ROOT, SKY, T, bloom, fret, head, pen, playing, seal, seated, sleeping, svg, text, width
from cards import vessel

USER = "crystalng2005"
DAYS = 30
RANKS = [(0, "Palace Puppy"), (3, "Garden Keeper"), (7, "Gate Guardian"), (14, "Court Scholar"), (30, "Imperial Lion Dog")]
NEW_YEAR = {2027: (2, 6), 2028: (1, 26), 2029: (2, 13), 2030: (2, 3), 2031: (1, 23)}
MID_AUTUMN = {2027: (9, 15), 2028: (10, 3), 2029: (9, 22), 2030: (9, 12)}

HELLO = {"dawn": "Good morning", "day": "Hello", "dusk": "Good evening", "night": "Good evening"}


def moment(now):
    """(time of day, season, festival) for a Warwick local time."""
    h = now.hour
    part = "dawn" if 5 <= h < 9 else "day" if 9 <= h < 17 else "dusk" if 17 <= h < 20 else "night"
    season = ("winter", "spring", "summer", "autumn")[now.month % 12 // 3]
    festival = None
    for name, table, before, after in (("new year", NEW_YEAR, 3, 15), ("mid-autumn", MID_AUTUMN, 2, 2)):
        if now.year in table:
            gap = (now.date() - dt.date(now.year, *table[now.year])).days
            if -before <= gap < after:
                festival = name
    return part, season, festival


def lantern(c, x, y, k, delay, lit):
    glow = '<circle cy="38" r="44" fill="#ffcf6b" opacity=".28"/>' if lit else ""
    return (f'<g transform="translate({x} {y}) scale({k})"><g class="sway" style="animation-delay:-{delay}s">{glow}<path d="M0-14V14M0 64V74M-5 74V92M0 74V96M5 74V92" fill="none" stroke="{c["gold"]}" stroke-width="3" stroke-linecap="round"/>'
            f'<ellipse cy="38" rx="28" ry="23" fill="{c["red"]}" {pen(c, 3)}/><path d="M-11 16C-17 30-17 46-11 60M11 16C17 30 17 46 11 60M0 15V61" fill="none" stroke="#8f2419" stroke-width="2.500"/><rect x="-13" y="10" width="26" height="7" rx="2" fill="{c["gold"]}" {pen(c, 2.5)}/><rect x="-13" y="59" width="26" height="7" rx="2" fill="{c["gold"]}" {pen(c, 2.5)}/></g></g>')


def roof(c, cx, y, half, h, snow):
    """One sweeping tiled roof: ridge at y, eaves at y+h with upturned corners."""
    top = half * .62
    d = (f"M{cx - top} {y}C{cx - top - 10} {y + h * .5} {cx - half * .86} {y + h * .82} {cx - half - 14} {y + h * .62}C{cx - half - 6} {y + h * .95} {cx - half * .9} {y + h} {cx - half * .8} {y + h}"
         f"H{cx + half * .8}C{cx + half * .9} {y + h} {cx + half + 6} {y + h * .95} {cx + half + 14} {y + h * .62}C{cx + half * .86} {y + h * .82} {cx + top + 10} {y + h * .5} {cx + top} {y}z")
    s = f'<path d="{d}" fill="{c["gold"]}" {pen(c)}/>'
    n = int(half / 13)
    s += '<path d="' + "".join(f"M{cx + top * i / n:.1f} {y + 6}Q{cx + top * i / n * 1.04:.1f} {y + h * .6:.1f} {cx + half * .82 * i / n:.1f} {y + h - 4:.1f}" for i in range(-n + 1, n)) + '" fill="none" stroke="#a8741d" stroke-width="2"/>'
    s += f'<rect x="{cx - top - 7}" y="{y - 9}" width="{2 * top + 14}" height="11" rx="3" fill="{c["gold"]}" {pen(c)}/>'
    for m in (-1, 1):
        s += f'<path transform="translate({cx + m * (top + 2)} {y - 9}) scale({m} 1)" d="M-8 0C-8-10 2-12 2-20C10-16 12-6 8 0z" fill="{c["gold"]}" {pen(c, 2.6)}/>'
    if snow:
        s += f'<path d="M{cx - top - 9} {y - 7}C{cx - top * .5} {y - 19} {cx + top * .5} {y - 19} {cx + top + 9} {y - 7}C{cx + top * .7} {y} {cx + top * .5} {y - 5} {cx + top * .2} {y - 2}C{cx} {y + 2} {cx - top * .4} {y - 5} {cx - top - 9} {y - 7}z" fill="#fff" {pen(c, 2.2)}/>'
    return s


def cloud(x, y, k, fill, line, cls):
    """An auspicious cloud: stacked curls with a trailing tail."""
    return (f'<g class="{cls}"><g transform="translate({x} {y}) scale({k})"><path d="M-70 14H60C78 14 80-8 62-9C62-26 38-32 28-20C18-40-14-38-18-18C-34-28-52-14-44 0C-54 0-62 4-70 14z" fill="{fill}" stroke="{line}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M-32 4C-32-8-16-8-16 2C-16 8-24 8-24 3M10 0C10-16 32-16 32-2C32 8 20 8 20 1" fill="none" stroke="{line}" stroke-width="3" stroke-linecap="round"/></g></g>')


def branch(c, season):
    """Tree reaching in from the upper right of the gate."""
    r = random.Random(4)
    s = f'<g fill="none" stroke="#5b4036" stroke-linecap="round"><path d="M1136 176C1100 150 1070 154 1040 126C1020 108 1000 106 976 104" stroke-width="9"/><path d="M1086 152C1070 176 1060 182 1040 192M1040 126C1034 104 1022 92 1012 84M1112 160C1104 130 1094 118 1080 104" stroke-width="5"/></g>'
    spots = [(976, 104), (996, 103), (1012, 84), (1020, 112), (1028, 100), (1040, 126), (1040, 192), (1054, 184), (1062, 144), (1070, 172), (1080, 104), (1088, 120), (1098, 142), (1106, 160), (1086, 158), (1120, 168)]
    for x, y in spots:
        for _ in range(1 if season == "winter" else 3):
            a, b, turn = x + r.randint(-11, 11), y + r.randint(-10, 10), r.randint(0, 359)
            if season in ("spring", "winter"):
                petal, heart = ("#f4b6c2", "#c94f6d") if season == "spring" else ("#d8455a", "#f3c45a")
                s += f'<g transform="translate({a} {b}) rotate({turn})">' + "".join(f'<circle r="4.600" cy="-5" transform="rotate({i * 72})" fill="{petal}"/>' for i in range(5)) + f'<circle r="2.600" fill="{heart}"/></g>'
            else:
                shade = r.choice(["#5f9c6d", "#7bb07a", "#4a8560"] if season == "summer" else ["#d9642f", "#c0392b", "#e2a03b"])
                s += f'<path transform="translate({a} {b}) rotate({turn})" d="M0-11C8-5 8 5 0 11C-8 5-8-5 0-11z" fill="{shade}"/>'
    if season == "winter":
        s += '<path d="M1132 170C1100 145 1070 148 1042 121C1022 103 1000 100 978 99" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'
    return s


def drift(season, lo=560, hi=1190):
    """Petals, leaves or snow falling through the gate."""
    r = random.Random(9)
    fill = {"spring": ["#f4b6c2"], "summer": ["#7bb07a"], "autumn": ["#d9642f", "#e2a03b"], "winter": ["#ffffff"]}[season]
    s = ""
    for i in range({"summer": 6, "winter": 36}.get(season, 16)):
        t = r.uniform(9, 16)
        shape = f'<circle r="{r.uniform(2, 4):.1f}"' if season == "winter" else '<path d="M0-7C6-3 6 3 0 7C-6 3-6-3 0-7z"'
        s += f'<g transform="translate({r.randint(lo, hi)} 0)"><g class="fall" style="animation-duration:{t:.1f}s;animation-delay:-{r.uniform(0, t):.1f}s">{shape} fill="{r.choice(fill)}"/></g></g>'
    return s


def hall(c, cx, base, k, night, snow, wings=True):
    """The main hall: two sweeping roofs over red columns and lattice doors."""
    s = f'<g transform="translate({cx} {base}) scale({k}) translate(-900 -416)">'
    if wings:
        for m in (-1, 1):
            x = 900 + m * 212
            s += f'<rect x="{x - 78}" y="306" width="156" height="110" fill="{"#e9b04f" if night else "#8f2a1e"}" {pen(c)}/>'
            s += f'<path d="' + "".join(f"M{x + q} 322V404" for q in range(-60, 61, 20)) + f'M{x - 78} 346H{x + 78}M{x - 78} 376H{x + 78}" stroke="{"#b5521f" if night else "#c8573f"}" stroke-width="3"/>'
            for q in (-78, 58):
                s += f'<rect x="{x + q}" y="318" width="20" height="98" fill="{c["red"]}" {pen(c)}/>'
            s += f'<rect x="{x - 82}" y="304" width="164" height="16" fill="{c["jade"]}" {pen(c)}/>' + roof(c, x, 258, 100, 48, snow)
    s += f'<rect x="820" y="140" width="160" height="30" fill="{c["jade"]}" {pen(c)}/>' + roof(c, 900, 92, 112, 52, snow)
    s += f'<rect x="776" y="212" width="248" height="204" fill="{"#ffcf6b" if night else "#8f2a1e"}" {pen(c)}/>'
    s += '<path d="' + "".join(f"M{x} 236V414" for x in range(792, 1020, 16)) + "".join(f"M776 {y}H1024" for y in range(252, 412, 16)) + f'" fill="none" stroke="{"#b5521f" if night else "#c8573f"}" stroke-width="3"/>'
    s += f'<rect x="770" y="212" width="260" height="22" fill="{c["jade"]}" {pen(c)}/>' + fret(778, 217, 10, 3, c["gold"], 2) + roof(c, 900, 160, 168, 56, snow)
    for x in (778, 1000):
        s += f'<rect x="{x}" y="234" width="22" height="182" fill="{c["red"]}" {pen(c)}/><rect x="{x - 4}" y="404" width="30" height="12" fill="{c["fur"]}" {pen(c)}/>'
    return s + "</g>"


def skyline(fill, y, spots):
    """Silhouettes of rooftops further off."""
    s = ""
    for x, k in spots:
        s += f'<path transform="translate({x} {y}) scale({k})" d="M-44-62H44C48-44 62-32 88-34C82-22 74-18 66-18H56V60H-56V-18H-66C-74-18-82-22-88-34C-62-32-48-44-44-62zM-30-92H30C32-80 42-72 60-74C56-64 50-62 44-62H-44C-50-62-56-64-60-74C-42-72-32-80-30-92z"/>'
    return f'<g fill="{fill}">{s}</g>'


def mist(y, cls, opacity):
    d = f"M-200 {y}C-120 {y - 34} -60 {y - 6} 0 {y - 14}C90 {y - 44} 170 {y - 8} 250 {y - 12}C340 {y - 42} 430 {y - 4} 520 {y - 12}C610 {y - 38} 700 {y - 6} 800 {y - 14}C900 {y - 40} 1000 {y - 8} 1090 {y - 12}C1180 {y - 38} 1280 {y - 10} 1400 {y}V{y + 26}H-200z"
    return f'<path class="{cls}" d="{d}" fill="#fff" opacity="{opacity}"/>'


def door(c, w, h):
    """Left leaf of the palace gate: nine rows of gold studs and a lion-dog knocker."""
    kx, ky, cols = w - 92, h / 2, 9 if w > 400 else 5
    s = f'<rect width="{w}" height="{h}" fill="{c["red"]}" stroke="{c["o"]}" stroke-width="6"/><rect x="18" y="18" width="{w - 36}" height="{h - 36}" fill="none" stroke="#8f2419" stroke-width="5"/>'
    for i in range(cols):
        for j in range(9):
            x, y = 62 + i * (w - 124) / (cols - 1), 62 + j * (h - 124) / 8
            if abs(x - kx) > 72 or abs(y - ky) > 92:
                s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="{c["gold"]}" stroke="{c["o"]}" stroke-width="3"/><circle cx="{x - 4:.1f}" cy="{y - 4:.1f}" r="4" fill="#fbe3a6"/>'
    return s + f'<g transform="translate({kx} {ky})" {pen(c, 3.5)}><circle r="50" fill="{c["gold"]}"/><circle r="37" fill="none" stroke="#a8741d"/><path d="M-20-10h.1M20-10h.1" stroke-width="12"/><path d="M-9 2C-6-3 6-3 9 2C8 9-8 9-9 2z" fill="{c["o"]}"/><path d="M-22 18C-12 8-6 10 0 14C6 10 12 8 22 18" fill="none"/><circle cy="44" r="30" fill="none" stroke="{c["o"]}" stroke-width="13"/><circle cy="44" r="30" fill="none" stroke="{c["gold"]}" stroke-width="7"/></g>'


def nametag(c, phone):
    """A paper label and an arrow introducing Peanut."""
    if phone:
        box, words = (32, 688, 182, 78), text(123, 720, "That’s my dog,", 21.5, c["o"], "600", True) + text(123, 751, "Peanut!", 30, c["red"], "serif", True)
        line, tip = "M136 688C136 660 152 646 190 648", "M176 635L192 648L177 662"
    else:
        box = (150, 398, 342, 56)
        x = 321 - (width("That’s my dog, ", 26, "600") + width("Peanut!", 30, "serif")) / 2
        words = text(x, 435, "That’s my dog,", 26, c["o"], "600") + text(x + width("That’s my dog, ", 26, "600"), 435, "Peanut!", 30, c["red"], "serif")
        line, tip = "M490 428C562 466 664 456 738 406", "M716 404L740 405L732 428"
    x, y, w, h = box
    arrow = "".join(f'<path d="{line}{tip}" fill="none" stroke="{colour}" stroke-width="{size}" stroke-linecap="round" stroke-linejoin="round"/>' for colour, size in ((c["o"], 13), ("#fff6e4", 6.5)))
    return (f'<g class="tag"><g class="nudge">{arrow}</g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#fff6e4" {pen(c)}/>'
            f'<rect x="{x + 6}" y="{y + 6}" width="{w - 12}" height="{h - 12}" rx="3" fill="none" stroke="{c["gold"]}" stroke-width="2"/>{words}</g>')


MOVES = (".sway{animation:sw 3.6s ease-in-out infinite alternate}@keyframes sw{from{transform:rotate(-5deg)}to{transform:rotate(5deg)}}"
         ".c1{animation:c1 30s ease-in-out infinite alternate}@keyframes c1{from{transform:translateX(-60px)}to{transform:translateX(70px)}}"
         ".c2{animation:c2 38s ease-in-out infinite alternate}@keyframes c2{from{transform:translateX(70px)}to{transform:translateX(-70px)}}"
         ".c3{animation:c3 24s ease-in-out infinite alternate}@keyframes c3{from{transform:translateX(-14px)}to{transform:translateX(22px)}}")


def paving(night, snow):
    if snow:
        return "#aab6d0" if night else "#e9eef2"
    return "#6d7391" if night else "#e6d5bd"


def courtyard(part, season, festival=None, phone=False):
    """Everything behind the shih tzu, from the stars down to his cushion."""
    c = DOG
    _, low, hill, orb, puff = SKY[part]
    night, snow = part == "night", season == "winter"
    s = f'<rect y="270" width="1200" height="330" fill="{low}"/>'
    if night:
        r = random.Random(3)
        s += '<g fill="#f7ecc6">' + "".join(f'<circle cx="{r.randint(650, 1150)}" cy="{r.randint(94 if phone else 36, 270)}" r="{r.choice([1.5, 2, 2.8])}"/>' for _ in range(32)) + "</g>"
    s += f'<circle cx="1046" cy="{112 if part in ("day", "night") else 168}" r="{62 if festival == "mid-autumn" else 42}" fill="{orb}"/>'
    s += f'<path transform="translate(0 46)" d="M0 350C60 292 130 300 190 336C260 270 340 276 410 332C480 286 560 280 620 330C700 262 800 266 900 330C980 280 1090 276 1200 340V600H0z" fill="{hill}"/>'
    far, near = {"dawn": ("#cf9488", "#b0695e"), "day": ("#8bb3ad", "#5f938b"), "dusk": ("#a15c57", "#7d3f41"), "night": ("#22305a", "#101a33")}[part]
    s += skyline(far, 402, ((110, .8), (300, 1), (480, .8), (1130, .8))) + mist(436, "c1", .5 if not night else .16)
    s += skyline(near, 456, ((30, 1), (200, .85), (392, 1.05), (560, .8))) + mist(492, "c2", .75 if not night else .2)
    if not phone:
        s += cloud(690, 72, .5, puff, c["gold"], "c3")
    s += hall(c, 850, 466, 1.12, night, snow)
    # marble terrace, steps and courtyard
    s += f'<rect y="514" width="1200" height="90" fill="{paving(night, snow)}"/><path d="M0 550H1200M0 582H1200M120 514L60 600M300 514L260 600M480 514L460 600M1080 514L1130 600" stroke="{c["o"]}" stroke-opacity=".22" stroke-width="2.500"/>'
    s += f'<rect x="470" y="464" width="760" height="52" fill="{c["fur"]}" {pen(c)}/><rect x="462" y="458" width="768" height="12" fill="{c["fur"]}" {pen(c)}/>' + fret(486, 482, 29, 4, c["red"], 2.5)
    s += "".join(f'<rect x="{730 - i * 16}" y="{470 + i * 18}" width="{240 + i * 32}" height="19" fill="{c["fur"]}" {pen(c)}/>' for i in range(5))
    s += lantern(c, 664, 288, .95, 1.1, night) + lantern(c, 1036, 288, .95, 2.4, night)
    s += f'<g transform="translate(66 -26)">{branch(c, season)}</g>'
    s += f'<path d="M744 548C732 548 728 574 744 576H956C972 574 968 548 956 548z" fill="{c["red"]}" {pen(c)}/><path d="M760 562H940" stroke="{c["gold"]}" stroke-width="4" stroke-dasharray="2 9" stroke-linecap="round"/>'
    return s


def palace(part, season, festival, level, phone=False):
    c = DOG
    # the phone view is portrait: lettering above, the same courtyard shifted below it
    W, H, dx, dy = (600, 878, -550, 278) if phone else (1200, 600, 0, 0)
    sky, night = SKY[part][0], part == "night"
    ink, sub = ("#fff6e4", "#cfd6ea") if night else ("#2a1d1a", "#4d3b36")
    css = BLINK + MOVES + (".tail{animation:ta 2.4s ease-in-out infinite alternate}@keyframes ta{from{transform:rotate(-3deg)}to{transform:rotate(7deg)}}"
                   ".fall{animation:fa 12s linear infinite}@keyframes fa{from{transform:translate(20px,-10px) rotate(0)}to{transform:translate(-80px,"
                   f"{H + 30}px) rotate(300deg)}}}}"
                   # the resting state is open, so the gate never hides the page if animation is unavailable
                   ".dl,.dr{transform:scaleX(.07);animation:open 2.8s .7s cubic-bezier(.6,0,.2,1) both}"
                   f".dr{{transform-origin:{W}px 0;animation-name:openr;transform:scaleX(-.07)}}"
                   "@keyframes open{from{transform:scaleX(1)}to{transform:scaleX(.07)}}@keyframes openr{from{transform:scaleX(-1)}to{transform:scaleX(-.07)}}"
                   ".rise{animation:rise 1.2s 2.3s ease-out both}@keyframes rise{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}"
                   "@media (prefers-reduced-motion:reduce){.dl,.dr,.rise,.tag{animation:none!important}}"
                   ".tag{animation:rise .9s 3.4s ease-out both}.nudge{animation:nu .9s ease-in-out infinite alternate}@keyframes nu{to{transform:translate(6px,-2px)}}")
    s = f'<defs><clipPath id="view"><rect width="{W}" height="{H}" rx="10"/></clipPath></defs><g clip-path="url(#view)"><rect width="{W}" height="{H}" fill="{sky}"/><g transform="translate({dx} {dy})">{courtyard(part, season, festival, phone)}'
    s += f'<g transform="translate(850 366) scale(.83)">{seated(c, level)}</g></g>' + (drift(season, 40, 640) if phone else drift(season))
    if festival and phone:
        s += '<path d="M20 26C160 60 440 60 580 26" fill="none" stroke="#8f2419" stroke-width="3"/>' + "".join(lantern(c, x, y, .4, i * .7, True) for i, (x, y) in enumerate(((90, 40), (195, 49), (300, 52), (405, 49), (510, 40))))
    elif festival:
        s += '<path d="M40 26C240 52 420 52 600 28C780 52 960 52 1160 26" fill="none" stroke="#8f2419" stroke-width="3"/>' + "".join(lantern(c, x, y, .36, i * .7, True) for i, (x, y) in enumerate(((130, 38), (250, 46), (370, 47), (490, 41), (710, 41), (830, 47), (950, 46), (1070, 38))))
    # lettering
    hello = HELLO[part] + (", and happy Lunar New Year" if festival == "new year" else ", and happy Mid-Autumn Festival" if festival else " from Warwick")
    lines = (("3rd year CS", "at the University of Warwick"), ("Secretary", "of UWCS"), ("Former Intern", "at WMG"))
    if phone:
        t = text(42, 116, hello, 22 if festival else 27, ink, "600") + text(38, 194, "I’m Crystal", 88, ink, "serif")
        for i, (a, b) in enumerate(lines):
            t += text(42, 244 + i * 40, a, 26.5, ink, "600") + text(42 + width(a + " ", 26.5, "600"), 244 + i * 40, b, 26.5, sub)
        s += f'<g class="rise">{t}</g>' + seal(40, H - 78, 58, c)
    else:
        top = 34 if festival else 0
        t = text(80, 98 + top, hello, 27, ink, "600") + text(75, 184 + top * .8, "I’m Crystal", 94 - top * .4, ink, "serif")
        for i, (a, b) in enumerate(lines):
            y = 240 + top * .3 + i * (40 if not festival else 38)
            t += text(80, y, a, 28, ink, "600") + text(80 + width(a + " ", 28, "600"), y, b, 28, sub)
        s += f'<g class="rise">{t}</g>' + seal(64, 520, 58, c)
    s += nametag(c, phone)
    s += f'<g class="dl">{door(c, W / 2, H + 20)}</g><g class="dr"><g transform="translate({W} 0)">{door(c, W / 2, H + 20)}</g></g>'
    s += f'<rect width="{W}" height="26" fill="{c["jade"]}" {pen(c)}/>' + fret(12, 6, W // 24 - 1, 4, c["gold"], 2.5) + f'</g><rect x="1.500" y="1.500" width="{W - 3}" height="{H - 3}" rx="10" fill="none" stroke="{c["o"]}" stroke-width="3"/>'
    when = {"dawn": "at dawn", "day": "by day", "dusk": "at dusk", "night": "at night"}[part]
    return svg(W, H, f"I’m Crystal. Palace gates open onto an imperial Chinese courtyard {when} in {season}, where a shih tzu waits on the steps. An arrow points to him: That’s my dog, Peanut!", css, s)


def fetch():
    end = dt.datetime.now(dt.timezone.utc)
    query = """query($u:String!,$f:DateTime!,$t:DateTime!){user(login:$u){contributionsCollection(from:$f,to:$t){
      contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"""
    variables = {"u": USER, "f": (end - dt.timedelta(days=364)).isoformat(), "t": end.isoformat()}
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": query, "variables": variables}).encode(),
        {"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"], "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if data.get("errors"):
        raise SystemExit(f"GitHub API error: {data['errors']}")
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return sorted((dt.date.fromisoformat(d["date"]), d["contributionCount"]) for w in weeks for d in w["contributionDays"])


def streak(days):
    """Consecutive days with contributions; today may still be empty."""
    counts = [n for _, n in days]
    if counts and not counts[-1]:
        counts.pop()
    run = 0
    while counts and counts.pop():
        run += 1
    return run


def rank_level(run):
    return max(i for i, (need, _) in enumerate(RANKS) if run >= need)


def garden(c, season):
    """Peonies, bamboo or plum blossom beside the shih tzu, by season."""
    petal = {"spring": "#ee9fb0", "summer": "#e8637a", "autumn": "#e2a03b", "winter": "#d8455a"}[season]
    s = f'<g fill="none" stroke="{c["jade"]}" stroke-linecap="round"><path d="M392 172V40M412 172V66" stroke-width="7"/><path d="M386 84H398M386 128H398M406 104H418M406 142H418" stroke="{c["o"]}" stroke-opacity=".6" stroke-width="2.500"/></g>'
    s += "".join(f'<path transform="translate({x} {y}) rotate({a})" d="M0 0C10-8 26-8 36 0C26 7 10 7 0 0z" fill="{c["jade"]}"/>' for x, y, a in ((394, 60, -28), (390, 60, 206), (394, 96, 16), (390, 104, 196), (414, 78, -20), (414, 118, 20)))
    return s + "".join(f'<path d="M{x} 172V{y}" stroke="{c["jade"]}" stroke-width="4"/>' + bloom(x, y, k, petal, c["gold"]) for x, y, k in ((372, 146, .8), (402, 152, .95), (428, 144, .75)))


def activity(c, history, season, phone=False):
    """history: [(date, count)], oldest first."""
    run, days = streak(history), history[-DAYS:]
    level = rank_level(run)
    rank = RANKS[level][1]
    active = [d for d, n in days if n]
    awake = bool(active) and (days[-1][0] - active[-1]).days <= 2
    css, dog = playing(c, level) if awake else sleeping(c, level)
    s = f'<g transform="translate(24 70)">{garden(c, season)}<path d="M-6 172H438" stroke="{c["line"]}" stroke-width="3" stroke-linecap="round"/>{dog}</g>'
    s += text(18, 292, f"Rank: {rank}", 26, c["ink"], "serif")
    for i in range(len(RANKS)):
        on = i <= level
        s += f'<g transform="translate({34 + i * 34} 322)"><path d="M0-13V-9M0 9V16" stroke="{c["line"]}" stroke-width="2.500"/><ellipse rx="12" ry="9.500" fill="{c["red"] if on else "none"}" stroke="{c["red"] if on else c["ring"]}" stroke-width="2.500"/></g>'
    nxt = f"{RANKS[level + 1][0] - run} more for {RANKS[level + 1][1]}" if level + 1 < len(RANKS) else "Highest rank in the palace"
    s += text(204, 329, nxt, 19, c["sub"])
    if phone:
        s = f'<g transform="translate(24 -56) scale(1.18)">{s}</g><g transform="translate(0 356)">'
    x0, x1, base, top = (22, 578, 284, 112) if phone else (500, 1180, 284, 112)
    total = sum(n for _, n in days)
    line = f"{total} contribution{'' if total == 1 else 's'}"
    s += text(x0, 52, line, 34, c["ink"], "serif") + text(x0 + width(line + " ", 34, "serif"), 52, f"in the last {len(days)} days", 26, c["sub"])
    now = f"{run}-day streak" if run else "No current streak"
    s += text(x0, 86, now, 24, c["acc"], "600")
    if len(history) > DAYS:
        best = longest = 0
        for _, n in history:
            best = best + 1 if n else 0
            longest = max(longest, best)
        rest = f"· longest {longest} days · {sum(n for _, n in history)} this past year"
        x = x0 + width(now + " ", 24, "600")
        s += text(x, 86, rest, min(22, 22 * (x1 - x) / width(rest, 22)), c["sub"])
    peak, step = max(max(n for _, n in days), 1), (x1 - x0) / len(days)
    for i, (d, n) in enumerate(days):
        x, h = x0 + i * step, n / peak * (base - top)
        if n:
            s += f'<path d="M{x + 3:.1f} {base}V{base - h:.1f}H{x + step - 3:.1f}V{base}z" fill="{c["red"] if d == active[-1] else c["line"]}"/>'
        else:
            s += f'<circle cx="{x + step / 2:.1f}" cy="{base - 5}" r="2.500" fill="{c["ring"]}"/>'
    s += f'<path d="M{x0} {base + 2}H{x1}" stroke="{c["ink"]}" stroke-width="2.500" stroke-linecap="round"/>'
    first, last = (f"{d.day} {d:%b}" for d in (days[0][0], days[-1][0]))
    s += text(x0, 314, first, 20, c["sub"]) + text(x1 - width(last, 20), 314, last, 20, c["sub"])
    mood = "playing after recent work" if awake else "napping until the next commit"
    if phone:
        s += "</g>"
    return svg(*((600, 686) if phone else (1200, 346)), f"{line} in the last {len(days)} days, {run}-day streak, palace rank {rank}. The shih tzu is {mood}.", css, s)


def wall(level, phone=False):
    """The palace wall that closes the page, with the shih tzu looking over it."""
    c, W, H = DOG, 600 if phone else 1200, 276
    x = 300 if phone else 230
    css = BLINK + ".peek{animation:pk 5s ease-in-out infinite alternate}@keyframes pk{0%,25%{transform:translateY(30px)}60%,100%{transform:translateY(0)}}"
    s = f'<defs><clipPath id="over"><rect y="-26" width="{W}" height="158"/></clipPath></defs><g transform="translate(0 26)"><g clip-path="url(#over)"><g class="peek"><g transform="translate({x} 76) scale(.76)">{head(c, level=level)}</g></g></g>'
    s += f'<rect x="3" y="140" width="{W - 6}" height="106" fill="{c["red"]}" {pen(c)}/><rect x="3" y="226" width="{W - 6}" height="20" fill="{c["fur"]}" {pen(c)}/>'
    s += f'<path d="M3 156V128L14 116H{W - 14}L{W - 3} 128V156z" fill="{c["gold"]}" {pen(c)}/>'
    s += "".join(f'<path d="M{q} 118V146" stroke="#a8741d" stroke-width="2.500"/><circle cx="{q + 10}" cy="152" r="8.500" fill="{c["gold"]}" {pen(c, 2.5)}/>' for q in range(12, W - 20, 20))
    s += f'<rect x="3" y="110" width="{W - 6}" height="10" rx="3" fill="{c["gold"]}" {pen(c)}/>'
    for m in (-1, 1):
        s += f'<ellipse cx="{x + m * 56}" cy="112" rx="21" ry="15" fill="{c["fur"]}" {pen(c, 2.6)}/><path d="M{x + m * 56 - 6} 113v10M{x + m * 56 + 6} 113v10" stroke="{c["o"]}" stroke-width="2.400" stroke-linecap="round"/>'
    s += text(W / 2, 205, "Thank you for visiting", 36 if phone else 34, "#fff6e4", "serif", True)
    if not phone:
        s += fret(60, 184, 10, 5, c["gold"], 2.5) + fret(840, 184, 10, 5, c["gold"], 2.5)
    s += "</g>"
    return svg(W, H, "Thank you for visiting. The shih tzu peeks over the palace wall.", css, s)


if __name__ == "__main__":
    contributions = fetch()
    scene = moment(dt.datetime.now(ZoneInfo("Europe/London")))
    level = rank_level(streak(contributions))
    for size, phone in (("", False), ("-phone", True)):
        art = {f"palace-gate{size}": palace(*scene, level, phone), f"wall{size}": wall(level, phone)}
        for theme, colours in T.items():
            art[f"activity{size}-{theme}"] = activity(colours, contributions, scene[1], phone)
            art[f"card-wmg{size}-{theme}"] = vessel(colours, scene[0], phone)
        for name, drawing in art.items():
            (ROOT / f"assets/{name}.svg").write_text(drawing, encoding="utf-8")
