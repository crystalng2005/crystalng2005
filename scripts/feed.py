"""Feed Peanut: counts treats given through GitHub issues and redraws the treat panel.

Peanut is happy once he has been fed that day and hungry until then. He also changes as treats add up:
10 a round tummy, 25 a chef's hat, 50 a nap after dinner, 100 a golden bowl.

With LOGIN set (by the "Feed Peanut" workflow) it first records a treat, one per person a day,
and writes a thank-you to REPLY. Without LOGIN it only redraws the panel from data/treats.json.
"""
import datetime as dt
import json
import os
import pathlib
import re
import unicodedata
import urllib.request
import zlib
from zoneinfo import ZoneInfo

from art import BLINK, ROOT, T, both, fluff, head, headwear, pen, sleeping, svg, text, width

STATE = ROOT / "data/treats.json"
TITLES = ("Royal Biscuit Bearer", "Keeper of the Snacks", "Imperial Treat Giver", "Minister of Biscuits", "Guardian of the Bowl", "Royal Snack Captain",
          "Grand Biscuit Chef", "Palace Snack Hero", "Noble Treat Friend", "Best Human Ever", "Biscuit Champion", "Chief Belly Rubber")


def title(login):
    """A palace title for visitors whose name is not clear; the same person always gets the same one."""
    return TITLES[zlib.crc32(login.lower().encode()) % len(TITLES)]


def profile_name(login):
    """The name on someone's public GitHub profile, or "" if there is none or GitHub does not answer."""
    request = urllib.request.Request(f"https://api.github.com/users/{login}", headers={"Authorization": f"Bearer {os.environ.get('GITHUB_TOKEN', '')}"})
    try:
        with urllib.request.urlopen(request, timeout=10) as reply:
            return json.load(reply).get("name") or ""
    except (OSError, ValueError):
        return ""


def nickname(name, login):
    """What Peanut calls a visitor: first name from their profile, else from a username like MikeyMictan1, else a title."""
    plain = "".join(ch for ch in unicodedata.normalize("NFKD", name) if not unicodedata.combining(ch)).replace("’", "'")
    for word in plain.split():
        word = word.strip(".,'\"()")
        if word.lower() in ("dr", "mr", "mrs", "ms", "miss", "mx", "prof", "sir"):
            continue
        if re.fullmatch(r"[A-Za-z]+(?:['-][A-Za-z]+)*", word) and 2 <= len(word) <= 14:
            return word[0].upper() + (word[1:].lower() if word.isupper() and len(word) > 2 else word[1:])
        break
    parts = re.findall(r"[A-Z]?[a-z]+|[A-Z]+(?![a-z])", login)
    if len(parts) > 1 and 3 <= len(parts[0]) <= 14:
        return parts[0].capitalize()
    return title(login)


def give(state, login, today, name=""):
    """Record a treat. Returns what to tell the visitor."""
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}", login):
        raise SystemExit("Not a GitHub username")
    if state["day"] != today:
        state.update(day=today, today=[])
    if login.lower() in state["today"]:
        return "Peanut has already had a treat from you today. He says come back tomorrow!"
    state["today"].append(login.lower())
    state.update(count=state["count"] + 1, last=login, nick=nickname(name, login))
    n = state["count"]
    return (f"Crunch! Thank you, {state['nick']}! Peanut loved it. That was treat number {n}.\n\n"
            "Your name will appear on [Crystal's profile](https://github.com/crystalng2005) in about a minute.")


def biscuit(c, x, y, k, turn=0):
    d = "M-13-5C-15-14-28-13-26-4C-33-1-30 11-22 9C-19 14-13 11-13 5H13C13 11 19 14 22 9C30 11 33-1 26-4C28-13 15-14 13-5z"
    return f'<path transform="translate({x} {y}) rotate({turn}) scale({k})" d="{d}" fill="#d9a05b" {pen(c, 2.6)}/>'


def bowl(c, x, y, golden):
    """His name bowl; (x, y) is the middle of the rim."""
    pot, rim, ink = (c["gold"], c["red"], c["red"]) if golden else (c["red"], c["gold"], "#ffe2a0")
    return (f'<g transform="translate({x} {y})"><path d="M-84 4H84L68 62C66 70-66 70-68 62z" fill="{pot}" {pen(c)}/>{text(0, 45, "PEANUT", 29, ink, "serif", True)}'
            f'<rect x="-94" y="-7" width="188" height="15" rx="7" fill="{rim}" {pen(c, 2.6)}/></g>')


def chef(c):
    """A chef's hat rising out of his crown."""
    return (f'<g transform="translate(6 -66) rotate(7)"><path fill="#fffdf8" d="M-22-6C-44-20-38-50-18-47C-14-66 14-66 18-47C38-50 44-20 22-6z"/><path stroke="{c["hair"]}" stroke-width="2.200" d="M-9-24V-38M9-24V-38"/></g>' + headwear(c, 0))


def at_bowl(c, n, fed):
    """Peanut behind his bowl: catching and munching a treat, or waiting for one. Origin at the rim."""
    hat = chef(c) if n >= 25 else None
    face = lambda **k: f'<g transform="translate(0 -70) scale(.7)">{head(c, hat=hat, **k)}</g>'
    round_ = n >= 10
    rx = 112 if round_ else 74
    s = both(f'<path fill="{c["fur"]}" {pen(c)} d="M0 -30{fluff(0, 14, rx, 44, 10, 6.5 if round_ else 8, -58, 60)}H0z"/>')
    if round_:
        s += both(f'<path fill="none" stroke="{c["hair"]}" stroke-width="2.200" stroke-linecap="round" d="M-100 4C-104 12-104 20-101 28M-97 36C-94 42-90 46-86 49"/>')
    if fed:
        s += f'<g class="wait">{face(pant=True)}</g><g class="munch" opacity="0"><g class="chew">{face(asleep=True)}</g></g><g class="glad" opacity="0">{face(pant=False)}</g>'
        s += "".join(biscuit(c, x, y, .72, t) for x, y, t in ((-24, -13, -16), (25, -14, 15), (1, -18, 3)))
    else:
        s += f'<g class="beg">{face(plead=True)}</g>'
    s += bowl(c, 0, 0, n >= 100)
    s += both(f'<path fill="{c["fur"]}" {pen(c, 2.8)} d="M-78 8C-90 8-91-12-77-16C-68-20-52-20-44-15C-32-11-34 8-45 8z"/><path fill="none" {pen(c, 2.4)} d="M-68-1v8M-55-1v8"/>')
    if fed:
        s += f'<g class="fly">{biscuit(c, 0, -43, .72)}</g>'
        s += "".join(f'<circle class="crumb" style="animation-delay:{d}s" cx="{x}" cy="-32" r="{r}" fill="#d9a05b" stroke="{c["o"]}" stroke-width="1.400" opacity="0"/>' for x, r, d in ((-10, 3.2, 0), (9, 2.6, .25), (1, 2.8, .5)))
        s += f'<g transform="translate(74 -118)"><path class="heart" opacity="0" d="M0 12C-22-4-18-22-7-22C-3-22 0-18 0-14C0-18 3-22 7-22C18-22 22-4 0 12z" fill="#e0566a" {pen(c, 2.6)}/></g>'
    return s


FEAST = (".wait{animation:wt 7s step-end infinite}@keyframes wt{0%{opacity:1}23%{opacity:0}}"
         ".munch{animation:mu 7s step-end infinite}@keyframes mu{0%{opacity:0}23%{opacity:1}62%{opacity:0}}"
         ".glad{animation:gl 7s step-end infinite}@keyframes gl{0%{opacity:0}62%{opacity:1}}"
         ".chew{animation:ch .26s ease-in-out infinite alternate}@keyframes ch{to{transform:translateY(4px)}}"
         ".fly{animation:fl 7s linear infinite}@keyframes fl{0%{transform:translate(150px,-88px) rotate(0)}6%{transform:translate(112px,-108px) rotate(-110deg)}12%{transform:translate(70px,-98px) rotate(-220deg)}18%{transform:translate(30px,-52px) rotate(-320deg)}22.900%{transform:translate(0,4px) rotate(-400deg);opacity:1}23%,100%{transform:translate(0,4px);opacity:0}}"
         ".crumb{animation:cr 7s linear infinite}@keyframes cr{0%,27%{transform:none;opacity:0}28%{opacity:1}40%{transform:translateY(24px);opacity:1}41%,100%{opacity:0}}"
         ".heart{animation:he 7s ease-out infinite}@keyframes he{0%,42%{transform:translateY(16px) scale(.2);opacity:0}48%{transform:translateY(0) scale(1.15);opacity:1}54%{transform:scale(1)}74%{transform:translateY(-6px) scale(1);opacity:1}82%,100%{transform:translateY(-18px) scale(1);opacity:0}}")
BEG = ".beg{animation:bg 2.8s ease-in-out infinite alternate}@keyframes bg{0%,30%{transform:rotate(-4deg)}70%,100%{transform:rotate(5deg)}}"


def speech(c, s, x, y, most, down=False):
    """A speech bubble with its left edge at x (or centred on x when it points down)."""
    size = min(25, 25 * (most - 40) / width(s, 25, "serif"))
    w = width(s, size, "serif") + 40
    left = x - w / 2 if down else x
    tail = f"M{left} {y}H{left + w:.1f}V{y + 46}" + (f"H172L150 {y + 64}L148 {y + 46}H{left}z" if down else f"H{left}V{y + 36}L{left - 20} {y + 38}L{left} {y + 20}z")
    return f'<path d="{tail}" fill="#fff6e4" {pen(c)}/>' + text(left + w / 2, y + 23 + size * .33, s, size, "#2a1d1a", "serif", True)


def treats(c, state, today, phone=False):
    """The panel that invites visitors to give Peanut a treat."""
    n, name = state["count"], state["last"]
    fed = bool(n and name and state["day"] == today and state["today"])
    nap = fed and 50 <= n < 100
    W, H = (600, 486) if phone else (1200, 268)
    s = f'<rect x="3" y="3" width="{W - 6}" height="{H - 6}" rx="4" fill="none" stroke="{c["line"]}" stroke-width="2.500"/>'
    if not phone:
        s += f'<path d="M12 44V12H44M12 32H32V12M22 32V22H32" fill="none" stroke="{c["line"]}" stroke-width="2.500"/>'
    x, y = (160, 262) if phone else (164, 180)
    if nap:
        css, dog = sleeping(c, 0, chef(c))
        s += f'<g transform="translate({x - 146} {y - 74}) scale(.8)">{dog}</g><g transform="translate({x + 128 if not phone else x + 30} {y + 38 if not phone else y + 32}) scale(.5)">{bowl(c, 0, 0, False)}</g>'
    else:
        css = BLINK + (FEAST if fed else BEG)
        s += f'<g transform="translate({x} {y})">{at_bowl(c, n, fed)}</g>'
    nick = state.get("nick") or nickname("", name)
    words = f"Zzz... thank you, {nick}!" if nap else f"Thank you, {nick}!" if fed else "Is it dinner time yet?"
    count = f"{n:,} treat{'' if n == 1 else 's'} so far" if n else "His bowl is empty"
    last = f"Last fed by @{name}" if n and name else "Be the first to feed him"
    if phone:
        s += speech(c, words, 300, 20, 540, True)
        s += text(338, 178, "Feed Peanut", 37, c["ink"], "serif")
        s += text(338, 218, count, min(26, 26 * 236 / width(count, 26, "600")), c["ink"], "600")
        s += text(300, 368, last, min(27, 27 * 540 / width(last, 27)), c["sub"], mid=True)
        bx, by, bw, bh, z = 90, 388, 420, 78, 36
    else:
        s += speech(c, words, 326, 26, 470)
        s += text(400, 136, "Feed Peanut", 42, c["ink"], "serif") + text(400, 178, count, 25, c["ink"], "600")
        s += text(400, 214, last, min(24, 24 * 410 / width(last, 24)), c["sub"])
        bx, by, bw, bh, z = 836, 98, 316, 84, 31
    s += f'<g transform="translate({bx} {by})"><path d="M14 0H{bw - 14}A14 14 0 0 0 {bw} 14V{bh - 14}A14 14 0 0 0 {bw - 14} {bh}H14A14 14 0 0 0 0 {bh - 14}V14A14 14 0 0 0 14 0z" fill="{c["red"]}" {pen(c)}/><rect x="11" y="11" width="{bw - 22}" height="{bh - 22}" fill="none" stroke="{c["gold"]}" stroke-width="2.500"/>{text(bw / 2, bh / 2 + z * .34, "Give him a treat", z, "#fff6e4", "serif", True)}</g>'
    return svg(W, H, f"Feed Peanut. He says: {words} {count}. {last}.", css, s)


def publish(state, today):
    """Draw the panel under a name that includes the count, and point the README at it.

    GitHub serves old copies of a picture for five minutes, so only a new name shows a treat straight away.
    The previous panel stays for anyone whose page is already open.
    """
    n = state["count"]
    for old in (ROOT / "assets").glob("treats*.svg"):
        number = re.match(r"treats-(\d+)-", old.name)
        if not number or int(number[1]) not in (n - 1, n):
            old.unlink()
    for theme, colours in T.items():
        for size, phone in (("", False), ("-phone", True)):
            (ROOT / f"assets/treats-{n}{size}-{theme}.svg").write_text(treats(colours, state, today, phone), encoding="utf-8")
    readme = ROOT / "README.md"
    page = readme.read_text(encoding="utf-8")
    readme.write_text(re.sub(r"assets/treats(?:-\d+)?((?:-phone)?-(?:light|dark)\.svg)", rf"assets/treats-{n}\1", page), encoding="utf-8")


if __name__ == "__main__":
    state = json.loads(STATE.read_text(encoding="utf-8"))
    today = str(dt.datetime.now(ZoneInfo("Europe/London")).date())
    if os.environ.get("LOGIN"):
        reply = give(state, os.environ["LOGIN"], today, profile_name(os.environ["LOGIN"]))
        STATE.write_text(json.dumps(state) + "\n", encoding="utf-8")
        pathlib.Path(os.environ["REPLY"]).write_text(reply + "\n", encoding="utf-8")
    publish(state, today)
