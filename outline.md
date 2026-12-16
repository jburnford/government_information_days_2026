# GID 2026 workshop: the deck as built (16 December 2026)

**Title:** *Colonial Office Lists, British Empire Documents and Linked Open Data* (the title in the GID schedule). Subtitle: *Text mining government publications at a new scale, 2012–2026.*

**Session:** Government Information Day 2026, Zoom, 16 December 2026, 1:50–3:20 p.m. Eastern (12:50 Saskatchewan). About 78 minutes of workshop, then questions to 90.

**Thread:** from 2012 to 2016 a team of five mined ten million pages of government publications and was defeated by the tables and the handwriting. In 2026 one historian with a coding agent turns a government serial into open, checkable data, snowballs out to a colony's whole printed record, and reads handwritten customs ledgers about as accurately as a person. What makes it possible is the work in this room: digitisation, metadata, persistent access.

**Source files:** each section is one file in `src/`; `src/build_deck.py` lists the order. Minutes are from the speaker notes. ★ animated, 🎬 video, ✂ cut if short of time. Every section's last slide has a specific question for the chat in its notes.

| # | Minutes | Slide ID | Title |
|---|---|---|---|
| | | **Opening** (`slides_open.html`) | |
| 1 | 0 | `title` | Colonial Office Lists, British Empire Documents and Linked Open Data |
| 2 | 0–1 | `llm-concerns` | My concerns about LLMs, and why I use them (teaching, a bubble, energy and climate, oligarchs; changing the world, I need to understand it and teach in it) |
| 3 | 1–2 | `overview` | Ninety minutes in seven sections |
| | | **1. Trading Consequences, 2012–2016** (`slides_2016.html`) | |
| 4 | 2–3 | `tc-corpus` | Ten million pages of government publications, 2012–2016 |
| 5 | 3–4 | `tc-coal` ★ | How it was meant to work: coal near Edmonton, 1857 (from the 2017 ProQuest talk) |
| 6 | 4–5 | `tc-tables` ★ | The trade tables became one long sentence |
| 7 | 5–6 | `tc-kew` | Handwritten letters could not be read |
| 8 | 6–8 | `tc-scores` | How well the 2016 system worked |
| 9 | 8–9 | `tc-turn` | Statement: from 2012 to 2016 the tables and the handwriting were out of reach; now they are the data |
| | | **2. Page to record** (`slides_page.html`) | |
| 10 | 9–10 | `pr-page` | Thousands of pages like this |
| 11 | 10–11 | `pr-atlas` 🎬 | The Imperial Careers atlas |
| 12 | 11–12 | `pr-base` | From pages to ground others can build on |
| 13 | 12–13 | `pr-questions` | Three steps between the OCR and the atlas |
| 14 | 13–14 | `pr-terms` | Three kinds of AI in this workshop |
| 15 | 14–15 | `pr-ocr` | Every block of OCR keeps its place on the page |
| 16 | 15–20 | `pr-ex` | Exercise 1: mark up Balmer (three minutes, answers in the chat) |
| 17 | 20–21 | `pr-ex-answer` | Balmer: the last two positions (debrief) |
| 18 | 21–22 | `pr-rules` ★ | Rules: mostly right, quietly wrong |
| 19 | 22–23 | `pr-hybrid` | Python, then the model, then Python |
| 20 | 23–24 | `pr-prompt` | The prompt is the decisions |
| 21 | 24–26 | `pr-ditto` ★ | Balmer's ditto, resolved |
| 22 | 26–28 | `pr-cost` ✂ | What reading the corpus cost |
| | | **3. People and places** (`slides_people.html`) | |
| 23 | 28–29 | `pp-forty` | Forty editions, one person |
| 24 | 29–30 | `pp-abery` | Abery or Carbery: one person or two? (chat vote) |
| 25 | 30–31 | `pp-abery-answer` | The ledger merged them, and kept the reason |
| 26 | 31–32 | `pp-three` | One entry, three kinds of link |
| 27 | 32–33 | `pp-cricket` | Eighteen officials Wikidata records as cricketers (Wikidata as a community record) |
| 28 | 33–34 | `pp-mcp` | Wikidata search: by meaning, then read |
| 29 | 34–35 | `pp-qlever` | For people, ask an exact question |
| 30 | 35–36 | `pp-victoria` | Which Victoria? A completed repair |
| 31 | 36–37 | `pp-checked` | What has been checked so far, and by whom (no human review yet; Wikidata as stand-in; errors remain) |
| 32 | 37–43 | `pp-exercise` | Exercise 2: decide three saved records (seven minutes, decisions in the chat) |
| 33 | 43–44 | `pp-harris` | Harris: link the person, keep the disagreement (debrief) |
| 34 | 44–46 | `pp-provenance` | Every record points back to its page |
| | | **4. Linked open data** (`slides_lod.html`) | |
| 35 | 46–48 | `lod-coordinates` | Wikidata gives every project the same coordinates |
| 36 | 48–50 | `lod-territories` | A graph of how British territories changed (Working Paper 002) |
| 37 | 50–52 | `lod-lincs` | An Indian Affairs officer as linked data (LINCS, already public) |
| 38 | 52–53 | `lod-join` | One person in both datasets: John A. Macdonald (Imperial Careers → Wikidata → VIAF → LINCS) |
| 39 | 53–54 | `lod-open` | Three open datasets, each with a DOI |
| | | **5. Snowballing** (`slides_ceylon.html`) | |
| 40 | 54–55 | `sb-base` | A base world for others to build on |
| 41 | 55–56 | `sb-scale` | One colony's printed record is twenty times the Lists |
| 42 | 56–57 | `sb-trade` 🎬 | Ceylon's trade, 1913–1928 |
| 43 | 57–59 | `sb-growth` ★ | Each source adds people and institutions to the base |
| 44 | 59–60.5 | `sb-inwood` | Eight minutes from question to source |
| 45 | 60.5–62 | `sb-wlo` ★ | Crown claims moved north after 1910 |
| | | **6. Handwriting** (`slides_ledgers.html`) | |
| 46 | 62–63 | `cu-ledgers` | The handwritten ledgers behind the printed trade tables |
| 47 | 63–66 | `cu-parity` | Gemini Neon and a person read the same 4,042 figures |
| 48 | 66–67 | `cu-decide` | Neither reading is taken as the truth |
| 49 | 67–69 | `cu-cocoa` ★ | The printed total catches a misread digit |
| 50 | 69–70 | `cu-century` | A century of customs ledgers |
| 51 | 70–71.5 | `cu-reach` 🎬 | Video: every place the ledgers name, every fifth year 1810–1895 (reach, not value) |
| | | **7. Canada78** (`slides_canada78.html`) | |
| 52 | 71.5–72.5 | `c78-build` | Canada's government record, built the same way |
| 53 | 72.5–73.5 | `c78-quinine` | Quinine: from Ceylon's hills to Canada (five sources joined; the militia's "Howard's quinine", 1899) |
| 54 | 73.5–74 | `c78-bark` | Ceylon flooded London with bark |
| 55 | 74–75 | `c78-cheap` | And quinine became cheap in Canada |
| 56 | 75–76 | `c78-hgis` | Two places called Westmeath in one 1891 list (HGIS Canada preview: grounding Canadiana in the census geography) |
| 57 | 76–77 | `c78-methods` | Two methods from Ceylon and the customs ledgers |
| 58 | 77–78 | `c78-lists` | What this work is built on |
| 59 | 78–90 | `closing` | Questions |

## Lessons from the Hopkins session (15 October 2026), now in the deck

- Exercises state their minutes on the slide and in the notes; don't advance until answers are in the chat.
- Each exercise is followed by a debrief slide (`pr-ex-answer`, `pp-harris`).
- No live demos: every result shown is saved output.
- Each section ends with a specific question for the chat, written into the notes, instead of "any questions?".

## Open questions for Jim

- Push to GitHub and turn on Pages, so the QR code and exercise links work before 12:50.
- The CUST 4 ledger images (`cu-ledgers`, `cu-cocoa`) are tagged Crown copyright, private, in the spark manifest. Clear their terms before the deck is public.
- Printed entries: slides 10 and 21 use 199,000 / 199,099 (the September build, as in the Hopkins workshop); the SSHA deck rounded an October recount to 196,000. Which build to cite?
- Delete the leftover CLS files at the repo root (listed in CLAUDE.md).
