# Data Card

## Dataset Name

GEO-Insight Medical Structure Dataset

## Version

1.1.0

## Summary

This dataset provides aligned medical content variants in FAQ, list, and paragraph formats. It is designed for content-structure experiments in LLM citation, retrieval, and generative search visibility.

## Sources

v1.0.0 includes transformed rows from:

- MedQuAD
- LiveQA Medical TREC 2017
- MedicationQA

v1.1.0 adds extension rows from:

- PubMedQA
- MedMCQA
- Medical Meadow WikiDoc

The source registries are available at `data/v1.0.0/source_registry.csv` and `data/v1.1.0/source_registry.csv`.

## Size

- v1.0.0 samples: 17,191
- v1.0.0 structure variants: 51,573
- v1.1.0 extension content samples: 10,998
- v1.1.0 extension structure variants: 32,994
- v1.1.0 extension queries: 204,153
- v1.1.0 PubMedQA evidence rows: 1,000
- v1.1.0 MedMCQA exam rows: 193,155

## Languages

English.

## Processing

Records without usable answers were skipped. Each retained content QA pair was converted into three aligned variants: FAQ, list, and paragraph. MedMCQA is stored as exam-query data rather than aligned content variants.

## Safety

The dataset is not for clinical or patient-specific use. It is intended for research on information structure and model behavior.

## License Status

The package is prepared for a CC BY 4.0 style release, but upstream source license compatibility must be reviewed before public redistribution.
