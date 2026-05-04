# Datasheet for GEO-Insight Medical Structure Dataset

## Motivation

The dataset was created to support research on how content structure affects citation behavior, visibility, and answer presentation in LLM-based generative search systems.

## Composition

Version `1.0.0` contains aligned medical information samples in three structures:

- FAQ / QA-like
- List
- Paragraph

The main file is `data/v1.0.0/content_variants.csv`. Each included sample has exactly three rows in the main file, one per `structure_type`.

Version `1.1.0` is an extension release under `data/v1.1.0/`. It adds PubMedQA evidence records, Medical Meadow WikiDoc content variants, and MedMCQA medical exam questions.

## Collection Process

The v1.0.0 build uses public datasets:

- MedQuAD
- LiveQA Medical TREC 2017
- MedicationQA
- PubMedQA
- MedMCQA
- Medical Meadow WikiDoc

Rows without usable answers were excluded. Source records and inclusion status are documented in `data/v1.0.0/source_registry.csv` and `data/v1.1.0/source_registry.csv`.

## Preprocessing

For each usable QA pair:

- FAQ content was created as `Q: {question}` and `A: {answer}`.
- Paragraph content was created from the normalized answer text.
- List content was created by deterministic sentence or bullet splitting of the answer text.
- MedMCQA rows were stored as exam queries in `qa_exam.csv` rather than content variants.

No new medical claims were intentionally introduced.

## Data Format

All primary files are CSV, UTF-8 encoded, comma-delimited, and use LF line endings. Missing values are left blank.

## Intended Uses

The dataset is intended for GEO, LLM citation, retrieval, and content-structure research.

## Out-of-Scope Uses

The dataset should not be used for diagnosis, treatment planning, clinical decision support, or patient-specific medical advice.

## Privacy and Safety

The selected sources are public medical QA datasets. v1.0.0 and v1.1.0 do not intentionally include private patient identifiers. Users should still run their own privacy review before redistribution or downstream use.

## Medical Disclaimer

This dataset is for research on content structure and LLM citation behavior. It is not medical advice.

## Limitations

The dataset is English-only in v1.0.0 and v1.1.0. Some source licenses require review before public redistribution. The list variant is generated with deterministic text splitting and may not always match expert-authored list style. MedMCQA rows are exam questions, not patient-facing content.

## Maintenance

Issues should be tracked in the dataset repository. Future versions may add additional domains or more source-specific supplementary files after schema and license review.
