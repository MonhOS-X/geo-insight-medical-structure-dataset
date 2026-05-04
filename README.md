# GEO-Insight Medical Structure Dataset

## Overview

GEO-Insight Medical Structure Dataset is a content-structure dataset for studying how FAQ-like, list-based, and paragraph-based medical information formats affect citation behavior, visibility, and content presentation in LLM-based generative search systems.

Version `1.0.0` contains aligned structure variants derived from public medical QA datasets:

- MedQuAD
- LiveQA Medical TREC 2017
- MedicationQA

Each sample is represented in three aligned structures:

- `faq`
- `list`
- `paragraph`

The shared key is `sample_id`. For every included `sample_id`, `content_variants.csv` contains exactly one row for each structure type.

## Version 1.0.0 Files

| File | Description |
|---|---|
| `data/v1.0.0/content_variants.csv` | Main long-format dataset containing all structure variants. |
| `data/v1.0.0/aq.csv` | FAQ / QA-like content only. |
| `data/v1.0.0/list.csv` | List-structured content only. |
| `data/v1.0.0/paragraph.csv` | Paragraph-structured content only. |
| `data/v1.0.0/topic_metadata.csv` | Sample-level metadata and source tracing fields. |
| `data/v1.0.0/queries.csv` | Source questions for evaluation and retrieval experiments. |
| `data/v1.0.0/source_registry.csv` | Source registry and v1 inclusion status. |

## Dataset Size

Version `1.0.0` contains:

- 17,191 aligned samples
- 51,573 structure variant rows
- 17,191 query rows

Source contribution after filtering records without usable answers:

- MedQuAD: 16,407 samples
- LiveQA Medical TREC 2017: 104 samples
- MedicationQA: 680 samples

## Intended Use

This dataset is intended for:

- Generative Engine Optimization research
- LLM citation behavior analysis
- Content structure comparison
- Retrieval and answer-presentation evaluation
- Reproducible experiments on structure-sensitive visibility

## Not Intended For

This dataset is not intended for:

- Medical diagnosis
- Treatment recommendation
- Clinical decision-making
- Patient-specific advice
- Training systems that present outputs as professional medical guidance

## Medical Disclaimer

The dataset is for research on content structure and LLM citation behavior. It is not medical advice. Users should consult qualified medical professionals and authoritative clinical resources for medical decisions.

## Source And License Notes

The files are transformed from public source datasets listed in `data/v1.0.0/source_registry.csv`. The v1.0.0 build marks upstream license status as `needs_review`; complete upstream license review is required before public redistribution.

The repository is prepared for a CC BY 4.0 style release for the dataset package, metadata, and transformations, subject to upstream source license compatibility.

## Schema

See `docs/schema.md` for detailed field definitions.

## Citation

If you use this dataset, cite it using `CITATION.cff` and cite the upstream source datasets where appropriate.
