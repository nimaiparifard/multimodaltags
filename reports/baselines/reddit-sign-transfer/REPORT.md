# SIGN extension sweep

Deltas are Macro-F1 percentage points. The baseline row shows absolute test Macro-F1.
The validation ranking uses mean delta + worst dataset delta with equal dataset weights.

| Variant | Validation mean Δ | Validation worst Δ | roberta-clip | qwen |
| --- | --- | --- | --- | --- |
| baseline | — | — | +82.14 | +81.76 |
| independent_clean_retrieval | +0.49 | +0.32 | +0.11 | +0.33 |
| independent_all | +0.48 | +0.31 | +0.06 | +0.39 |
| repair_both | +0.34 | +0.26 | -0.09 | +0.29 |
| adaptive | +0.25 | +0.18 | +0.11 | +0.02 |
| independent_local_retrieval | +0.22 | +0.19 | +0.21 | +0.10 |
| rival | +0.26 | +0.15 | +0.26 | +0.09 |
| original_local_retrieval | +0.19 | +0.18 | +0.27 | +0.19 |
| repair_messages | +0.19 | +0.17 | -0.01 | +0.08 |
| original_all | +0.16 | +0.10 | +0.26 | +0.13 |
| fixed | +0.17 | +0.01 | +0.26 | +0.03 |
| original_local | +0.09 | +0.04 | +0.07 | +0.20 |
| original_clean_retrieval | +0.08 | -0.03 | +0.24 | +0.01 |
| original_clean | -0.80 | -1.15 | -0.12 | -0.33 |

## Mechanism comparisons

| Variant vs control | roberta-clip | qwen |
| --- | --- | --- |

## roberta-clip stress Macro-F1 (%)

| Variant | drop_text | drop_image | hard_swap_text | hard_swap_image |
| --- | --- | --- | --- | --- |
| baseline | 80.41 | 77.17 | 78.09 | 66.33 |
| fixed | 80.43 | 77.17 | 76.96 | 66.04 |
| repair_both | 80.40 | 76.88 | 77.97 | 65.97 |
| independent_clean_retrieval | 80.61 | 77.14 | 78.05 | 65.90 |

## qwen stress Macro-F1 (%)

| Variant | drop_text | drop_image | hard_swap_text | hard_swap_image |
| --- | --- | --- | --- | --- |
| baseline | 79.74 | 77.44 | 77.22 | 68.21 |
| fixed | 79.77 | 77.73 | 76.99 | 67.61 |
| repair_both | 80.02 | 77.49 | 77.43 | 67.82 |
| independent_clean_retrieval | 80.03 | 77.65 | 77.45 | 67.98 |
