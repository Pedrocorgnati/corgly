# Images plan for the manuscript (companion to outline.md)

- Four jobs, not one rule that every picture is a diagram. A, diagrams and charts: IMG01, IMG02, IMG05, IMG06, IMG07, IMG09, IMG14. Preserve them. B, semantic illustrations of a contrast, still typeset, not a scene: IMG03 and IMG04. Preserve them. IMG04 is a production cue. A jump of the paper means the puff is still there. It is not a listening test and not proof of what a listener heard. C, communicative scenes: the cover café painting, one painted scene per chapter opener (see the openers below), and the padaria comic in chapter 6. D, editorial elements: the contents, the running heads, the callouts and the card the reader copies. They are typeset, not drawn.
- This pass works in three registers, each with a fixed role (spec §7.2). R1, painted scenes: the cover and the chapter openers in `illustrations/openers/`, gouache style, flat painterly shapes, warm light, no black outlines, no text except the painted word PADARIA on the cover. R2, vocabulary objects: isolated clay-style 3D icons from the author's Corgly bank, exported onto a white ground into `illustrations/objects/` and placed on book-palette tiles; gaps and stand-ins are listed in `illustrations/objects/MISSING.md`. R3, typographic diagrams: live HTML/SVG with real, selectable text, composed by `layout/html_figures.py`; the PNG files in `illustrations/` are only the fallback for figures not yet redrawn, plus the cover art.
- The cover painting was generated for this book. The openers and objects are the author's own Corgly art (generated or bank), registered in `_originals/provenance.json`. Do not overwrite illustrations/_originals.
- Text inside images is set in a font, not drawn. Portuguese, respellings and broad IPA must match the chapter letter for letter. Broad IPA appears only in the figures of chapters 3 and 4 and in the appendix minimal-pairs figure.
- Faces, mouths and objects are simple forms with limited color. No likeness of a real person, no logo, no trademark. One opener image with a headless figure was rejected and quarantined to `illustrations/_rejected/`.
- All figures are shared-deck friendly: dark ink on light paper, one idea per image, labels readable at PDF page width.

| ID | chapter | didactic purpose | suggested aspect ratio | planned final file name |
| --- | --- | --- | --- | --- |
| IMG00 | cover | Two adults talking at a café table on a Brazilian street, notebook open and blank, coffee between them | 2:3 | img00-cover-strategy-guide-false-beginner.png |
| IMG01 | 1 | Close on the page, far in conversation: learned words overlap; the short words of a chat do not | 16:9 | img01-ch01-close-and-far-similarity-board.png |
| IMG02 | 2 | Endings that usually convert: -tion to -ção, -ence to -ência, -ble to -vel, -ty to -dade. Difference is diferença, not diferência | 4:3 | img02-ch02-suffix-patterns-machine.png |
| IMG03 | 2 | Ten false friends. The English look-alike is crossed out; the real meaning is in green; the last line gives the word you actually wanted | 1:1 | img03-ch02-false-friends-trap-cards.png |
| IMG04 | 3 | The paper test in three panels: the strip flies after English pin and stays still after Portuguese pato. The jump shows a puff. It does not show what a listener heard | 16:9 | img04-ch03-aspiration-paper-test.png |
| IMG05 | 3 | Eight minimal pairs as twin tiles: puff against voiced, closed against open vowels, nasal against oral. Each tile carries its IPA, respelling and audio chip | 4:3 | img05-ch03-mid-and-nasal-vowel-chart.png |
| IMG06 | 4 | Clean pairs only: caro against carro changes the word. L at the end of a syllable, and s at the end of a syllable, usually only mark an accent. Stress is in the text, because it can do both | 16:9 | img06-ch04-meaning-versus-accent-table.png |
| IMG07 | 4 | Four sounds: what the mouth does | 4:3 | img07-ch04-tap-strong-r-s-voicing.png |
| IMG08 | 5 | Where a place is, or how far it is: ser or ficar. Where a person is right now: estar. Permanent versus temporary does not decide it. Blue tag: ser · green: estar · mustard: ficar | 1:1 | img08-ch05-ser-estar-decision-sketch.png |
| IMG09 | 5 | After quando, the verb is not the English present. I've seen this movie is Já vi esse filme. Tenho visto esse filme is crossed out | 16:9 | img09-ch05-subjunctive-future-timeline.png |
| IMG10 | 6 | The same lines, said to a friend and written out in full | 4:3 | img10-ch06-spoken-register-rewrite-board.png |
| IMG11 | 7 | The same request, direct, polite, and the way you will hear it in Brazil | 16:9 | img11-ch07-politeness-refusal-three-versions.png |
| IMG12 | 8 | Full closure in cada, lado and fogo. The soft Spanish consonant is the one to refuse | 1:1 | img12-ch08-spanish-stop-drill-card.png |
| IMG13 | 9 | A small deck reviewed on day 1, day 3, day 8 and day 27. A miss goes back to day 1 | 4:3 | img13-ch09-error-deck-interleaving.png |
| IMG14 | appendix | Practice pairs for the puff, the mid vowels, and nasal against oral | 3:2 | img14-appendix-minimal-pairs-poster.png |

## Visual program V-01..V-50 (status — gap-implementation pass 2026-10-23)

Machine-readable status of the visual program from spec §7.7. The IMG00–IMG14
table above is unchanged and remains the contract `compose_pages.py` validates.

### Openers (R1) — placed, content-verified

Every opener file was inspected and renamed so the file matches the chapter
whose brief its content actually satisfies. `compose_pages.py` reads the art
from the `OPENER_ART` map: the final round replaced the openers of chapters
1, 2, 6, 8 and 9 with new 4:3 scenes in `illustrations/scenes/` (spec §9.3);
the other chapters keep `illustrations/openers/<anchor>.jpg`. The alt text
describes what the image really shows.

| V-item | Chapter | File | Content verified |
| --- | --- | --- | --- |
| V-01 | ch01 | `scenes/ch01-opener-page-vs-chat.jpg` | split scene: museum label reading / lost at bus stop |
| V-02 | ch02 | `scenes/ch02-opener-bookstore-door.jpg` | bookstore glass door, blank hanging sign (PUXE set in type over it) |
| V-03 | ch03 | `openers/ch03.jpg` | Sunday family lunch, wide |
| V-04 | ch04 | `openers/ch04.jpg` | used-car lot, blank price tag |
| V-05 | ch05 | `openers/ch05.jpg` | airport arrivals, waving |
| V-06 | ch06 | `scenes/ch06-opener-padaria-street.jpg` | morning street corner outside a padaria, Daniel and Marina chatting |
| V-07 | ch07 | `openers/ch07.jpg` | office, report discussion at a table |
| V-08 | ch08 | `scenes/ch08-opener-retune.jpg` | hand tuning a vintage radio between two book stacks |
| V-09 | ch09 | `scenes/ch09-opener-study-desk.jpg` | study desk: flashcards, calendar, headphones, coffee |
| V-10 | appendix | `openers/appendix.jpg` | street market, mangoes, striped awnings |

Chapter 6 comic panels: `openers/bakery-1.jpg` (counter, matches "Daniel is
about to order"), `openers/bakery-2.jpg` (attendant names the price, generated
2026-10-23), `openers/bakery-3.jpg` (Daniel cups a hand behind his ear,
generated 2026-10-23), `scenes/ch06-bakery-panel-4.jpg` (the attendant points to a buttered
roll toasting on the griddle; replaces the old domestic kitchen scene). `openers/padaria-chapa.jpg` is the spare griddle
scene. The original `bakery-1.jpg` (headless figure) is quarantined in
`illustrations/_rejected/` and must never be used.

### Objects (R2) — exported from the Corgly bank

61 objects in `illustrations/objects/` (16 pre-existing + 45 exported on
2026-10-23, including the generated `sabia.jpg`). Coverage includes every
concept the false-friend, minimal-pair, gender and ser/estar cards need
(avô/avó, polegar, prédio, relógio, TV, família, escola, jornal, troféu,
fábrica, lua, sol, mala, farmácia, ônibus, táxi, guarda-chuva, chave,
ingresso, celular, mapa, porta, xícara, sofá, máscara, lista, recibo, aluno,
tecido, fantasia, agenda, moeda, envelope, lenço, médico, cansado, aeroporto,
reunião, raio, calendário, fones, lápis, nota musical, canário). Remaining
gaps and stand-ins: `illustrations/objects/MISSING.md`.

New generated icons (spec §9.4) live in `illustrations/icons/` as 600×600
transparent PNGs (`i01-resumir` … `i18-mapa`) and replace the wrong bank
objects, the six monogram placeholders and the repeated calendar/door icons.
Agent B generates them; figures reference the exact file names.

New scenes (spec §9.3) in `illustrations/scenes/`: the ch01/02/06/08/09
openers, the ch06 bakery panel 4 (`ch06-bakery-panel-4.jpg`, wired into the
comic in chapter 6), the ch07 "drop by later" scene and the ch09 tutor
feedback scene (both figures composed in the manuscripts).

### Scenes and icons — final polish pass 2026-10-23 (spec §9)

Generated with the Codex CLI imagegen (gpt-image family), full prompts in
`_originals/provenance.json`; intact generation originals in `_originals/`.
All scenes are 4:3, 1365x1024, JPEG q85 sRGB, no text anywhere; every
character appears exactly once per scene (S-07: Daniel exactly twice, once
per half). All icons are 600x600 transparent PNG, clay style matching
`objects/aluno.jpg`, no text/numbers (tick marks only on dials).

| Item | File | Status |
| --- | --- | --- |
| S-01 | `scenes/ch02-opener-bookstore-door.jpg` | generated 2026-10-23, approved (blank sign for composed PUXE) |
| S-02 | `scenes/ch06-opener-padaria-street.jpg` | generated 2026-10-23, approved |
| S-03 | `scenes/ch06-bakery-panel-4.jpg` | generated 2026-10-23, approved (matches panels 1-3, space for speech bubble) |
| S-04 | `scenes/ch08-opener-retune.jpg` | generated 2026-10-23, approved |
| S-05 | `scenes/ch09-opener-study-desk.jpg` | generated 2026-10-23, approved |
| S-06 | `scenes/ch07-drop-by-later.jpg` | generated 2026-10-23, approved |
| S-07 | `scenes/ch01-opener-page-vs-chat.jpg` | generated 2026-10-23, approved (replaces 3x-Daniel opener) |
| S-08 | `scenes/ch09-tutor-feedback.jpg` | generated 2026-10-23, approved |
| I-01..I-18 | `icons/i01-resumir.png` … `icons/i18-mapa.png` | generated 2026-10-23, approved (replace monograms/wrong icons per spec §9.4) |
| harmonization | `icons/obj-*.png` (38 bank icons) | white/gray square backgrounds removed to transparent 600x600 PNG; car saturation restored (1.35) |
| cover retouch | `img00-cover-strategy-guide-false-beginner.png` | lipstick mark on cup rim removed (manual PIL inpaint); pristine backup in `illustrations/_rejected/cover-pre-retouch-backup.png` |

### Diagrams and cards (R3) — live HTML

`layout/html_figures.py` composes the typographic figures as HTML/SVG with
real text (M6); `illustrations/img*.png` remains the fallback for figures not
yet redrawn. V-12 through V-50 keep their spec destinations; cards that pair
words with R2 objects are composed on book-palette tiles per §7.2/§7.4.
All fifteen figures IMG01–IMG14 are now drawn live (IMG04 paper test and
IMG12 closure drill included); the legacy PNGs stay on disk as the fallback
only. In-chapter R3 components (V-13, V-14, V-17, V-18, V-26, V-27, V-30,
V-31, V-32, V-34, V-36, V-37, V-38, V-41, V-43, V-45, V-46, V-49) are raw
HTML in the manuscripts; compose_pages.py adds the audio-chip icon, the
section icons, the opener checklist, the priority ladder, the listening
write-in lines and the Portuguese .pt styling for leading bold list items.

### Build

`layout/compose_pages.py` writes the pages and manifest;
`layout/build_pdf.py` renders the tagged PDF (pdf/ua-1 when supported) with
Title, Author, Subject, Keywords, dates and /Lang en-US.
