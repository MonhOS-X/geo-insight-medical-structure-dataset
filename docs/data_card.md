# Data Card

## Dataset Name

GEO-Insight Medical Structure Dataset

## Version

1.0.0

## Summary

This dataset provides aligned medical content variants in FAQ, list, and paragraph formats. It is designed for content-structure experiments in LLM citation, retrieval, and generative search visibility.

## Sources

v1.0.0 includes transformed rows from:

- MedQuAD
- LiveQA Medical TREC 2017
- MedicationQA

The source registry is available at `data/v1.0.0/source_registry.csv`.

## Size

- Samples: 17,191
- Structure variants: 51,573
- Queries: 17,191

## Languages

English.

## Processing

Records without usable answers were skipped. Each retained QA pair was converted into three aligned variants: FAQ, list, and paragraph. The transformations are deterministic and preserve the source answer text as much as possible.

## Safety

The dataset is not for clinical or patient-specific use. It is intended for research on information structure and model behavior.

## License Status

The package is prepared for a CC BY 4.0 style release, but upstream source license compatibility must be reviewed before public redistribution.
