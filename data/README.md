# Data

| Folder | What it is | Languages | Units | Use |
|---|---|---|---|---|
| `real/v0.9/` | The official HIPE-OCRepair-2026 data as released, unchanged | all | 3,228 | reference copy |
| `real/v0.95/` | Data set aside to be checked later: German collections and the other ICDAR 2019 languages | de, other | | not used |
| `real/v1.0/` | English and French only, ICDAR 2019 added, the mark `¬` written as `-` in the references | en, fr | 4,808 | evaluation, with the official references |
| `real/v1.1/` | Same units as v1.0; references revised by an LLM and rules | en, fr | 4,808 | training |
| `real/v1.2/` | Same units as v1.1; no line breaks and no line-end hyphens in the Impresso snippets | en, fr | 4,808 | training; **latest** |
| `pseudo-labels/pleias-en/` | PleIAs/Post-OCR-Correction chunks; the reference is a model correction (not checked) | en | 6,000 | training only |
| `pseudo-labels/europeana-fr/` | Europeana newspaper OCR; the reference is an LLM correction (mostly not checked) | fr | 333 | training only |
| `synthetic/` | OCR-like noise added to the revised training references; the reference is exact | en, fr | 5,109 | training only |

The OCR text of the real data is the same in every version; only the reference changes (details in `real/v1.2/README.md`). Pseudo-labelled and synthetic data have no test split and must not be used for evaluation.

## Real data in v1.2, units per split

| Collection | EN train / dev / test | FR train / dev / test |
|---|---|---|
| `icdar2017` | 455 / 188 / 101 | 391 / --- / 100 |
| `icdar2019` | 148 / --- / 48 | 2,257 / --- / 592 |
| `impresso-snippets` | 50 / 10 / 100 | 50 / 10 / 100 |
| `overproof` | 146 / 30 / 32 | --- |

`icdar2017` FR and `icdar2019` have no official development split (---); a development part can be taken from the training units by document. Our experiments use slightly fewer training units than listed here, after this split and after dropping units with an empty reference or OCR text.

## Synthetic data, units per collection

| Collection | EN | FR |
|---|---|---|
| `icdar2017` | 1,362 | 1,032 |
| `icdar2019` | 0 | 1,997 |
| `impresso-snippets` | 143 | 137 |
| `overproof` | 438 | --- |

More on each folder: `real/v1.2/README.md`, `pseudo-labels/README.md`, `synthetic/README.md`.
