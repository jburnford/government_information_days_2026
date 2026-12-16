# GID 2026 workshop: how this deck is built

Jim Clifford's 90-minute workshop for **Government Information Day(s) 2026**, a free Zoom conference run since 2011 by the Ontario Council of University Libraries Government Information Community (OCUL-GIC). Jim was invited by Hélène LeBlanc (Laurier), on Mark Humphries' suggestion.

**The foundation is the Hopkins workshop; the design language is the SSHA deck; the snowball material comes from the SSHA and CLS decks.** The slide-by-slide plan is in [outline.md](outline.md).

| Deck | Local | Live | Take from it |
|---|---|---|---|
| Johns Hopkins workshop, *Cleaning, Structuring and Grounding Historical Data*, 15 October 2026 (60 min, "very tight") | `~/johnhopkins` | jimclifford.ca/imperial-careers-workshop/slides.html?motion | The workshop: running order, exercises (`annotate/`, `review/`), `presenter.qmd` (likely questions, claims to keep bounded). Rebuild its slides in the SSHA look; don't copy its look |
| SSHA 2026, *Mapping the Colonial Administrative State* | `~/ceylon/ssha_talk` (working source), `~/ssha-2026` (published) | jimclifford.ca/ssha-2026/ | **The look and the build system**, and slides to copy: Colonial Office List, Ceylon, Wikidata, the snowball |
| CLS talk, *Do Better, Not More*, December 2026 | `~/cls_presentation` (Jim's slides: `sections/_1-jim-open.qmd`, `_4-jim-close.qmd`) | jimclifford.ca/cls_presentation/slides.html?motion | Content only (Quarto markup, a different look): Waste Lands map, eight minutes from question to source, customs ledgers, biscuit maps. Its timed-animation system is ported here |

Facts come from the projects' own files, cited in the speaker notes: Imperial Careers `~/col_matching` (README, `docs/OCR_AND_PARSING.md`); CUST 4 `~/spark-drive-archive/layer2_llm/cust4/CUST4_TWO_READINGS_REPORT.md`; Canada78 `~/Canada50` (`DESIGN.md`, `docs/SESSIONAL_PARSING.md`); Trading Consequences, *Historical Methods* 49.3 (2016), doi:10.1080/01615440.2015.1116419; Working Papers in Critical Search 002, doi:10.5281/zenodo.20189978; LINCS *Historical Indian Affairs Agents*, doi:10.5683/SP3/C0O4TS.

## The workshop

| | |
|---|---|
| Title | *Colonial Office Lists, British Empire Documents and Linked Open Data* (the GID schedule's title). Subtitle: *Text mining government publications at a new scale, 2012–2026* |
| Event | Government Information Day(s) 2026, OCUL-GIC. **Online, Zoom.** 14–17 December 2026, noon–4 p.m. Eastern. Jim's session: **16 December 2026, 1:50–3:20 p.m. Eastern (12:50 Saskatchewan)**, 90 minutes |
| Length | **90 minutes**: about 78 of workshop with two short exercises, 12 of questions. Use the extra time over Hopkins for participation and questions, not more slides |
| Speaker | Jim Clifford, Professor of History, University of Saskatchewan |
| Sections | Trading Consequences · Page to record · People and places · Linked open data · Snowballing · Handwriting · Canada78 |
| Public URL | jimclifford.ca/government_information_days_2026/ (GitHub Pages from `main` / `docs/`; turn Pages on) |

### Writing for this audience

Government-information, data and legal librarians, mostly academic and Ontario-heavy, plus archivists, digital preservationists, legislative librarians, journalists and civic-tech people.

- **Don't explain library terms** (serial, edition, depository, metadata, persistent identifier). **Gloss the AI and computing terms** where they first appear: OCR model, coding agent, open-weight model, grounding, knowledge graph.
- **Lead with the documents and where they break**: the page, the scan, the raw OCR, the record, and exactly where digitisation, OCR or cataloguing fails between them. Historiography in a sentence.
- **Linked Open Data is the key interest.** Show identifiers, DOIs, licences, SPARQL endpoints and CIDOC-CRM where they exist, and say who can reuse what.
- **Provenance on every slide that shows data**: edition, page, block; the scan's source; the model and version where known; and plainly what was not recorded.
- **Name the stewardship labour**: Google Books and the Internet Archive (the Colonial Office List scans), the British Library (India Office Lists), ProQuest (Parliamentary Papers), Canadiana/CRKN and its IIIF, Library and Archives Canada, Kew, The National Archives, the Ceylon digitisers, the hand transcribers.
- **Low tolerance for hype.** Measured results with sample and method. Errors as completed corrections. Keep Hopkins' *Claims to keep bounded*. The ledger claim is parity with a person, not superiority.
- **Expect operational questions** (OCR on dense tables, recording uncertainty, Crown copyright and licensing, long-term preservation, reuse by students and non-technical patrons). Answers go in the notes of the relevant slide.
- **Indigenous-history material.** Canada78's Indian Affairs material has no public website until consultation with Indigenous colleagues (`~/Canada50/DESIGN.md`). Show none of its records on a slide without Jim's explicit decision. The LINCS dataset is already public; keep its naming note.

### Zoom, not a room

- Share the browser window, with **Optimize for video clip** on for video and animated slides. Rehearse once on Zoom.
- Links go in the chat (deck, exercises); the title slide's QR code is for second devices. A slide that asks for a decision says what to type in the chat.
- GID sessions are usually not recorded; don't promise a recording.
- At most one network-dependent demo, with a saved fallback.

## The build system (from the SSHA deck)

| Path | What it is |
|---|---|
| `src/slides_*.html` | The slides: each a `<section class="slide ..." id="...">`, 1280 × 720, absolutely positioned HTML and inline SVG. Each file opens on its own in Chrome (slides stacked; `?dark` for dark) |
| `src/slides.css` | The SSHA stylesheet, plus a GID block at the end (notes, title slide, error/fixed colours, timed animation) |
| `src/anim.js` | SSHA's animations: `playYears` (`.clock` slides) and `playStages` (`.stages` slides) |
| `src/build_deck.py` | Assembles `ORDER` into `docs/index.html` and `docs/notes.html` (the notes are git-ignored, local only, never published); adds the section route and slide number; copies only the images, videos and fonts used |
| `src/render_slides.py` | PNG of every slide in one file, for checking |
| `src/images`, `src/videos`, `src/fonts` | Assets (fonts: Atkinson Hyperlegible Next and Mono, OFL) |
| `docs/` | The published site; committed for Pages |

Build and view:

```bash
python3 src/build_deck.py
cd docs && python3 -m http.server 4392   # http://localhost:4392/?motion
```

Deck keys: arrows/space, `d` dark, `f` full screen, `r` replay, **`n` speaker notes** in a second window that follows the deck.

### Writing a slide

- **Look**: copy the SSHA slides (`~/ceylon/ssha_talk/slides_*.html`). Label at 96px left, title `h2` 42px; route-map lines (`.line`, 7px, round caps) with stations (`.st`) and station labels (`.stn`, `.yr`, `.ln`); `.note` for one or two sentences under a visual; `.statement` for a one-sentence slide; `.video` for a full-screen clip. Colours are the SSHA variables (`--career`, `--iol`, `--tea`, `--bark`, `--rubber`, `--rice`, `--coconut`, `--neutral`, `--accent`). Lines are drawn, not boxes or cards.
- **Error and fixed colours** (`--error`, `--fixed`, classes `.err`, `.ok`) mean only error and checked; never decorative, and always with a word, ✗/✓ or strike-through. Don't use `--bark` beside them where it could be read as an error.
- **The route at the bottom is added by the build** from the slide's section in `ORDER`; don't hand-draw `.where`. Title, closing and `.video` slides get none.
- **Speaker notes**: `<aside class="notes">` inside the section, starting with the minute range (`23–25.`), then what to say, where each number comes from, and any question for the chat.
- **Timed animation** (from CLS): add `motion` to the slide's class and `data-at="ms"` to elements; effect classes `.rise`, `.mk`, `.mk.co`, `.mk.diff`, `.strike`, `.win`, `path.draw` (with `pathLength="1"`). About 8–15 s per slide; the final frame must read as a static slide (print and reduced motion show it).
- **Literal headings**, one idea per slide, real material only, `[TBD: …]` rather than an invented detail.

**Before calling a slide done**: build, screenshot it at 1280 × 720 in light and dark (and the final frame of an animation), and look for overflow and overlap.

## Working on this deck

- Single speaker, single repository. Commit in small steps with messages that say what changed for the audience. Push only when Jim asks.
- The CLS (Quarto) files at the repository root (`_head.md`, `slides.scss`, `slides-head.html`, `slides-motion.html`, `workshop.js`, `workshop-responsive.html`, `style-guide/`, `sections/`, `scripts/`, `media/`, and the root `fonts/` and `images/`, which are duplicated in `src/`) were copied in on 16 December 2026 before the switch to the SSHA system. They are not used or committed; delete them once Jim agrees.
