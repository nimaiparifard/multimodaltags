# SIGN extension sweep

Deltas are Macro-F1 percentage points. The baseline row shows absolute test Macro-F1.
The validation ranking uses mean delta + worst dataset delta with equal dataset weights.

| Variant | Validation mean Δ | Validation worst Δ | Movies | Toys | Grocery |
| --- | --- | --- | --- | --- | --- |
| baseline | — | — | +54.78 | +80.91 | +79.80 |
| independent_clean_retrieval | +1.45 | +1.12 | +0.09 | +0.20 | +0.37 |
| independent_all | +1.45 | +1.07 | +0.09 | +0.23 | +0.50 |
| fixed | +1.44 | +0.91 | +0.78 | +0.20 | -1.18 |
| independent_local_retrieval | +1.33 | +0.97 | +0.08 | +0.25 | +0.51 |
| original_clean_retrieval | +1.15 | +0.97 | +0.81 | +0.20 | +0.44 |
| adaptive | +1.32 | +0.72 | +0.58 | +0.03 | -0.53 |
| original_local_retrieval | +1.11 | +0.84 | +0.83 | +0.23 | +0.51 |
| original_all | +1.10 | +0.79 | +0.86 | +0.26 | +0.40 |
| rival | +0.87 | +0.41 | +0.05 | +0.28 | +0.56 |
| residual | +0.65 | +0.20 | +0.07 | -0.08 | +0.00 |
| joint_rank | +0.51 | +0.25 | +0.04 | +0.12 | +0.29 |
| local_interaction | +0.51 | +0.25 | +0.38 | -0.06 | +0.50 |
| joint_fixed | +0.49 | +0.03 | +0.07 | -0.32 | +0.53 |
| repair_memory | +0.36 | +0.16 | -0.05 | -0.14 | -0.21 |
| original_local | +0.45 | +0.03 | -0.04 | -0.10 | +0.48 |
| local_residual | +0.32 | -0.03 | +0.01 | -0.06 | -0.21 |
| repair_private | +0.31 | -0.13 | +0.04 | -0.22 | -0.31 |
| repair_both | +0.42 | -0.26 | -0.54 | -0.36 | -0.26 |
| original_clean | +0.18 | -0.03 | -0.08 | +0.03 | +0.07 |
| repair_messages | +0.38 | -0.24 | -0.45 | -0.44 | -0.22 |
| original_unimodal_clean | +0.07 | -0.01 | -0.14 | +0.05 | +0.16 |
| repair_task | +0.29 | -0.24 | -0.36 | -0.22 | -0.36 |
| repair_reconstruct | +0.26 | -0.22 | -0.52 | -0.32 | -0.28 |
| recog_res_tuned | -0.39 | -0.94 | -2.32 | -1.17 | -1.00 |
| local_concat | — | — | -0.06 | -0.11 | -0.42 |
| local_no_aux | — | — | -0.17 | -0.13 | -0.51 |
| matched_label_vote | — | — | -1.83 | +0.18 | -1.45 |
| repair_random | — | — | -0.38 | -0.18 | -0.22 |

## Mechanism comparisons

| Variant vs control | Movies | Toys | Grocery |
| --- | --- | --- | --- |
| joint_rank vs joint_fixed | -0.03 | +0.45 | -0.24 |
| joint_rank vs independent_local_retrieval | -0.03 | -0.13 | -0.22 |
| repair_memory vs repair_random | +0.32 | +0.04 | +0.01 |
| repair_memory vs repair_both | +0.48 | +0.22 | +0.05 |
| repair_memory vs independent_clean_retrieval | -0.14 | -0.34 | -0.58 |
| repair_messages vs recog_res_tuned | +1.87 | +0.73 | +0.79 |

## Movies stress Macro-F1 (%)

| Variant | drop_text | drop_image | hard_swap_text | hard_swap_image |
| --- | --- | --- | --- | --- |
| baseline | 52.48 | 52.19 | 47.90 | 44.00 |
| fixed | 52.46 | 52.53 | 45.32 | 43.10 |
| joint_rank | 52.52 | 52.74 | 47.37 | 43.06 |
| repair_both | 52.30 | 52.06 | 47.95 | 44.09 |
| repair_random | 52.02 | 52.37 | 48.01 | 44.13 |
| repair_memory | 52.75 | 52.74 | 48.59 | 44.14 |
| independent_clean_retrieval | 52.85 | 52.70 | 48.52 | 44.41 |

## Toys stress Macro-F1 (%)

| Variant | drop_text | drop_image | hard_swap_text | hard_swap_image |
| --- | --- | --- | --- | --- |
| baseline | 78.20 | 80.16 | 72.76 | 75.45 |
| fixed | 78.78 | 80.42 | 71.35 | 73.92 |
| joint_rank | 78.91 | 80.37 | 72.52 | 75.16 |
| repair_both | 77.74 | 79.88 | 72.21 | 74.47 |
| repair_random | 77.95 | 80.06 | 72.35 | 74.97 |
| repair_memory | 77.99 | 80.13 | 72.37 | 74.78 |

## Grocery stress Macro-F1 (%)

| Variant | drop_text | drop_image | hard_swap_text | hard_swap_image |
| --- | --- | --- | --- | --- |
| baseline | 74.89 | 79.47 | 65.28 | 75.52 |
| fixed | 73.58 | 77.63 | 59.14 | 75.09 |
| joint_rank | 75.78 | 79.84 | 65.17 | 75.21 |
| repair_both | 74.46 | 79.07 | 65.16 | 74.73 |
| repair_random | 74.73 | 79.15 | 65.04 | 75.23 |
| repair_memory | 74.72 | 79.15 | 65.04 | 75.22 |
| independent_clean_retrieval | 75.90 | 79.39 | 62.79 | 76.03 |

## Split 137 with discovery configurations frozen

| Variant | Movies | Toys | Grocery |
| --- | --- | --- | --- |
| baseline | +55.36 | +79.81 | +80.52 |
| fixed | +0.42 | +0.06 | -0.32 |
| independent_clean_retrieval | +0.63 | +0.21 | +0.18 |
| original_clean | +0.25 | -0.17 | +0.01 |
| original_local | +0.83 | -0.21 | +0.05 |
