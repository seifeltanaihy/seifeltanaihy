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
    "meta": "EIGHT SELECTED BUILDS \u00b7 FRONT-END \u00b7 CYBERSECURITY",
    "place": "EGYPT \u00b7 REMOTE",
    "photo": "photo.jpg",
}

PROJECTS = [
    dict(n="01", img="shot-aegispentest", out="card-01-aegispentest", title="AEGISPENTEST",
         tag="SECURITY UI", url="https://seifeltanaihy.github.io/aegispentest-demo/",
         desc="Dashboard for a web-security assessment tool: scans, findings and reports."),
    dict(n="02", img="shot-ips", out="card-02-ips", title="IPS-by-ML",
         tag="SECURITY UI", url="https://seifeltanaihy.github.io/ips-by-ml-demo/",
         desc="Live monitoring console for an intrusion-prevention project."),
    dict(n="03", img="shot-ueba", out="card-03-ueba", title="UEBA-SIEM",
         tag="SECURITY UI", url="https://seifeltanaihy.github.io/ueba-siem-demo/",
         desc="Incident console for an insider-threat tool: alerts, risk scores, audit trail."),
    dict(n="04", img="shot-nursing", out="card-04-nursing", title="Nursing Room",
         tag="PRODUCT UI", url="https://seifeltanaihy.github.io/nursing-room-demo/",
         desc="Owner, doctor, patient and admin screens for nursing rooms."),
    dict(n="05", img="shot-taekwondo", out="card-05-taekwondo", title="Taekwondo Academy",
         tag="PRODUCT UI", url="https://seifeltanaihy.github.io/taekwondo-academy-demo/",
         desc="Students, belts, attendance and finance screens for an academy. Arabic RTL."),
    dict(n="06", img="shot-wedding", out="card-06-wedding", title="Wedding Invitation",
         tag="WEB · UI", url="https://seifeltanaihy.github.io/wedding-invitation-demo/",
         desc="A one-page digital invitation: typography, live countdown and RSVP."),
    dict(n="07", img="shot-chatbot", out="card-07-chatbot", title="Chatbot",
         tag="AI UI", url="https://seifeltanaihy.github.io/chatbot-demo/",
         desc="Chat interface for a conversational assistant, built for long threads."),
    dict(n="08", img="shot-mostakbal", out="card-08-mostakbal", title="Mostakbal Watan",
         tag="E-LEARNING UI", url="https://seifeltanaihy.github.io/mostakbal-watan-demo/",
         desc="Course platform landing page and sign-in screen. Arabic RTL, token-based CSS."),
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
    url = p["url"].replace("https://", "").rstrip("/")
    body = f"""
<div style="position:absolute;inset:0;background:#FBF8F2;border:1px solid #E6DFD0;border-radius:18px"></div>
<div style="position:absolute;left:22px;top:22px;width:{w-44}px;height:404px;background:#FFFFFF;
     border:1px solid #E6DFD0;border-radius:12px;overflow:hidden;
     box-shadow:0 18px 40px rgba(23,20,15,.10)">
  <div style="height:30px;background:#F2EDE2;border-bottom:1px solid #E6DFD0;display:flex;align-items:center;gap:6px;padding:0 12px">
    <span style="width:8px;height:8px;border-radius:50%;background:#D8CDBA"></span>
    <span style="width:8px;height:8px;border-radius:50%;background:#D8CDBA"></span>
    <span style="width:8px;height:8px;border-radius:50%;background:#D8CDBA"></span>
    <span style="margin-left:10px;flex:1;height:15px;border-radius:8px;background:#FFFFFF;border:1px solid #E6DFD0;
          display:flex;align-items:center;padding:0 8px;font-family:'JetBrains Mono',monospace;
          font-size:8.5px;letter-spacing:.06em;color:#8A8175">{url}</span>
  </div>
  <div style="height:372px;background-image:url('{shot}');background-size:cover;background-position:top center"></div>
</div>
<div style="position:absolute;left:22px;top:448px;width:{w-44}px;display:flex;justify-content:space-between;
     font-family:'JetBrains Mono',monospace;font-size:11.5px;letter-spacing:.2em">
  <span style="color:#A8792F">{p['n']}</span>
  <span style="color:#8A8175">{p['tag']}</span>
</div>
<div class="serif" style="position:absolute;left:22px;top:470px;width:{w-44}px;font-size:37px;line-height:1.05;
     letter-spacing:-.01em;color:#17140F">{p['title']}</div>
<div style="position:absolute;left:22px;top:522px;width:{w-58}px;font-size:13.5px;line-height:1.55;color:#5B5449">{p['desc']}</div>
<div style="position:absolute;left:22px;right:22px;bottom:20px;padding-top:13px;border-top:1px solid #E6DFD0;
     display:flex;justify-content:space-between;align-items:center;
     font-family:'JetBrains Mono',monospace;font-size:11px;letter-spacing:.2em;color:#A8792F">
  <span>OPEN DEMO &rarr;</span>
  <span style="width:7px;height:7px;border:1px solid #A8792F;transform:rotate(45deg);display:inline-block"></span>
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
    section_header("02", "Selected work", "EIGHT BUILDS", ASSETS / "sec-02-work.png")
    section_header("03", "Capabilities", "WHAT I DO", ASSETS / "sec-03-capabilities.png")
    section_header("04", "Contact", "OPEN TO WORK", ASSETS / "sec-04-contact.png")
    for p in PROJECTS:
        card(p)
