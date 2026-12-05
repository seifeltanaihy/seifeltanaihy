#!/usr/bin/env python3
"""Generate every image the profile README uses: hero, section headers, project cards.

Run:  python3 build.py
Edit CONFIG / PROJECTS below, re-run, and every asset updates.

Dark edition: obsidian ground, ivory type, champagne hairlines.
"""
import pathlib, subprocess
from PIL import Image

ROOT = pathlib.Path(__file__).parent
ASSETS = ROOT / "assets"
BUILD = ROOT / "_build"
BUILD.mkdir(exist_ok=True)
ASSETS.mkdir(exist_ok=True)

CONFIG = {
    "name_lines": ["SEIF", "ELTANAIHY"],
    "handle": "@seifeltanaihy",
    "email": "seifeltanaihy22@gmail.com",
    "whatsapp": "wa.me/201210626692",
    "role": "FRONT-END DEVELOPER",
    "tagline": "I build interfaces that load fast, read clearly, and feel right under the hand.",
    "meta": "TWO SELECTED BUILDS \u00b7 FRONT-END \u00b7 CYBERSECURITY",
    "place": "EGYPT \u00b7 REMOTE",
    "photo": "photo.jpg",
}

PROJECTS = [
    dict(n="01", img="shot-mostakbal", out="card-01-mostakbal", title="Mostakbal Watan",
         tag="E-LEARNING UI",
         desc="Course platform landing page and sign-in screen. Arabic RTL, token-based CSS, no framework.",
         url="https://seifeltanaihy.github.io/mostakbal-watan-demo/"),
    dict(n="02", img="shot-invitation", out="card-02-invitation", title="Wedding Invitation",
         tag="WEB \u00b7 UI",
         desc="A one-page digital invitation: typographic layout, live countdown, RSVP. Reads well on any phone.",
         url="https://seifeltanaihy.github.io/wedding-invitation-demo/"),
]

BG = "#0B0A09"
SURFACE = "#100E0C"
SURFACE_2 = "#15120F"
INK = "#F3EEE4"
INK_2 = "#C9C1B4"
MUTED = "#948A7B"
LINE = "rgba(243,238,228,.14)"
LINE_2 = "rgba(243,238,228,.07)"
GOLD = "#C8A96A"
GOLD_2 = "#E7D3A6"

css = (ASSETS / "fonts" / "all.css").read_text()
for f in (ASSETS / "fonts").iterdir():
    if f.suffix == ".woff2":
        css = css.replace(f.name, f"file://{f}")
FONT_CSS = css


def render(html, out, w, h, scale=2):
    page = BUILD / (pathlib.Path(out).stem + ".html")
    page.write_text(html)
    subprocess.run([
        "google-chrome", "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
        "--allow-file-access-from-files",
        f"--force-device-scale-factor={scale}",
        f"--window-size={w},{h}", f"--screenshot={out}", f"file://{page}",
    ], check=True, capture_output=True, timeout=120)
    print("wrote", pathlib.Path(out).name, pathlib.Path(out).stat().st_size, "bytes")


def base_page(body, w, h):
    return f"""<!doctype html><html><head><meta charset="utf-8">
<style>
{FONT_CSS}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{w}px;height:{h}px;background:{BG};overflow:hidden}}
body{{font-family:'Space Grotesk',Helvetica,Arial,sans-serif;color:{INK};
 -webkit-font-smoothing:antialiased}}
.mono{{font-family:'JetBrains Mono',ui-monospace,monospace}}
.serif{{font-family:'Instrument Serif',Georgia,serif}}
</style></head><body>{body}</body></html>"""


def hero():
    w, h = 1400, 600
    photo = "file://" + str(ASSETS / CONFIG["photo"])
    lines = CONFIG["name_lines"]
    body = f"""
<div style="position:absolute;inset:0;background:{BG}"></div>
<div style="position:absolute;right:-180px;top:-260px;width:900px;height:900px;
     background:radial-gradient(circle,rgba(200,169,106,.16),rgba(200,169,106,.04) 42%,transparent 68%)"></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:1px;background:{LINE_2}"></div>

<div style="position:absolute;left:72px;top:52px;right:72px;display:flex;justify-content:space-between;
     font-family:'JetBrains Mono',monospace;font-size:12.5px;letter-spacing:.24em;color:{GOLD}">
  <span>{CONFIG['role']}</span>
</div>

<div class="serif" style="position:absolute;left:66px;top:104px;font-size:120px;line-height:.94;
     letter-spacing:-.02em;color:{INK}">{lines[0]}</div>
<div class="serif" style="position:absolute;left:66px;top:212px;font-size:120px;line-height:.94;
     letter-spacing:-.02em;color:transparent;-webkit-text-stroke:1px rgba(243,238,228,.55)">{lines[1]}</div>

<div style="position:absolute;left:72px;top:372px;width:620px;font-size:22px;line-height:1.5;
     color:{INK_2}">{CONFIG['tagline']}</div>

<div style="position:absolute;left:72px;right:72px;top:478px;height:1px;background:{LINE}"></div>
<div style="position:absolute;left:72px;top:500px;display:flex;gap:34px;font-family:'JetBrains Mono',monospace;
     font-size:11.5px;letter-spacing:.2em;color:{MUTED}">
  <span style="color:{GOLD}">{CONFIG['meta']}</span><span>{CONFIG['place']}</span>
</div>

<div style="position:absolute;right:104px;top:58px;width:290px;height:392px;
     border:1px solid {GOLD};border-radius:150px 150px 6px 6px;padding:8px;
     background:linear-gradient(180deg,rgba(200,169,106,.10),rgba(200,169,106,0))">
  <div style="width:100%;height:100%;border-radius:144px 144px 3px 3px;
       background-image:url('{photo}');background-size:cover;background-position:center top"></div>
</div>
<div style="position:absolute;right:104px;top:496px;width:290px;text-align:center;
     font-family:'JetBrains Mono',monospace;font-size:11px;letter-spacing:.2em;color:{GOLD}">{CONFIG['handle']}</div>
"""
    png = BUILD / "hero.png"
    render(base_page(body, w, h), png, w, h, 2)
    im = Image.open(png).convert("RGB")
    im.save(ASSETS / "hero.webp", "WEBP", quality=90, method=6)
    print("  -> hero.webp", (ASSETS / "hero.webp").stat().st_size, "bytes")


def section_header(idx, title, note, out):
    w, h = 1400, 112
    body = f"""
<div style="position:absolute;left:0;top:0;width:{w}px;height:{h}px;background:{BG}"></div>
<div style="position:absolute;left:0;top:0;width:4px;height:{h}px;background:{GOLD}"></div>
<div class="mono" style="position:absolute;left:34px;top:56px;font-size:14px;letter-spacing:.22em;color:{GOLD}">{idx}</div>
<div class="serif" style="position:absolute;left:86px;top:8px;font-size:50px;letter-spacing:-.01em;color:{INK}">{title}</div>
<div style="position:absolute;left:34px;right:34px;top:102px;height:1px;background:{LINE_2}"></div>
<div class="mono" style="position:absolute;right:34px;top:58px;font-size:11.5px;letter-spacing:.2em;color:{MUTED}">{note}</div>
"""
    render(base_page(body, w, h), out, w, h, 2)


def card(p):
    w, h, s = 760, 610, 1.8
    shot = f"file://{ASSETS / (p['img'] + '.webp')}"
    body = f"""
<div style="position:absolute;inset:0;background:linear-gradient(180deg,{SURFACE_2},{SURFACE});
     border:1px solid {LINE};border-radius:16px"></div>
<div style="position:absolute;left:24px;top:24px;width:{w-48}px;height:400px;border-radius:10px;
     background-image:url('{shot}');background-size:cover;background-position:top center;
     border:1px solid {LINE_2}"></div>
<div style="position:absolute;left:24px;top:444px;width:{w-48}px;display:flex;justify-content:space-between;
     font-family:'JetBrains Mono',monospace;font-size:11.5px;letter-spacing:.2em">
  <span style="color:{GOLD}">{p['n']}</span>
  <span style="color:{MUTED}">{p['tag']}</span>
</div>
<div class="serif" style="position:absolute;left:24px;top:466px;width:{w-48}px;font-size:37px;line-height:1.05;
     letter-spacing:-.01em;color:{INK}">{p['title']}</div>
<div style="position:absolute;left:24px;top:518px;width:{w-62}px;font-size:13.5px;line-height:1.55;color:{MUTED}">{p['desc']}</div>
<div style="position:absolute;left:24px;right:24px;bottom:22px;padding-top:14px;border-top:1px solid {LINE_2};
     display:flex;justify-content:space-between;align-items:center;
     font-family:'JetBrains Mono',monospace;font-size:11px;letter-spacing:.2em;color:{GOLD}">
  <span>OPEN DEMO &rarr;</span>
  <span style="width:7px;height:7px;border:1px solid {GOLD};transform:rotate(45deg);display:inline-block"></span>
</div>
"""
    png = BUILD / (p["out"] + ".png")
    render(base_page(body, w, h), png, w, h, s)
    im = Image.open(png).convert("RGB")
    im.save(ASSETS / (p["out"] + ".webp"), "WEBP", quality=88, method=6)
    print("  ->", p["out"] + ".webp", (ASSETS / (p["out"] + ".webp")).stat().st_size, "bytes")


if __name__ == "__main__":
    hero()
    section_header("01", "Profile", "WHO / HOW", ASSETS / "sec-01-profile.png")
    section_header("02", "Selected work", "TWO BUILDS", ASSETS / "sec-02-work.png")
    section_header("03", "Capabilities", "WHAT I DO", ASSETS / "sec-03-capabilities.png")
    section_header("04", "Contact", "OPEN TO WORK", ASSETS / "sec-04-contact.png")
    for p in PROJECTS:
        card(p)
