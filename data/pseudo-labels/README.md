# Pseudo-labelled data (training only)

Units whose reference is **not** human-checked: it was produced by a model. Use for training, never for evaluation. Format: one JSON object per line with `id`, `document_id`, `language`, `dataset`, `provenance`, `ocr_text`, `reference_text`, `split` (always `train`).

| Folder | Source | Language | Units | `provenance` |
|---|---|---|---|---|
| `pleias-en/train.jsonl` | [PleIAs/Post-OCR-Correction](https://huggingface.co/datasets/PleIAs/Post-OCR-Correction) (English chunks from historical US newspapers) | en | 6,000 | `pleias_pseudo_correction` |
| `europeana-fr/train.jsonl` | Europeana newspaper OCR (ChronoCorrect), references written by an LLM | fr | 333 | `llm_silver_silver_needs_review` (322), `llm_silver_silver` (11) |

- PleIAs: the reference is the correction given by the PleIAs dataset; chunks were cut and filtered by `scripts/prepare_pleias.py` of our project (length ratio between the OCR and the reference 0.9 to 1.1, at most 25% edit rate).
- Europeana: the reference is an LLM correction; units marked `needs_review` were not checked by a person.
- These are noisy labels. In our experiments they did not beat training on the human-checked data alone.
