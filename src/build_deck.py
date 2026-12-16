"""Assemble the slide files in this folder into the published deck, docs/index.html, and the speaker notes,
docs/notes.html (git-ignored: it works from the local preview and is never published).

    python3 src/build_deck.py

Each slide is a <section class="slide ..." id="..."> in one of the slides_*.html files here. A slide may hold
<aside class="notes">...</aside> (speaker notes, which start with the minute range). Change ORDER to reorder or
drop slides, then rerun.

The build adds to every slide except the title, closing and full-screen video slides the small route at the
bottom left (which section of the workshop this is) and to the deck the slide number. It copies only the images,
videos and fonts the deck uses into docs/.

Deck keys: right/space/PageDown next, left/PageUp back, Home/End, d dark, f full screen, r replay an animated
slide, n open the speaker notes in a second window (it follows the deck). The address keeps the slide number
(index.html#7); add ?dark to start dark and ?motion to play animations even when the system asks for reduced motion.
"""
import html as H
import re
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOCS = HERE.parent / "docs"
TITLE = "Colonial Office Lists, British Empire Documents and Linked Open Data"

# The workshop's sections, in order: the route at the bottom of each slide.
SECTIONS = ["Trading Consequences", "Page to record", "People and places", "Linked open data", "Snowballing", "Handwriting", "Canada78"]

# (slide file, [slide ids], section index or None for no route)
ORDER = [
    ("slides_open.html", ["title", "llm-concerns", "overview"], None),
    ("slides_2016.html", ["tc-corpus", "tc-coal", "tc-tables", "tc-kew", "tc-scores", "tc-turn"], 0),
    ("slides_page.html", ["pr-page", "pr-atlas", "pr-base", "pr-questions", "pr-terms", "pr-ocr", "pr-ex", "pr-ex-answer",
                          "pr-rules", "pr-hybrid", "pr-prompt", "pr-ditto", "pr-cost"], 1),
    ("slides_people.html", ["pp-forty", "pp-abery", "pp-abery-answer", "pp-three", "pp-cricket", "pp-mcp", "pp-qlever", "pp-victoria", "pp-checked",
                            "pp-exercise", "pp-harris", "pp-provenance"], 2),
    ("slides_lod.html", ["lod-coordinates", "lod-territories", "lod-lincs", "lod-join", "lod-open"], 3),
    ("slides_ceylon.html", ["sb-base", "sb-scale", "sb-trade", "sb-growth", "sb-inwood", "sb-wlo"], 4),
    ("slides_ledgers.html", ["cu-ledgers", "cu-parity", "cu-decide", "cu-cocoa", "cu-century", "cu-reach"], 5),
    ("slides_canada78.html", ["c78-build", "c78-quinine", "c78-bark", "c78-cheap", "c78-hgis", "c78-methods", "c78-lists", "closing"], 6),
]

NO_ROUTE = ("video", "full", "title-slide", "closing")


def sections(text):
    return {m.group(1): m.group(0) for m in re.finditer(r'<section class="slide[^"]*" id="([^"]+)">.*?</section>', text, re.S)}


def route(k):
    """The small route at the bottom left: one dot per section, the current one larger and blue."""
    dots = "".join(f'<circle cx="{6 + 36 * j}" cy="10" r="{6 if j == k else 4}" fill="var(--{"accent" if j == k else "neutral"})"/>'
                   for j in range(len(SECTIONS)))
    end = 6 + 36 * (len(SECTIONS) - 1)
    return (f'<svg class="where" width="500" height="20" aria-hidden="true"><path d="M6 10 H{end}" stroke="var(--neutral)" stroke-width="3"/>'
            f'{dots}<text x="{end + 18}" y="15">{H.escape(SECTIONS[k])}</text></svg>')


def main():
    cache, slides, notes = {}, [], []
    for name, ids, sec in ORDER:
        if name not in cache:
            cache[name] = sections((HERE / name).read_text(encoding="utf-8"))
        for sid in ids:
            s = cache[name][sid]
            m = re.search(r'<aside class="notes">(.*?)</aside>', s, re.S)
            notes.append((sid, m.group(1).strip() if m else ""))
            s = re.sub(r'\s*<aside class="notes">.*?</aside>', "", s, flags=re.S)
            cls = re.match(r'<section class="([^"]*)"', s).group(1).split()
            if sec is not None and not any(c in NO_ROUTE for c in cls):
                s = s.replace("</section>", f"  {route(sec)}\n</section>")
            slides.append(s)

    css = (HERE / "slides.css").read_text(encoding="utf-8")
    anim = (HERE / "anim.js").read_text(encoding="utf-8")
    page = PAGE.replace("@TITLE@", H.escape(TITLE)).replace("@CSS@", css).replace("@ANIM@", anim) \
               .replace("@N@", str(len(slides))).replace("@SLIDES@", "\n".join(slides))
    DOCS.mkdir(exist_ok=True)
    (DOCS / "index.html").write_text(page, encoding="utf-8")
    (DOCS / ".nojekyll").write_text("")

    # Speaker notes: one block per slide, in deck order, with the slide's title.
    blocks = []
    for n, ((sid, note), s) in enumerate(zip(notes, slides), 1):
        t = re.search(r"<h[12][^>]*>(.*?)</h[12]>", s, re.S) or re.search(r'class="statement"[^>]*>(.*?)</', s, re.S)
        head = re.sub(r"<[^>]+>", "", t.group(1)) if t else sid
        blocks.append(f'<section id="n{n}"><h2><span>{n}</span> {head}</h2>{note or "<p class=none>No notes yet.</p>"}</section>')
    (DOCS / "notes.html").write_text(NOTES.replace("@TITLE@", H.escape(TITLE)).replace("@BLOCKS@", "\n".join(blocks)), encoding="utf-8")

    # Copy only the files the deck refers to.
    refs = set(re.findall(r'(?:src|poster|href)="((?:images|videos)/[^"#?]+)"', page)) | set(re.findall(r'url\("(fonts/[^"]+)"\)', page))
    missing = []
    for ref in sorted(refs):
        src = HERE / ref
        if not src.exists():
            missing.append(ref); continue
        (DOCS / ref).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, DOCS / ref)
    if (HERE / "exercises").is_dir():                       # the two exercises, copied whole
        shutil.copytree(HERE / "exercises", DOCS / "exercises", dirs_exist_ok=True)
    print("wrote", DOCS / "index.html", "|", len(slides), "slides |", len(refs) - len(missing), "files copied")
    if missing:
        print("MISSING:", *missing, sep="\n  ")


PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>@TITLE@</title>
<!-- Written by src/build_deck.py from the slide files in src/; edit those, not this. @N@ slides. -->
<style>
@CSS@
html, body { margin: 0; height: 100%; background: var(--ground); overflow: hidden; }
#stage { position: absolute; left: 50%; top: 50%; width: 1280px; height: 720px; transform-origin: 0 0; }
#stage > .slide { position: absolute; left: 0; top: 0; margin: 0; display: none; }
#stage > .slide.on { display: block; }
#count { position: fixed; right: 14px; bottom: 10px; font: 14px "Atkinson Next", Arial, sans-serif; color: var(--second); opacity: .7; }
@media print {
  html, body { height: auto; overflow: visible; }
  #stage { position: static; transform: none !important; width: auto; height: auto; }
  #stage > .slide { position: relative; display: block; break-after: page; }
  #count { display: none; }
}
</style>
</head>
<body>
<div id="stage">
@SLIDES@
</div>
<div id="count"></div>
<script>
@ANIM@

// Timed animation (from the CLS deck): on a slide with class "motion", each element with data-at="ms" gets the
// class "on" that many milliseconds after the slide opens. Reduced motion shows the final frame unless ?motion.
const REDUCED = matchMedia('(prefers-reduced-motion: reduce)').matches && !location.search.includes('motion');
function finalMotion(s) { (s._m || []).forEach(clearTimeout); s._m = null; s.querySelectorAll('[data-at]').forEach(e => e.classList.add('on')); }
function playMotion(s) {
  finalMotion(s);
  if (REDUCED) return;
  const els = [...s.querySelectorAll('[data-at]')];
  s.classList.add('motion-reset'); els.forEach(e => e.classList.remove('on')); void s.offsetWidth; s.classList.remove('motion-reset');
  s._m = els.map(e => setTimeout(() => e.classList.add('on'), +e.dataset.at));
}
if (location.search.includes('dark')) document.documentElement.classList.add('dark');
const S = [...document.querySelectorAll('#stage > .slide')], stage = document.getElementById('stage'), count = document.getElementById('count');
const chan = 'BroadcastChannel' in window ? new BroadcastChannel('gid-2026-deck') : null;
let i = Math.min(S.length - 1, Math.max(0, (parseInt(location.hash.slice(1)) || 1) - 1));
function fit() { const k = Math.min(innerWidth / 1280, innerHeight / 720); stage.style.transform = `scale(${k}) translate(-50%, -50%)`; }
function show(n) {
  i = Math.min(S.length - 1, Math.max(0, n));
  S.forEach((s, j) => {
    const here = j === i; s.classList.toggle('on', here);
    const v = s.querySelector('video'); if (v) { if (here) { v.currentTime = 0; v.play().catch(() => {}); } else v.pause(); }
    if (s.querySelector('.clock')) { if (here && !REDUCED) playYears(s); else stopYears(s); }
    if (s.classList.contains('stages')) { if (here && !REDUCED) playStages(s); else stopStages(s); }
    if (s.classList.contains('motion')) { if (here) playMotion(s); else finalMotion(s); }
  });
  history.replaceState(null, '', location.search + '#' + (i + 1)); count.textContent = (i + 1) + ' / ' + S.length;
  if (chan) chan.postMessage({ slide: i + 1 });
}
addEventListener('resize', fit);
addEventListener('keydown', e => {
  if (e.ctrlKey || e.metaKey || e.altKey) return;
  if (['ArrowRight', 'PageDown', ' ', 'Enter'].includes(e.key)) { show(i + 1); e.preventDefault(); }
  else if (['ArrowLeft', 'PageUp', 'Backspace'].includes(e.key)) { show(i - 1); e.preventDefault(); }
  else if (e.key === 'Home') show(0); else if (e.key === 'End') show(S.length - 1);
  else if (e.key === 'd') document.documentElement.classList.toggle('dark');
  else if (e.key === 'n') window.open('notes.html#n' + (i + 1), 'gid-notes', 'width=760,height=900');
  else if (e.key === 'r') { const s = S[i]; if (s.querySelector('.clock')) playYears(s); else if (s.classList.contains('stages')) playStages(s); else if (s.classList.contains('motion')) playMotion(s); }
  else if (e.key === 'f') (document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen());
});
addEventListener('click', e => { if (e.target.closest('video, a, button')) return; show(i + (e.clientX < innerWidth / 3 ? -1 : 1)); });
if (chan) chan.onmessage = e => { if (e.data && e.data.ask) chan.postMessage({ slide: i + 1 }); };
fit(); show(i);
</script>
</body>
</html>
"""

NOTES = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Speaker notes: @TITLE@</title>
<style>
@font-face { font-family: "Atkinson Next"; src: url("fonts/AtkinsonHyperlegibleNext-Regular.woff") format("woff"); font-weight: 400; }
@font-face { font-family: "Atkinson Next"; src: url("fonts/AtkinsonHyperlegibleNext-Bold.woff") format("woff"); font-weight: 700; }
body { margin: 0 auto; max-width: 46em; padding: 1.5em; background: #FDFCF9; color: #404040; font: 19px/1.45 "Atkinson Next", Arial, sans-serif; }
h1 { font-size: 1.1em; color: #5C6166; }
section { padding: .6em 1em 1em; margin: 0 0 .8em; border-left: 4px solid transparent; }
section.now { border-left-color: #1F5F96; background: #F2EFE6; }
h2 { font-size: 1.15em; color: #22272B; margin: .2em 0 .5em; }
h2 span { color: #1F5F96; margin-right: .4em; }
.none { color: #8C8880; }
</style>
</head>
<body>
<h1>Speaker notes: @TITLE@. This page follows the deck when both are open in the same browser.</h1>
@BLOCKS@
<script>
const chan = 'BroadcastChannel' in window ? new BroadcastChannel('gid-2026-deck') : null;
function go(n) { document.querySelectorAll('section').forEach(s => s.classList.toggle('now', s.id === 'n' + n));
  const el = document.getElementById('n' + n); if (el) el.scrollIntoView({ block: 'start', behavior: 'smooth' }); }
if (chan) { chan.onmessage = e => { if (e.data && e.data.slide) go(e.data.slide); }; chan.postMessage({ ask: true }); }
if (location.hash) go(location.hash.slice(2));
</script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
