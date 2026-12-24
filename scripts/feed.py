"""Feed Peanut: counts treats given through GitHub issues and redraws the treat panel.

With LOGIN set (by the "Feed Peanut" workflow) it first records a treat, one per person a day,
and writes a thank-you to REPLY. Without LOGIN it only redraws the panel from data/treats.json.
"""
import datetime as dt
import json
import os
import pathlib
import re
from zoneinfo import ZoneInfo

from art import BLINK, ROOT, T, fret, head, pen, svg, text, width

STATE = ROOT / "data/treats.json"


def give(state, login, today):
    """Record a treat. Returns what to tell the visitor."""
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}", login):
        raise SystemExit("Not a GitHub username")
    if state["day"] != today:
        state.update(day=today, today=[])
    if login.lower() in state["today"]:
        return "Peanut has already had a treat from you today. He says come back tomorrow!"
    state["today"].append(login.lower())
    state.update(count=state["count"] + 1, last=login)
    n = state["count"]
    return (f"Crunch! Peanut loved it. That was treat number {n}, and you are the last person who fed him.\n\n"
            "Your name will appear on [Crystal's profile](https://github.com/crystalng2005) in about a minute.")


def biscuit(c, x, y, k, turn=0):
    d = "M-13-5C-15-14-28-13-26-4C-33-1-30 11-22 9C-19 14-13 11-13 5H13C13 11 19 14 22 9C30 11 33-1 26-4C28-13 15-14 13-5z"
    return f'<path transform="translate({x} {y}) rotate({turn}) scale({k})" d="{d}" fill="#d9a05b" {pen(c, 2.6)}/>'


def treats(c, state, phone=False):
    """The panel that invites visitors to give Peanut a treat."""
    W, H = (600, 372) if phone else (1200, 216)
    css = BLINK + (".tr{animation:tr 3.2s cubic-bezier(.4,0,.7,1) infinite}@keyframes tr{0%,12%{transform:translate(0,0) rotate(0);opacity:1}40%{transform:translate(-34px,-66px) rotate(-150deg);opacity:1}"
                   "52%{transform:translate(-62px,-44px) rotate(-240deg);opacity:1}54%,90%{transform:translate(-62px,-44px);opacity:0}91%{transform:translate(0,0);opacity:0}100%{opacity:1}}")
    s = f'<rect x="3" y="3" width="{W - 6}" height="{H - 6}" rx="4" fill="none" stroke="{c["line"]}" stroke-width="2.500"/><path d="M12 44V12H44M12 32H32V12M22 32V22H32" fill="none" stroke="{c["line"]}" stroke-width="2.500"/>'
    # Peanut and his bowl
    s += f'<g transform="translate(150 112) scale(.84)">{head(c, pant=True)}</g>'
    s += "".join(biscuit(c, x, y, .8, t) for x, y, t in ((262, 142, -12), (298, 140, 14), (280, 130, 3)))
    s += f'<g transform="translate(272 124)"><g class="tr">{biscuit(c, 0, 0, .8, 20)}</g></g>'
    s += f'<path d="M228 148H332L320 194C318 200 242 200 240 194z" fill="{c["red"]}" {pen(c)}/><rect x="222" y="142" width="116" height="13" rx="6" fill="{c["gold"]}" {pen(c, 2.6)}/>' + fret(250, 168, 3, 4, c["gold"], 2.5)
    n = state["count"]
    count = f"{n:,} treat{'' if n == 1 else 's'} so far" if n else "His bowl is waiting"
    last = f"Last fed by @{state['last']}" if n and state["last"] else "Be the first to feed him"
    if phone:
        s += text(360, 78, "Feed Peanut", 34, c["ink"], "serif")
        s += text(360, 116, count, min(25, 25 * 214 / width(count, 25, "600")), c["ink"], "600")
        s += text(300, 246, last, min(27, 27 * 540 / width(last, 27)), c["sub"], mid=True)
        bx, by, bw, bh, z = 90, 270, 420, 78, 36
    else:
        s += text(392, 88, "Feed Peanut", 42, c["ink"], "serif") + text(392, 130, count, 25, c["ink"], "600")
        s += text(392, 166, last, min(24, 24 * 420 / width(last, 24)), c["sub"])
        bx, by, bw, bh, z = 836, 66, 316, 84, 31
    s += f'<g transform="translate({bx} {by})"><path d="M14 0H{bw - 14}A14 14 0 0 0 {bw} 14V{bh - 14}A14 14 0 0 0 {bw - 14} {bh}H14A14 14 0 0 0 0 {bh - 14}V14A14 14 0 0 0 14 0z" fill="{c["red"]}" {pen(c)}/><rect x="11" y="11" width="{bw - 22}" height="{bh - 22}" fill="none" stroke="{c["gold"]}" stroke-width="2.500"/>{text(bw / 2, bh / 2 + z * .34, "Give him a treat", z, "#fff6e4", "serif", True)}</g>'
    return svg(W, H, f"Feed Peanut. {count}. {last}.", css, s)


def publish(state):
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
            (ROOT / f"assets/treats-{n}{size}-{theme}.svg").write_text(treats(colours, state, phone), encoding="utf-8")
    readme = ROOT / "README.md"
    page = readme.read_text(encoding="utf-8")
    readme.write_text(re.sub(r"assets/treats(?:-\d+)?((?:-phone)?-(?:light|dark)\.svg)", rf"assets/treats-{n}\1", page), encoding="utf-8")


if __name__ == "__main__":
    state = json.loads(STATE.read_text(encoding="utf-8"))
    if os.environ.get("LOGIN"):
        reply = give(state, os.environ["LOGIN"], str(dt.datetime.now(ZoneInfo("Europe/London")).date()))
        STATE.write_text(json.dumps(state) + "\n", encoding="utf-8")
        pathlib.Path(os.environ["REPLY"]).write_text(reply + "\n", encoding="utf-8")
    publish(state)
