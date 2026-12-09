# Version v1.2: references without line breaks and line-end hyphens (English and French)

The same units as `../v1.0/` and `../v1.1/` (same ids, same OCR text, same file layout), with the **reference** (`ground_truth.transcription_unit`) revised once more. The OCR text is never touched, in any version.
File names have `v1.2` in place of the benchmark version (`hipe-ocrepair-bench_v1.2_..._train_en.jsonl`).

This file lists every change made to the data since the official competition release `v0.9`, version by version, so that a reference text can be traced back to its source. The counts below come from comparing the files of the versions unit by unit (same collection, language, split and document id).

## Summary

| Version | What changed with respect to the version before | Units |
|---|---|---|
| `v0.9` | The official HIPE-OCRepair-2026 data, as released. Nothing changed. | 3,228 (all languages) |
| `v0.95` | Not a new text: the German data and the other ICDAR 2019 languages are set aside here, to be checked later. | |
| `v1.0` | English and French only; the ICDAR 2019 data added; in the references of `impresso-snippets` and `overproof` the hyphenation mark `¬` is written as `-`. | 4,808 |
| `v1.1` | References revised by an LLM and rules (3,105 units changed). For training. | 4,808 |
| `v1.2` | In `impresso-snippets` and `overproof`: line breaks removed; strict rules for the hyphens at the end of a line. In `icdar2019`: leftover special hyphens joined. | 4,808 |

The OCR text is identical in all versions. Only the reference changes.

## From v0.9 to v1.0

- **Languages.** Only English and French are kept in `v1.0`. The German datasets (`dta19`, `impresso-nzz`, `impresso-snippets/de`) and the German sub-collections of ICDAR 2019 are in `../v0.95/de-to-check/`, the other ICDAR 2019 languages in `../v0.95/other-languages/`.
- **ICDAR 2019 added.** The English and French data of the ICDAR 2019 competition on post-OCR text correction (Rigaud et al., 2019), converted to the same `jsonl` format with the competition's own train/test split and no dev set: 3,045 units (see `../v1.0/icdar2019/README.md` for sources and licenses, and `scripts/convert_icdar2019.py`).
- **The mark `¬`.** In the references of `impresso-snippets` and `overproof`, the mark `¬` that ends a hyphenated line is written as `-` (`oc¬⏎casion` becomes `oc-⏎casion`). This changes the reference of 251 of the 320 snippet units and 194 of the 206 Overproof units (the units that contain the mark). The OCR text keeps `¬` where it had it. `icdar2017` is unchanged.
- **Unchanged.** `icdar2017` (English and French) and the units themselves: no unit was added, removed or renumbered inside the three competition collections that remain.

## From v1.0 to v1.1

The references are revised by an LLM and rules (no human review yet), in 3,105 of 4,808 units: typos in the reference, missing or extra spaces, case, accents, punctuation, and words left split by a hyphen or by `¬` at the end of a line. The details, the steps and the counts per collection are in [`../v1.1/README.md`](../v1.1/README.md), and the edits in `../../../corrections/`. Use `v1.1` for **training**. Scores against it are not comparable with the participants' scores.

## From v1.1 to v1.2 (this version)

The change is in the references of three collections. The references of `icdar2017` are the same as in `v1.1`, except one unit of `icdar2017` EN train.

| collection | units | references that differ from v1.1 |
|---|---|---|
| `impresso-snippets` (EN, FR; dev, test, train) | 320 | 320 (all) |
| `overproof` (EN; dev, test, train) | 206 | 205 (all but one) |
| `icdar2019` (EN, FR; test, train) | 3,045 | 113 |
| `icdar2017` | 1,235 | 1 |

1. **Line breaks removed (`impresso-snippets`, `overproof`).** In `v1.1` the references still had the line breaks of the printed column. In `v1.2` every line break is replaced by a space, so a unit is one running text (`Les prochains procès.⏎Le commissaire` becomes `Les prochains procès. Le commissaire`). The same is done in `overproof`, where `v1.1` had already joined a word split by a hyphen at a line end.
2. **Strict rules for the hyphen at the end of a line (`impresso-snippets`).** The rules of `v1.1` join the two parts of a word when the word list says the joined form is a word. In `v1.2` they are stricter, because a wrong join changes a real compound or a name:
   - the hyphen is removed and the parts are joined when a part is not a word on its own (`repré-⏎sentants` becomes `représentants`);
   - when both parts are words and the joined form is not, the hyphen becomes a space (a real compound or two words);
   - a hyphen at the very end of a unit is removed;
   - the mark `¬` is never left in the text.
   These rules change the hyphen handling in 46 of the 320 snippet units with respect to `v1.1`; in the others only the line breaks differ.
3. **Special hyphens joined (`icdar2019`).** 335 hyphens of the type U+2010 and U+2011 (a hyphen with no line break, followed by a space, left over from the line layout of the source) are removed and the two parts joined, in 113 units (9 in `icdar2019` EN test, 38 in EN train, 16 in FR test, 50 in FR train). The official references keep these splits (`kinswo‑ man`), so a system that joins the word is counted as wrong against them; the official references are not changed.

The edits are in `../../../corrections/v1.2-llm-rules_ref-corrections.json` (the `v1.1` revision with the new rules on top; its field `base` is `v1.0`). The script is `viewers/rule_correct_refs.py` with the new options `--strict-snippets` and `--version`; the files are built with `viewers/apply_ref_corrections.py` as for `v1.1`. Units whose document id is shared by two units (three units in `overproof` train) are left as they are, because edits are stored by id.

## Use

- **Training.** `v1.1` and `v1.2` are meant for training the correctors. `v1.2` has running text without line breaks for `impresso-snippets` and `overproof`.
- **Evaluation.** The results of the shared task are on the official references of `../v1.0/` (or `../v0.9/`); use them to compare with the participants. Scores against `v1.2` and `v1.1` are close: no score of a system moves by more than 0.00005 between them in the competition's cMER, and by at most 0.0022 against the official references in our experiments. They are not comparable with the participants' scores in any case.
- `icdar2019` is not part of the shared task. It has its own train/test split (no dev).

## Content

Units per collection (the same in `v1.0`, `v1.1` and `v1.2`):

| collection | language | dev | test | train |
|---|---|---|---|---|
| icdar2017 | en | 188 | 101 | 455 |
| icdar2017 | fr | 0 | 100 | 391 |
| icdar2019 | en | 0 | 48 | 148 |
| icdar2019 | fr | 0 | 592 | 2,257 |
| impresso-snippets | en | 10 | 100 | 50 |
| impresso-snippets | fr | 10 | 100 | 50 |
| overproof | en | 30 | 32 | 146 |

Total: 4,808 units.
