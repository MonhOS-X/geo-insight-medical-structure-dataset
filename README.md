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

Version `1.1.0` is an extension release that adds biomedical literature evidence, medical exam questions, and WikiDoc-derived medical knowledge. It is stored separately under `data/v1.1.0/` to avoid duplicating the large v1.0.0 base files. Use v1.0.0 and v1.1.0 together for the full dataset.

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

## Version 1.1.0 Files

| File | Description |
|---|---|
| `data/v1.1.0/content_variants.csv` | Extension long-format content variants from PubMedQA and WikiDoc. |
| `data/v1.1.0/aq.csv` | v1.1 FAQ / QA-like content only. |
| `data/v1.1.0/list.csv` | v1.1 list-structured content only. |
| `data/v1.1.0/paragraph.csv` | v1.1 paragraph-structured content only. |
| `data/v1.1.0/topic_metadata.csv` | v1.1 sample-level metadata. |
| `data/v1.1.0/queries.csv` | v1.1 source questions, including MedMCQA exam queries. |
| `data/v1.1.0/evidence_context.csv` | PubMedQA context passages and answer labels. |
| `data/v1.1.0/qa_exam.csv` | MedMCQA multiple-choice medical exam questions. |
| `data/v1.1.0/source_registry.csv` | Source registry with v1.0/v1.1 inclusion flags. |

## Dataset Size

Version `1.0.0` contains:

- 17,191 aligned samples
- 51,573 structure variant rows
- 17,191 query rows

Source contribution after filtering records without usable answers:

- MedQuAD: 16,407 samples
- LiveQA Medical TREC 2017: 104 samples
- MedicationQA: 680 samples

Version `1.1.0` extension contains:

- 10,998 aligned content samples
- 32,994 structure variant rows
- 204,153 query rows
- 1,000 PubMedQA evidence rows
- 193,155 MedMCQA exam rows

v1.1.0 source contribution:

- PubMedQA expert-labeled set: 1,000 content/evidence samples
- Medical Meadow WikiDoc: 9,998 content samples after filtering empty records
- MedMCQA: 193,155 exam-query rows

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

The files are transformed from public source datasets listed in `data/v1.0.0/source_registry.csv` and `data/v1.1.0/source_registry.csv`. Complete upstream license review is recommended before public redistribution.

The repository is prepared for a CC BY 4.0 style release for the dataset package, metadata, and transformations, subject to upstream source license compatibility.

## Schema

See `docs/schema.md` for detailed field definitions.

## Citation

If you use this dataset, cite it using `CITATION.cff` and cite the upstream source datasets where appropriate.
