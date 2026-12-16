# GID 2026 workshop: slide outline, first draft (16 December 2026)

**Not yet approved by Jim.** Built from the Hopkins workshop (running order, exercises, notes), the SSHA and CLS decks (the snowball), and the 2016 *Historical Methods* paper. Every figure below is traced to a file; the source is in brackets and goes in the speaker notes.

**Working title:** *From Page Image to Open Data: Government publications, AI and one historian's snowball, 2016–2026.* (Jim to confirm.)

**Thread:** in 2016 a team of five mined ten million pages of government publications and was defeated by the tables and the handwriting. In 2026 one historian with a coding agent turns a government serial into open, checkable data, snowballs out to a colony's whole printed record, and reads handwritten customs ledgers about as accurately as a person. What makes it possible is the work in this room: digitisation, metadata, persistent access.

**Sections:** Ten years ago · Page to record · People and places · Linked open data · Snowballing · Handwriting · Canada78.

**Timing:** about 78 minutes of workshop and 12 of questions. ✂ marks cut candidates. 🎬 a video. ★ an animated slide. Sections are the route at the bottom of each slide.

---

## Opening (0–2)

1. **Title.** Government Information Days 2026; title, subtitle; Jim Clifford; QR code and address (also posted in the chat). Route map: 2016 → Colonial Office List → Ceylon (print) / customs ledgers (handwriting) / your collections (dotted). *Built.*
2. **Ninety minutes in six sections** (overview). *Built.*

## 1. Ten years ago (2–9)

Source: Clifford, Alex, Coates, Klein and Watson, "Geoparsing history: Locating commodities in ten million pages of nineteenth-century sources", *Historical Methods* 49.3 (2016), 115–131, doi:10.1080/01615440.2015.1116419.

3. **Ten million pages in 2016** (big numbers on a line). House of Commons Parliamentary Papers (ProQuest): 118,526 documents, 6,448,739 page images. Early Canadiana Online (Canadiana.org): 83,016 documents, 3,938,758 images. Confidential Prints (Adam Matthew): 140,010 images. Kew Directors' Correspondence: 24,765 letters. Total 10,527,507 images, 6.96 billion words (Table 1). Notes: a team of five in two countries, Digging into Data funding.
4. **The trade tables became one long sentence** (source beside its record). The *Annual Statement of the Trade and Navigation of the United Kingdom*: the OCR of one table read as a 210-word "sentence" ("GLASS— continued … D«nm&amp;rlc … Forolgn Countries … GLUE, SIZE, and GELATINE") beside what the page shows, a table. The pipeline related glass and glue to every country in it (p. 118).
5. **Handwritten letters could not be read** (text). The Kew letters were mined from short descriptions written by Kew's project team, not the letters (p. 116). Credit that cataloguing work.
6. **How well it worked** (bars). System F-score 0.62 for commodities and 0.61 for places; two trained historians agreed with each other at 0.72 and 0.82; 14.9% of the places in the test set contained OCR errors (pp. 122–123).
7. **Statement:** "In 2016 the tables and the handwriting were out of reach. Now they are the data." Hands to section 2; the customs ledgers in section 5 are the handwritten originals of the tables on slide 4.

## 2. Page to record (9–28)

8. **Thousands of pages like this** (SSHA s02). The 1913 Colonial Office List, pp. 561–562. *Credit:* scans digitised by Google, from the Internet Archive (the first page of each volume carries the Google Books notice); India Office Lists from the British Library (`col_matching/docs/OCR_AND_PARSING.md`).
9. **The atlas** 🎬 (SSHA s03, full screen). combined-mobility video.
10. **From pages to ground others can build on** (SSHA s04). 85 volumes · 196,000 printed entries · 47,000 people · 305,000 career events.
11. **Three questions a historian owns** (Hopkins). What counts as an event? Which entries are one person? What does an identifier assert?
12. **Definitions** (Hopkins). OCR model; coding agent (Claude Code); open-weight model (Qwen). One line each, in plain words.
13. **The raw OCR** (source beside its record, Hopkins "Start with the raw OCR"). Balmer's entry as Infinity-Parser2-Pro returned it, with its locator: edition, page, block, bounding box.
14. **Exercise 1: mark up Balmer** (5 min). The Hopkins annotate tool (link in chat). Three minutes tagging the last two postings, two comparing in chat.
15. **Rules: mostly right, quietly wrong** ★ (Hopkins regex demo).
16. **Python, then the model, then Python** (process; Hopkins "Develop the hybrid"). Python drops any place or year the source does not contain.
17. **The prompt is the decisions** (Hopkins).
18. **Balmer's ditto, resolved** ★ (error and fix; Hopkins). "do." → inherited place, flagged `place_inherited`; checked across affected records.
19. **What reading the corpus cost** (Hopkins). Where Qwen ran (OpenRouter, DGX Spark, Alliance cluster); measured tokens; hosted cost. ✂

## 3. People and places (28–46)

20. **Forty editions, one person** (Hopkins "Clean").
21. **Abery or Carbery?** (Hopkins). Decide in the chat before the reveal.
22. **One entry, three kinds of link** ★ (Hopkins ground-three).
23. **Search by meaning, then read; ask exactly when you can** ★ (Hopkins WikidataMCP + QLever, merged). ✂ to one slide.
24. **Which Victoria?** ★ (error and fix; Hopkins).
25. **Use the place as it was, and mint it if missing** (SSHA s14, British Ceylon vs Sri Lanka).
26. **Exercise 2: three saved records** (10 min). Hopkins review tool, R1 and R3 as recap, R8 (Harris) as the decision; answers by chat ("Copy decision and reason").
27. **Every record points back to its page** (provenance). Edition, page index, block index, bounding box. What was *not* recorded: checkpoint revisions, decoding settings, batch job IDs (`OCR_AND_PARSING.md`). Record those next time.
28. **The atlas, from the data** ✂ (link to jimclifford.ca/col_matching; Wodehouse across both Lists).

## 4. Linked open data (46–54)

LOD is what this room cares about most: the identifiers are what let other projects build on the data.

29. **Wikidata gives every project the same coordinates** (SSHA s13). Five sources name British Ceylon; one QID lets them meet.
30. **Territories change, so the identifiers must too** (visual). *A Cypher Knowledge Graph of British Imperial Territorial Evolution*, Working Papers in Critical Search 002 (14 May 2026, doi:10.5281/zenodo.20189978): 747 territories (314 colonial polities, 433 princely states), 1,203 typed relationships (EVOLVED_INTO 508, ADMINISTERED_UNDER 436). The Sankey of the Canadian lineage (`images/paste-2.png` in that paper). Notes: coding agents "regularly hallucinated Wikidata QIDs"; every QID was checked on a review page. The graph records British claims, not control on the ground.
31. **A government serial as Linked Open Data: LINCS** (source beside its record). *Historical Indian Affairs Agents*: 2,470 officers and employees, 1875–1916, from Library and Archives Canada's Indian Affairs Annual Reports. Data gathered by Benjamin Hoy; linked, matched and geolocated by the LINCS team under Jim's leadership. CIDOC-CRM, CC BY 4.0, doi:10.5683/SP3/C0O4TS; graph `http://graph.lincsproject.ca/hist-canada/ind-affairs`, SPARQL at fuseki.lincsproject.ca. One agent's record beside the annual-report line it came from. *Needs:* pick the record (a saved SPARQL result as fallback; at most one live demo). Use the LINCS naming note on the slide or in the notes.
32. **Open, citable, reusable** (route of DOIs). Imperial Careers (CC0, doi:10.5281/zenodo.21079938, JSONL, World Historical Gazetteer contribution); the territories graph (CC0, doi:10.5281/zenodo.20189978); LINCS Indian Affairs Agents (CC BY 4.0, doi:10.5683/SP3/C0O4TS).

## 5. Snowballing (54–62)

33. **A base world for others to build on** (SSHA s12).
34. **One colony's printed record is twenty times the Lists** (SSHA s05). Blue Books 41,000 pages; Gazettes 207,000; books, reports and planters' records 730,000. *Needs:* who digitised the Ceylon material, for the credit.
35. **Ceylon's trade, 1913–1928** 🎬 (SSHA r1; from the Blue Book trade ledgers).
36. **Crown claims moved north after 1910** ★ (CLS; Government Gazette Waste Lands notices by district; OCR pattern matches, trends not totals).
37. **Eight minutes from question to source** ★ (CLS, 30 November 2026 session log). ✂
38. **Each source adds people and institutions** (SSHA s26). ✂

## 6. Handwriting (62–70)

Source: `spark-drive-archive/layer2_llm/cust4/CUST4_TWO_READINGS_REPORT.md` (9 December 2026 run, 161 page-image answers).

39. **The ledgers behind the Annual Statement** (visual). A CUST 4 ledger page (The National Archives, UK) beside the printed table from slide 4. *Needs:* a page image Jim can show (TNA image terms).
40. **Two readings of the same 4,042 figures** (bars). British North America, 1809–1852; 1,571 lines matched by year, place and commodity, never by their figures. Misread: Gemini 1.98%, hand transcription 1.58% (95% intervals 1.59–2.46% and 1.24–2.02%). Material misreadings (≥1% of the figure and ≥£10): Gemini 15, hand 21 (0.37% and 0.52% of figures). Pounds misstated: 0.20% and 0.28% of £15.2 million compared. **Claim: about the same as a person, under 1% where it matters; not better** (p = 0.2 on material errors).
41. **Neither reading is the truth** (process). Disagreements decided by evidence neither reader produced: the line's own sums, the official rate per unit, the page image (115 of 122 decided by the page).
42. **The ledger corrects the print** (error and fix). 1899 Belgian raw cocoa read 10,432 in print; the ledger image and uk-trade-db show 13,432, which closes the cocoa lines to the abstract (`curated_cust4_hand_checked_figures.tsv`).
43. **A century of customs ledgers** ★ (CLS). ✂

## 7. Canada78 (70–78)

Work in progress, ending the workshop: the Canadian build, which will change as the Ceylon and Global Ghost Acres methods come home. Source: `~/Canada50` (`DESIGN.md`, `docs/SESSIONAL_PARSING.md`).

44. **Canada's government record, as one build** (route map, like the title slide). Dominion Sessional Papers, Canadiana series oocihm.9_08052: 372 volumes, about 298,000 pages, with Canadiana's IIIF page manifests as the page spine; the census LOD of HGIS Canada (about 13,000 persistent census subdivisions, 1.4 million census measurements); 51 volumes of Indian Affairs annual reports, 1880–1930; Imperial Careers; the UK trade tables.
45. **What comes from Ceylon and Ghost Acres** (comparison). From Ceylon: the base graph seeds the reading of the next source (snowball). From Ghost Acres: two independent readings ground each other (ledger and print). Applied to the Sessional Papers' annual reports and tables.
46. **Some of this is not published yet** (statement). The Indian Affairs reports and everything derived from them stay as data for researchers, with no public website, until consultation with Indigenous colleagues (`DESIGN.md`, 24 August 2026). Notes: OCAP; the LINCS dataset is already public and carries its own naming note.
47. **What made this possible, and what helps most** (two lists). Built on: Google Books and the Internet Archive; the British Library; ProQuest's Parliamentary Papers; Canadiana (CRKN) and its IIIF; Library and Archives Canada; Kew; The National Archives; the Ceylon digitisers; the hand transcribers. Helps most: stable page-level identifiers (IIIF), bulk download of images and text, clear rights statements, edition metadata.
48. **Questions** (closing). Links: the deck, the atlas, the three DOIs, the Hopkins exercises.

## Open questions for Jim

- Day and time of the session (GID runs 14–17 December).
- Title.
- The Gemini model name and version for the ledger reading ("Gemini Neon"?), and whether to name the student who made the hand transcription.
- A CUST 4 page image you can show, and who digitised the Ceylon material.
- Is "Canada78" the name to use on the slides (the repo is `Canada50`)?
- Reuse the Hopkins exercises where they are published (jimclifford.ca/imperial-careers-workshop/annotate/ and /review/), or copy them into this site?
