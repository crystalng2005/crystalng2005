"""Redraws the live parts of the README: the palace banner and the activity panel.

Palace: sky follows the time of day in Warwick, the tree follows the season, and
extra lanterns come out for Lunar New Year and the Mid-Autumn Festival.
Activity: 30 days of contributions, current streak and the palace rank it earns.
Needs GITHUB_TOKEN; run by .github/workflows/activity.yml.
"""
import datetime as dt
import json
import os
import random
import urllib.request
from zoneinfo import ZoneInfo

from art import BLINK, ROOT, T, fret, pen, playing, seal, seated, sleeping, svg, text, width

USER = "crystalng2005"
DAYS = 30
RANKS = [(0, "Palace Puppy"), (3, "Garden Keeper"), (7, "Gate Guardian"), (14, "Court Scholar"), (30, "Imperial Lion Dog")]
NEW_YEAR = {2027: (2, 6), 2028: (1, 26), 2029: (2, 13), 2030: (2, 3), 2031: (1, 23)}
MID_AUTUMN = {2027: (9, 15), 2028: (10, 3), 2029: (9, 22), 2030: (9, 12)}

SKY = {  # sky, lower sky, far hills, sun or moon, cloud
    "dawn": ("#f7d9c4", "#fbead9", "#dfae9f", "#f0935f", "#fff6ec"),
    "day": ("#cfe5ea", "#e9f3f1", "#a9c9c4", "#f3c45a", "#ffffff"),
    "dusk": ("#e9a57e", "#f6cf9f", "#b9736a", "#d9502f", "#fbe3c8"),
    "night": ("#1d2a4a", "#2c3b61", "#16203a", "#f7ecc6", "#4a5a85"),
}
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


def drift(season):
    """Petals, leaves or snow falling through the gate."""
    r = random.Random(9)
    fill = {"spring": ["#f4b6c2"], "summer": ["#7bb07a"], "autumn": ["#d9642f", "#e2a03b"], "winter": ["#ffffff"]}[season]
    s = ""
    for i in range({"summer": 4, "winter": 26}.get(season, 12)):
        t = r.uniform(9, 16)
        shape = f'<circle r="{r.uniform(2, 4):.1f}"' if season == "winter" else '<path d="M0-7C6-3 6 3 0 7C-6 3-6-3 0-7z"'
        s += f'<g transform="translate({r.randint(690, 1130)} 0)"><g class="fall" style="animation-duration:{t:.1f}s;animation-delay:-{r.uniform(0, t):.1f}s">{shape} fill="{r.choice(fill)}"/></g></g>'
    return s


def palace(c, part, season, festival):
    sky, low, hill, orb, puff = SKY[part]
    night, snow = part == "night", season == "winter"
    cx, cy, R = 900, 244, 212
    css = BLINK + (".tail{animation:ta 2.4s ease-in-out infinite alternate}@keyframes ta{from{transform:rotate(-3deg)}to{transform:rotate(7deg)}}"
                   ".sway{animation:sw 3.6s ease-in-out infinite alternate}@keyframes sw{from{transform:rotate(-5deg)}to{transform:rotate(5deg)}}"
                   ".c1{animation:c1 26s ease-in-out infinite alternate}@keyframes c1{from{transform:translateX(-30px)}to{transform:translateX(50px)}}"
                   ".c2{animation:c2 34s ease-in-out infinite alternate}@keyframes c2{from{transform:translateX(40px)}to{transform:translateX(-40px)}}"
                   ".fall{animation:fa 12s linear infinite}@keyframes fa{from{transform:translate(20px,10px) rotate(0)}to{transform:translate(-60px,470px) rotate(300deg)}}")
    s = f'<defs><clipPath id="gate"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath></defs>'
    # lettering
    s += text(30, 96, HELLO[part] + (", and happy Lunar New Year" if festival == "new year" else ", and happy Mid-Autumn Festival" if festival else " from Warwick"), 25, c["acc"], "600")
    s += text(26, 178, "I’m Crystal", 88, c["ink"], "serif")
    y = 236
    for a, b in (("3rd year CS", "at the University of Warwick"), ("Secretary", "of UWCS"), ("Former Intern", "at WMG")):
        s += text(30, y, a, 27, c["ink"], "600") + text(30 + width(a + " ", 27, "600"), y, b, 27, c["sub"])
        y += 41
    s += seal(30, 358, 62, c) + fret(112, 370, 13, 6, c["line"], 3)
    # view through the moon gate
    s += f'<g clip-path="url(#gate)"><rect x="680" y="20" width="440" height="450" fill="{sky}"/><rect x="680" y="190" width="440" height="280" fill="{low}"/>'
    if night:
        r = random.Random(3)
        s += '<g fill="#f7ecc6">' + "".join(f'<circle cx="{r.randint(700, 1100)}" cy="{r.randint(45, 185)}" r="{r.choice([1.5, 2, 2.6])}"/>' for _ in range(26)) + "</g>"
    big = 40 if festival == "mid-autumn" else 27
    s += f'<circle cx="{770 if part != "dusk" else 748}" cy="{98 if part in ("day", "night") else 150}" r="{big}" fill="{orb}"/>'
    s += f'<path d="M680 262C720 214 752 226 780 250C812 206 850 214 880 246C930 200 976 214 1010 248C1050 216 1090 226 1130 262V470H680z" fill="{hill}"/>'
    s += cloud(764, 150, .62, puff, c["line"], "c1") + cloud(1034, 236, .5, puff, c["line"], "c2")
    # hall
    s += f'<rect x="820" y="140" width="160" height="30" fill="{c["jade"]}" {pen(c)}/>' + roof(c, 900, 92, 112, 52, snow)
    s += f'<rect x="776" y="212" width="248" height="200" fill="{"#ffcf6b" if night else "#8f2a1e"}" {pen(c)}/>'
    s += '<path d="' + "".join(f"M{x} 236V400" for x in range(792, 1020, 16)) + "".join(f"M776 {y}H1024" for y in range(252, 400, 16)) + f'" fill="none" stroke="{"#b5521f" if night else "#c8573f"}" stroke-width="3"/>'
    s += f'<rect x="770" y="212" width="260" height="22" fill="{c["jade"]}" {pen(c)}/>' + fret(778, 217, 10, 3, c["gold"], 2) + roof(c, 900, 160, 168, 56, snow)
    for x in (778, 1000):
        s += f'<rect x="{x}" y="234" width="22" height="180" fill="{c["red"]}" {pen(c)}/><rect x="{x - 4}" y="404" width="30" height="12" fill="{c["fur"]}" {pen(c)}/>'
    s += f'<rect x="680" y="414" width="440" height="60" fill="{"#ffffff" if snow else "#efe4d4"}" {pen(c)}/>'
    s += lantern(c, 748, 236, .72, 1.1, night) + lantern(c, 1052, 236, .72, 2.4, night)
    if festival:
        s += "".join(lantern(c, x, y, .46, i * .7, True) for i, (x, y) in enumerate(((812, 242), (988, 242), (716, 214), (1084, 214))))
    s += branch(c, season) + drift(season) + "</g>"
    # gate ring
    s += f'<circle cx="{cx}" cy="{cy}" r="{R + 7}" fill="none" stroke="{c["o"]}" stroke-width="24"/><circle cx="{cx}" cy="{cy}" r="{R + 7}" fill="none" stroke="{c["red"]}" stroke-width="18"/><circle cx="{cx}" cy="{cy}" r="{R + 7}" fill="none" stroke="{c["gold"]}" stroke-width="3"/>'
    # step, cushion and shih tzu, in front of the ring
    s += f'<rect x="700" y="456" width="400" height="26" rx="4" fill="{c["fur"]}" {pen(c)}/>' + fret(709, 463, 21, 3, c["red"], 2)
    s += f'<path d="M800 434C790 434 786 456 800 458H1000C1014 456 1010 434 1000 434z" fill="{c["red"]}" {pen(c)}/><path d="M812 446H988" stroke="{c["gold"]}" stroke-width="4" stroke-dasharray="2 9" stroke-linecap="round"/>'
    s += f'<g transform="translate(900 278) scale(.72)">{seated(c)}</g>'
    when = {"dawn": "at dawn", "day": "by day", "dusk": "at dusk", "night": "at night"}[part]
    return svg(1200, 492, f"I’m Crystal. A shih tzu sits before an imperial Chinese palace {when} in {season}.", css, s)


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


def activity(c, history):
    """history: [(date, count)], oldest first."""
    run, days = streak(history), history[-DAYS:]
    level = max(i for i, (need, _) in enumerate(RANKS) if run >= need)
    rank = RANKS[level][1]
    active = [d for d, n in days if n]
    awake = bool(active) and (days[-1][0] - active[-1]).days <= 2
    css, dog = playing(c) if awake else sleeping(c)
    s = f'<g transform="translate(24 70)"><path d="M-6 172H356" stroke="{c["line"]}" stroke-width="3" stroke-linecap="round"/>{dog}</g>'
    s += text(18, 292, f"Rank: {rank}", 26, c["ink"], "serif")
    for i in range(len(RANKS)):
        on = i <= level
        s += f'<g transform="translate({34 + i * 34} 322)"><path d="M0-13V-9M0 9V16" stroke="{c["line"]}" stroke-width="2.500"/><ellipse rx="12" ry="9.500" fill="{c["red"] if on else "none"}" stroke="{c["red"] if on else c["ring"]}" stroke-width="2.500"/></g>'
    nxt = f"{RANKS[level + 1][0] - run} more for {RANKS[level + 1][1]}" if level + 1 < len(RANKS) else "Highest rank in the palace"
    s += text(204, 329, nxt, 19, c["sub"])
    x0, x1, base, top = 470, 1180, 284, 112
    total = sum(n for _, n in days)
    line = f"{total} contribution{'' if total == 1 else 's'}"
    s += text(x0, 52, line, 34, c["ink"], "serif") + text(x0 + width(line + " ", 34, "serif"), 52, f"in the last {len(days)} days", 26, c["sub"])
    now = f"{run}-day streak" if run else "No streak right now"
    s += text(x0, 86, now, 24, c["acc"], "600")
    if len(history) > DAYS:
        best = longest = 0
        for _, n in history:
            best = best + 1 if n else 0
            longest = max(longest, best)
        s += text(x0 + width(now + " ", 24, "600"), 86, f"· longest {longest} days · {sum(n for _, n in history)} contributions this past year", 22, c["sub"])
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
    return svg(1200, 346, f"{line} in the last {len(days)} days, {run}-day streak, palace rank {rank}. The shih tzu is {mood}.", css, s)


if __name__ == "__main__":
    contributions = fetch()
    scene = moment(dt.datetime.now(ZoneInfo("Europe/London")))
    for theme, colours in T.items():
        (ROOT / f"assets/palace-{theme}.svg").write_text(palace(colours, *scene), encoding="utf-8")
        (ROOT / f"assets/activity-{theme}.svg").write_text(activity(colours, contributions), encoding="utf-8")
