# Missing and stand-in objects — gap-implementation pass 2026-10-23

Register R2 (vocabulary objects) comes first from the Corgly bank
(`corgly-desktop/public`, read-only). This file lists every concept the bank
could not supply as a matching object, what needs it, and the decision taken.
Exports actually performed are logged in `layout/export_bank_objects.py` and
registered in `../_originals/provenance.json`.

## Solved in this pass

| Concept | Needed by | Decision | Result |
| --- | --- | --- | --- |
| sabiá (thrush) | V-14 / V-20 minimal-pair card (sabiá vs. sabia), appendix pairs | generated (Codex imagegen, R2 clay style, white ground) | `sabia.jpg` — orange-brown thrush, no text, QA passed |
| tom / nota musical | V-14 / appendix pair tom vs. dom | bank stand-in accepted | `nota-musical.jpg` from `música.png` (floating pastel notes). A single-note icon would be cleaner; optional generate later. |
| calendário | V-16/V-18 false friends (data, eventualmente) | bank | `calendario.jpg` from `data-calendario.png` |
| fones | V-09 study desk; listening chips | bank | `fones.jpg` from `fone.png` |
| lápis | self-test icon; V-09 | bank | `lapis.jpg` from `lápis.png` |

## Open gaps (no bank match; decision recorded)

| Concept | Needed by | Decision |
| --- | --- | --- |
| médica (woman doctor with stethoscope) | §7.5 grammar-and-speech list (doctor scene/dialogue) | `medico.jpg` (male doctor, bank `médico.png`) copied as stand-in. Generate a female variant later only if the final V-item specifies a woman. |
| raio (lightning bolt as object) | weather/small-talk vocabulary | `raio.jpg` from `trovao.png` = storm cloud with lightning over a house (scene-ish, not a pure bolt). Usable; generate a pure bolt later if a clean object is wanted. |
| lenço (handkerchief as object) | clothing/repair vocabulary | `lenco.jpg` from `lenco-de-mao.png` = a woman holding a handkerchief (concept in use, person shown). No plain handkerchief object exists in the bank. |

## Rejected (never use)

| File | Reason |
| --- | --- |
| `../_rejected/bakery-1-headless.jpg` | Anatomy QA fail: the elderly man at the table has no head (shirt and hands only). Quarantined out of `../openers/`. The name `bakery-1.jpg` now carries the padaria-counter scene that matches its caption in manuscript ch. 6. |

## Notes for the figure builder

- `familia.jpg` (bank `família.png`) shows two adults with two children. The
  "no children in the foreground" rule in §7.2 targets generated R1 scenes;
  this is the author's own bank art and the only family-group icon, kept for
  the parentes card. If it bothers the final QA, fall back to typographic-only.
- `canario.jpg` (yellow canary) is a stand-in songbird for sabiá only if a
  second bird icon is ever wanted; prefer the generated `sabia.jpg`.
