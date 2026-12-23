"""Builds Peanut's Palace, the interactive page in docs/. Run by hand: python3 -B scripts/page.py

The drawings come from art.py and live.py, so the page always matches the README.
"""
from art import BLINK, DOG, ROOT, SKY, bloom, body, both, cloak, head, headwear, pen, side, svg, text, toy, width
from live import MOVES, courtyard, door, drift, paving

C = DOG
SEASONS = ("winter", "spring", "summer", "autumn")
ROBES = ("no robe", "jade robe", "blue robe", "golden robe")
SAY = {"woof": "Woof!", "more": "More, please!", "love": "Peanut loves that!", "fetch": "Fetch!", "good": "Good boy, Peanut!",
       "regal": "Very regal!", "hat": "How do I look?"}
FEED = "https://github.com/crystalng2005/crystalng2005/issues/new?title=Feed+Peanut&amp;body=Press+the+green+Create+button+and+Peanut+gets+his+treat.+There+is+nothing+else+to+fill+in."

HATS = [
    ("tiny crown", headwear(C, 0)),
    ("imperial crown", headwear(C, 4)),
    ("scholar’s hat", both('<path fill="#2f2a33" d="M-44-74C-66-84-94-84-112-76C-116-71-114-65-108-64C-90-68-68-66-46-62z"/>')
     + f'<path fill="#2f2a33" d="M-50-46C-54-72-46-84-32-88C-32-106-18-118 0-118C18-118 32-106 32-88C46-84 54-72 50-46C30-60-30-60-50-46z"/><path stroke="{C["gold"]}" stroke-width="3" d="M-32-86C-14-78 14-78 32-86M-47-56C-28-68 28-68 47-56"/><circle cy="-72" r="7.500" fill="{C["jade"]}" stroke="{C["gold"]}"/>'),
    ("jade headband", f'<path fill="{C["jade"]}" d="M-46-54C-30-66 30-66 46-54L43-43C26-54-26-54-43-43z"/><path fill="{C["gold"]}" d="M0-70L11-57L0-44L-11-57z"/><circle cy="-57" r="4" fill="{C["red"]}" stroke-width="2"/>'),
    ("peony", bloom(44, -52, 1.15, "#ee9fb0", C["gold"])),
]


def scene(part, season):
    """One backdrop, with plenty of extra sky above and paving below for tall screens."""
    night, snow = part == "night", season == "winter"
    floor = "".join(f"M0 {y}H1200" for y in (622, 676, 750, 850, 980))
    css = MOVES + ".fall{animation:fa 12s linear infinite}@keyframes fa{from{transform:translate(20px,300px) rotate(0)}to{transform:translate(-80px,1820px) rotate(300deg)}}"
    s = f'<rect width="1200" height="2700" fill="{SKY[part][0]}"/><g transform="translate(0 1500)">{courtyard(part, season)}'
    s += f'<rect y="600" width="1200" height="600" fill="{paving(night, snow)}"/><path d="{floor}M60 600L-20 720M260 600L60 1200M460 600L330 1200M660 600L620 1200M850 600V1200M1040 600L1080 1200M1130 600L1300 1000" stroke="{C["o"]}" stroke-opacity=".22" stroke-width="2.500"/></g>'
    return svg(1200, 2700, f"Palace courtyard, {part}, {season}", css, s + drift(season, 20, 1190))


def button(key, label, wide=None):
    w = wide or width(label, 25, "serif") + 52
    return (f'<button id="{key}" aria-label="{label}"><svg viewBox="0 0 {w:.0f} 62" height="62" aria-hidden="true"><path d="M14 3H{w - 14:.0f}A11 11 0 0 0 {w - 3:.0f} 14V48A11 11 0 0 0 {w - 14:.0f} 59H14A11 11 0 0 0 3 48V14A11 11 0 0 0 14 3z" fill="{C["red"]}" {pen(C, 2.6)}/>'
            f'<path d="M18 9H{w - 18:.0f}V53H18z" fill="none" stroke="{C["gold"]}" stroke-width="2"/>{text(w / 2, 40, label, 25, "#fff6e4", "serif", True)}</svg></button>')


def line(s, size, weight="600", pad=2):
    """A line of lettering in the page's own colour."""
    return f'<svg viewBox="0 0 {width(s, size, weight) + 2 * pad:.0f} {size * 1.35:.0f}" role="img" aria-label="{s}">{text(pad, size, s, size, "currentColor", weight)}</svg>'


def bubble(key, s):
    w = width(s, 25, "serif") + 40
    return f'<g id="say-{key}" class="say"><path d="M{-w / 2:.0f}-46H{w / 2:.0f}V0H12L0 14L-12 0H{-w / 2:.0f}z" fill="#fff6e4" {pen(C)}/>{text(0, -14, s, 25, C["o"], "serif", True)}</g>'


def page():
    hat = f'<g fill="none" {pen(C)}><use class="hat" href="#hat0"/></g>'
    defs = "".join(f'<g id="hat{i}">{art}</g>' for i, (_, art) in enumerate(HATS))
    sitting = "".join(f'<g class="r{i}">{body(C, i and i + 1)}</g>' for i in range(4))
    robes = "".join(f'<g class="r{i}">{cloak(C, i + 1, 88)}</g>' for i in range(1, 4))
    running = side(C, robes, head(C, level=None, pant=True) + hat)
    leaf = f'<svg viewBox="0 0 600 800" preserveAspectRatio="xMaxYMid slice" aria-hidden="true">{door(C, 600, 800)}</svg>'
    controls = button("throw", "Throw toy") + button("robe", "Robe") + button("hat", "Hat") + button("time", "Time") + button("season", "Season") + button("close", "Gates")
    fill = {
        "CSS": BLINK, "HATS": defs, "SITTING": sitting, "RUNNING": running, "TOY": toy(C), "LEAF": leaf, "HAT": hat,
        "AWAKE": head(C, level=None), "BLISS": head(C, asleep=True, level=None),
        "BUBBLES": "".join(bubble(k, v) for k, v in SAY.items()), "CONTROLS": controls, "OPEN": button("open", "Open the gates"),
        "TITLE": line("Peanut’s Palace", 60, "serif"), "HINT1": line("Stroke him, or drag his toy and throw it.", 24),
        "BOARD1": line("Peanut’s Palace", 60, "serif"), "BOARD2": line("Home of Crystal Ng’s royal shih tzu", 25),
        "GITHUB": line("Crystal’s GitHub", 23), "LINKEDIN": line("LinkedIn", 23), "TREAT": line("Give him a treat", 23), "FEED": FEED,
        "HATNAMES": repr([n for n, _ in HATS]), "ROBENAMES": repr(list(ROBES)), "SKIES": repr({k: v[0] for k, v in SKY.items()}),
        "TRIM": f'<svg class="trim" width="100%" height="22" aria-hidden="true"><defs><pattern id="tiles" width="22" height="22" patternUnits="userSpaceOnUse"><rect width="22" height="14" fill="{C["gold"]}"/><path d="M0 0H22M0 0V14" stroke="#a8741d" stroke-width="2.500"/><circle cx="11" cy="14" r="6.500" fill="{C["gold"]}" stroke="{C["o"]}" stroke-width="2"/></pattern></defs><rect width="100%" height="22" fill="url(#tiles)"/></svg>',
    }
    out = (ROOT / "scripts/page.html").read_text(encoding="utf-8")
    for key, value in fill.items():
        out = out.replace("{{" + key + "}}", value)
    assert "{{" not in out
    return out


if __name__ == "__main__":
    docs = ROOT / "docs"
    (docs / "scenes").mkdir(parents=True, exist_ok=True)
    for part in SKY:
        for season in SEASONS:
            (docs / f"scenes/{part}-{season}.svg").write_text(scene(part, season), encoding="utf-8")
    (docs / "index.html").write_text(page(), encoding="utf-8")
