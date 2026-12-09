# Synthetic OCR pairs (training only)

`synth_enfr.jsonl`: 5,109 units, English and French. The clean text is the **revised training reference** of a real training unit of the seven collections (HIPE-OCRepair `icdar2017`, `impresso-snippets`, `overproof`, and `icdar2019`); OCR-like noise is added to it, so the reference is exact. The OCR text is synthetic and never from a real scan.

Noise model: for each collection, edit rates of reference strings of one to three characters (substitution, deletion) and of insertions after a character are counted on the aligned real training pairs only; a unit is made by applying them with a noise level drawn per unit and per window of about 120 characters, calibrated so that the mean CER equals the real one. Script: `make_synthetic.py` of our project (seed 0, three versions per unit, one for `icdar2019` FR; `icdar2019` EN is left out because its errors are long blocks).

| Collection | Units |
|---|---|
| icdar2017 en / fr | 1,362 / 1,032 |
| icdar2019 fr | 1,997 |
| impresso-snippets en / fr | 143 / 137 |
| overproof en | 438 |

Fields: `id`, `document_id`, `language`, `dataset`, `provenance` (`synthetic`), `ocr_text`, `reference_text`, `source_unit` (id of the real unit it was made from), `variant`, `split` (`train`). Use for training only; the development and test sets stay the official real ones.
