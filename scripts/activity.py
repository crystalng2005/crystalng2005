"""Draws assets/activity-{light,dark}.svg from the last 30 days of GitHub contributions.

The shih tzu plays if there was a contribution in the last two days and naps otherwise.
Standard library only. Needs GITHUB_TOKEN; run daily by .github/workflows/activity.yml.
Lettering uses outlines from Bricolage Grotesque (see FONT-LICENSE.txt).
"""
import datetime as dt
import html
import json
import os
import pathlib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONT = json.loads((ROOT / "scripts/glyphs.json").read_text())
USER = "crystalng2005"
DAYS = 30
T={'light':dict(bg='#ffffff',ink='#1f2430',sub='#565d6d',ring='#b9bfcc',acc='#d9822b',fur='#ffffff',tan='#c99566',tand='#a87447',suit='#e6eaf2',o='#1f2430',pl='#c5cad6',edge='#d0d5df'),
'dark':dict(bg='#0d1117',ink='#eceff4',sub='#a2aab8',ring='#4a5261',acc='#f0a04b',fur='#fbf8f3',tan='#c99566',tand='#a87447',suit='#c9d1e0',o='#1f2430',pl='#4a5261',edge='#30363d')}
RM='@media (prefers-reduced-motion:reduce){*{animation-play-state:paused!important}}'
BL='.bl{animation:bl 5.5s linear infinite;animation-delay:-1s}@keyframes bl{0%,94%,100%{transform:scaleY(1)}97%{transform:scaleY(.08)}}'


def width(s, size, w):
    f = FONT[str(w)]
    return sum(f["glyphs"][ch][0] for ch in s) * size / f["upm"]


def text(x, y, s, size, fill, w=400, mid=False):
    f = FONT[str(w)]
    k = size / f["upm"]
    if mid:
        x -= width(s, size, w) / 2
    out = ""
    for ch in s:
        adv, d = f["glyphs"][ch]
        if d:
            out += f'<path transform="translate({x:.1f} {y}) scale({k:.4f} -{k:.4f})" d="{d}"/>'
        x += adv * k
    return f'<g fill="{fill}">{out}</g>'


def head(c,asleep=False):
    o=f'stroke="{c["o"]}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"'
    s=f'<g {o}>'
    # topknot, ears, skull
    s+=f'<path fill="{c["fur"]}" d="M-13-60C-30-76-32-94-20-101C-17-93-13-92-9-91C-10-101-3-109 6-111C5-102 9-98 13-95C18-99 24-99 29-95C22-85 24-72 12-60z"/>'
    ear='M-46-54C-70-56-84-32-88-4C-91 18-93 38-86 60C-81 57-79 55-76 52C-75 60-71 66-66 71C-62 66-60 62-59 57C-55 62-51 64-46 64C-42 40-44 10-40-14z'
    s+=f'<path fill="{c["fur"]}" d="M0-64C-32-66-56-44-59-14C-62 8-61 26-52 42C-47 41-45 40-42 38C-40 48-34 56-26 61C-22 58-20 56-18 53C-13 61-6 66 1 68C7 65 12 60 16 54C19 57 22 59 27 60C34 55 40 48 42 38C45 41 48 41 52 41C61 26 62 8 59-14C56-44 32-66 0-64z"/>'
    s+=f'<path fill="{c["tan"]}" stroke="none" d="M-10-61C-36-60-55-42-57-14C-59 2-58 12-55 20C-42 22-24 16-16 2C-9-14-13-38-10-61zM10-61C36-60 55-42 57-14C59 2 58 12 55 20C42 22 24 16 16 2C9-14 13-38 10-61z"/>'
    for sc in ('','transform="scale(-1 1)"'):
        s+=f'<g {sc}><path fill="{c["tan"]}" d="{ear}"/><path fill="none" stroke="{c["tand"]}" stroke-width="2.5" d="M-72-26C-78-4-79 14-77 34M-60-22C-65 2-65 20-63 42"/></g>'
    # bow
    s+=f'<path fill="{c["acc"]}" d="M0-64C-10-76-22-78-27-73C-30-66-29-58-25-53C-16-52-7-56 0-64zM0-64C10-76 22-78 27-73C30-66 29-58 25-53C16-52 7-56 0-64z"/><circle cx="0" cy="-64" r="5.5" fill="{c["acc"]}"/>'
    if asleep: s+='<path fill="none" d="M-40 0C-35 7-25 7-20 1M40 0C35 7 25 7 20 1"/>'
    else:
        for x in (-30,30): s+=f'<g transform="translate({x} 0)"><g class="bl"><circle r="10.5" fill="{c["o"]}" stroke="none"/><circle cx="3.5" cy="-4" r="3.4" fill="#fff" stroke="none"/></g></g>'
    # tongue, muzzle, nose
    if not asleep: s+='<path fill="#e88a8a" stroke-width="3" d="M-7 35C-8 48-4 53 0 53C4 53 8 48 7 35z"/>'
    s+=f'<path fill="{c["fur"]}" d="M0 14C-12 10-29 14-33 27C-35 34-32 40-30 42C-27 41-25 40-23 38C-21 43-18 45-15 45C-9 43-3 39 0 33C3 39 9 43 15 45C18 45 21 43 23 38C25 40 27 41 30 42C32 40 35 34 33 27C29 14 12 10 0 14z"/><path fill="none" d="M0 20V32"/><path fill="{c["o"]}" d="M-8 11C-5 8 5 8 8 11C9 16 4 21 0 21C-4 21-9 16-8 11z"/>'
    return s+'</g>'


def sleepy(c):
    css='.br{transform-origin:200px 168px;animation:br 3.4s ease-in-out infinite alternate}@keyframes br{to{transform:scaleY(1.035)}}.z{animation:z 5s linear infinite;opacity:0}@keyframes z{0%{transform:translate(0,14px);opacity:0}25%,60%{opacity:1}100%{transform:translate(12px,-22px);opacity:0}}'
    o=f'stroke="{c["o"]}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"'
    s=f'<path d="M30 169C110 167 290 171 372 168" stroke="{c["ring"]}" stroke-width="2.5" stroke-linecap="round" fill="none"/><g {o}><g class="br"><path fill="{c["fur"]}" d="M150 168C140 120 176 84 226 84C282 82 318 116 318 152C318 160 314 166 308 168z"/><path fill="{c["tan"]}" stroke="none" d="M214 85.500C246 82 286 92 304 118C290 130 262 132 240 122C222 114 212 100 214 85.500z"/><path fill="none" d="M262 168C254 146 268 130 290 132M196 150l5 8M226 142l5 8M180 128l5 7"/></g><path fill="{c["fur"]}" d="M300 168C322 170 346 164 350 146C351 138 346 131 340 129C339 134 336 136 332 136C333 131 330 127 326 126C322 140 312 150 296 152z"/><path fill="{c["fur"]}" d="M84 168C80 158 90 152 104 153H176C190 154 194 164 186 168z"/><path fill="none" d="M94 161v6M103 161v6"/></g><g transform="translate(140 122) rotate(-5) scale(.68)">{head(c,True)}</g>'
    for i,(x,y,z) in enumerate(((206,62,20),(226,42,26),(252,22,32))): s+=f'<g class="z" style="animation-delay:{i*.7-3:.1f}s">{text(x,y+12,"z",z,c["acc"],600).strip()}</g>'
    return css,s


def playing(c):
    css = BL + '.tail{transform-origin:292px 118px;animation:ta .45s ease-in-out infinite alternate}@keyframes ta{from{transform:rotate(-8deg)}to{transform:rotate(16deg)}}.hd{transform-origin:140px 110px;animation:hd 1.1s ease-in-out infinite alternate}@keyframes hd{from{transform:rotate(-5deg)}to{transform:rotate(4deg)}}.ball{animation:ba .55s cubic-bezier(.2,.6,.4,1) infinite alternate}@keyframes ba{to{transform:translateY(-62px)}}'
    o = f'stroke="{c["o"]}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"'
    s = f'<path d="M10 169C110 167 290 171 372 168" stroke="{c["ring"]}" stroke-width="2.5" stroke-linecap="round" fill="none"/><g {o}>'
    s += f'<path class="tail" fill="{c["fur"]}" d="M280 112C296 104 306 86 300 62C308 64 314 68 317 74C321 72 325 72 329 74C332 96 318 124 288 130z"/>'
    s += f'<path fill="{c["fur"]}" d="M262 128L266 166H290C296 166 296 158 288 156L292 118zM168 130L164 166H188C194 166 194 158 187 156L190 130z"/>'
    s += f'<path fill="{c["fur"]}" d="M148 100C176 84 262 80 290 100C304 114 302 140 288 146C283 152 277 152 273 148C267 154 259 154 255 149C247 155 239 155 234 150C226 155 218 155 213 150C206 155 198 154 194 149C180 154 156 150 148 136z"/>'
    s += f'<path fill="{c["tan"]}" stroke="none" d="M208 90C236 86 274 89 288 101C290 116 268 124 244 120C222 116 206 106 208 90z"/>'
    s += f'<path fill="{c["fur"]}" d="M140 128L134 166H160C166 166 166 158 159 156L166 132zM240 138L238 166H262C268 166 268 158 261 156L268 134z"/><path fill="none" d="M146 161v5M250 161v5M206 134l5 7M232 136l5 7"/></g>'
    s += f'<g class="hd"><g transform="translate(134 86) scale(.68)">{head(c)}</g></g>'
    s += f'<g class="ball"><circle cx="38" cy="155" r="13" fill="{c["acc"]}" {o}/><path d="M28 148C36 151 41 158 41 167" fill="none" {o}/></g>'
    return css, s


def fetch():
    end = dt.datetime.now(dt.timezone.utc)
    query = """query($u:String!,$f:DateTime!,$t:DateTime!){user(login:$u){contributionsCollection(from:$f,to:$t){
      contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"""
    variables = {"u": USER, "f": (end - dt.timedelta(days=DAYS - 1)).isoformat(), "t": end.isoformat()}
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
    days = [(dt.date.fromisoformat(d["date"]), d["contributionCount"]) for w in weeks for d in w["contributionDays"]]
    return sorted(days)[-DAYS:]


def draw(c, days):
    """days: [(date, count)], oldest first; empty draws the panel without a chart."""
    active = [d for d, n in days if n]
    awake = not days or bool(active) and (days[-1][0] - active[-1]).days <= 2
    css, dog = playing(c) if awake else sleepy(c)
    s = f'<g transform="translate(10 70)">{dog}</g>'
    x0, x1, base, top = 460, 1176, 238, 104
    if days:
        total = sum(n for _, n in days)
        line = f"{total} contribution{'' if total == 1 else 's'}"
        s += text(x0, 50, line, 32, c["ink"], 600)
        s += text(x0 + width(line + " ", 32, 600), 50, f"in the last {len(days)} days", 32, c["sub"])
        peak = max(max(n for _, n in days), 1)
        step = (x1 - x0) / len(days)
        for i, (d, n) in enumerate(days):
            h = max(n / peak * (base - top), 0)
            x = x0 + i * step
            if n:
                fill = c["acc"] if d == active[-1] else c["ink"]
                s += f'<rect x="{x + 2:.1f}" y="{base - h:.1f}" width="{step - 6:.1f}" height="{h:.1f}" rx="3" fill="{fill}"><title>{d}: {n}</title></rect>'
            else:
                s += f'<circle cx="{x + step / 2 - 1:.1f}" cy="{base - 4}" r="2.5" fill="{c["ring"]}"/>'
        s += f'<path d="M{x0} {base + 2}H{x1}" stroke="{c["ring"]}" stroke-width="2.5" stroke-linecap="round"/>'
        fmt = lambda d: f"{d.day} {d:%b}"
        s += text(x0, 268, fmt(days[0][0]), 20, c["sub"])
        last = fmt(days[-1][0])
        s += text(x1 - width(last, 20, 400), 268, last, 20, c["sub"])
        mood = "playing after recent work" if awake else "napping until the next commit"
        title = f"{line} in the last {len(days)} days. The shih tzu is {mood}."
    else:
        title = "A shih tzu playing with a ball. The activity chart appears after the first update."
        s += text(x0, 150, "Fetching the latest activity...", 32, c["sub"])
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="280" viewBox="0 0 1200 280" role="img">\n<title>{html.escape(title)}</title>\n<style>{css}{RM}</style>\n{s}\n</svg>\n'


if __name__ == "__main__":
    contributions = fetch()
    for theme, colours in T.items():
        (ROOT / f"assets/activity-{theme}.svg").write_text(draw(colours, contributions))
