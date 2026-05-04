# Dataset Schema

## content_variants.csv

| Field | Type | Required | Description |
|---|---|---:|---|
| sample_id | string | yes | Unique sample ID shared across all content structures. |
| topic | string | yes | Medical topic or source focus. |
| structure_type | string | yes | One of `faq`, `list`, or `paragraph`. |
| content | string | yes | Full text in the selected structure. |
| question | string | yes | Source question text. |
| answer | string | yes | Source answer text after whitespace normalization. |
| specialty | string | recommended | Reporting bucket such as `other` or `pharmacy`. |
| source_type | string | recommended | Source category. |
| source_id | string | yes | Stable source identifier from `source_registry.csv`. |
| source_name | string | yes | Human-readable source dataset name. |
| source_url | string | optional | Source URL if available. |
| language | string | yes | ISO language code. v1.0.0 uses `en`. |
| license_note | string | recommended | Source license or reuse note. |
| created_at | string | yes | Build date in YYYY-MM-DD format. |
| version | string | yes | Dataset version. |

## aq.csv, list.csv, paragraph.csv

These split files contain one row per sample for the selected structure. They use the same fields as `content_variants.csv` except `structure_type`.

## topic_metadata.csv

| Field | Type | Required | Description |
|---|---|---:|---|
| sample_id | string | yes | Unique sample ID. |
| topic | string | yes | Medical topic or source focus. |
| specialty | string | recommended | Reporting bucket. |
| source_type | string | recommended | Source category. |
| language | string | yes | ISO language code. |
| source_id | string | yes | Stable source identifier. |
| source_name | string | yes | Source dataset name. |
| source_url | string | optional | Source URL if available. |
| source_document_id | string | optional | Original document or URL identifier. |
| source_question_id | string | optional | Original question identifier. |
| question_type | string | optional | Original source question type. |
| notes | string | optional | Processing note. |
| license_note | string | recommended | License or reuse note. |
| created_at | string | yes | Build date. |
| version | string | yes | Dataset version. |

## queries.csv

| Field | Type | Required | Description |
|---|---|---:|---|
| query_id | string | yes | Unique query ID. |
| sample_id | string | yes | Corresponding sample ID. |
| topic | string | yes | Query topic. |
| query_text | string | yes | Source question used as an evaluation query. |
| query_type | string | recommended | Normalized query category. |
| source_question_type | string | optional | Original source question type. |
| language | string | yes | ISO language code. |
| created_by | string | yes | Query creation method. v1.0.0 uses `source_question`. |
| source_id | string | yes | Stable source identifier. |
| source_name | string | yes | Source dataset name. |
| version | string | yes | Dataset version. |

## source_registry.csv

| Field | Type | Required | Description |
|---|---|---:|---|
| source_id | string | yes | Stable source identifier. |
| source_name | string | yes | Source dataset name. |
| source_type | string | yes | Source category. |
| original_format | string | yes | Original data format. |
| recommended_use | string | yes | Intended use in this dataset. |
| license_status | string | yes | License review status. |
| include_in_v1 | string | yes | `yes` or `no`. |
| source_url | string | optional | Public source URL. |
| notes | string | optional | Additional source notes. |

## Enumerations

Allowed `structure_type` values:

- `faq`
- `list`
- `paragraph`

Expected `language` value in v1.0.0:

- `en`
