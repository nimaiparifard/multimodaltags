# SIGN component experiments

Per-row results average training seeds. Macro-F1 and paired differences are percentage points.
Intervals describe seed variation within a split. The repeat split resamples the same MAGB graphs.
Delta uses the comparator of each experimental row. Affected rows share the same corruption mask.
Separate datasets and encoders are reported without pooling their node counts.

## Grocery / qwen / split-42

### C01. Identity and legacy cleaners

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| identity | 5 | 75.75 | +0.00 | [+0.00, +0.00] |
| legacy_cross | 5 | 75.66 | -0.09 | [-0.27, +0.09] |
| legacy_unimodal | 5 | 75.67 | -0.09 | [-0.35, +0.18] |

### C02. Repair training objectives

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| repair_both | 5 | 75.76 | -0.23 | [-0.43, -0.04] |
| repair_reconstruct | 5 | 75.29 | -0.71 | [-1.64, +0.22] |
| repair_task | 5 | 75.32 | -0.68 | [-1.55, +0.20] |

### C03. Shared versus matched half

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| matched_half_without_alignment | 5 | 75.75 | -0.24 | [-0.51, +0.03] |
| repair_both | 5 | 75.76 | -0.23 | [-0.43, -0.04] |
| repair_private | 5 | 76.00 | +0.00 | [-0.88, +0.89] |
| shared_source_without_alignment | 5 | 75.73 | -0.26 | [-0.56, +0.04] |

### C04. Node versus graph-message repair

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| repair_both | 5 | 75.76 | -0.23 | [-0.43, -0.04] |
| repair_both_high_agreement | 5 | 76.06 | -0.49 | [-1.73, +0.75] |
| repair_both_high_degree | 5 | 73.48 | -0.12 | [-0.93, +0.70] |
| repair_both_low_agreement | 5 | 72.94 | +0.73 | [-0.55, +2.00] |
| repair_both_low_degree | 5 | 74.46 | -0.38 | [-1.05, +0.30] |
| repair_messages | 5 | 75.96 | -0.03 | [-0.54, +0.47] |
| repair_messages_high_agreement | 5 | 76.56 | +0.02 | [-1.16, +1.20] |
| repair_messages_high_degree | 5 | 73.37 | -0.23 | [-1.02, +0.56] |
| repair_messages_low_agreement | 5 | 72.84 | +0.62 | [-0.49, +1.74] |
| repair_messages_low_degree | 5 | 74.89 | +0.05 | [-0.49, +0.60] |

### C05. Strength and selective repair

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/always | 5 | 75.76 | -0.23 | [-0.43, -0.04] |
| clean/validation_gate | 5 | 75.82 | -0.17 | [-0.37, +0.03] |
| clean/weak_constant | 5 | 76.71 | +0.72 | [+0.03, +1.40] |
| different_class_image_0.3/always | 5 | 72.14 | -0.72 | [-1.34, -0.09] |
| different_class_image_0.3/validation_gate | 5 | 72.37 | -0.49 | [-0.90, -0.08] |
| different_class_image_0.3/weak_constant | 5 | 73.24 | +0.38 | [-0.18, +0.95] |
| different_class_text_0.3/always | 5 | 64.93 | -1.49 | [-3.03, +0.05] |
| different_class_text_0.3/validation_gate | 5 | 65.17 | -1.25 | [-2.45, -0.05] |
| different_class_text_0.3/weak_constant | 5 | 66.61 | +0.19 | [-0.12, +0.51] |

### C06. Corruption factorial

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| coordinates_image_0.1/baseline | 5 | 76.04 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.1/baseline/affected | 5 | 75.88 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.1/fixed | 5 | 78.06 | +2.02 | [+1.36, +2.68] |
| coordinates_image_0.1/fixed/affected | 5 | 76.69 | +0.81 | [+0.58, +1.03] |
| coordinates_image_0.1/fixed_plus_clean | 5 | 78.04 | +2.00 | [+1.24, +2.77] |
| coordinates_image_0.1/fixed_plus_clean/affected | 5 | 76.65 | +0.77 | [+0.09, +1.44] |
| coordinates_image_0.1/repair_both | 5 | 75.75 | -0.29 | [-0.55, -0.03] |
| coordinates_image_0.1/repair_both/affected | 5 | 74.42 | -1.46 | [-3.85, +0.93] |
| coordinates_image_0.1/repair_reconstruct | 5 | 75.24 | -0.80 | [-1.83, +0.23] |
| coordinates_image_0.1/repair_reconstruct/affected | 5 | 74.37 | -1.52 | [-2.62, -0.41] |
| coordinates_image_0.3/baseline | 5 | 76.01 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.3/baseline/affected | 5 | 74.98 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.3/fixed | 5 | 77.63 | +1.62 | [+1.17, +2.08] |
| coordinates_image_0.3/fixed/affected | 5 | 76.14 | +1.15 | [+0.27, +2.04] |
| coordinates_image_0.3/fixed_plus_clean | 5 | 77.78 | +1.77 | [+0.78, +2.76] |
| coordinates_image_0.3/fixed_plus_clean/affected | 5 | 77.17 | +2.19 | [-0.47, +4.84] |
| coordinates_image_0.3/repair_both | 5 | 75.58 | -0.43 | [-1.11, +0.25] |
| coordinates_image_0.3/repair_both/affected | 5 | 74.69 | -0.29 | [-2.25, +1.68] |
| coordinates_image_0.3/repair_reconstruct | 5 | 75.00 | -1.01 | [-1.70, -0.32] |
| coordinates_image_0.3/repair_reconstruct/affected | 5 | 74.49 | -0.50 | [-3.36, +2.37] |
| coordinates_image_0.5/baseline | 5 | 75.90 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.5/baseline/affected | 5 | 73.94 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.5/fixed | 5 | 77.48 | +1.58 | [+1.30, +1.85] |
| coordinates_image_0.5/fixed/affected | 5 | 76.95 | +3.01 | [+2.54, +3.47] |
| coordinates_image_0.5/fixed_plus_clean | 5 | 77.51 | +1.60 | [+0.80, +2.41] |
| coordinates_image_0.5/fixed_plus_clean/affected | 5 | 76.94 | +2.99 | [+2.15, +3.83] |
| coordinates_image_0.5/repair_both | 5 | 75.44 | -0.47 | [-1.21, +0.28] |
| coordinates_image_0.5/repair_both/affected | 5 | 73.16 | -0.78 | [-1.92, +0.35] |
| coordinates_image_0.5/repair_reconstruct | 5 | 74.96 | -0.94 | [-1.55, -0.33] |
| coordinates_image_0.5/repair_reconstruct/affected | 5 | 73.49 | -0.45 | [-2.15, +1.24] |
| coordinates_text_0.1/baseline | 5 | 75.95 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.1/baseline/affected | 5 | 71.38 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.1/fixed | 5 | 77.75 | +1.80 | [+1.11, +2.50] |
| coordinates_text_0.1/fixed/affected | 5 | 76.14 | +4.76 | [+4.07, +5.45] |
| coordinates_text_0.1/fixed_plus_clean | 5 | 77.81 | +1.86 | [+0.82, +2.90] |
| coordinates_text_0.1/fixed_plus_clean/affected | 5 | 76.76 | +5.37 | [+4.83, +5.92] |
| coordinates_text_0.1/repair_both | 5 | 75.62 | -0.32 | [-0.57, -0.08] |
| coordinates_text_0.1/repair_both/affected | 5 | 70.87 | -0.51 | [-1.51, +0.50] |
| coordinates_text_0.1/repair_reconstruct | 5 | 75.15 | -0.80 | [-1.89, +0.29] |
| coordinates_text_0.1/repair_reconstruct/affected | 5 | 70.59 | -0.80 | [-2.58, +0.99] |
| coordinates_text_0.3/baseline | 5 | 75.58 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.3/baseline/affected | 5 | 73.37 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.3/fixed | 5 | 77.52 | +1.94 | [+1.47, +2.41] |
| coordinates_text_0.3/fixed/affected | 5 | 77.09 | +3.73 | [+2.71, +4.74] |
| coordinates_text_0.3/fixed_plus_clean | 5 | 77.64 | +2.06 | [+1.12, +3.00] |
| coordinates_text_0.3/fixed_plus_clean/affected | 5 | 77.71 | +4.35 | [+2.78, +5.91] |
| coordinates_text_0.3/repair_both | 5 | 75.02 | -0.56 | [-1.17, +0.05] |
| coordinates_text_0.3/repair_both/affected | 5 | 71.94 | -1.43 | [-2.74, -0.12] |
| coordinates_text_0.3/repair_reconstruct | 5 | 74.64 | -0.94 | [-2.05, +0.17] |
| coordinates_text_0.3/repair_reconstruct/affected | 5 | 71.72 | -1.65 | [-2.86, -0.43] |
| coordinates_text_0.5/baseline | 5 | 75.29 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.5/baseline/affected | 5 | 73.46 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.5/fixed | 5 | 76.97 | +1.67 | [+1.15, +2.20] |
| coordinates_text_0.5/fixed/affected | 5 | 75.75 | +2.29 | [+1.74, +2.84] |
| coordinates_text_0.5/fixed_plus_clean | 5 | 77.30 | +2.00 | [+0.94, +3.06] |
| coordinates_text_0.5/fixed_plus_clean/affected | 5 | 76.16 | +2.71 | [+1.53, +3.88] |
| coordinates_text_0.5/repair_both | 5 | 74.83 | -0.46 | [-1.05, +0.12] |
| coordinates_text_0.5/repair_both/affected | 5 | 72.33 | -1.13 | [-2.09, -0.17] |
| coordinates_text_0.5/repair_reconstruct | 5 | 74.32 | -0.97 | [-2.21, +0.26] |
| coordinates_text_0.5/repair_reconstruct/affected | 5 | 71.93 | -1.52 | [-3.03, -0.01] |
| different_class_image_0.1/baseline | 5 | 74.86 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.1/baseline/affected | 5 | 65.35 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.1/fixed | 5 | 76.27 | +1.41 | [+0.83, +1.98] |
| different_class_image_0.1/fixed/affected | 5 | 57.64 | -7.71 | [-9.39, -6.03] |
| different_class_image_0.1/fixed_plus_clean | 5 | 76.41 | +1.54 | [+0.77, +2.32] |
| different_class_image_0.1/fixed_plus_clean/affected | 5 | 59.56 | -5.79 | [-9.38, -2.21] |
| different_class_image_0.1/repair_both | 5 | 74.54 | -0.32 | [-0.65, +0.01] |
| different_class_image_0.1/repair_both/affected | 5 | 61.80 | -3.55 | [-8.73, +1.63] |
| different_class_image_0.1/repair_reconstruct | 5 | 74.08 | -0.79 | [-1.76, +0.19] |
| different_class_image_0.1/repair_reconstruct/affected | 5 | 62.11 | -3.24 | [-6.62, +0.15] |
| different_class_image_0.3/baseline | 5 | 72.86 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.3/baseline/affected | 5 | 64.13 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.3/fixed | 5 | 72.60 | -0.26 | [-0.83, +0.31] |
| different_class_image_0.3/fixed/affected | 5 | 58.73 | -5.40 | [-6.52, -4.28] |
| different_class_image_0.3/fixed_plus_clean | 5 | 73.18 | +0.32 | [-0.62, +1.26] |
| different_class_image_0.3/fixed_plus_clean/affected | 5 | 60.43 | -3.70 | [-6.23, -1.16] |
| different_class_image_0.3/repair_both | 5 | 72.14 | -0.72 | [-1.34, -0.09] |
| different_class_image_0.3/repair_both/affected | 5 | 62.94 | -1.19 | [-2.75, +0.36] |
| different_class_image_0.3/repair_reconstruct | 5 | 71.90 | -0.96 | [-1.56, -0.35] |
| different_class_image_0.3/repair_reconstruct/affected | 5 | 63.40 | -0.73 | [-2.41, +0.95] |
| different_class_image_0.5/baseline | 5 | 71.22 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.5/baseline/affected | 5 | 64.76 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.5/fixed | 5 | 68.49 | -2.73 | [-3.27, -2.19] |
| different_class_image_0.5/fixed/affected | 5 | 58.64 | -6.12 | [-6.90, -5.33] |
| different_class_image_0.5/fixed_plus_clean | 5 | 69.84 | -1.38 | [-2.03, -0.73] |
| different_class_image_0.5/fixed_plus_clean/affected | 5 | 60.80 | -3.96 | [-5.42, -2.51] |
| different_class_image_0.5/repair_both | 5 | 70.23 | -0.99 | [-2.28, +0.30] |
| different_class_image_0.5/repair_both/affected | 5 | 62.88 | -1.88 | [-4.30, +0.53] |
| different_class_image_0.5/repair_reconstruct | 5 | 69.90 | -1.32 | [-2.20, -0.45] |
| different_class_image_0.5/repair_reconstruct/affected | 5 | 63.22 | -1.54 | [-3.18, +0.09] |
| different_class_text_0.1/baseline | 5 | 73.26 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.1/baseline/affected | 5 | 43.60 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.1/fixed | 5 | 73.52 | +0.26 | [-0.20, +0.72] |
| different_class_text_0.1/fixed/affected | 5 | 34.15 | -9.45 | [-10.69, -8.22] |
| different_class_text_0.1/fixed_plus_clean | 5 | 73.78 | +0.52 | [-0.27, +1.31] |
| different_class_text_0.1/fixed_plus_clean/affected | 5 | 37.32 | -6.28 | [-7.88, -4.69] |
| different_class_text_0.1/repair_both | 5 | 72.42 | -0.84 | [-1.52, -0.17] |
| different_class_text_0.1/repair_both/affected | 5 | 39.83 | -3.77 | [-7.89, +0.35] |
| different_class_text_0.1/repair_reconstruct | 5 | 72.39 | -0.87 | [-1.91, +0.17] |
| different_class_text_0.1/repair_reconstruct/affected | 5 | 42.12 | -1.48 | [-2.68, -0.27] |
| different_class_text_0.3/baseline | 5 | 66.42 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/baseline/affected | 5 | 42.17 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/fixed | 5 | 64.29 | -2.13 | [-2.55, -1.71] |
| different_class_text_0.3/fixed/affected | 5 | 33.64 | -8.52 | [-9.06, -7.99] |
| different_class_text_0.3/fixed_plus_clean | 5 | 65.19 | -1.23 | [-1.57, -0.90] |
| different_class_text_0.3/fixed_plus_clean/affected | 5 | 36.32 | -5.85 | [-7.01, -4.68] |
| different_class_text_0.3/repair_both | 5 | 64.93 | -1.49 | [-3.03, +0.05] |
| different_class_text_0.3/repair_both/affected | 5 | 38.88 | -3.29 | [-6.45, -0.13] |
| different_class_text_0.3/repair_reconstruct | 5 | 65.02 | -1.39 | [-2.65, -0.14] |
| different_class_text_0.3/repair_reconstruct/affected | 5 | 40.10 | -2.07 | [-3.00, -1.14] |
| different_class_text_0.5/baseline | 5 | 60.22 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.5/baseline/affected | 5 | 43.91 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.5/fixed | 5 | 56.56 | -3.66 | [-4.13, -3.18] |
| different_class_text_0.5/fixed/affected | 5 | 36.40 | -7.51 | [-7.83, -7.20] |
| different_class_text_0.5/fixed_plus_clean | 5 | 57.85 | -2.37 | [-2.62, -2.13] |
| different_class_text_0.5/fixed_plus_clean/affected | 5 | 38.68 | -5.23 | [-6.24, -4.23] |
| different_class_text_0.5/repair_both | 5 | 58.21 | -2.01 | [-4.17, +0.15] |
| different_class_text_0.5/repair_both/affected | 5 | 40.36 | -3.55 | [-6.82, -0.29] |
| different_class_text_0.5/repair_reconstruct | 5 | 58.58 | -1.64 | [-2.97, -0.31] |
| different_class_text_0.5/repair_reconstruct/affected | 5 | 41.45 | -2.46 | [-3.61, -1.31] |
| drop_image_0.1/baseline | 5 | 75.98 | +0.00 | [+0.00, +0.00] |
| drop_image_0.1/baseline/affected | 5 | 76.59 | +0.00 | [+0.00, +0.00] |
| drop_image_0.1/fixed | 5 | 77.89 | +1.91 | [+1.26, +2.56] |
| drop_image_0.1/fixed/affected | 5 | 74.93 | -1.66 | [-3.05, -0.26] |
| drop_image_0.1/fixed_plus_clean | 5 | 77.85 | +1.87 | [+1.01, +2.74] |
| drop_image_0.1/fixed_plus_clean/affected | 5 | 74.73 | -1.85 | [-3.32, -0.38] |
| drop_image_0.1/repair_both | 5 | 75.80 | -0.18 | [-0.46, +0.10] |
| drop_image_0.1/repair_both/affected | 5 | 75.77 | -0.82 | [-3.73, +2.09] |
| drop_image_0.1/repair_reconstruct | 5 | 75.29 | -0.69 | [-1.65, +0.27] |
| drop_image_0.1/repair_reconstruct/affected | 5 | 75.59 | -0.99 | [-1.95, -0.04] |
| drop_image_0.3/baseline | 5 | 75.64 | +0.00 | [+0.00, +0.00] |
| drop_image_0.3/baseline/affected | 5 | 74.67 | +0.00 | [+0.00, +0.00] |
| drop_image_0.3/fixed | 5 | 77.54 | +1.89 | [+1.49, +2.30] |
| drop_image_0.3/fixed/affected | 5 | 77.22 | +2.55 | [+2.12, +2.98] |
| drop_image_0.3/fixed_plus_clean | 5 | 77.34 | +1.69 | [+0.78, +2.60] |
| drop_image_0.3/fixed_plus_clean/affected | 5 | 76.00 | +1.33 | [-1.10, +3.75] |
| drop_image_0.3/repair_both | 5 | 75.12 | -0.53 | [-1.05, +0.00] |
| drop_image_0.3/repair_both/affected | 5 | 73.23 | -1.44 | [-2.47, -0.40] |
| drop_image_0.3/repair_reconstruct | 5 | 74.98 | -0.67 | [-1.13, -0.20] |
| drop_image_0.3/repair_reconstruct/affected | 5 | 74.81 | +0.14 | [-1.62, +1.90] |
| drop_image_0.5/baseline | 5 | 75.39 | +0.00 | [+0.00, +0.00] |
| drop_image_0.5/baseline/affected | 5 | 73.50 | +0.00 | [+0.00, +0.00] |
| drop_image_0.5/fixed | 5 | 77.42 | +2.04 | [+1.70, +2.37] |
| drop_image_0.5/fixed/affected | 5 | 77.29 | +3.79 | [+3.42, +4.16] |
| drop_image_0.5/fixed_plus_clean | 5 | 77.26 | +1.88 | [+0.91, +2.84] |
| drop_image_0.5/fixed_plus_clean/affected | 5 | 76.80 | +3.29 | [+2.06, +4.53] |
| drop_image_0.5/repair_both | 5 | 75.05 | -0.34 | [-1.03, +0.35] |
| drop_image_0.5/repair_both/affected | 5 | 72.65 | -0.85 | [-2.05, +0.34] |
| drop_image_0.5/repair_reconstruct | 5 | 74.89 | -0.50 | [-0.83, -0.17] |
| drop_image_0.5/repair_reconstruct/affected | 5 | 73.80 | +0.29 | [-0.72, +1.31] |
| drop_text_0.1/baseline | 5 | 74.71 | +0.00 | [+0.00, +0.00] |
| drop_text_0.1/baseline/affected | 5 | 60.12 | +0.00 | [+0.00, +0.00] |
| drop_text_0.1/fixed | 5 | 77.03 | +2.32 | [+1.84, +2.80] |
| drop_text_0.1/fixed/affected | 5 | 69.06 | +8.94 | [+6.57, +11.32] |
| drop_text_0.1/fixed_plus_clean | 5 | 76.92 | +2.21 | [+1.34, +3.07] |
| drop_text_0.1/fixed_plus_clean/affected | 5 | 68.81 | +8.69 | [+6.64, +10.74] |
| drop_text_0.1/repair_both | 5 | 73.93 | -0.78 | [-1.17, -0.39] |
| drop_text_0.1/repair_both/affected | 5 | 56.41 | -3.71 | [-7.12, -0.29] |
| drop_text_0.1/repair_reconstruct | 5 | 73.77 | -0.95 | [-2.01, +0.11] |
| drop_text_0.1/repair_reconstruct/affected | 5 | 58.73 | -1.39 | [-3.36, +0.57] |
| drop_text_0.3/baseline | 5 | 72.22 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/baseline/affected | 5 | 61.84 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/fixed | 5 | 75.15 | +2.94 | [+2.70, +3.17] |
| drop_text_0.3/fixed/affected | 5 | 69.40 | +7.56 | [+5.99, +9.14] |
| drop_text_0.3/fixed_plus_clean | 5 | 74.96 | +2.74 | [+2.15, +3.34] |
| drop_text_0.3/fixed_plus_clean/affected | 5 | 69.36 | +7.52 | [+6.95, +8.09] |
| drop_text_0.3/repair_both | 5 | 71.01 | -1.21 | [-2.13, -0.28] |
| drop_text_0.3/repair_both/affected | 5 | 59.39 | -2.45 | [-4.61, -0.29] |
| drop_text_0.3/repair_reconstruct | 5 | 70.97 | -1.25 | [-2.42, -0.08] |
| drop_text_0.3/repair_reconstruct/affected | 5 | 60.14 | -1.70 | [-2.57, -0.83] |
| drop_text_0.5/baseline | 5 | 70.19 | +0.00 | [+0.00, +0.00] |
| drop_text_0.5/baseline/affected | 5 | 63.52 | +0.00 | [+0.00, +0.00] |
| drop_text_0.5/fixed | 5 | 73.31 | +3.13 | [+2.67, +3.58] |
| drop_text_0.5/fixed/affected | 5 | 68.50 | +4.98 | [+3.56, +6.40] |
| drop_text_0.5/fixed_plus_clean | 5 | 73.24 | +3.05 | [+2.58, +3.52] |
| drop_text_0.5/fixed_plus_clean/affected | 5 | 68.48 | +4.96 | [+4.62, +5.30] |
| drop_text_0.5/repair_both | 5 | 68.49 | -1.70 | [-3.04, -0.36] |
| drop_text_0.5/repair_both/affected | 5 | 60.42 | -3.10 | [-5.32, -0.87] |
| drop_text_0.5/repair_reconstruct | 5 | 68.41 | -1.77 | [-3.36, -0.19] |
| drop_text_0.5/repair_reconstruct/affected | 5 | 60.71 | -2.82 | [-4.25, -1.38] |
| same_class_image_0.1/baseline | 5 | 76.36 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.1/baseline/affected | 5 | 79.04 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.1/fixed | 5 | 78.87 | +2.51 | [+1.80, +3.22] |
| same_class_image_0.1/fixed/affected | 5 | 85.83 | +6.79 | [+6.36, +7.22] |
| same_class_image_0.1/fixed_plus_clean | 5 | 78.63 | +2.28 | [+1.40, +3.15] |
| same_class_image_0.1/fixed_plus_clean/affected | 5 | 83.79 | +4.75 | [+3.44, +6.06] |
| same_class_image_0.1/repair_both | 5 | 76.23 | -0.13 | [-0.31, +0.04] |
| same_class_image_0.1/repair_both/affected | 5 | 79.84 | +0.81 | [-0.43, +2.04] |
| same_class_image_0.1/repair_reconstruct | 5 | 75.75 | -0.60 | [-1.66, +0.45] |
| same_class_image_0.1/repair_reconstruct/affected | 5 | 80.20 | +1.17 | [-0.18, +2.51] |
| same_class_image_0.3/baseline | 5 | 77.16 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.3/baseline/affected | 5 | 79.88 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.3/fixed | 5 | 80.83 | +3.67 | [+3.20, +4.14] |
| same_class_image_0.3/fixed/affected | 5 | 89.69 | +9.81 | [+9.40, +10.22] |
| same_class_image_0.3/fixed_plus_clean | 5 | 80.31 | +3.15 | [+2.40, +3.91] |
| same_class_image_0.3/fixed_plus_clean/affected | 5 | 87.83 | +7.96 | [+7.26, +8.65] |
| same_class_image_0.3/repair_both | 5 | 77.39 | +0.23 | [-0.40, +0.86] |
| same_class_image_0.3/repair_both/affected | 5 | 82.05 | +2.17 | [-1.02, +5.36] |
| same_class_image_0.3/repair_reconstruct | 5 | 76.51 | -0.64 | [-1.43, +0.14] |
| same_class_image_0.3/repair_reconstruct/affected | 5 | 80.25 | +0.37 | [-0.10, +0.84] |
| same_class_image_0.5/baseline | 5 | 78.26 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.5/baseline/affected | 5 | 79.31 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.5/fixed | 5 | 83.29 | +5.03 | [+4.64, +5.42] |
| same_class_image_0.5/fixed/affected | 5 | 89.86 | +10.55 | [+10.17, +10.92] |
| same_class_image_0.5/fixed_plus_clean | 5 | 82.48 | +4.22 | [+3.55, +4.90] |
| same_class_image_0.5/fixed_plus_clean/affected | 5 | 88.03 | +8.71 | [+8.01, +9.42] |
| same_class_image_0.5/repair_both | 5 | 78.72 | +0.46 | [-0.66, +1.57] |
| same_class_image_0.5/repair_both/affected | 5 | 80.52 | +1.21 | [-0.80, +3.22] |
| same_class_image_0.5/repair_reconstruct | 5 | 77.78 | -0.48 | [-0.93, -0.02] |
| same_class_image_0.5/repair_reconstruct/affected | 5 | 79.79 | +0.47 | [-0.03, +0.98] |
| same_class_text_0.1/baseline | 5 | 76.68 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.1/baseline/affected | 5 | 76.78 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.1/fixed | 5 | 79.21 | +2.53 | [+1.82, +3.24] |
| same_class_text_0.1/fixed/affected | 5 | 90.14 | +13.37 | [+12.45, +14.29] |
| same_class_text_0.1/fixed_plus_clean | 5 | 78.97 | +2.29 | [+1.46, +3.13] |
| same_class_text_0.1/fixed_plus_clean/affected | 5 | 87.57 | +10.79 | [+9.11, +12.48] |
| same_class_text_0.1/repair_both | 5 | 76.34 | -0.34 | [-0.59, -0.10] |
| same_class_text_0.1/repair_both/affected | 5 | 77.02 | +0.25 | [-1.55, +2.04] |
| same_class_text_0.1/repair_reconstruct | 5 | 75.91 | -0.77 | [-1.85, +0.31] |
| same_class_text_0.1/repair_reconstruct/affected | 5 | 76.50 | -0.27 | [-1.51, +0.96] |
| same_class_text_0.3/baseline | 5 | 78.30 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.3/baseline/affected | 5 | 81.20 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.3/fixed | 5 | 81.71 | +3.42 | [+2.94, +3.90] |
| same_class_text_0.3/fixed/affected | 5 | 90.00 | +8.80 | [+8.02, +9.58] |
| same_class_text_0.3/fixed_plus_clean | 5 | 81.23 | +2.93 | [+2.24, +3.62] |
| same_class_text_0.3/fixed_plus_clean/affected | 5 | 89.04 | +7.84 | [+6.79, +8.89] |
| same_class_text_0.3/repair_both | 5 | 78.45 | +0.16 | [-0.08, +0.39] |
| same_class_text_0.3/repair_both/affected | 5 | 82.06 | +0.85 | [-0.65, +2.35] |
| same_class_text_0.3/repair_reconstruct | 5 | 77.58 | -0.72 | [-1.89, +0.45] |
| same_class_text_0.3/repair_reconstruct/affected | 5 | 80.61 | -0.59 | [-1.16, -0.03] |
| same_class_text_0.5/baseline | 5 | 79.39 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.5/baseline/affected | 5 | 81.34 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.5/fixed | 5 | 84.13 | +4.74 | [+4.12, +5.37] |
| same_class_text_0.5/fixed/affected | 5 | 89.22 | +7.88 | [+7.38, +8.38] |
| same_class_text_0.5/fixed_plus_clean | 5 | 83.28 | +3.89 | [+3.00, +4.78] |
| same_class_text_0.5/fixed_plus_clean/affected | 5 | 87.68 | +6.34 | [+5.29, +7.39] |
| same_class_text_0.5/repair_both | 5 | 79.58 | +0.19 | [-0.88, +1.26] |
| same_class_text_0.5/repair_both/affected | 5 | 81.79 | +0.45 | [-1.68, +2.58] |
| same_class_text_0.5/repair_reconstruct | 5 | 78.61 | -0.78 | [-2.11, +0.55] |
| same_class_text_0.5/repair_reconstruct/affected | 5 | 80.66 | -0.68 | [-1.69, +0.34] |

### C07. Clean contribution at fixed retrieval

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 75.99 | +0.00 | [+0.00, +0.00] |
| clean_increment | 5 | 77.43 | +0.38 | [-0.05, +0.81] |
| local_tuned_blend | 5 | 77.43 | +1.43 | [+0.78, +2.08] |
| no_clean | 5 | 77.05 | +1.05 | [+0.71, +1.40] |
| tuned_fixed | 5 | 77.90 | +1.91 | [+1.25, +2.57] |
| tuned_rival | 5 | 75.92 | -0.08 | [-0.41, +0.25] |

### C08. Matched memory controls

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| different_class_text_0.3/repair_both | 5 | 38.88 | -3.29 | [-6.45, -0.13] |
| different_class_text_0.3/repair_memory | 5 | 37.52 | -4.65 | [-6.41, -2.89] |
| different_class_text_0.3/repair_random | 5 | 39.64 | -2.53 | [-5.41, +0.35] |
| repair_both | 5 | 75.76 | -0.23 | [-0.43, -0.04] |
| repair_memory | 5 | 75.73 | -0.27 | [-1.43, +0.90] |
| repair_random | 5 | 75.89 | -0.10 | [-0.64, +0.44] |

### C09. Reconstruction and task agreement

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| drop_image_0.3/matched_mse_both_vs_reconstruct | 5 | 68.81 | -0.45 | [-1.72, +0.82] |
| drop_image_0.3/repair_both | 5 | 73.23 | -1.44 | [-2.47, -0.40] |
| drop_image_0.3/repair_reconstruct | 5 | 74.81 | +0.14 | [-1.62, +1.90] |
| drop_image_0.3/repair_task | 5 | 73.73 | -0.94 | [-1.75, -0.12] |
| drop_text_0.3/matched_mse_both_vs_reconstruct | 5 | 55.76 | -0.44 | [-2.37, +1.50] |
| drop_text_0.3/repair_both | 5 | 59.39 | -2.45 | [-4.61, -0.29] |
| drop_text_0.3/repair_reconstruct | 5 | 60.14 | -1.70 | [-2.57, -0.83] |
| drop_text_0.3/repair_task | 5 | 59.16 | -2.68 | [-4.99, -0.37] |

### C10. Frozen split confirmation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 77.17 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/original_clean | 5 | 46.03 | +0.02 | [-0.20, +0.24] |
| different_class_text_0.3/repair_messages | 5 | 39.97 | -6.04 | [-8.90, -3.18] |
| reference/original_clean | 5 | 77.04 | -0.12 | [-0.51, +0.26] |
| selected/repair_messages | 5 | 76.24 | -0.93 | [-1.50, -0.36] |
| selected_vs_reference | 5 | 76.24 | -0.81 | [-1.41, -0.20] |

### L01. Version comparison

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 75.99 | +0.00 | [+0.00, +0.00] |
| local_interaction | 5 | 76.77 | +0.77 | [+0.47, +1.07] |
| local_residual | 5 | 76.15 | +0.16 | [-0.71, +1.02] |
| original_local | 5 | 75.26 | -0.73 | [-1.26, -0.20] |

### L02. Unimodal and interaction controls

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| concat | 5 | 76.44 | +0.44 | [-0.59, +1.48] |
| image | 5 | 73.61 | -2.38 | [-3.93, -0.83] |
| interaction | 5 | 75.39 | -0.60 | [-1.31, +0.11] |
| interaction_vs_validation_text | 5 | 75.39 | -1.70 | [-2.30, -1.10] |
| text | 5 | 77.09 | +1.10 | [+0.17, +2.03] |

### L03. Auxiliary loss by modality dropout

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| auxFalse_dropFalse | 5 | 75.93 | -0.06 | [-0.85, +0.73] |
| auxFalse_dropTrue | 5 | 76.14 | +0.15 | [-0.73, +1.02] |
| auxTrue_dropFalse | 5 | 76.62 | +0.62 | [+0.16, +1.08] |
| auxTrue_dropTrue | 5 | 76.45 | +0.45 | [-0.03, +0.94] |

### L04. Paired interaction intervention

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| different_class_image_0.3/original_pair | 5 | 76.62 | +1.63 | [-0.57, +3.82] |
| different_class_image_0.3/swapped_interaction_only | 5 | 75.93 | +0.95 | [-0.89, +2.78] |
| different_class_text_0.3/original_pair | 5 | 75.46 | +1.17 | [+0.35, +1.99] |
| different_class_text_0.3/swapped_interaction_only | 5 | 75.05 | +0.76 | [-0.38, +1.90] |
| same_class_image_0.3/original_pair | 5 | 76.62 | +1.63 | [-0.57, +3.82] |
| same_class_image_0.3/swapped_interaction_only | 5 | 77.06 | +2.07 | [-0.16, +4.29] |
| same_class_text_0.3/original_pair | 5 | 75.46 | +1.17 | [+0.35, +1.99] |
| same_class_text_0.3/swapped_interaction_only | 5 | 74.80 | +0.52 | [-0.35, +1.38] |

### L05. Equal-coverage Local gates

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| constant | 5 | 75.39 | -0.60 | [-1.31, +0.11] |
| graph_0.1 | 5 | 75.85 | -0.14 | [-0.60, +0.31] |
| graph_0.25 | 5 | 75.84 | -0.15 | [-0.77, +0.47] |
| graph_0.5 | 5 | 75.77 | -0.22 | [-0.94, +0.49] |
| graph_0.75 | 5 | 75.66 | -0.34 | [-1.02, +0.34] |
| random_0.1 | 5 | 75.80 | -0.19 | [-0.52, +0.13] |
| random_0.25 | 5 | 75.70 | -0.30 | [-0.49, -0.10] |
| random_0.5 | 5 | 75.48 | -0.51 | [-0.97, -0.05] |
| random_0.75 | 5 | 75.78 | -0.22 | [-0.71, +0.27] |
| uncertainty_0.1 | 5 | 76.27 | +0.28 | [-0.16, +0.72] |
| uncertainty_0.25 | 5 | 75.96 | -0.04 | [-0.65, +0.58] |
| uncertainty_0.5 | 5 | 75.43 | -0.57 | [-1.22, +0.09] |
| uncertainty_0.75 | 5 | 75.39 | -0.60 | [-1.31, +0.11] |

### L06. Degree and disagreement subgroups

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| agree/concat | 5 | 82.06 | +0.54 | [-1.52, +2.60] |
| agree/image | 5 | 82.54 | +1.01 | [-0.61, +2.63] |
| agree/interaction | 5 | 81.06 | -0.46 | [-2.15, +1.23] |
| agree/text | 5 | 83.53 | +2.01 | [+0.79, +3.23] |
| disagree/concat | 5 | 64.68 | -0.61 | [-3.37, +2.16] |
| disagree/image | 5 | 57.43 | -7.86 | [-9.81, -5.91] |
| disagree/interaction | 5 | 63.71 | -1.58 | [-2.47, -0.70] |
| disagree/text | 5 | 65.80 | +0.51 | [-0.87, +1.88] |
| high_agreement/concat | 5 | 77.11 | +0.57 | [-0.44, +1.57] |
| high_agreement/image | 5 | 73.68 | -2.86 | [-4.43, -1.29] |
| high_agreement/interaction | 5 | 75.90 | -0.65 | [-1.28, -0.01] |
| high_agreement/text | 5 | 77.90 | +1.35 | [+0.77, +1.94] |
| high_degree/concat | 5 | 74.39 | +0.79 | [-0.57, +2.15] |
| high_degree/image | 5 | 71.90 | -1.70 | [-2.43, -0.97] |
| high_degree/interaction | 5 | 73.00 | -0.60 | [-2.36, +1.15] |
| high_degree/text | 5 | 74.48 | +0.87 | [-0.26, +2.01] |
| low_agreement/concat | 5 | 74.09 | +1.88 | [-0.17, +3.92] |
| low_agreement/image | 5 | 70.91 | -1.31 | [-3.11, +0.49] |
| low_agreement/interaction | 5 | 72.21 | -0.00 | [-2.05, +2.04] |
| low_agreement/text | 5 | 74.22 | +2.01 | [-0.28, +4.30] |
| low_degree/concat | 5 | 75.48 | +0.64 | [-0.33, +1.61] |
| low_degree/image | 5 | 72.19 | -2.65 | [-4.50, -0.81] |
| low_degree/interaction | 5 | 74.66 | -0.18 | [-0.97, +0.62] |
| low_degree/text | 5 | 76.20 | +1.37 | [+0.96, +1.77] |

### L07. Residual cap

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| cap_0.4 | 5 | 76.56 | +0.56 | [+0.09, +1.03] |
| cap_1.0 | 5 | 76.45 | +0.45 | [-0.03, +0.94] |
| cap_2.0 | 5 | 76.21 | +0.22 | [-0.50, +0.94] |

### L08. Independent versus joint ranking

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| independent_matched | 5 | 77.38 | +1.39 | [+0.72, +2.06] |
| joint_fixed | 5 | 77.33 | +1.33 | [+0.88, +1.78] |
| joint_rank | 5 | 77.06 | +1.06 | [+0.02, +2.10] |
| local_only_matched | 5 | 76.82 | +0.82 | [-0.01, +1.65] |

### L09. Missing-modality training

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/no_dropout | 5 | 76.62 | +0.62 | [+0.16, +1.08] |
| clean/original | 5 | 75.26 | -0.73 | [-1.26, -0.20] |
| clean/with_dropout | 5 | 76.45 | +0.45 | [-0.03, +0.94] |
| drop_image_0.1/no_dropout | 5 | 76.64 | +0.66 | [+0.14, +1.18] |
| drop_image_0.1/no_dropout/affected | 5 | 76.39 | -0.20 | [-0.51, +0.11] |
| drop_image_0.1/original | 5 | 74.93 | -1.05 | [-1.49, -0.61] |
| drop_image_0.1/original/affected | 5 | 67.28 | -9.31 | [-12.47, -6.14] |
| drop_image_0.1/with_dropout | 5 | 76.38 | +0.40 | [-0.17, +0.98] |
| drop_image_0.1/with_dropout/affected | 5 | 76.22 | -0.36 | [-1.88, +1.15] |
| drop_image_0.3/no_dropout | 5 | 76.54 | +0.89 | [+0.15, +1.63] |
| drop_image_0.3/no_dropout/affected | 5 | 75.84 | +1.17 | [-0.07, +2.42] |
| drop_image_0.3/original | 5 | 73.84 | -1.81 | [-2.60, -1.01] |
| drop_image_0.3/original/affected | 5 | 69.20 | -5.47 | [-6.90, -4.03] |
| drop_image_0.3/with_dropout | 5 | 76.11 | +0.47 | [-0.08, +1.01] |
| drop_image_0.3/with_dropout/affected | 5 | 75.92 | +1.25 | [-0.63, +3.13] |
| drop_image_0.5/no_dropout | 5 | 76.13 | +0.75 | [-0.01, +1.51] |
| drop_image_0.5/no_dropout/affected | 5 | 74.18 | +0.68 | [-0.29, +1.65] |
| drop_image_0.5/original | 5 | 73.21 | -2.17 | [-3.34, -1.00] |
| drop_image_0.5/original/affected | 5 | 69.72 | -3.79 | [-4.97, -2.60] |
| drop_image_0.5/with_dropout | 5 | 75.88 | +0.50 | [+0.20, +0.79] |
| drop_image_0.5/with_dropout/affected | 5 | 74.39 | +0.89 | [+0.22, +1.56] |
| drop_text_0.1/no_dropout | 5 | 75.60 | +0.89 | [+0.44, +1.34] |
| drop_text_0.1/no_dropout/affected | 5 | 63.93 | +3.81 | [+3.05, +4.56] |
| drop_text_0.1/original | 5 | 72.93 | -1.78 | [-2.06, -1.51] |
| drop_text_0.1/original/affected | 5 | 49.94 | -10.18 | [-12.20, -8.17] |
| drop_text_0.1/with_dropout | 5 | 75.36 | +0.65 | [+0.17, +1.13] |
| drop_text_0.1/with_dropout/affected | 5 | 63.71 | +3.59 | [+2.04, +5.14] |
| drop_text_0.3/no_dropout | 5 | 73.93 | +1.72 | [+1.36, +2.07] |
| drop_text_0.3/no_dropout/affected | 5 | 65.56 | +3.72 | [+2.81, +4.64] |
| drop_text_0.3/original | 5 | 68.57 | -3.64 | [-3.99, -3.29] |
| drop_text_0.3/original/affected | 5 | 51.38 | -10.46 | [-12.66, -8.26] |
| drop_text_0.3/with_dropout | 5 | 73.50 | +1.29 | [+0.89, +1.68] |
| drop_text_0.3/with_dropout/affected | 5 | 64.79 | +2.95 | [+2.11, +3.80] |
| drop_text_0.5/no_dropout | 5 | 71.96 | +1.78 | [+1.39, +2.16] |
| drop_text_0.5/no_dropout/affected | 5 | 66.11 | +2.59 | [+1.95, +3.22] |
| drop_text_0.5/original | 5 | 64.50 | -5.69 | [-7.19, -4.19] |
| drop_text_0.5/original/affected | 5 | 52.68 | -10.84 | [-13.24, -8.43] |
| drop_text_0.5/with_dropout | 5 | 71.44 | +1.25 | [+0.93, +1.58] |
| drop_text_0.5/with_dropout/affected | 5 | 65.26 | +1.74 | [+1.30, +2.18] |

### L10. Frozen split confirmation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 77.17 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/local_interaction | 5 | 66.21 | +3.94 | [+2.43, +5.44] |
| drop_text_0.3/original_local | 5 | 51.63 | -10.64 | [-13.65, -7.64] |
| reference/original_local | 5 | 76.09 | -1.08 | [-1.72, -0.44] |
| selected/local_interaction | 5 | 78.03 | +0.87 | [+0.59, +1.14] |
| selected_vs_reference | 5 | 78.03 | +1.94 | [+1.07, +2.82] |

### R01. Version comparison

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| adaptive | 5 | 76.19 | +0.20 | [-0.21, +0.60] |
| baseline | 5 | 75.99 | +0.00 | [+0.00, +0.00] |
| fixed | 5 | 77.90 | +1.91 | [+1.25, +2.57] |
| legacy | 5 | 77.90 | +1.91 | [+1.25, +2.57] |
| residual | 5 | 77.59 | +1.59 | [+1.18, +2.00] |
| rival | 5 | 75.92 | -0.08 | [-0.41, +0.25] |

### R02. Class prior

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| prior_0.0 | 5 | 77.47 | +1.48 | [+1.00, +1.96] |
| prior_0.25 | 5 | 77.90 | +1.91 | [+1.25, +2.57] |
| prior_0.5 | 5 | 77.67 | +1.68 | [+0.90, +2.46] |

### R03. Balanced rival control

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| balanced_from_rivals | 5 | 41.58 | -3.81 | [-6.17, -1.46] |
| global_from_rivals | 5 | 41.58 | -3.81 | [-6.17, -1.46] |
| rival_native | 5 | 75.92 | -0.08 | [-0.41, +0.25] |
| top_rivals | 5 | 75.92 | -0.08 | [-0.41, +0.25] |

### R04. Adaptive k and abstention

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| adaptive_k | 5 | 77.48 | +1.49 | [+0.98, +1.99] |
| adaptive_k_abstain | 5 | 76.09 | +0.09 | [-0.18, +0.37] |
| adaptive_k_abstain_hub | 5 | 76.19 | +0.20 | [-0.21, +0.60] |
| fixed_k | 5 | 77.90 | +1.91 | [+1.25, +2.57] |

### R05. Equal-coverage gates

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline_uncertainty_0.1 | 5 | 77.47 | +1.48 | [+1.02, +1.94] |
| baseline_uncertainty_0.25 | 5 | 77.81 | +1.81 | [+1.18, +2.45] |
| baseline_uncertainty_0.5 | 5 | 77.90 | +1.91 | [+1.25, +2.57] |
| baseline_uncertainty_0.75 | 5 | 77.90 | +1.91 | [+1.25, +2.57] |
| neighbor_quality_0.1 | 5 | 76.76 | +0.77 | [+0.69, +0.84] |
| neighbor_quality_0.25 | 5 | 76.99 | +1.00 | [+0.89, +1.10] |
| neighbor_quality_0.5 | 5 | 77.54 | +1.55 | [+1.33, +1.76] |
| neighbor_quality_0.75 | 5 | 77.70 | +1.70 | [+1.42, +1.99] |
| random_0.1 | 5 | 75.77 | -0.23 | [-0.40, -0.05] |
| random_0.25 | 5 | 75.96 | -0.04 | [-0.33, +0.26] |
| random_0.5 | 5 | 76.24 | +0.24 | [-0.08, +0.57] |
| random_0.75 | 5 | 77.19 | +1.20 | [+0.80, +1.59] |
| ungated | 5 | 77.90 | +1.91 | [+1.25, +2.57] |

### R06. OOF residual permutation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| label | 5 | 77.90 | +1.91 | [+1.25, +2.57] |
| residual | 5 | 77.59 | +1.59 | [+1.18, +2.00] |
| within_class_permuted | 5 | 77.01 | +1.01 | [+0.44, +1.59] |

### R07. Near, far and global bank

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| far | 5 | 75.50 | -0.89 | [-1.76, -0.03] |
| far_low_degree | 5 | 74.01 | -1.26 | [-2.37, -0.15] |
| global_matched | 5 | 77.43 | +1.03 | [+0.36, +1.70] |
| global_matched_low_degree | 5 | 76.19 | +0.92 | [-0.04, +1.87] |
| near | 5 | 75.88 | -0.52 | [-1.00, -0.03] |
| near_low_degree | 5 | 75.83 | +0.55 | [-0.10, +1.21] |

### R08. Modality fusion

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/by_quality | 5 | 77.87 | +1.87 | [+1.13, +2.62] |
| clean/fixed | 5 | 77.90 | +1.91 | [+1.25, +2.57] |
| clean/image | 5 | 76.39 | +0.40 | [+0.09, +0.70] |
| clean/text | 5 | 77.65 | +1.65 | [+1.28, +2.03] |
| different_class_image_0.3/by_quality | 5 | 72.14 | -0.72 | [-1.41, -0.03] |
| different_class_image_0.3/fixed | 5 | 72.60 | -0.26 | [-0.83, +0.31] |
| different_class_image_0.3/image | 5 | 60.91 | -11.95 | [-12.36, -11.54] |
| different_class_image_0.3/text | 5 | 75.95 | +3.09 | [+2.63, +3.56] |
| different_class_text_0.3/by_quality | 5 | 63.60 | -2.82 | [-3.24, -2.40] |
| different_class_text_0.3/fixed | 5 | 64.29 | -2.13 | [-2.55, -1.71] |
| different_class_text_0.3/image | 5 | 68.85 | +2.43 | [+2.03, +2.83] |
| different_class_text_0.3/text | 5 | 56.30 | -10.12 | [-10.61, -9.63] |

### R09. Projection width

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| 128/baseline | 5 | 74.35 | +0.00 | [+0.00, +0.00] |
| 128/fixed | 5 | 76.47 | +2.12 | [+1.63, +2.61] |
| 128/local_tuned_blend | 5 | 75.75 | +1.40 | [+0.43, +2.37] |
| 128/rival | 5 | 73.68 | -0.67 | [-0.98, -0.36] |
| 256/baseline | 5 | 75.99 | +0.00 | [+0.00, +0.00] |
| 256/fixed | 5 | 77.90 | +1.91 | [+1.25, +2.57] |
| 256/local_tuned_blend | 5 | 77.43 | +1.43 | [+0.78, +2.08] |
| 256/rival | 5 | 75.92 | -0.08 | [-0.41, +0.25] |
| 256_fixed_sample | 5 | 78.16 | +3.90 | [+2.61, +5.20] |
| 512/baseline | 5 | 77.42 | +0.00 | [+0.00, +0.00] |
| 512/fixed | 5 | 78.60 | +1.18 | [+0.96, +1.40] |
| 512/local_tuned_blend | 5 | 77.95 | +0.53 | [+0.12, +0.94] |
| 512/rival | 5 | 77.26 | -0.16 | [-0.64, +0.32] |
| projected_vs_raw_sample | 5 | 78.16 | -1.35 | [-2.50, -0.21] |
| raw_fixed_sample | 5 | 79.52 | +5.25 | [+4.69, +5.81] |

### R10. Frozen split and Movies transfer

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 77.17 | +0.00 | [+0.00, +0.00] |
| movies_frozen_rival | 5 | 77.13 | -0.12 | [-0.74, +0.50] |
| reference/fixed | 5 | 77.25 | +0.08 | [-0.37, +0.54] |
| selected/fixed | 5 | 77.25 | +0.08 | [-0.37, +0.54] |
| selected_vs_reference | 5 | 77.25 | +0.00 | [+0.00, +0.00] |

## Grocery / roberta-clip / split-42

### C01. Identity and legacy cleaners

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| identity | 5 | 71.42 | +0.00 | [+0.00, +0.00] |
| legacy_cross | 5 | 71.50 | +0.08 | [-0.14, +0.31] |
| legacy_unimodal | 5 | 71.46 | +0.04 | [-0.20, +0.28] |

### C02. Repair training objectives

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| repair_both | 5 | 71.36 | -0.31 | [-1.01, +0.38] |
| repair_reconstruct | 5 | 71.18 | -0.49 | [-1.10, +0.13] |
| repair_task | 5 | 71.13 | -0.54 | [-1.26, +0.18] |

### C03. Shared versus matched half

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| matched_half_without_alignment | 5 | 71.30 | -0.37 | [-1.11, +0.36] |
| repair_both | 5 | 71.36 | -0.31 | [-1.01, +0.38] |
| repair_private | 5 | 71.42 | -0.25 | [-0.83, +0.34] |
| shared_source_without_alignment | 5 | 71.27 | -0.39 | [-1.19, +0.40] |

### C04. Node versus graph-message repair

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| repair_both | 5 | 71.36 | -0.31 | [-1.01, +0.38] |
| repair_both_high_agreement | 5 | 70.36 | -0.54 | [-1.22, +0.13] |
| repair_both_high_degree | 5 | 69.05 | -0.20 | [-0.75, +0.35] |
| repair_both_low_agreement | 5 | 67.69 | +0.03 | [-0.77, +0.82] |
| repair_both_low_degree | 5 | 69.05 | -0.25 | [-0.97, +0.47] |
| repair_messages | 5 | 70.87 | -0.80 | [-1.79, +0.20] |
| repair_messages_high_agreement | 5 | 69.82 | -1.08 | [-1.89, -0.27] |
| repair_messages_high_degree | 5 | 68.35 | -0.90 | [-2.36, +0.55] |
| repair_messages_low_agreement | 5 | 67.05 | -0.60 | [-2.07, +0.86] |
| repair_messages_low_degree | 5 | 68.63 | -0.67 | [-1.43, +0.10] |

### C05. Strength and selective repair

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/always | 5 | 71.36 | -0.31 | [-1.01, +0.38] |
| clean/validation_gate | 5 | 71.40 | -0.27 | [-0.90, +0.35] |
| clean/weak_constant | 5 | 71.63 | -0.04 | [-0.39, +0.32] |
| different_class_image_0.3/always | 5 | 64.59 | -0.33 | [-0.93, +0.28] |
| different_class_image_0.3/validation_gate | 5 | 64.64 | -0.28 | [-0.82, +0.27] |
| different_class_image_0.3/weak_constant | 5 | 64.87 | -0.05 | [-0.17, +0.07] |
| different_class_text_0.3/always | 5 | 64.49 | -0.23 | [-0.89, +0.44] |
| different_class_text_0.3/validation_gate | 5 | 64.53 | -0.19 | [-0.78, +0.41] |
| different_class_text_0.3/weak_constant | 5 | 64.62 | -0.10 | [-0.33, +0.13] |

### C06. Corruption factorial

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| coordinates_image_0.1/baseline | 5 | 71.60 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.1/baseline/affected | 5 | 70.97 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.1/fixed | 5 | 74.28 | +2.69 | [+2.24, +3.13] |
| coordinates_image_0.1/fixed/affected | 5 | 72.51 | +1.55 | [-1.05, +4.14] |
| coordinates_image_0.1/fixed_plus_clean | 5 | 74.08 | +2.49 | [+1.76, +3.22] |
| coordinates_image_0.1/fixed_plus_clean/affected | 5 | 72.29 | +1.32 | [-1.59, +4.24] |
| coordinates_image_0.1/repair_both | 5 | 71.25 | -0.35 | [-1.15, +0.46] |
| coordinates_image_0.1/repair_both/affected | 5 | 70.19 | -0.78 | [-2.91, +1.34] |
| coordinates_image_0.1/repair_reconstruct | 5 | 71.10 | -0.50 | [-1.05, +0.05] |
| coordinates_image_0.1/repair_reconstruct/affected | 5 | 69.95 | -1.02 | [-2.01, -0.03] |
| coordinates_image_0.3/baseline | 5 | 71.31 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.3/baseline/affected | 5 | 69.03 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.3/fixed | 5 | 74.34 | +3.03 | [+2.54, +3.52] |
| coordinates_image_0.3/fixed/affected | 5 | 72.53 | +3.50 | [+2.29, +4.71] |
| coordinates_image_0.3/fixed_plus_clean | 5 | 74.02 | +2.71 | [+1.98, +3.44] |
| coordinates_image_0.3/fixed_plus_clean/affected | 5 | 71.96 | +2.93 | [+1.52, +4.34] |
| coordinates_image_0.3/repair_both | 5 | 71.12 | -0.19 | [-1.13, +0.76] |
| coordinates_image_0.3/repair_both/affected | 5 | 68.91 | -0.12 | [-1.55, +1.30] |
| coordinates_image_0.3/repair_reconstruct | 5 | 71.01 | -0.30 | [-1.01, +0.42] |
| coordinates_image_0.3/repair_reconstruct/affected | 5 | 68.97 | -0.06 | [-1.37, +1.25] |
| coordinates_image_0.5/baseline | 5 | 70.97 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.5/baseline/affected | 5 | 67.56 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.5/fixed | 5 | 74.30 | +3.33 | [+2.85, +3.80] |
| coordinates_image_0.5/fixed/affected | 5 | 73.49 | +5.94 | [+4.82, +7.06] |
| coordinates_image_0.5/fixed_plus_clean | 5 | 73.76 | +2.80 | [+2.21, +3.38] |
| coordinates_image_0.5/fixed_plus_clean/affected | 5 | 72.58 | +5.02 | [+4.21, +5.83] |
| coordinates_image_0.5/repair_both | 5 | 70.88 | -0.08 | [-0.76, +0.59] |
| coordinates_image_0.5/repair_both/affected | 5 | 68.21 | +0.65 | [-0.40, +1.70] |
| coordinates_image_0.5/repair_reconstruct | 5 | 70.81 | -0.16 | [-0.65, +0.33] |
| coordinates_image_0.5/repair_reconstruct/affected | 5 | 68.05 | +0.50 | [-0.62, +1.62] |
| coordinates_text_0.1/baseline | 5 | 71.59 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.1/baseline/affected | 5 | 66.80 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.1/fixed | 5 | 74.13 | +2.54 | [+2.02, +3.06] |
| coordinates_text_0.1/fixed/affected | 5 | 71.79 | +4.99 | [+3.31, +6.68] |
| coordinates_text_0.1/fixed_plus_clean | 5 | 73.94 | +2.35 | [+1.61, +3.09] |
| coordinates_text_0.1/fixed_plus_clean/affected | 5 | 71.76 | +4.96 | [+3.04, +6.89] |
| coordinates_text_0.1/repair_both | 5 | 71.11 | -0.47 | [-1.43, +0.48] |
| coordinates_text_0.1/repair_both/affected | 5 | 65.64 | -1.15 | [-3.48, +1.18] |
| coordinates_text_0.1/repair_reconstruct | 5 | 71.06 | -0.53 | [-1.14, +0.08] |
| coordinates_text_0.1/repair_reconstruct/affected | 5 | 65.85 | -0.94 | [-2.64, +0.75] |
| coordinates_text_0.3/baseline | 5 | 71.24 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.3/baseline/affected | 5 | 68.16 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.3/fixed | 5 | 73.93 | +2.69 | [+2.21, +3.16] |
| coordinates_text_0.3/fixed/affected | 5 | 72.93 | +4.77 | [+3.82, +5.72] |
| coordinates_text_0.3/fixed_plus_clean | 5 | 73.72 | +2.48 | [+1.79, +3.16] |
| coordinates_text_0.3/fixed_plus_clean/affected | 5 | 72.71 | +4.55 | [+3.39, +5.71] |
| coordinates_text_0.3/repair_both | 5 | 70.79 | -0.45 | [-1.59, +0.70] |
| coordinates_text_0.3/repair_both/affected | 5 | 67.42 | -0.74 | [-2.32, +0.84] |
| coordinates_text_0.3/repair_reconstruct | 5 | 70.75 | -0.49 | [-1.25, +0.28] |
| coordinates_text_0.3/repair_reconstruct/affected | 5 | 67.41 | -0.75 | [-1.97, +0.48] |
| coordinates_text_0.5/baseline | 5 | 70.60 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.5/baseline/affected | 5 | 69.30 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.5/fixed | 5 | 73.39 | +2.79 | [+2.57, +3.01] |
| coordinates_text_0.5/fixed/affected | 5 | 73.09 | +3.79 | [+3.25, +4.34] |
| coordinates_text_0.5/fixed_plus_clean | 5 | 72.88 | +2.27 | [+1.98, +2.57] |
| coordinates_text_0.5/fixed_plus_clean/affected | 5 | 72.09 | +2.79 | [+2.25, +3.32] |
| coordinates_text_0.5/repair_both | 5 | 70.18 | -0.42 | [-1.10, +0.25] |
| coordinates_text_0.5/repair_both/affected | 5 | 68.70 | -0.60 | [-1.52, +0.31] |
| coordinates_text_0.5/repair_reconstruct | 5 | 70.26 | -0.35 | [-0.53, -0.16] |
| coordinates_text_0.5/repair_reconstruct/affected | 5 | 68.79 | -0.51 | [-1.23, +0.20] |
| different_class_image_0.1/baseline | 5 | 69.44 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.1/baseline/affected | 5 | 49.44 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.1/fixed | 5 | 71.08 | +1.65 | [+1.32, +1.97] |
| different_class_image_0.1/fixed/affected | 5 | 38.69 | -10.75 | [-11.91, -9.59] |
| different_class_image_0.1/fixed_plus_clean | 5 | 71.29 | +1.86 | [+1.29, +2.42] |
| different_class_image_0.1/fixed_plus_clean/affected | 5 | 43.76 | -5.68 | [-6.73, -4.64] |
| different_class_image_0.1/repair_both | 5 | 68.99 | -0.45 | [-1.21, +0.31] |
| different_class_image_0.1/repair_both/affected | 5 | 48.22 | -1.22 | [-2.74, +0.30] |
| different_class_image_0.1/repair_reconstruct | 5 | 68.83 | -0.60 | [-1.25, +0.04] |
| different_class_image_0.1/repair_reconstruct/affected | 5 | 48.01 | -1.44 | [-3.56, +0.69] |
| different_class_image_0.3/baseline | 5 | 64.92 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.3/baseline/affected | 5 | 46.67 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.3/fixed | 5 | 64.40 | -0.52 | [-0.87, -0.18] |
| different_class_image_0.3/fixed/affected | 5 | 38.78 | -7.89 | [-8.32, -7.45] |
| different_class_image_0.3/fixed_plus_clean | 5 | 65.57 | +0.65 | [+0.30, +1.00] |
| different_class_image_0.3/fixed_plus_clean/affected | 5 | 42.76 | -3.91 | [-4.52, -3.30] |
| different_class_image_0.3/repair_both | 5 | 64.59 | -0.33 | [-0.93, +0.28] |
| different_class_image_0.3/repair_both/affected | 5 | 46.37 | -0.30 | [-1.02, +0.42] |
| different_class_image_0.3/repair_reconstruct | 5 | 64.51 | -0.41 | [-0.82, +0.00] |
| different_class_image_0.3/repair_reconstruct/affected | 5 | 46.78 | +0.11 | [-0.40, +0.62] |
| different_class_image_0.5/baseline | 5 | 61.13 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.5/baseline/affected | 5 | 47.82 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.5/fixed | 5 | 57.76 | -3.37 | [-3.66, -3.07] |
| different_class_image_0.5/fixed/affected | 5 | 39.79 | -8.04 | [-8.51, -7.56] |
| different_class_image_0.5/fixed_plus_clean | 5 | 60.07 | -1.06 | [-1.35, -0.78] |
| different_class_image_0.5/fixed_plus_clean/affected | 5 | 44.18 | -3.65 | [-3.95, -3.34] |
| different_class_image_0.5/repair_both | 5 | 60.76 | -0.37 | [-0.81, +0.08] |
| different_class_image_0.5/repair_both/affected | 5 | 47.81 | -0.01 | [-0.06, +0.03] |
| different_class_image_0.5/repair_reconstruct | 5 | 60.74 | -0.39 | [-0.72, -0.06] |
| different_class_image_0.5/repair_reconstruct/affected | 5 | 47.87 | +0.04 | [-0.41, +0.50] |
| different_class_text_0.1/baseline | 5 | 68.94 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.1/baseline/affected | 5 | 43.07 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.1/fixed | 5 | 70.20 | +1.26 | [+0.77, +1.76] |
| different_class_text_0.1/fixed/affected | 5 | 38.01 | -5.07 | [-6.63, -3.51] |
| different_class_text_0.1/fixed_plus_clean | 5 | 70.27 | +1.33 | [+0.59, +2.06] |
| different_class_text_0.1/fixed_plus_clean/affected | 5 | 40.16 | -2.91 | [-4.53, -1.29] |
| different_class_text_0.1/repair_both | 5 | 68.61 | -0.33 | [-0.96, +0.30] |
| different_class_text_0.1/repair_both/affected | 5 | 43.30 | +0.23 | [-0.93, +1.38] |
| different_class_text_0.1/repair_reconstruct | 5 | 68.56 | -0.39 | [-0.89, +0.12] |
| different_class_text_0.1/repair_reconstruct/affected | 5 | 43.44 | +0.37 | [-0.91, +1.64] |
| different_class_text_0.3/baseline | 5 | 64.72 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/baseline/affected | 5 | 47.44 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/fixed | 5 | 64.58 | -0.14 | [-0.49, +0.22] |
| different_class_text_0.3/fixed/affected | 5 | 42.82 | -4.61 | [-5.06, -4.17] |
| different_class_text_0.3/fixed_plus_clean | 5 | 65.26 | +0.54 | [-0.02, +1.11] |
| different_class_text_0.3/fixed_plus_clean/affected | 5 | 45.08 | -2.36 | [-2.80, -1.92] |
| different_class_text_0.3/repair_both | 5 | 64.49 | -0.23 | [-0.89, +0.44] |
| different_class_text_0.3/repair_both/affected | 5 | 47.67 | +0.24 | [-0.39, +0.87] |
| different_class_text_0.3/repair_reconstruct | 5 | 64.53 | -0.19 | [-0.78, +0.40] |
| different_class_text_0.3/repair_reconstruct/affected | 5 | 47.89 | +0.45 | [-0.35, +1.25] |
| different_class_text_0.5/baseline | 5 | 59.43 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.5/baseline/affected | 5 | 47.33 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.5/fixed | 5 | 57.72 | -1.72 | [-2.06, -1.38] |
| different_class_text_0.5/fixed/affected | 5 | 42.94 | -4.39 | [-4.78, -4.00] |
| different_class_text_0.5/fixed_plus_clean | 5 | 58.72 | -0.72 | [-1.20, -0.23] |
| different_class_text_0.5/fixed_plus_clean/affected | 5 | 44.67 | -2.65 | [-3.13, -2.17] |
| different_class_text_0.5/repair_both | 5 | 59.07 | -0.37 | [-1.02, +0.29] |
| different_class_text_0.5/repair_both/affected | 5 | 47.11 | -0.22 | [-0.86, +0.43] |
| different_class_text_0.5/repair_reconstruct | 5 | 58.91 | -0.52 | [-1.11, +0.07] |
| different_class_text_0.5/repair_reconstruct/affected | 5 | 47.09 | -0.24 | [-0.82, +0.34] |
| drop_image_0.1/baseline | 5 | 71.37 | +0.00 | [+0.00, +0.00] |
| drop_image_0.1/baseline/affected | 5 | 69.49 | +0.00 | [+0.00, +0.00] |
| drop_image_0.1/fixed | 5 | 73.92 | +2.55 | [+2.18, +2.92] |
| drop_image_0.1/fixed/affected | 5 | 68.22 | -1.27 | [-3.22, +0.68] |
| drop_image_0.1/fixed_plus_clean | 5 | 73.74 | +2.37 | [+1.69, +3.05] |
| drop_image_0.1/fixed_plus_clean/affected | 5 | 68.56 | -0.93 | [-3.40, +1.54] |
| drop_image_0.1/repair_both | 5 | 70.85 | -0.52 | [-1.34, +0.29] |
| drop_image_0.1/repair_both/affected | 5 | 68.51 | -0.98 | [-2.90, +0.93] |
| drop_image_0.1/repair_reconstruct | 5 | 70.75 | -0.62 | [-1.20, -0.04] |
| drop_image_0.1/repair_reconstruct/affected | 5 | 68.45 | -1.04 | [-3.10, +1.02] |
| drop_image_0.3/baseline | 5 | 70.05 | +0.00 | [+0.00, +0.00] |
| drop_image_0.3/baseline/affected | 5 | 65.79 | +0.00 | [+0.00, +0.00] |
| drop_image_0.3/fixed | 5 | 73.34 | +3.28 | [+2.70, +3.86] |
| drop_image_0.3/fixed/affected | 5 | 69.02 | +3.23 | [+2.02, +4.45] |
| drop_image_0.3/fixed_plus_clean | 5 | 73.36 | +3.31 | [+2.69, +3.92] |
| drop_image_0.3/fixed_plus_clean/affected | 5 | 69.29 | +3.51 | [+2.44, +4.57] |
| drop_image_0.3/repair_both | 5 | 69.57 | -0.49 | [-1.03, +0.06] |
| drop_image_0.3/repair_both/affected | 5 | 64.94 | -0.85 | [-1.83, +0.14] |
| drop_image_0.3/repair_reconstruct | 5 | 69.48 | -0.58 | [-1.06, -0.10] |
| drop_image_0.3/repair_reconstruct/affected | 5 | 65.24 | -0.55 | [-1.57, +0.47] |
| drop_image_0.5/baseline | 5 | 68.97 | +0.00 | [+0.00, +0.00] |
| drop_image_0.5/baseline/affected | 5 | 64.35 | +0.00 | [+0.00, +0.00] |
| drop_image_0.5/fixed | 5 | 72.26 | +3.28 | [+2.88, +3.68] |
| drop_image_0.5/fixed/affected | 5 | 69.47 | +5.13 | [+4.54, +5.71] |
| drop_image_0.5/fixed_plus_clean | 5 | 72.13 | +3.16 | [+2.66, +3.66] |
| drop_image_0.5/fixed_plus_clean/affected | 5 | 69.37 | +5.02 | [+4.58, +5.47] |
| drop_image_0.5/repair_both | 5 | 68.55 | -0.43 | [-0.87, +0.02] |
| drop_image_0.5/repair_both/affected | 5 | 64.24 | -0.10 | [-0.60, +0.40] |
| drop_image_0.5/repair_reconstruct | 5 | 68.40 | -0.58 | [-1.07, -0.08] |
| drop_image_0.5/repair_reconstruct/affected | 5 | 64.01 | -0.34 | [-1.08, +0.41] |
| drop_text_0.1/baseline | 5 | 70.56 | +0.00 | [+0.00, +0.00] |
| drop_text_0.1/baseline/affected | 5 | 56.90 | +0.00 | [+0.00, +0.00] |
| drop_text_0.1/fixed | 5 | 73.35 | +2.79 | [+2.42, +3.16] |
| drop_text_0.1/fixed/affected | 5 | 64.29 | +7.38 | [+6.65, +8.11] |
| drop_text_0.1/fixed_plus_clean | 5 | 73.05 | +2.49 | [+1.89, +3.09] |
| drop_text_0.1/fixed_plus_clean/affected | 5 | 63.47 | +6.57 | [+5.33, +7.81] |
| drop_text_0.1/repair_both | 5 | 70.25 | -0.31 | [-0.97, +0.35] |
| drop_text_0.1/repair_both/affected | 5 | 57.17 | +0.26 | [-1.19, +1.72] |
| drop_text_0.1/repair_reconstruct | 5 | 70.13 | -0.42 | [-0.91, +0.06] |
| drop_text_0.1/repair_reconstruct/affected | 5 | 57.09 | +0.19 | [-1.04, +1.42] |
| drop_text_0.3/baseline | 5 | 68.25 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/baseline/affected | 5 | 58.02 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/fixed | 5 | 72.38 | +4.12 | [+3.61, +4.64] |
| drop_text_0.3/fixed/affected | 5 | 67.82 | +9.81 | [+9.53, +10.08] |
| drop_text_0.3/fixed_plus_clean | 5 | 71.62 | +3.36 | [+2.70, +4.03] |
| drop_text_0.3/fixed_plus_clean/affected | 5 | 66.17 | +8.15 | [+7.70, +8.61] |
| drop_text_0.3/repair_both | 5 | 68.00 | -0.25 | [-1.08, +0.57] |
| drop_text_0.3/repair_both/affected | 5 | 58.15 | +0.14 | [-0.81, +1.08] |
| drop_text_0.3/repair_reconstruct | 5 | 67.96 | -0.29 | [-0.84, +0.26] |
| drop_text_0.3/repair_reconstruct/affected | 5 | 58.18 | +0.16 | [-0.78, +1.11] |
| drop_text_0.5/baseline | 5 | 65.74 | +0.00 | [+0.00, +0.00] |
| drop_text_0.5/baseline/affected | 5 | 59.62 | +0.00 | [+0.00, +0.00] |
| drop_text_0.5/fixed | 5 | 70.34 | +4.60 | [+4.05, +5.15] |
| drop_text_0.5/fixed/affected | 5 | 66.58 | +6.96 | [+5.82, +8.11] |
| drop_text_0.5/fixed_plus_clean | 5 | 69.70 | +3.96 | [+3.59, +4.33] |
| drop_text_0.5/fixed_plus_clean/affected | 5 | 65.52 | +5.90 | [+5.10, +6.70] |
| drop_text_0.5/repair_both | 5 | 65.64 | -0.10 | [-1.06, +0.86] |
| drop_text_0.5/repair_both/affected | 5 | 59.70 | +0.08 | [-1.84, +2.00] |
| drop_text_0.5/repair_reconstruct | 5 | 65.42 | -0.32 | [-1.02, +0.38] |
| drop_text_0.5/repair_reconstruct/affected | 5 | 59.38 | -0.24 | [-1.82, +1.35] |
| same_class_image_0.1/baseline | 5 | 72.18 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.1/baseline/affected | 5 | 77.17 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.1/fixed | 5 | 76.17 | +3.99 | [+3.60, +4.38] |
| same_class_image_0.1/fixed/affected | 5 | 91.61 | +14.44 | [+14.25, +14.62] |
| same_class_image_0.1/fixed_plus_clean | 5 | 75.58 | +3.40 | [+2.94, +3.86] |
| same_class_image_0.1/fixed_plus_clean/affected | 5 | 87.72 | +10.54 | [+9.25, +11.84] |
| same_class_image_0.1/repair_both | 5 | 71.78 | -0.40 | [-1.20, +0.39] |
| same_class_image_0.1/repair_both/affected | 5 | 76.36 | -0.81 | [-3.11, +1.49] |
| same_class_image_0.1/repair_reconstruct | 5 | 71.65 | -0.54 | [-1.20, +0.12] |
| same_class_image_0.1/repair_reconstruct/affected | 5 | 76.68 | -0.49 | [-2.27, +1.29] |
| same_class_image_0.3/baseline | 5 | 73.75 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.3/baseline/affected | 5 | 79.63 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.3/fixed | 5 | 79.15 | +5.40 | [+4.90, +5.90] |
| same_class_image_0.3/fixed/affected | 5 | 91.73 | +12.10 | [+11.69, +12.51] |
| same_class_image_0.3/fixed_plus_clean | 5 | 77.72 | +3.97 | [+3.55, +4.40] |
| same_class_image_0.3/fixed_plus_clean/affected | 5 | 87.32 | +7.69 | [+6.62, +8.76] |
| same_class_image_0.3/repair_both | 5 | 73.48 | -0.27 | [-0.90, +0.36] |
| same_class_image_0.3/repair_both/affected | 5 | 78.73 | -0.89 | [-2.29, +0.50] |
| same_class_image_0.3/repair_reconstruct | 5 | 73.29 | -0.46 | [-0.97, +0.06] |
| same_class_image_0.3/repair_reconstruct/affected | 5 | 78.82 | -0.80 | [-2.02, +0.42] |
| same_class_image_0.5/baseline | 5 | 74.97 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.5/baseline/affected | 5 | 77.94 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.5/fixed | 5 | 82.25 | +7.28 | [+6.74, +7.82] |
| same_class_image_0.5/fixed/affected | 5 | 90.51 | +12.57 | [+12.08, +13.05] |
| same_class_image_0.5/fixed_plus_clean | 5 | 79.93 | +4.96 | [+4.61, +5.31] |
| same_class_image_0.5/fixed_plus_clean/affected | 5 | 86.30 | +8.36 | [+7.43, +9.30] |
| same_class_image_0.5/repair_both | 5 | 74.98 | +0.01 | [-0.29, +0.31] |
| same_class_image_0.5/repair_both/affected | 5 | 77.99 | +0.05 | [-0.62, +0.71] |
| same_class_image_0.5/repair_reconstruct | 5 | 74.83 | -0.14 | [-0.63, +0.36] |
| same_class_image_0.5/repair_reconstruct/affected | 5 | 77.80 | -0.14 | [-1.15, +0.86] |
| same_class_text_0.1/baseline | 5 | 72.23 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.1/baseline/affected | 5 | 72.47 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.1/fixed | 5 | 75.72 | +3.49 | [+2.91, +4.08] |
| same_class_text_0.1/fixed/affected | 5 | 87.90 | +15.43 | [+13.36, +17.50] |
| same_class_text_0.1/fixed_plus_clean | 5 | 75.27 | +3.04 | [+2.26, +3.83] |
| same_class_text_0.1/fixed_plus_clean/affected | 5 | 84.96 | +12.49 | [+11.26, +13.71] |
| same_class_text_0.1/repair_both | 5 | 71.73 | -0.50 | [-1.28, +0.27] |
| same_class_text_0.1/repair_both/affected | 5 | 72.41 | -0.06 | [-1.67, +1.55] |
| same_class_text_0.1/repair_reconstruct | 5 | 71.64 | -0.59 | [-1.12, -0.05] |
| same_class_text_0.1/repair_reconstruct/affected | 5 | 72.08 | -0.39 | [-1.63, +0.85] |
| same_class_text_0.3/baseline | 5 | 73.65 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.3/baseline/affected | 5 | 76.22 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.3/fixed | 5 | 79.11 | +5.46 | [+4.93, +5.99] |
| same_class_text_0.3/fixed/affected | 5 | 88.87 | +12.65 | [+12.04, +13.26] |
| same_class_text_0.3/fixed_plus_clean | 5 | 78.19 | +4.54 | [+4.01, +5.07] |
| same_class_text_0.3/fixed_plus_clean/affected | 5 | 86.78 | +10.56 | [+10.07, +11.04] |
| same_class_text_0.3/repair_both | 5 | 73.39 | -0.26 | [-0.87, +0.35] |
| same_class_text_0.3/repair_both/affected | 5 | 75.82 | -0.40 | [-0.96, +0.15] |
| same_class_text_0.3/repair_reconstruct | 5 | 73.37 | -0.28 | [-0.53, -0.02] |
| same_class_text_0.3/repair_reconstruct/affected | 5 | 75.87 | -0.35 | [-0.85, +0.15] |
| same_class_text_0.5/baseline | 5 | 75.33 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.5/baseline/affected | 5 | 77.95 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.5/fixed | 5 | 81.62 | +6.29 | [+5.85, +6.74] |
| same_class_text_0.5/fixed/affected | 5 | 87.77 | +9.82 | [+9.30, +10.34] |
| same_class_text_0.5/fixed_plus_clean | 5 | 80.16 | +4.83 | [+4.29, +5.37] |
| same_class_text_0.5/fixed_plus_clean/affected | 5 | 85.34 | +7.39 | [+6.67, +8.10] |
| same_class_text_0.5/repair_both | 5 | 75.08 | -0.25 | [-0.63, +0.14] |
| same_class_text_0.5/repair_both/affected | 5 | 77.37 | -0.58 | [-0.97, -0.20] |
| same_class_text_0.5/repair_reconstruct | 5 | 75.09 | -0.24 | [-0.67, +0.19] |
| same_class_text_0.5/repair_reconstruct/affected | 5 | 77.43 | -0.52 | [-1.05, +0.00] |

### C07. Clean contribution at fixed retrieval

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 71.67 | +0.00 | [+0.00, +0.00] |
| clean_increment | 5 | 74.05 | +0.00 | [-0.32, +0.33] |
| local_tuned_blend | 5 | 74.05 | +2.38 | [+1.84, +2.92] |
| no_clean | 5 | 74.05 | +2.38 | [+1.82, +2.93] |
| tuned_fixed | 5 | 74.35 | +2.68 | [+2.31, +3.06] |
| tuned_rival | 5 | 71.22 | -0.45 | [-0.74, -0.17] |

### C08. Matched memory controls

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| different_class_text_0.3/repair_both | 5 | 47.67 | +0.24 | [-0.39, +0.87] |
| different_class_text_0.3/repair_memory | 5 | 47.67 | +0.23 | [-0.42, +0.88] |
| different_class_text_0.3/repair_random | 5 | 47.66 | +0.22 | [-0.45, +0.88] |
| repair_both | 5 | 71.36 | -0.31 | [-1.01, +0.38] |
| repair_memory | 5 | 71.43 | -0.24 | [-0.83, +0.35] |
| repair_random | 5 | 71.27 | -0.40 | [-1.17, +0.38] |

### C09. Reconstruction and task agreement

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| drop_image_0.3/matched_mse_both_vs_reconstruct | 5 | 63.29 | -0.40 | [-1.04, +0.25] |
| drop_image_0.3/repair_both | 5 | 64.94 | -0.85 | [-1.83, +0.14] |
| drop_image_0.3/repair_reconstruct | 5 | 65.24 | -0.55 | [-1.57, +0.47] |
| drop_image_0.3/repair_task | 5 | 64.61 | -1.18 | [-3.10, +0.75] |
| drop_text_0.3/matched_mse_both_vs_reconstruct | 5 | 56.48 | -0.16 | [-0.86, +0.54] |
| drop_text_0.3/repair_both | 5 | 58.15 | +0.14 | [-0.81, +1.08] |
| drop_text_0.3/repair_reconstruct | 5 | 58.18 | +0.16 | [-0.78, +1.11] |
| drop_text_0.3/repair_task | 5 | 57.67 | -0.35 | [-1.06, +0.37] |

### C10. Frozen split confirmation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 72.27 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/original_clean | 5 | 51.35 | +0.87 | [+0.35, +1.38] |
| different_class_text_0.3/repair_messages | 5 | 47.08 | -3.41 | [-5.39, -1.42] |
| reference/original_clean | 5 | 72.50 | +0.23 | [-0.15, +0.62] |
| selected/repair_messages | 5 | 71.31 | -0.96 | [-2.29, +0.38] |
| selected_vs_reference | 5 | 71.31 | -1.19 | [-2.81, +0.43] |

### L01. Version comparison

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 71.67 | +0.00 | [+0.00, +0.00] |
| local_interaction | 5 | 72.64 | +0.97 | [-0.32, +2.27] |
| local_residual | 5 | 70.98 | -0.69 | [-1.52, +0.13] |
| original_local | 5 | 72.55 | +0.88 | [+0.24, +1.53] |

### L02. Unimodal and interaction controls

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| concat | 5 | 72.46 | +0.79 | [+0.14, +1.44] |
| image | 5 | 71.67 | -0.00 | [-0.67, +0.67] |
| interaction | 5 | 72.68 | +1.01 | [-0.00, +2.03] |
| interaction_vs_validation_text | 5 | 72.68 | -0.06 | [-0.82, +0.69] |
| text | 5 | 72.74 | +1.08 | [+0.65, +1.51] |

### L03. Auxiliary loss by modality dropout

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| auxFalse_dropFalse | 5 | 71.34 | -0.33 | [-1.33, +0.66] |
| auxFalse_dropTrue | 5 | 71.26 | -0.41 | [-1.41, +0.59] |
| auxTrue_dropFalse | 5 | 72.10 | +0.43 | [-0.37, +1.24] |
| auxTrue_dropTrue | 5 | 72.61 | +0.94 | [+0.21, +1.67] |

### L04. Paired interaction intervention

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| different_class_image_0.3/original_pair | 5 | 70.70 | +0.24 | [-1.57, +2.06] |
| different_class_image_0.3/swapped_interaction_only | 5 | 70.66 | +0.21 | [-1.41, +1.83] |
| different_class_text_0.3/original_pair | 5 | 71.86 | +2.26 | [-1.58, +6.11] |
| different_class_text_0.3/swapped_interaction_only | 5 | 71.75 | +2.16 | [-0.56, +4.88] |
| same_class_image_0.3/original_pair | 5 | 70.70 | +0.24 | [-1.57, +2.06] |
| same_class_image_0.3/swapped_interaction_only | 5 | 71.03 | +0.58 | [-1.19, +2.35] |
| same_class_text_0.3/original_pair | 5 | 71.86 | +2.26 | [-1.58, +6.11] |
| same_class_text_0.3/swapped_interaction_only | 5 | 71.50 | +1.90 | [-1.48, +5.28] |

### L05. Equal-coverage Local gates

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| constant | 5 | 72.68 | +1.01 | [-0.00, +2.03] |
| graph_0.1 | 5 | 71.62 | -0.05 | [-0.39, +0.30] |
| graph_0.25 | 5 | 71.61 | -0.06 | [-0.56, +0.44] |
| graph_0.5 | 5 | 71.87 | +0.20 | [-0.63, +1.03] |
| graph_0.75 | 5 | 72.55 | +0.88 | [-0.04, +1.81] |
| random_0.1 | 5 | 71.70 | +0.03 | [-0.13, +0.19] |
| random_0.25 | 5 | 71.53 | -0.13 | [-0.44, +0.17] |
| random_0.5 | 5 | 71.94 | +0.27 | [-0.24, +0.77] |
| random_0.75 | 5 | 72.46 | +0.79 | [-0.10, +1.68] |
| uncertainty_0.1 | 5 | 72.76 | +1.09 | [+0.61, +1.57] |
| uncertainty_0.25 | 5 | 72.68 | +1.01 | [-0.00, +2.03] |
| uncertainty_0.5 | 5 | 72.68 | +1.01 | [-0.00, +2.03] |
| uncertainty_0.75 | 5 | 72.68 | +1.01 | [-0.00, +2.03] |

### L06. Degree and disagreement subgroups

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| agree/concat | 5 | 76.87 | +0.70 | [-0.16, +1.55] |
| agree/image | 5 | 76.74 | +0.57 | [+0.37, +0.77] |
| agree/interaction | 5 | 77.32 | +1.14 | [+0.78, +1.50] |
| agree/text | 5 | 77.08 | +0.90 | [+0.47, +1.33] |
| disagree/concat | 5 | 64.08 | +0.47 | [-0.46, +1.40] |
| disagree/image | 5 | 63.15 | -0.45 | [-1.64, +0.74] |
| disagree/interaction | 5 | 64.44 | +0.83 | [-0.79, +2.45] |
| disagree/text | 5 | 64.91 | +1.30 | [+1.01, +1.59] |
| high_agreement/concat | 5 | 71.60 | +0.69 | [+0.19, +1.20] |
| high_agreement/image | 5 | 70.82 | -0.09 | [-0.79, +0.62] |
| high_agreement/interaction | 5 | 72.04 | +1.14 | [+0.60, +1.68] |
| high_agreement/text | 5 | 72.42 | +1.52 | [+1.02, +2.02] |
| high_degree/concat | 5 | 70.15 | +0.91 | [-1.81, +3.62] |
| high_degree/image | 5 | 70.11 | +0.86 | [-0.50, +2.22] |
| high_degree/interaction | 5 | 70.65 | +1.40 | [-1.33, +4.13] |
| high_degree/text | 5 | 68.97 | -0.28 | [-1.42, +0.86] |
| low_agreement/concat | 5 | 68.73 | +1.07 | [-1.26, +3.41] |
| low_agreement/image | 5 | 68.43 | +0.77 | [-0.34, +1.88] |
| low_agreement/interaction | 5 | 68.86 | +1.20 | [-1.26, +3.66] |
| low_agreement/text | 5 | 67.69 | +0.03 | [-0.80, +0.87] |
| low_degree/concat | 5 | 70.25 | +0.95 | [+0.57, +1.33] |
| low_degree/image | 5 | 69.25 | -0.05 | [-0.69, +0.59] |
| low_degree/interaction | 5 | 70.45 | +1.15 | [+0.40, +1.91] |
| low_degree/text | 5 | 70.86 | +1.57 | [+1.19, +1.94] |

### L07. Residual cap

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| cap_0.4 | 5 | 72.34 | +0.67 | [+0.20, +1.15] |
| cap_1.0 | 5 | 72.61 | +0.94 | [+0.21, +1.67] |
| cap_2.0 | 5 | 72.07 | +0.40 | [-0.12, +0.92] |

### L08. Independent versus joint ranking

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| independent_matched | 5 | 73.80 | +2.13 | [+1.84, +2.42] |
| joint_fixed | 5 | 72.51 | +0.84 | [+0.23, +1.44] |
| joint_rank | 5 | 73.21 | +1.54 | [+0.89, +2.20] |
| local_only_matched | 5 | 72.74 | +1.08 | [+0.69, +1.46] |

### L09. Missing-modality training

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/no_dropout | 5 | 72.10 | +0.43 | [-0.37, +1.24] |
| clean/original | 5 | 72.55 | +0.88 | [+0.24, +1.53] |
| clean/with_dropout | 5 | 72.61 | +0.94 | [+0.21, +1.67] |
| drop_image_0.1/no_dropout | 5 | 72.03 | +0.66 | [-0.24, +1.56] |
| drop_image_0.1/no_dropout/affected | 5 | 70.74 | +1.25 | [-0.30, +2.80] |
| drop_image_0.1/original | 5 | 72.23 | +0.86 | [+0.16, +1.57] |
| drop_image_0.1/original/affected | 5 | 69.14 | -0.35 | [-3.19, +2.49] |
| drop_image_0.1/with_dropout | 5 | 72.62 | +1.25 | [+0.48, +2.02] |
| drop_image_0.1/with_dropout/affected | 5 | 71.37 | +1.88 | [+0.92, +2.85] |
| drop_image_0.3/no_dropout | 5 | 71.09 | +1.03 | [-0.02, +2.08] |
| drop_image_0.3/no_dropout/affected | 5 | 66.97 | +1.18 | [+0.18, +2.19] |
| drop_image_0.3/original | 5 | 71.18 | +1.13 | [+0.27, +1.99] |
| drop_image_0.3/original/affected | 5 | 65.61 | -0.18 | [-2.13, +1.77] |
| drop_image_0.3/with_dropout | 5 | 71.57 | +1.52 | [+0.49, +2.54] |
| drop_image_0.3/with_dropout/affected | 5 | 67.52 | +1.73 | [+0.94, +2.53] |
| drop_image_0.5/no_dropout | 5 | 69.90 | +0.93 | [+0.34, +1.51] |
| drop_image_0.5/no_dropout/affected | 5 | 65.60 | +1.25 | [+0.57, +1.93] |
| drop_image_0.5/original | 5 | 69.38 | +0.41 | [-0.41, +1.22] |
| drop_image_0.5/original/affected | 5 | 63.69 | -0.66 | [-1.75, +0.44] |
| drop_image_0.5/with_dropout | 5 | 70.53 | +1.55 | [+1.05, +2.05] |
| drop_image_0.5/with_dropout/affected | 5 | 65.79 | +1.44 | [+0.93, +1.95] |
| drop_text_0.1/no_dropout | 5 | 70.75 | +0.19 | [-0.49, +0.88] |
| drop_text_0.1/no_dropout/affected | 5 | 56.34 | -0.56 | [-1.17, +0.05] |
| drop_text_0.1/original | 5 | 70.96 | +0.41 | [-0.37, +1.19] |
| drop_text_0.1/original/affected | 5 | 56.63 | -0.28 | [-5.36, +4.81] |
| drop_text_0.1/with_dropout | 5 | 71.26 | +0.70 | [+0.24, +1.17] |
| drop_text_0.1/with_dropout/affected | 5 | 57.18 | +0.28 | [-1.28, +1.83] |
| drop_text_0.3/no_dropout | 5 | 68.59 | +0.34 | [-0.17, +0.84] |
| drop_text_0.3/no_dropout/affected | 5 | 58.05 | +0.04 | [-0.88, +0.95] |
| drop_text_0.3/original | 5 | 68.40 | +0.14 | [-0.56, +0.85] |
| drop_text_0.3/original/affected | 5 | 57.99 | -0.02 | [-2.42, +2.37] |
| drop_text_0.3/with_dropout | 5 | 68.85 | +0.60 | [-0.08, +1.28] |
| drop_text_0.3/with_dropout/affected | 5 | 58.81 | +0.79 | [-0.17, +1.75] |
| drop_text_0.5/no_dropout | 5 | 66.50 | +0.76 | [-0.17, +1.68] |
| drop_text_0.5/no_dropout/affected | 5 | 59.59 | -0.03 | [-1.45, +1.38] |
| drop_text_0.5/original | 5 | 66.18 | +0.44 | [-0.43, +1.31] |
| drop_text_0.5/original/affected | 5 | 60.09 | +0.47 | [-0.64, +1.58] |
| drop_text_0.5/with_dropout | 5 | 66.45 | +0.71 | [-0.08, +1.50] |
| drop_text_0.5/with_dropout/affected | 5 | 59.55 | -0.07 | [-1.22, +1.09] |

### L10. Frozen split confirmation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 72.27 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/local_interaction | 5 | 63.28 | +1.97 | [-0.25, +4.18] |
| drop_text_0.3/original_local | 5 | 59.37 | -1.93 | [-3.66, -0.21] |
| reference/original_local | 5 | 72.42 | +0.15 | [-0.44, +0.75] |
| selected/local_interaction | 5 | 73.60 | +1.33 | [+0.55, +2.12] |
| selected_vs_reference | 5 | 73.60 | +1.18 | [+0.02, +2.34] |

### R01. Version comparison

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| adaptive | 5 | 73.70 | +2.03 | [+1.54, +2.53] |
| baseline | 5 | 71.67 | +0.00 | [+0.00, +0.00] |
| fixed | 5 | 74.35 | +2.68 | [+2.31, +3.06] |
| legacy | 5 | 74.35 | +2.68 | [+2.31, +3.06] |
| residual | 5 | 72.87 | +1.20 | [+0.75, +1.66] |
| rival | 5 | 71.22 | -0.45 | [-0.74, -0.17] |

### R02. Class prior

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| prior_0.0 | 5 | 74.35 | +2.68 | [+2.33, +3.03] |
| prior_0.25 | 5 | 74.35 | +2.68 | [+2.31, +3.06] |
| prior_0.5 | 5 | 74.26 | +2.59 | [+2.11, +3.08] |

### R03. Balanced rival control

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| balanced_from_rivals | 5 | 40.36 | -1.82 | [-4.65, +1.02] |
| global_from_rivals | 5 | 40.36 | -1.82 | [-4.65, +1.02] |
| rival_native | 5 | 71.22 | -0.45 | [-0.74, -0.17] |
| top_rivals | 5 | 71.22 | -0.45 | [-0.74, -0.17] |

### R04. Adaptive k and abstention

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| adaptive_k | 5 | 74.47 | +2.80 | [+2.40, +3.20] |
| adaptive_k_abstain | 5 | 73.45 | +1.78 | [+1.26, +2.31] |
| adaptive_k_abstain_hub | 5 | 73.70 | +2.03 | [+1.54, +2.53] |
| fixed_k | 5 | 74.35 | +2.68 | [+2.31, +3.06] |

### R05. Equal-coverage gates

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline_uncertainty_0.1 | 5 | 73.72 | +2.05 | [+1.78, +2.33] |
| baseline_uncertainty_0.25 | 5 | 74.19 | +2.52 | [+2.15, +2.90] |
| baseline_uncertainty_0.5 | 5 | 74.35 | +2.68 | [+2.31, +3.06] |
| baseline_uncertainty_0.75 | 5 | 74.35 | +2.68 | [+2.31, +3.06] |
| neighbor_quality_0.1 | 5 | 72.52 | +0.86 | [+0.78, +0.94] |
| neighbor_quality_0.25 | 5 | 73.29 | +1.62 | [+1.48, +1.75] |
| neighbor_quality_0.5 | 5 | 73.58 | +1.91 | [+1.73, +2.10] |
| neighbor_quality_0.75 | 5 | 73.84 | +2.17 | [+1.80, +2.54] |
| random_0.1 | 5 | 71.80 | +0.13 | [-0.01, +0.28] |
| random_0.25 | 5 | 72.12 | +0.46 | [+0.26, +0.65] |
| random_0.5 | 5 | 72.51 | +0.84 | [+0.62, +1.05] |
| random_0.75 | 5 | 73.69 | +2.02 | [+1.58, +2.47] |
| ungated | 5 | 74.35 | +2.68 | [+2.31, +3.06] |

### R06. OOF residual permutation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| label | 5 | 74.35 | +2.68 | [+2.31, +3.06] |
| residual | 5 | 72.87 | +1.20 | [+0.75, +1.66] |
| within_class_permuted | 5 | 73.17 | +1.50 | [+1.35, +1.65] |

### R07. Near, far and global bank

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| far | 5 | 71.79 | -0.08 | [-0.42, +0.27] |
| far_low_degree | 5 | 70.02 | +0.58 | [+0.08, +1.08] |
| global_matched | 5 | 74.58 | +2.71 | [+2.42, +3.00] |
| global_matched_low_degree | 5 | 72.37 | +2.93 | [+2.63, +3.22] |
| near | 5 | 74.03 | +2.17 | [+1.76, +2.58] |
| near_low_degree | 5 | 73.08 | +3.64 | [+3.21, +4.08] |

### R08. Modality fusion

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/by_quality | 5 | 74.31 | +2.64 | [+2.31, +2.97] |
| clean/fixed | 5 | 74.35 | +2.68 | [+2.31, +3.06] |
| clean/image | 5 | 73.76 | +2.09 | [+1.82, +2.36] |
| clean/text | 5 | 73.88 | +2.22 | [+1.72, +2.72] |
| different_class_image_0.3/by_quality | 5 | 63.13 | -1.79 | [-2.00, -1.59] |
| different_class_image_0.3/fixed | 5 | 64.40 | -0.52 | [-0.87, -0.18] |
| different_class_image_0.3/image | 5 | 52.05 | -12.87 | [-13.16, -12.57] |
| different_class_image_0.3/text | 5 | 69.45 | +4.53 | [+4.11, +4.95] |
| different_class_text_0.3/by_quality | 5 | 63.12 | -1.60 | [-2.07, -1.13] |
| different_class_text_0.3/fixed | 5 | 64.58 | -0.14 | [-0.49, +0.22] |
| different_class_text_0.3/image | 5 | 69.78 | +5.06 | [+4.98, +5.13] |
| different_class_text_0.3/text | 5 | 55.20 | -9.52 | [-9.97, -9.07] |

### R09. Projection width

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| 128/baseline | 5 | 70.31 | +0.00 | [+0.00, +0.00] |
| 128/fixed | 5 | 73.09 | +2.78 | [+2.26, +3.29] |
| 128/local_tuned_blend | 5 | 72.73 | +2.42 | [+1.69, +3.15] |
| 128/rival | 5 | 70.56 | +0.24 | [-0.40, +0.89] |
| 256/baseline | 5 | 71.67 | +0.00 | [+0.00, +0.00] |
| 256/fixed | 5 | 74.35 | +2.68 | [+2.31, +3.06] |
| 256/local_tuned_blend | 5 | 74.05 | +2.38 | [+1.84, +2.92] |
| 256/rival | 5 | 71.22 | -0.45 | [-0.74, -0.17] |
| 256_fixed_sample | 5 | 74.42 | +4.84 | [+4.48, +5.21] |
| 512/baseline | 5 | 73.47 | +0.00 | [+0.00, +0.00] |
| 512/fixed | 5 | 75.44 | +1.97 | [+1.69, +2.24] |
| 512/local_tuned_blend | 5 | 74.33 | +0.86 | [+0.62, +1.09] |
| 512/rival | 5 | 73.30 | -0.17 | [-0.46, +0.13] |
| projected_vs_raw_sample | 5 | 74.42 | -0.29 | [-1.15, +0.58] |
| raw_fixed_sample | 5 | 74.70 | +5.13 | [+4.12, +6.14] |

### R10. Frozen split and Movies transfer

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 72.27 | +0.00 | [+0.00, +0.00] |
| movies_frozen_rival | 5 | 72.54 | -1.57 | [-1.92, -1.21] |
| reference/fixed | 5 | 74.11 | +1.84 | [+1.20, +2.48] |
| selected/adaptive | 5 | 73.00 | +0.73 | [+0.42, +1.04] |
| selected_vs_reference | 5 | 73.00 | -1.11 | [-1.73, -0.49] |

## Movies / qwen / split-42

### C01. Identity and legacy cleaners

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| identity | 5 | 49.93 | +0.00 | [+0.00, +0.00] |
| legacy_cross | 5 | 50.01 | +0.08 | [-0.45, +0.61] |
| legacy_unimodal | 5 | 49.90 | -0.04 | [-0.19, +0.12] |

### C02. Repair training objectives

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| repair_both | 5 | 50.60 | +0.48 | [-0.02, +0.99] |
| repair_reconstruct | 5 | 50.58 | +0.47 | [-0.21, +1.15] |
| repair_task | 5 | 50.91 | +0.79 | [+0.43, +1.15] |

### C03. Shared versus matched half

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| matched_half_without_alignment | 5 | 50.69 | +0.57 | [+0.25, +0.90] |
| repair_both | 5 | 50.60 | +0.48 | [-0.02, +0.99] |
| repair_private | 5 | 50.57 | +0.46 | [-0.02, +0.95] |
| shared_source_without_alignment | 5 | 50.72 | +0.61 | [+0.28, +0.94] |

### C04. Node versus graph-message repair

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| repair_both | 5 | 50.60 | +0.48 | [-0.02, +0.99] |
| repair_both_high_agreement | 5 | 50.28 | +0.41 | [-0.07, +0.89] |
| repair_both_high_degree | 5 | 54.84 | +0.73 | [+0.23, +1.24] |
| repair_both_low_agreement | 5 | 48.99 | +0.64 | [-0.12, +1.41] |
| repair_both_low_degree | 5 | 43.38 | +0.44 | [-0.37, +1.25] |
| repair_messages | 5 | 50.66 | +0.55 | [+0.21, +0.90] |
| repair_messages_high_agreement | 5 | 50.31 | +0.44 | [-0.16, +1.04] |
| repair_messages_high_degree | 5 | 54.92 | +0.82 | [+0.58, +1.06] |
| repair_messages_low_agreement | 5 | 49.05 | +0.70 | [+0.18, +1.22] |
| repair_messages_low_degree | 5 | 43.42 | +0.48 | [-0.36, +1.32] |

### C05. Strength and selective repair

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/always | 5 | 50.60 | +0.48 | [-0.02, +0.99] |
| clean/validation_gate | 5 | 50.56 | +0.45 | [-0.13, +1.02] |
| clean/weak_constant | 5 | 50.34 | +0.23 | [-0.06, +0.52] |
| different_class_image_0.3/always | 5 | 44.71 | +0.67 | [-0.01, +1.36] |
| different_class_image_0.3/validation_gate | 5 | 44.64 | +0.61 | [-0.07, +1.28] |
| different_class_image_0.3/weak_constant | 5 | 44.18 | +0.15 | [-0.07, +0.38] |
| different_class_text_0.3/always | 5 | 47.75 | +0.16 | [-0.43, +0.75] |
| different_class_text_0.3/validation_gate | 5 | 47.72 | +0.14 | [-0.45, +0.73] |
| different_class_text_0.3/weak_constant | 5 | 47.75 | +0.17 | [-0.12, +0.45] |

### C06. Corruption factorial

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| coordinates_image_0.1/baseline | 5 | 49.94 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.1/baseline/affected | 5 | 50.39 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.1/fixed | 5 | 50.42 | +0.48 | [-0.30, +1.26] |
| coordinates_image_0.1/fixed/affected | 5 | 52.25 | +1.86 | [+1.31, +2.41] |
| coordinates_image_0.1/fixed_plus_clean | 5 | 50.85 | +0.91 | [+0.36, +1.47] |
| coordinates_image_0.1/fixed_plus_clean/affected | 5 | 51.29 | +0.90 | [-0.33, +2.13] |
| coordinates_image_0.1/repair_both | 5 | 50.45 | +0.51 | [+0.02, +1.01] |
| coordinates_image_0.1/repair_both/affected | 5 | 50.31 | -0.08 | [-0.93, +0.77] |
| coordinates_image_0.1/repair_reconstruct | 5 | 50.43 | +0.49 | [-0.13, +1.10] |
| coordinates_image_0.1/repair_reconstruct/affected | 5 | 50.37 | -0.02 | [-1.18, +1.13] |
| coordinates_image_0.3/baseline | 5 | 49.95 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.3/baseline/affected | 5 | 47.63 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.3/fixed | 5 | 50.15 | +0.20 | [-0.33, +0.72] |
| coordinates_image_0.3/fixed/affected | 5 | 50.87 | +3.24 | [+2.09, +4.39] |
| coordinates_image_0.3/fixed_plus_clean | 5 | 50.56 | +0.61 | [+0.23, +0.99] |
| coordinates_image_0.3/fixed_plus_clean/affected | 5 | 49.37 | +1.75 | [+1.22, +2.27] |
| coordinates_image_0.3/repair_both | 5 | 50.24 | +0.29 | [-0.43, +1.01] |
| coordinates_image_0.3/repair_both/affected | 5 | 47.60 | -0.02 | [-1.31, +1.27] |
| coordinates_image_0.3/repair_reconstruct | 5 | 50.37 | +0.42 | [+0.09, +0.76] |
| coordinates_image_0.3/repair_reconstruct/affected | 5 | 47.81 | +0.18 | [-0.35, +0.72] |
| coordinates_image_0.5/baseline | 5 | 49.46 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.5/baseline/affected | 5 | 48.79 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.5/fixed | 5 | 49.79 | +0.33 | [-0.15, +0.81] |
| coordinates_image_0.5/fixed/affected | 5 | 50.88 | +2.08 | [+1.46, +2.71] |
| coordinates_image_0.5/fixed_plus_clean | 5 | 49.99 | +0.53 | [+0.13, +0.94] |
| coordinates_image_0.5/fixed_plus_clean/affected | 5 | 50.21 | +1.42 | [+0.74, +2.09] |
| coordinates_image_0.5/repair_both | 5 | 49.87 | +0.41 | [-0.19, +1.01] |
| coordinates_image_0.5/repair_both/affected | 5 | 49.37 | +0.57 | [-0.22, +1.36] |
| coordinates_image_0.5/repair_reconstruct | 5 | 50.07 | +0.61 | [+0.31, +0.91] |
| coordinates_image_0.5/repair_reconstruct/affected | 5 | 49.58 | +0.79 | [+0.21, +1.37] |
| coordinates_text_0.1/baseline | 5 | 50.17 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.1/baseline/affected | 5 | 41.07 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.1/fixed | 5 | 50.57 | +0.41 | [-0.33, +1.14] |
| coordinates_text_0.1/fixed/affected | 5 | 45.70 | +4.63 | [+4.00, +5.25] |
| coordinates_text_0.1/fixed_plus_clean | 5 | 51.35 | +1.18 | [+0.65, +1.72] |
| coordinates_text_0.1/fixed_plus_clean/affected | 5 | 43.13 | +2.06 | [-0.50, +4.62] |
| coordinates_text_0.1/repair_both | 5 | 50.72 | +0.56 | [+0.16, +0.95] |
| coordinates_text_0.1/repair_both/affected | 5 | 42.39 | +1.31 | [+0.20, +2.42] |
| coordinates_text_0.1/repair_reconstruct | 5 | 50.68 | +0.52 | [-0.11, +1.15] |
| coordinates_text_0.1/repair_reconstruct/affected | 5 | 42.22 | +1.15 | [+0.03, +2.26] |
| coordinates_text_0.3/baseline | 5 | 49.94 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.3/baseline/affected | 5 | 45.50 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.3/fixed | 5 | 50.55 | +0.61 | [-0.13, +1.35] |
| coordinates_text_0.3/fixed/affected | 5 | 48.25 | +2.75 | [+2.36, +3.14] |
| coordinates_text_0.3/fixed_plus_clean | 5 | 50.95 | +1.01 | [+0.46, +1.56] |
| coordinates_text_0.3/fixed_plus_clean/affected | 5 | 46.74 | +1.24 | [+0.43, +2.05] |
| coordinates_text_0.3/repair_both | 5 | 50.11 | +0.17 | [-0.33, +0.67] |
| coordinates_text_0.3/repair_both/affected | 5 | 44.66 | -0.84 | [-1.94, +0.25] |
| coordinates_text_0.3/repair_reconstruct | 5 | 50.33 | +0.39 | [-0.34, +1.11] |
| coordinates_text_0.3/repair_reconstruct/affected | 5 | 45.21 | -0.29 | [-1.03, +0.44] |
| coordinates_text_0.5/baseline | 5 | 49.95 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.5/baseline/affected | 5 | 47.16 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.5/fixed | 5 | 50.54 | +0.59 | [+0.42, +0.76] |
| coordinates_text_0.5/fixed/affected | 5 | 48.78 | +1.62 | [+0.96, +2.29] |
| coordinates_text_0.5/fixed_plus_clean | 5 | 50.81 | +0.86 | [+0.49, +1.24] |
| coordinates_text_0.5/fixed_plus_clean/affected | 5 | 48.43 | +1.28 | [+0.54, +2.01] |
| coordinates_text_0.5/repair_both | 5 | 50.12 | +0.17 | [-0.43, +0.77] |
| coordinates_text_0.5/repair_both/affected | 5 | 47.28 | +0.12 | [-1.03, +1.27] |
| coordinates_text_0.5/repair_reconstruct | 5 | 50.39 | +0.45 | [-0.32, +1.21] |
| coordinates_text_0.5/repair_reconstruct/affected | 5 | 47.57 | +0.41 | [+0.16, +0.67] |
| different_class_image_0.1/baseline | 5 | 47.19 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.1/baseline/affected | 5 | 22.57 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.1/fixed | 5 | 46.52 | -0.67 | [-1.59, +0.25] |
| different_class_image_0.1/fixed/affected | 5 | 13.54 | -9.03 | [-11.07, -7.00] |
| different_class_image_0.1/fixed_plus_clean | 5 | 47.55 | +0.36 | [-0.44, +1.16] |
| different_class_image_0.1/fixed_plus_clean/affected | 5 | 18.02 | -4.55 | [-7.72, -1.39] |
| different_class_image_0.1/repair_both | 5 | 47.95 | +0.76 | [+0.29, +1.22] |
| different_class_image_0.1/repair_both/affected | 5 | 24.46 | +1.89 | [-0.18, +3.96] |
| different_class_image_0.1/repair_reconstruct | 5 | 48.00 | +0.81 | [+0.06, +1.56] |
| different_class_image_0.1/repair_reconstruct/affected | 5 | 24.58 | +2.01 | [-0.56, +4.58] |
| different_class_image_0.3/baseline | 5 | 44.03 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.3/baseline/affected | 5 | 28.27 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.3/fixed | 5 | 40.22 | -3.81 | [-4.55, -3.07] |
| different_class_image_0.3/fixed/affected | 5 | 18.66 | -9.62 | [-10.61, -8.62] |
| different_class_image_0.3/fixed_plus_clean | 5 | 42.49 | -1.54 | [-1.87, -1.22] |
| different_class_image_0.3/fixed_plus_clean/affected | 5 | 23.06 | -5.22 | [-5.79, -4.65] |
| different_class_image_0.3/repair_both | 5 | 44.71 | +0.67 | [-0.01, +1.36] |
| different_class_image_0.3/repair_both/affected | 5 | 28.91 | +0.64 | [-0.28, +1.56] |
| different_class_image_0.3/repair_reconstruct | 5 | 44.59 | +0.56 | [-0.11, +1.22] |
| different_class_image_0.3/repair_reconstruct/affected | 5 | 28.44 | +0.17 | [-1.25, +1.59] |
| different_class_image_0.5/baseline | 5 | 40.88 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.5/baseline/affected | 5 | 31.47 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.5/fixed | 5 | 34.60 | -6.29 | [-6.74, -5.84] |
| different_class_image_0.5/fixed/affected | 5 | 20.66 | -10.81 | [-11.45, -10.17] |
| different_class_image_0.5/fixed_plus_clean | 5 | 37.49 | -3.40 | [-3.93, -2.86] |
| different_class_image_0.5/fixed_plus_clean/affected | 5 | 25.26 | -6.21 | [-7.15, -5.27] |
| different_class_image_0.5/repair_both | 5 | 41.36 | +0.48 | [+0.29, +0.66] |
| different_class_image_0.5/repair_both/affected | 5 | 32.37 | +0.89 | [+0.27, +1.51] |
| different_class_image_0.5/repair_reconstruct | 5 | 41.07 | +0.19 | [-0.22, +0.59] |
| different_class_image_0.5/repair_reconstruct/affected | 5 | 31.94 | +0.47 | [-0.28, +1.22] |
| different_class_text_0.1/baseline | 5 | 49.44 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.1/baseline/affected | 5 | 33.20 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.1/fixed | 5 | 47.93 | -1.50 | [-2.59, -0.41] |
| different_class_text_0.1/fixed/affected | 5 | 22.46 | -10.74 | [-12.96, -8.52] |
| different_class_text_0.1/fixed_plus_clean | 5 | 49.70 | +0.26 | [-0.44, +0.96] |
| different_class_text_0.1/fixed_plus_clean/affected | 5 | 28.98 | -4.22 | [-6.02, -2.41] |
| different_class_text_0.1/repair_both | 5 | 49.74 | +0.30 | [-0.03, +0.63] |
| different_class_text_0.1/repair_both/affected | 5 | 32.92 | -0.28 | [-1.18, +0.61] |
| different_class_text_0.1/repair_reconstruct | 5 | 49.68 | +0.24 | [-0.21, +0.70] |
| different_class_text_0.1/repair_reconstruct/affected | 5 | 32.92 | -0.28 | [-0.86, +0.30] |
| different_class_text_0.3/baseline | 5 | 47.59 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/baseline/affected | 5 | 36.20 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/fixed | 5 | 43.66 | -3.92 | [-5.08, -2.77] |
| different_class_text_0.3/fixed/affected | 5 | 23.77 | -12.43 | [-14.06, -10.79] |
| different_class_text_0.3/fixed_plus_clean | 5 | 46.39 | -1.20 | [-1.90, -0.50] |
| different_class_text_0.3/fixed_plus_clean/affected | 5 | 30.46 | -5.74 | [-6.93, -4.54] |
| different_class_text_0.3/repair_both | 5 | 47.75 | +0.16 | [-0.43, +0.75] |
| different_class_text_0.3/repair_both/affected | 5 | 35.72 | -0.48 | [-1.30, +0.34] |
| different_class_text_0.3/repair_reconstruct | 5 | 47.69 | +0.10 | [-0.79, +1.00] |
| different_class_text_0.3/repair_reconstruct/affected | 5 | 35.79 | -0.41 | [-1.37, +0.56] |
| different_class_text_0.5/baseline | 5 | 45.12 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.5/baseline/affected | 5 | 36.33 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.5/fixed | 5 | 38.15 | -6.97 | [-7.50, -6.44] |
| different_class_text_0.5/fixed/affected | 5 | 23.17 | -13.16 | [-13.73, -12.59] |
| different_class_text_0.5/fixed_plus_clean | 5 | 41.66 | -3.46 | [-3.83, -3.10] |
| different_class_text_0.5/fixed_plus_clean/affected | 5 | 29.56 | -6.77 | [-7.24, -6.31] |
| different_class_text_0.5/repair_both | 5 | 45.36 | +0.24 | [-0.18, +0.66] |
| different_class_text_0.5/repair_both/affected | 5 | 36.95 | +0.62 | [+0.48, +0.76] |
| different_class_text_0.5/repair_reconstruct | 5 | 45.35 | +0.23 | [-0.41, +0.87] |
| different_class_text_0.5/repair_reconstruct/affected | 5 | 37.11 | +0.78 | [+0.43, +1.13] |
| drop_image_0.1/baseline | 5 | 49.09 | +0.00 | [+0.00, +0.00] |
| drop_image_0.1/baseline/affected | 5 | 44.38 | +0.00 | [+0.00, +0.00] |
| drop_image_0.1/fixed | 5 | 49.61 | +0.52 | [-0.19, +1.23] |
| drop_image_0.1/fixed/affected | 5 | 43.76 | -0.62 | [-2.49, +1.25] |
| drop_image_0.1/fixed_plus_clean | 5 | 50.20 | +1.11 | [+0.46, +1.75] |
| drop_image_0.1/fixed_plus_clean/affected | 5 | 46.64 | +2.26 | [+0.96, +3.55] |
| drop_image_0.1/repair_both | 5 | 49.64 | +0.55 | [+0.00, +1.11] |
| drop_image_0.1/repair_both/affected | 5 | 44.00 | -0.38 | [-1.53, +0.77] |
| drop_image_0.1/repair_reconstruct | 5 | 49.56 | +0.47 | [-0.40, +1.33] |
| drop_image_0.1/repair_reconstruct/affected | 5 | 44.43 | +0.04 | [-0.97, +1.06] |
| drop_image_0.3/baseline | 5 | 47.87 | +0.00 | [+0.00, +0.00] |
| drop_image_0.3/baseline/affected | 5 | 40.56 | +0.00 | [+0.00, +0.00] |
| drop_image_0.3/fixed | 5 | 48.41 | +0.53 | [+0.26, +0.81] |
| drop_image_0.3/fixed/affected | 5 | 45.18 | +4.61 | [+3.64, +5.59] |
| drop_image_0.3/fixed_plus_clean | 5 | 48.69 | +0.81 | [+0.21, +1.41] |
| drop_image_0.3/fixed_plus_clean/affected | 5 | 43.83 | +3.26 | [+2.28, +4.25] |
| drop_image_0.3/repair_both | 5 | 48.38 | +0.50 | [-0.07, +1.08] |
| drop_image_0.3/repair_both/affected | 5 | 41.02 | +0.45 | [-0.90, +1.81] |
| drop_image_0.3/repair_reconstruct | 5 | 48.43 | +0.55 | [-0.22, +1.32] |
| drop_image_0.3/repair_reconstruct/affected | 5 | 41.16 | +0.59 | [-0.72, +1.90] |
| drop_image_0.5/baseline | 5 | 45.51 | +0.00 | [+0.00, +0.00] |
| drop_image_0.5/baseline/affected | 5 | 40.65 | +0.00 | [+0.00, +0.00] |
| drop_image_0.5/fixed | 5 | 47.37 | +1.85 | [+1.29, +2.42] |
| drop_image_0.5/fixed/affected | 5 | 45.89 | +5.24 | [+4.73, +5.75] |
| drop_image_0.5/fixed_plus_clean | 5 | 47.26 | +1.75 | [+1.15, +2.34] |
| drop_image_0.5/fixed_plus_clean/affected | 5 | 44.97 | +4.32 | [+3.76, +4.88] |
| drop_image_0.5/repair_both | 5 | 45.95 | +0.43 | [-0.21, +1.08] |
| drop_image_0.5/repair_both/affected | 5 | 41.27 | +0.62 | [+0.01, +1.23] |
| drop_image_0.5/repair_reconstruct | 5 | 46.19 | +0.68 | [-0.41, +1.76] |
| drop_image_0.5/repair_reconstruct/affected | 5 | 41.76 | +1.11 | [+0.09, +2.13] |
| drop_text_0.1/baseline | 5 | 49.78 | +0.00 | [+0.00, +0.00] |
| drop_text_0.1/baseline/affected | 5 | 40.21 | +0.00 | [+0.00, +0.00] |
| drop_text_0.1/fixed | 5 | 49.88 | +0.10 | [-0.68, +0.88] |
| drop_text_0.1/fixed/affected | 5 | 44.31 | +4.09 | [+1.69, +6.49] |
| drop_text_0.1/fixed_plus_clean | 5 | 50.93 | +1.15 | [+0.79, +1.50] |
| drop_text_0.1/fixed_plus_clean/affected | 5 | 44.64 | +4.42 | [+2.64, +6.20] |
| drop_text_0.1/repair_both | 5 | 50.30 | +0.51 | [-0.07, +1.09] |
| drop_text_0.1/repair_both/affected | 5 | 39.93 | -0.29 | [-3.78, +3.20] |
| drop_text_0.1/repair_reconstruct | 5 | 50.26 | +0.48 | [-0.39, +1.35] |
| drop_text_0.1/repair_reconstruct/affected | 5 | 40.30 | +0.08 | [-3.02, +3.19] |
| drop_text_0.3/baseline | 5 | 48.24 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/baseline/affected | 5 | 42.36 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/fixed | 5 | 49.38 | +1.14 | [+0.57, +1.70] |
| drop_text_0.3/fixed/affected | 5 | 45.99 | +3.63 | [+2.54, +4.73] |
| drop_text_0.3/fixed_plus_clean | 5 | 49.88 | +1.64 | [+0.97, +2.30] |
| drop_text_0.3/fixed_plus_clean/affected | 5 | 45.04 | +2.68 | [+1.33, +4.04] |
| drop_text_0.3/repair_both | 5 | 48.92 | +0.68 | [+0.10, +1.26] |
| drop_text_0.3/repair_both/affected | 5 | 42.85 | +0.49 | [-1.00, +1.98] |
| drop_text_0.3/repair_reconstruct | 5 | 48.75 | +0.50 | [-0.68, +1.68] |
| drop_text_0.3/repair_reconstruct/affected | 5 | 42.73 | +0.38 | [-1.22, +1.98] |
| drop_text_0.5/baseline | 5 | 47.66 | +0.00 | [+0.00, +0.00] |
| drop_text_0.5/baseline/affected | 5 | 43.21 | +0.00 | [+0.00, +0.00] |
| drop_text_0.5/fixed | 5 | 48.51 | +0.85 | [+0.39, +1.31] |
| drop_text_0.5/fixed/affected | 5 | 44.75 | +1.54 | [+0.53, +2.54] |
| drop_text_0.5/fixed_plus_clean | 5 | 48.71 | +1.05 | [+0.46, +1.64] |
| drop_text_0.5/fixed_plus_clean/affected | 5 | 44.68 | +1.47 | [+0.65, +2.29] |
| drop_text_0.5/repair_both | 5 | 47.77 | +0.11 | [-0.21, +0.44] |
| drop_text_0.5/repair_both/affected | 5 | 43.23 | +0.01 | [-0.71, +0.74] |
| drop_text_0.5/repair_reconstruct | 5 | 47.80 | +0.15 | [-0.59, +0.89] |
| drop_text_0.5/repair_reconstruct/affected | 5 | 43.31 | +0.10 | [-0.54, +0.74] |
| same_class_image_0.1/baseline | 5 | 50.66 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.1/baseline/affected | 5 | 58.43 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.1/fixed | 5 | 53.29 | +2.63 | [+1.82, +3.43] |
| same_class_image_0.1/fixed/affected | 5 | 83.42 | +24.99 | [+22.59, +27.40] |
| same_class_image_0.1/fixed_plus_clean | 5 | 53.02 | +2.35 | [+1.97, +2.74] |
| same_class_image_0.1/fixed_plus_clean/affected | 5 | 75.12 | +16.69 | [+15.55, +17.83] |
| same_class_image_0.1/repair_both | 5 | 51.42 | +0.75 | [+0.30, +1.21] |
| same_class_image_0.1/repair_both/affected | 5 | 60.62 | +2.19 | [-0.70, +5.08] |
| same_class_image_0.1/repair_reconstruct | 5 | 51.34 | +0.68 | [+0.10, +1.26] |
| same_class_image_0.1/repair_reconstruct/affected | 5 | 60.28 | +1.85 | [+0.34, +3.35] |
| same_class_image_0.3/baseline | 5 | 52.85 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.3/baseline/affected | 5 | 58.10 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.3/fixed | 5 | 59.40 | +6.56 | [+6.21, +6.90] |
| same_class_image_0.3/fixed/affected | 5 | 82.60 | +24.51 | [+23.60, +25.41] |
| same_class_image_0.3/fixed_plus_clean | 5 | 57.69 | +4.85 | [+4.26, +5.43] |
| same_class_image_0.3/fixed_plus_clean/affected | 5 | 74.61 | +16.51 | [+14.30, +18.72] |
| same_class_image_0.3/repair_both | 5 | 53.99 | +1.14 | [+0.74, +1.54] |
| same_class_image_0.3/repair_both/affected | 5 | 60.77 | +2.68 | [+0.54, +4.81] |
| same_class_image_0.3/repair_reconstruct | 5 | 53.84 | +0.99 | [+0.72, +1.27] |
| same_class_image_0.3/repair_reconstruct/affected | 5 | 59.86 | +1.77 | [+0.94, +2.60] |
| same_class_image_0.5/baseline | 5 | 55.29 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.5/baseline/affected | 5 | 61.12 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.5/fixed | 5 | 66.02 | +10.74 | [+10.26, +11.22] |
| same_class_image_0.5/fixed/affected | 5 | 83.51 | +22.39 | [+21.76, +23.01] |
| same_class_image_0.5/fixed_plus_clean | 5 | 62.42 | +7.14 | [+6.33, +7.95] |
| same_class_image_0.5/fixed_plus_clean/affected | 5 | 76.01 | +14.88 | [+13.53, +16.24] |
| same_class_image_0.5/repair_both | 5 | 56.27 | +0.98 | [+0.18, +1.78] |
| same_class_image_0.5/repair_both/affected | 5 | 62.94 | +1.82 | [+0.47, +3.16] |
| same_class_image_0.5/repair_reconstruct | 5 | 56.08 | +0.79 | [+0.56, +1.03] |
| same_class_image_0.5/repair_reconstruct/affected | 5 | 62.30 | +1.18 | [+0.79, +1.57] |
| same_class_text_0.1/baseline | 5 | 51.06 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.1/baseline/affected | 5 | 53.36 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.1/fixed | 5 | 53.07 | +2.01 | [+1.21, +2.81] |
| same_class_text_0.1/fixed/affected | 5 | 80.28 | +26.92 | [+22.08, +31.76] |
| same_class_text_0.1/fixed_plus_clean | 5 | 53.06 | +2.00 | [+1.47, +2.53] |
| same_class_text_0.1/fixed_plus_clean/affected | 5 | 68.83 | +15.47 | [+12.65, +18.30] |
| same_class_text_0.1/repair_both | 5 | 51.63 | +0.57 | [-0.00, +1.14] |
| same_class_text_0.1/repair_both/affected | 5 | 54.11 | +0.75 | [-2.58, +4.08] |
| same_class_text_0.1/repair_reconstruct | 5 | 51.56 | +0.49 | [-0.21, +1.20] |
| same_class_text_0.1/repair_reconstruct/affected | 5 | 54.39 | +1.03 | [-2.29, +4.35] |
| same_class_text_0.3/baseline | 5 | 53.07 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.3/baseline/affected | 5 | 60.43 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.3/fixed | 5 | 58.56 | +5.48 | [+4.69, +6.28] |
| same_class_text_0.3/fixed/affected | 5 | 80.60 | +20.18 | [+18.69, +21.67] |
| same_class_text_0.3/fixed_plus_clean | 5 | 56.96 | +3.89 | [+3.46, +4.31] |
| same_class_text_0.3/fixed_plus_clean/affected | 5 | 72.13 | +11.71 | [+10.08, +13.34] |
| same_class_text_0.3/repair_both | 5 | 53.76 | +0.69 | [-0.03, +1.41] |
| same_class_text_0.3/repair_both/affected | 5 | 60.71 | +0.28 | [-1.30, +1.86] |
| same_class_text_0.3/repair_reconstruct | 5 | 53.62 | +0.54 | [-0.35, +1.44] |
| same_class_text_0.3/repair_reconstruct/affected | 5 | 60.59 | +0.17 | [-1.46, +1.79] |
| same_class_text_0.5/baseline | 5 | 55.20 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.5/baseline/affected | 5 | 58.64 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.5/fixed | 5 | 64.95 | +9.75 | [+9.24, +10.26] |
| same_class_text_0.5/fixed/affected | 5 | 79.87 | +21.22 | [+20.09, +22.36] |
| same_class_text_0.5/fixed_plus_clean | 5 | 61.33 | +6.13 | [+5.75, +6.51] |
| same_class_text_0.5/fixed_plus_clean/affected | 5 | 71.47 | +12.83 | [+11.97, +13.68] |
| same_class_text_0.5/repair_both | 5 | 56.16 | +0.96 | [+0.54, +1.38] |
| same_class_text_0.5/repair_both/affected | 5 | 59.86 | +1.22 | [+0.59, +1.84] |
| same_class_text_0.5/repair_reconstruct | 5 | 56.01 | +0.81 | [+0.05, +1.57] |
| same_class_text_0.5/repair_reconstruct/affected | 5 | 59.75 | +1.11 | [+0.22, +2.00] |

### C07. Clean contribution at fixed retrieval

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 50.11 | +0.00 | [+0.00, +0.00] |
| clean_increment | 5 | 51.25 | -0.03 | [-0.21, +0.15] |
| local_tuned_blend | 5 | 51.25 | +1.14 | [+0.70, +1.58] |
| no_clean | 5 | 51.28 | +1.17 | [+0.85, +1.48] |
| tuned_fixed | 5 | 50.36 | +0.25 | [-0.59, +1.08] |
| tuned_rival | 5 | 51.20 | +1.09 | [+0.65, +1.52] |

### C08. Matched memory controls

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| different_class_text_0.3/repair_both | 5 | 35.72 | -0.48 | [-1.30, +0.34] |
| different_class_text_0.3/repair_memory | 5 | 35.92 | -0.28 | [-0.95, +0.38] |
| different_class_text_0.3/repair_random | 5 | 35.82 | -0.38 | [-0.99, +0.22] |
| repair_both | 5 | 50.60 | +0.48 | [-0.02, +0.99] |
| repair_memory | 5 | 50.78 | +0.67 | [+0.34, +0.99] |
| repair_random | 5 | 50.63 | +0.52 | [+0.22, +0.82] |

### C09. Reconstruction and task agreement

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| drop_image_0.3/matched_mse_both_vs_reconstruct | 5 | 36.28 | -0.23 | [-0.78, +0.32] |
| drop_image_0.3/repair_both | 5 | 41.02 | +0.45 | [-0.90, +1.81] |
| drop_image_0.3/repair_reconstruct | 5 | 41.16 | +0.59 | [-0.72, +1.90] |
| drop_image_0.3/repair_task | 5 | 40.55 | -0.01 | [-1.26, +1.23] |
| drop_text_0.3/matched_mse_both_vs_reconstruct | 5 | 40.43 | -0.10 | [-0.96, +0.76] |
| drop_text_0.3/repair_both | 5 | 42.85 | +0.49 | [-1.00, +1.98] |
| drop_text_0.3/repair_reconstruct | 5 | 42.73 | +0.38 | [-1.22, +1.98] |
| drop_text_0.3/repair_task | 5 | 42.52 | +0.17 | [-1.11, +1.44] |

### C10. Frozen split confirmation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 50.81 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/original_clean | 5 | 35.35 | -1.11 | [-2.12, -0.10] |
| different_class_text_0.3/repair_reconstruct | 5 | 36.76 | +0.31 | [-0.63, +1.24] |
| reference/original_clean | 5 | 49.90 | -0.91 | [-1.81, -0.01] |
| selected/repair_reconstruct | 5 | 51.11 | +0.31 | [-0.45, +1.07] |
| selected_vs_reference | 5 | 51.11 | +1.22 | [-0.24, +2.68] |

### L01. Version comparison

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 50.11 | +0.00 | [+0.00, +0.00] |
| local_interaction | 5 | 50.61 | +0.49 | [+0.12, +0.87] |
| local_residual | 5 | 48.33 | -1.79 | [-4.58, +1.01] |
| original_local | 5 | 49.74 | -0.37 | [-1.48, +0.74] |

### L02. Unimodal and interaction controls

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| concat | 5 | 49.86 | -0.25 | [-0.94, +0.44] |
| image | 5 | 50.65 | +0.54 | [+0.22, +0.85] |
| interaction | 5 | 49.56 | -0.55 | [-1.74, +0.64] |
| interaction_vs_validation_image | 5 | 49.56 | -1.09 | [-2.14, -0.04] |
| text | 5 | 49.14 | -0.97 | [-1.70, -0.25] |

### L03. Auxiliary loss by modality dropout

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| auxFalse_dropFalse | 5 | 49.22 | -0.90 | [-2.10, +0.31] |
| auxFalse_dropTrue | 5 | 49.14 | -0.97 | [-2.11, +0.17] |
| auxTrue_dropFalse | 5 | 49.91 | -0.20 | [-1.24, +0.83] |
| auxTrue_dropTrue | 5 | 50.04 | -0.08 | [-1.39, +1.24] |

### L04. Paired interaction intervention

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| different_class_image_0.3/original_pair | 5 | 48.65 | +0.48 | [-1.28, +2.23] |
| different_class_image_0.3/swapped_interaction_only | 5 | 48.52 | +0.35 | [-1.64, +2.34] |
| different_class_text_0.3/original_pair | 5 | 45.77 | -0.13 | [-0.99, +0.74] |
| different_class_text_0.3/swapped_interaction_only | 5 | 45.78 | -0.12 | [-1.17, +0.94] |
| same_class_image_0.3/original_pair | 5 | 48.65 | +0.48 | [-1.28, +2.23] |
| same_class_image_0.3/swapped_interaction_only | 5 | 48.91 | +0.73 | [-0.76, +2.23] |
| same_class_text_0.3/original_pair | 5 | 45.77 | -0.13 | [-0.99, +0.74] |
| same_class_text_0.3/swapped_interaction_only | 5 | 46.73 | +0.84 | [-0.37, +2.05] |

### L05. Equal-coverage Local gates

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| constant | 5 | 49.56 | -0.55 | [-1.74, +0.64] |
| graph_0.1 | 5 | 50.08 | -0.03 | [-0.62, +0.56] |
| graph_0.25 | 5 | 49.86 | -0.26 | [-0.98, +0.47] |
| graph_0.5 | 5 | 49.63 | -0.49 | [-1.44, +0.47] |
| graph_0.75 | 5 | 49.70 | -0.42 | [-1.50, +0.67] |
| random_0.1 | 5 | 50.04 | -0.07 | [-0.61, +0.46] |
| random_0.25 | 5 | 49.95 | -0.16 | [-0.67, +0.36] |
| random_0.5 | 5 | 49.43 | -0.68 | [-1.52, +0.15] |
| random_0.75 | 5 | 49.58 | -0.54 | [-1.71, +0.64] |
| uncertainty_0.1 | 5 | 50.29 | +0.17 | [-0.23, +0.58] |
| uncertainty_0.25 | 5 | 49.77 | -0.34 | [-1.42, +0.74] |
| uncertainty_0.5 | 5 | 49.56 | -0.55 | [-1.74, +0.64] |
| uncertainty_0.75 | 5 | 49.56 | -0.55 | [-1.74, +0.64] |

### L06. Degree and disagreement subgroups

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| agree/concat | 5 | 51.50 | +0.52 | [-0.98, +2.02] |
| agree/image | 5 | 51.21 | +0.23 | [-1.06, +1.52] |
| agree/interaction | 5 | 50.96 | -0.02 | [-1.57, +1.53] |
| agree/text | 5 | 51.04 | +0.06 | [-1.25, +1.37] |
| disagree/concat | 5 | 46.55 | -0.61 | [-1.40, +0.18] |
| disagree/image | 5 | 48.02 | +0.87 | [+0.10, +1.63] |
| disagree/interaction | 5 | 46.01 | -1.15 | [-3.00, +0.71] |
| disagree/text | 5 | 45.65 | -1.50 | [-2.28, -0.73] |
| high_agreement/concat | 5 | 49.68 | -0.19 | [-1.14, +0.75] |
| high_agreement/image | 5 | 50.57 | +0.70 | [+0.03, +1.36] |
| high_agreement/interaction | 5 | 49.77 | -0.11 | [-1.10, +0.89] |
| high_agreement/text | 5 | 48.85 | -1.02 | [-2.10, +0.06] |
| high_degree/concat | 5 | 53.80 | -0.30 | [-2.09, +1.49] |
| high_degree/image | 5 | 54.37 | +0.27 | [-0.45, +0.99] |
| high_degree/interaction | 5 | 53.43 | -0.68 | [-3.10, +1.75] |
| high_degree/text | 5 | 52.82 | -1.28 | [-2.21, -0.35] |
| low_agreement/concat | 5 | 48.25 | -0.10 | [-1.51, +1.31] |
| low_agreement/image | 5 | 49.24 | +0.89 | [+0.28, +1.51] |
| low_agreement/interaction | 5 | 47.64 | -0.71 | [-2.36, +0.95] |
| low_agreement/text | 5 | 47.49 | -0.85 | [-1.85, +0.14] |
| low_degree/concat | 5 | 42.81 | -0.13 | [-1.34, +1.08] |
| low_degree/image | 5 | 43.97 | +1.03 | [-0.04, +2.10] |
| low_degree/interaction | 5 | 42.88 | -0.05 | [-1.64, +1.53] |
| low_degree/text | 5 | 42.08 | -0.86 | [-1.35, -0.36] |

### L07. Residual cap

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| cap_0.4 | 5 | 50.79 | +0.68 | [+0.30, +1.07] |
| cap_1.0 | 5 | 50.04 | -0.08 | [-1.39, +1.24] |
| cap_2.0 | 5 | 49.21 | -0.90 | [-1.80, -0.00] |

### L08. Independent versus joint ranking

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| independent_matched | 5 | 50.60 | +0.49 | [-0.61, +1.59] |
| joint_fixed | 5 | 50.36 | +0.24 | [-0.31, +0.79] |
| joint_rank | 5 | 50.09 | -0.02 | [-1.39, +1.35] |
| local_only_matched | 5 | 49.76 | -0.36 | [-1.41, +0.70] |

### L09. Missing-modality training

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/no_dropout | 5 | 49.91 | -0.20 | [-1.24, +0.83] |
| clean/original | 5 | 49.74 | -0.37 | [-1.48, +0.74] |
| clean/with_dropout | 5 | 50.04 | -0.08 | [-1.39, +1.24] |
| drop_image_0.1/no_dropout | 5 | 48.84 | -0.24 | [-1.28, +0.79] |
| drop_image_0.1/no_dropout/affected | 5 | 41.68 | -2.70 | [-4.60, -0.80] |
| drop_image_0.1/original | 5 | 48.24 | -0.85 | [-1.74, +0.03] |
| drop_image_0.1/original/affected | 5 | 39.03 | -5.35 | [-7.64, -3.07] |
| drop_image_0.1/with_dropout | 5 | 49.17 | +0.09 | [-1.08, +1.25] |
| drop_image_0.1/with_dropout/affected | 5 | 43.60 | -0.78 | [-2.33, +0.76] |
| drop_image_0.3/no_dropout | 5 | 47.30 | -0.57 | [-1.30, +0.17] |
| drop_image_0.3/no_dropout/affected | 5 | 40.03 | -0.53 | [-1.89, +0.83] |
| drop_image_0.3/original | 5 | 46.61 | -1.26 | [-2.38, -0.14] |
| drop_image_0.3/original/affected | 5 | 38.13 | -2.44 | [-4.39, -0.48] |
| drop_image_0.3/with_dropout | 5 | 47.87 | +0.00 | [-0.87, +0.88] |
| drop_image_0.3/with_dropout/affected | 5 | 40.91 | +0.35 | [-0.52, +1.22] |
| drop_image_0.5/no_dropout | 5 | 44.94 | -0.57 | [-1.18, +0.04] |
| drop_image_0.5/no_dropout/affected | 5 | 39.94 | -0.70 | [-2.22, +0.81] |
| drop_image_0.5/original | 5 | 44.20 | -1.31 | [-1.86, -0.77] |
| drop_image_0.5/original/affected | 5 | 38.51 | -2.14 | [-3.33, -0.94] |
| drop_image_0.5/with_dropout | 5 | 45.47 | -0.04 | [-0.50, +0.42] |
| drop_image_0.5/with_dropout/affected | 5 | 40.90 | +0.25 | [-0.90, +1.40] |
| drop_text_0.1/no_dropout | 5 | 49.93 | +0.14 | [-0.94, +1.23] |
| drop_text_0.1/no_dropout/affected | 5 | 39.67 | -0.55 | [-2.23, +1.14] |
| drop_text_0.1/original | 5 | 49.50 | -0.28 | [-1.01, +0.44] |
| drop_text_0.1/original/affected | 5 | 36.57 | -3.64 | [-7.02, -0.27] |
| drop_text_0.1/with_dropout | 5 | 49.91 | +0.13 | [-1.03, +1.28] |
| drop_text_0.1/with_dropout/affected | 5 | 40.30 | +0.09 | [-1.60, +1.77] |
| drop_text_0.3/no_dropout | 5 | 48.67 | +0.42 | [-0.85, +1.70] |
| drop_text_0.3/no_dropout/affected | 5 | 42.00 | -0.36 | [-1.78, +1.07] |
| drop_text_0.3/original | 5 | 48.13 | -0.11 | [-0.61, +0.39] |
| drop_text_0.3/original/affected | 5 | 39.24 | -3.12 | [-4.96, -1.28] |
| drop_text_0.3/with_dropout | 5 | 48.91 | +0.67 | [-0.67, +2.02] |
| drop_text_0.3/with_dropout/affected | 5 | 43.84 | +1.48 | [-0.90, +3.87] |
| drop_text_0.5/no_dropout | 5 | 47.51 | -0.15 | [-1.22, +0.92] |
| drop_text_0.5/no_dropout/affected | 5 | 42.56 | -0.65 | [-1.86, +0.57] |
| drop_text_0.5/original | 5 | 46.62 | -1.04 | [-1.80, -0.28] |
| drop_text_0.5/original/affected | 5 | 41.24 | -1.97 | [-2.53, -1.41] |
| drop_text_0.5/with_dropout | 5 | 47.61 | -0.04 | [-0.96, +0.87] |
| drop_text_0.5/with_dropout/affected | 5 | 43.35 | +0.14 | [-0.47, +0.75] |

### L10. Frozen split confirmation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 50.81 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/original_local | 5 | 42.60 | -2.63 | [-4.34, -0.91] |
| reference/original_local | 5 | 51.53 | +0.73 | [+0.20, +1.26] |
| selected/original_local | 5 | 51.53 | +0.73 | [+0.20, +1.26] |
| selected_vs_reference | 5 | 51.53 | +0.00 | [+0.00, +0.00] |

### R01. Version comparison

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| adaptive | 5 | 50.69 | +0.58 | [+0.01, +1.15] |
| baseline | 5 | 50.11 | +0.00 | [+0.00, +0.00] |
| fixed | 5 | 50.36 | +0.25 | [-0.59, +1.08] |
| legacy | 5 | 50.36 | +0.25 | [-0.59, +1.08] |
| residual | 5 | 51.37 | +1.26 | [+0.83, +1.68] |
| rival | 5 | 51.20 | +1.09 | [+0.65, +1.52] |

### R02. Class prior

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| prior_0.0 | 5 | 48.72 | -1.39 | [-2.41, -0.37] |
| prior_0.25 | 5 | 50.36 | +0.25 | [-0.59, +1.08] |
| prior_0.5 | 5 | 51.10 | +0.99 | [+0.40, +1.58] |

### R03. Balanced rival control

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| balanced_from_rivals | 5 | 43.04 | +2.24 | [+1.35, +3.13] |
| global_from_rivals | 5 | 42.50 | +1.71 | [+0.80, +2.61] |
| rival_native | 5 | 51.20 | +1.09 | [+0.65, +1.52] |
| top_rivals | 5 | 51.20 | +1.09 | [+0.65, +1.52] |

### R04. Adaptive k and abstention

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| adaptive_k | 5 | 50.09 | -0.03 | [-0.45, +0.40] |
| adaptive_k_abstain | 5 | 49.09 | -1.02 | [-1.87, -0.16] |
| adaptive_k_abstain_hub | 5 | 49.59 | -0.53 | [-1.25, +0.19] |
| fixed_k | 5 | 50.36 | +0.25 | [-0.59, +1.08] |

### R05. Equal-coverage gates

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline_uncertainty_0.1 | 5 | 50.88 | +0.77 | [+0.26, +1.27] |
| baseline_uncertainty_0.25 | 5 | 50.36 | +0.25 | [-0.38, +0.88] |
| baseline_uncertainty_0.5 | 5 | 50.31 | +0.19 | [-0.60, +0.99] |
| baseline_uncertainty_0.75 | 5 | 50.37 | +0.26 | [-0.58, +1.09] |
| neighbor_quality_0.1 | 5 | 50.18 | +0.07 | [-0.09, +0.22] |
| neighbor_quality_0.25 | 5 | 50.25 | +0.14 | [-0.12, +0.40] |
| neighbor_quality_0.5 | 5 | 50.41 | +0.30 | [-0.29, +0.88] |
| neighbor_quality_0.75 | 5 | 49.76 | -0.35 | [-1.12, +0.41] |
| random_0.1 | 5 | 50.36 | +0.24 | [+0.06, +0.43] |
| random_0.25 | 5 | 50.11 | -0.01 | [-0.21, +0.19] |
| random_0.5 | 5 | 50.55 | +0.44 | [+0.05, +0.83] |
| random_0.75 | 5 | 50.56 | +0.45 | [-0.13, +1.04] |
| ungated | 5 | 50.36 | +0.25 | [-0.59, +1.08] |

### R06. OOF residual permutation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| label | 5 | 50.36 | +0.25 | [-0.59, +1.08] |
| residual | 5 | 51.37 | +1.26 | [+0.83, +1.68] |
| within_class_permuted | 5 | 51.33 | +1.22 | [+0.91, +1.53] |

### R07. Near, far and global bank

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| far | 5 | 47.05 | -3.46 | [-4.78, -2.15] |
| far_low_degree | 5 | 41.43 | -1.98 | [-3.42, -0.54] |
| global_matched | 5 | 50.61 | +0.10 | [-0.68, +0.88] |
| global_matched_low_degree | 5 | 43.76 | +0.35 | [-0.50, +1.20] |
| near | 5 | 51.04 | +0.53 | [+0.15, +0.91] |
| near_low_degree | 5 | 43.01 | -0.40 | [-1.00, +0.21] |

### R08. Modality fusion

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/by_quality | 5 | 50.50 | +0.39 | [-0.48, +1.26] |
| clean/fixed | 5 | 50.36 | +0.25 | [-0.59, +1.08] |
| clean/image | 5 | 49.49 | -0.62 | [-1.07, -0.16] |
| clean/text | 5 | 49.35 | -0.77 | [-1.30, -0.24] |
| different_class_image_0.3/by_quality | 5 | 39.53 | -4.50 | [-5.02, -3.99] |
| different_class_image_0.3/fixed | 5 | 40.22 | -3.81 | [-4.55, -3.07] |
| different_class_image_0.3/image | 5 | 34.61 | -9.42 | [-9.90, -8.93] |
| different_class_image_0.3/text | 5 | 45.51 | +1.47 | [+1.01, +1.94] |
| different_class_text_0.3/by_quality | 5 | 42.97 | -4.62 | [-5.67, -3.57] |
| different_class_text_0.3/fixed | 5 | 43.66 | -3.92 | [-5.08, -2.77] |
| different_class_text_0.3/image | 5 | 47.52 | -0.07 | [-0.75, +0.61] |
| different_class_text_0.3/text | 5 | 37.58 | -10.01 | [-10.75, -9.27] |

### R09. Projection width

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| 128/baseline | 5 | 47.29 | +0.00 | [+0.00, +0.00] |
| 128/fixed | 5 | 49.58 | +2.29 | [+2.16, +2.42] |
| 128/local_tuned_blend | 5 | 49.01 | +1.72 | [+1.29, +2.14] |
| 128/rival | 5 | 49.66 | +2.38 | [+2.02, +2.73] |
| 256/baseline | 5 | 50.11 | +0.00 | [+0.00, +0.00] |
| 256/fixed | 5 | 50.36 | +0.25 | [-0.59, +1.08] |
| 256/local_tuned_blend | 5 | 51.25 | +1.14 | [+0.70, +1.58] |
| 256/rival | 5 | 51.20 | +1.09 | [+0.65, +1.52] |
| 256_fixed_sample | 5 | 46.70 | +1.73 | [+0.35, +3.11] |
| 512/baseline | 5 | 50.78 | +0.00 | [+0.00, +0.00] |
| 512/fixed | 5 | 51.28 | +0.51 | [-0.23, +1.25] |
| 512/local_tuned_blend | 5 | 51.61 | +0.83 | [+0.34, +1.32] |
| 512/rival | 5 | 51.97 | +1.20 | [+0.45, +1.95] |
| projected_vs_raw_sample | 5 | 46.70 | -1.36 | [-2.60, -0.12] |
| raw_fixed_sample | 5 | 48.06 | +3.09 | [+1.54, +4.64] |

### R10. Frozen split and Movies transfer

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 50.81 | +0.00 | [+0.00, +0.00] |
| movies_frozen_rival | 5 | 52.57 | +0.17 | [-0.28, +0.61] |
| reference/fixed | 5 | 52.40 | +1.59 | [+1.24, +1.94] |
| selected/residual | 5 | 52.75 | +1.95 | [+1.36, +2.53] |
| selected_vs_reference | 5 | 52.75 | +0.35 | [-0.10, +0.80] |

## Movies / roberta-clip / split-42

### C01. Identity and legacy cleaners

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| identity | 5 | 48.29 | +0.00 | [+0.00, +0.00] |
| legacy_cross | 5 | 47.86 | -0.43 | [-0.75, -0.11] |
| legacy_unimodal | 5 | 48.09 | -0.20 | [-0.41, +0.01] |

### C02. Repair training objectives

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| repair_both | 5 | 47.17 | -1.06 | [-2.25, +0.13] |
| repair_reconstruct | 5 | 47.93 | -0.31 | [-1.14, +0.53] |
| repair_task | 5 | 47.05 | -1.18 | [-3.49, +1.13] |

### C03. Shared versus matched half

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| matched_half_without_alignment | 5 | 47.17 | -1.06 | [-2.40, +0.27] |
| repair_both | 5 | 47.17 | -1.06 | [-2.25, +0.13] |
| repair_private | 5 | 47.17 | -1.06 | [-1.82, -0.31] |
| shared_source_without_alignment | 5 | 47.14 | -1.09 | [-2.61, +0.43] |

### C04. Node versus graph-message repair

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| repair_both | 5 | 47.17 | -1.06 | [-2.25, +0.13] |
| repair_both_high_agreement | 5 | 42.36 | -2.26 | [-3.87, -0.66] |
| repair_both_high_degree | 5 | 53.74 | -0.10 | [-1.41, +1.22] |
| repair_both_low_agreement | 5 | 47.82 | -0.23 | [-1.07, +0.61] |
| repair_both_low_degree | 5 | 38.40 | -1.26 | [-2.38, -0.14] |
| repair_messages | 5 | 46.95 | -1.28 | [-2.61, +0.05] |
| repair_messages_high_agreement | 5 | 42.75 | -1.87 | [-5.13, +1.38] |
| repair_messages_high_degree | 5 | 53.44 | -0.39 | [-1.80, +1.01] |
| repair_messages_low_agreement | 5 | 47.57 | -0.48 | [-1.43, +0.47] |
| repair_messages_low_degree | 5 | 38.40 | -1.26 | [-3.01, +0.49] |

### C05. Strength and selective repair

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/always | 5 | 47.17 | -1.06 | [-2.25, +0.13] |
| clean/validation_gate | 5 | 47.53 | -0.70 | [-1.30, -0.10] |
| clean/weak_constant | 5 | 48.42 | +0.19 | [-0.13, +0.51] |
| different_class_image_0.3/always | 5 | 41.62 | -0.53 | [-1.58, +0.53] |
| different_class_image_0.3/validation_gate | 5 | 42.00 | -0.15 | [-0.80, +0.49] |
| different_class_image_0.3/weak_constant | 5 | 42.34 | +0.19 | [-0.29, +0.67] |
| different_class_text_0.3/always | 5 | 43.25 | -0.87 | [-1.67, -0.06] |
| different_class_text_0.3/validation_gate | 5 | 43.42 | -0.70 | [-1.22, -0.18] |
| different_class_text_0.3/weak_constant | 5 | 44.11 | -0.01 | [-0.46, +0.44] |

### C06. Corruption factorial

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| coordinates_image_0.1/baseline | 5 | 48.13 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.1/baseline/affected | 5 | 48.76 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.1/fixed | 5 | 49.06 | +0.93 | [+0.51, +1.35] |
| coordinates_image_0.1/fixed/affected | 5 | 51.59 | +2.83 | [+0.35, +5.30] |
| coordinates_image_0.1/fixed_plus_clean | 5 | 49.08 | +0.94 | [+0.40, +1.49] |
| coordinates_image_0.1/fixed_plus_clean/affected | 5 | 51.16 | +2.40 | [-0.04, +4.85] |
| coordinates_image_0.1/repair_both | 5 | 47.26 | -0.87 | [-2.18, +0.44] |
| coordinates_image_0.1/repair_both/affected | 5 | 47.68 | -1.08 | [-4.89, +2.74] |
| coordinates_image_0.1/repair_reconstruct | 5 | 47.90 | -0.24 | [-1.04, +0.56] |
| coordinates_image_0.1/repair_reconstruct/affected | 5 | 47.80 | -0.96 | [-3.89, +1.97] |
| coordinates_image_0.3/baseline | 5 | 48.26 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.3/baseline/affected | 5 | 46.98 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.3/fixed | 5 | 49.28 | +1.03 | [+0.62, +1.44] |
| coordinates_image_0.3/fixed/affected | 5 | 49.20 | +2.22 | [+1.75, +2.69] |
| coordinates_image_0.3/fixed_plus_clean | 5 | 49.13 | +0.88 | [+0.38, +1.37] |
| coordinates_image_0.3/fixed_plus_clean/affected | 5 | 48.16 | +1.18 | [+0.43, +1.92] |
| coordinates_image_0.3/repair_both | 5 | 47.24 | -1.02 | [-2.37, +0.33] |
| coordinates_image_0.3/repair_both/affected | 5 | 45.81 | -1.17 | [-3.94, +1.60] |
| coordinates_image_0.3/repair_reconstruct | 5 | 47.77 | -0.48 | [-1.83, +0.86] |
| coordinates_image_0.3/repair_reconstruct/affected | 5 | 45.80 | -1.18 | [-3.49, +1.13] |
| coordinates_image_0.5/baseline | 5 | 47.77 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.5/baseline/affected | 5 | 47.00 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.5/fixed | 5 | 48.31 | +0.53 | [+0.17, +0.89] |
| coordinates_image_0.5/fixed/affected | 5 | 48.19 | +1.19 | [+0.67, +1.71] |
| coordinates_image_0.5/fixed_plus_clean | 5 | 48.51 | +0.73 | [+0.15, +1.32] |
| coordinates_image_0.5/fixed_plus_clean/affected | 5 | 48.20 | +1.20 | [+0.57, +1.82] |
| coordinates_image_0.5/repair_both | 5 | 46.90 | -0.87 | [-1.96, +0.22] |
| coordinates_image_0.5/repair_both/affected | 5 | 46.10 | -0.91 | [-3.06, +1.25] |
| coordinates_image_0.5/repair_reconstruct | 5 | 47.27 | -0.50 | [-1.82, +0.82] |
| coordinates_image_0.5/repair_reconstruct/affected | 5 | 46.26 | -0.75 | [-2.57, +1.08] |
| coordinates_text_0.1/baseline | 5 | 47.90 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.1/baseline/affected | 5 | 41.02 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.1/fixed | 5 | 48.86 | +0.96 | [+0.48, +1.44] |
| coordinates_text_0.1/fixed/affected | 5 | 43.29 | +2.28 | [-0.89, +5.44] |
| coordinates_text_0.1/fixed_plus_clean | 5 | 48.75 | +0.85 | [+0.22, +1.48] |
| coordinates_text_0.1/fixed_plus_clean/affected | 5 | 43.99 | +2.97 | [-0.18, +6.12] |
| coordinates_text_0.1/repair_both | 5 | 46.96 | -0.94 | [-2.04, +0.17] |
| coordinates_text_0.1/repair_both/affected | 5 | 43.22 | +2.21 | [-1.80, +6.21] |
| coordinates_text_0.1/repair_reconstruct | 5 | 47.81 | -0.09 | [-0.74, +0.57] |
| coordinates_text_0.1/repair_reconstruct/affected | 5 | 43.03 | +2.02 | [-1.58, +5.61] |
| coordinates_text_0.3/baseline | 5 | 47.44 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.3/baseline/affected | 5 | 43.24 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.3/fixed | 5 | 48.54 | +1.10 | [+0.65, +1.56] |
| coordinates_text_0.3/fixed/affected | 5 | 44.76 | +1.52 | [+0.50, +2.53] |
| coordinates_text_0.3/fixed_plus_clean | 5 | 48.65 | +1.21 | [+0.94, +1.48] |
| coordinates_text_0.3/fixed_plus_clean/affected | 5 | 44.54 | +1.30 | [+0.11, +2.49] |
| coordinates_text_0.3/repair_both | 5 | 46.65 | -0.79 | [-1.78, +0.20] |
| coordinates_text_0.3/repair_both/affected | 5 | 43.77 | +0.53 | [-1.43, +2.49] |
| coordinates_text_0.3/repair_reconstruct | 5 | 47.44 | +0.00 | [-0.63, +0.63] |
| coordinates_text_0.3/repair_reconstruct/affected | 5 | 45.04 | +1.80 | [+0.91, +2.70] |
| coordinates_text_0.5/baseline | 5 | 47.24 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.5/baseline/affected | 5 | 45.07 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.5/fixed | 5 | 48.19 | +0.95 | [+0.37, +1.53] |
| coordinates_text_0.5/fixed/affected | 5 | 46.13 | +1.05 | [+0.16, +1.95] |
| coordinates_text_0.5/fixed_plus_clean | 5 | 48.51 | +1.27 | [+1.12, +1.42] |
| coordinates_text_0.5/fixed_plus_clean/affected | 5 | 46.05 | +0.97 | [+0.19, +1.76] |
| coordinates_text_0.5/repair_both | 5 | 46.64 | -0.60 | [-1.47, +0.28] |
| coordinates_text_0.5/repair_both/affected | 5 | 44.70 | -0.37 | [-1.78, +1.03] |
| coordinates_text_0.5/repair_reconstruct | 5 | 47.03 | -0.21 | [-0.62, +0.19] |
| coordinates_text_0.5/repair_reconstruct/affected | 5 | 45.18 | +0.10 | [-0.73, +0.93] |
| different_class_image_0.1/baseline | 5 | 45.81 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.1/baseline/affected | 5 | 26.50 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.1/fixed | 5 | 46.32 | +0.50 | [+0.18, +0.83] |
| different_class_image_0.1/fixed/affected | 5 | 23.71 | -2.79 | [-4.19, -1.39] |
| different_class_image_0.1/fixed_plus_clean | 5 | 46.30 | +0.49 | [-0.13, +1.11] |
| different_class_image_0.1/fixed_plus_clean/affected | 5 | 24.05 | -2.45 | [-3.88, -1.02] |
| different_class_image_0.1/repair_both | 5 | 45.23 | -0.58 | [-1.78, +0.62] |
| different_class_image_0.1/repair_both/affected | 5 | 26.21 | -0.29 | [-3.58, +3.00] |
| different_class_image_0.1/repair_reconstruct | 5 | 45.89 | +0.08 | [-0.74, +0.90] |
| different_class_image_0.1/repair_reconstruct/affected | 5 | 26.80 | +0.30 | [-2.29, +2.89] |
| different_class_image_0.3/baseline | 5 | 42.15 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.3/baseline/affected | 5 | 27.19 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.3/fixed | 5 | 41.31 | -0.85 | [-1.05, -0.64] |
| different_class_image_0.3/fixed/affected | 5 | 23.97 | -3.22 | [-4.10, -2.34] |
| different_class_image_0.3/fixed_plus_clean | 5 | 42.02 | -0.13 | [-0.45, +0.19] |
| different_class_image_0.3/fixed_plus_clean/affected | 5 | 25.10 | -2.08 | [-3.26, -0.91] |
| different_class_image_0.3/repair_both | 5 | 41.62 | -0.53 | [-1.58, +0.53] |
| different_class_image_0.3/repair_both/affected | 5 | 27.03 | -0.15 | [-2.23, +1.92] |
| different_class_image_0.3/repair_reconstruct | 5 | 41.94 | -0.21 | [-0.67, +0.24] |
| different_class_image_0.3/repair_reconstruct/affected | 5 | 26.64 | -0.55 | [-2.08, +0.98] |
| different_class_image_0.5/baseline | 5 | 39.18 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.5/baseline/affected | 5 | 29.85 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.5/fixed | 5 | 36.81 | -2.37 | [-2.67, -2.07] |
| different_class_image_0.5/fixed/affected | 5 | 25.73 | -4.12 | [-4.86, -3.38] |
| different_class_image_0.5/fixed_plus_clean | 5 | 37.88 | -1.30 | [-1.71, -0.88] |
| different_class_image_0.5/fixed_plus_clean/affected | 5 | 27.20 | -2.65 | [-3.53, -1.77] |
| different_class_image_0.5/repair_both | 5 | 38.61 | -0.57 | [-1.76, +0.62] |
| different_class_image_0.5/repair_both/affected | 5 | 29.36 | -0.49 | [-2.20, +1.22] |
| different_class_image_0.5/repair_reconstruct | 5 | 38.67 | -0.51 | [-1.26, +0.24] |
| different_class_image_0.5/repair_reconstruct/affected | 5 | 29.14 | -0.71 | [-1.50, +0.07] |
| different_class_text_0.1/baseline | 5 | 46.80 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.1/baseline/affected | 5 | 30.17 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.1/fixed | 5 | 47.26 | +0.46 | [-0.05, +0.97] |
| different_class_text_0.1/fixed/affected | 5 | 27.78 | -2.40 | [-3.30, -1.50] |
| different_class_text_0.1/fixed_plus_clean | 5 | 47.36 | +0.56 | [+0.00, +1.13] |
| different_class_text_0.1/fixed_plus_clean/affected | 5 | 29.44 | -0.73 | [-1.68, +0.22] |
| different_class_text_0.1/repair_both | 5 | 45.76 | -1.04 | [-2.22, +0.14] |
| different_class_text_0.1/repair_both/affected | 5 | 31.71 | +1.54 | [-1.28, +4.36] |
| different_class_text_0.1/repair_reconstruct | 5 | 46.57 | -0.23 | [-0.85, +0.40] |
| different_class_text_0.1/repair_reconstruct/affected | 5 | 31.36 | +1.19 | [-0.56, +2.94] |
| different_class_text_0.3/baseline | 5 | 44.12 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/baseline/affected | 5 | 31.19 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/fixed | 5 | 43.57 | -0.55 | [-1.23, +0.13] |
| different_class_text_0.3/fixed/affected | 5 | 26.76 | -4.43 | [-5.74, -3.12] |
| different_class_text_0.3/fixed_plus_clean | 5 | 44.11 | -0.01 | [-0.49, +0.47] |
| different_class_text_0.3/fixed_plus_clean/affected | 5 | 27.88 | -3.31 | [-4.65, -1.97] |
| different_class_text_0.3/repair_both | 5 | 43.25 | -0.87 | [-1.67, -0.06] |
| different_class_text_0.3/repair_both/affected | 5 | 31.98 | +0.79 | [-1.13, +2.70] |
| different_class_text_0.3/repair_reconstruct | 5 | 43.75 | -0.37 | [-0.81, +0.06] |
| different_class_text_0.3/repair_reconstruct/affected | 5 | 32.24 | +1.05 | [-0.49, +2.60] |
| different_class_text_0.5/baseline | 5 | 41.31 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.5/baseline/affected | 5 | 32.63 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.5/fixed | 5 | 39.90 | -1.41 | [-2.22, -0.59] |
| different_class_text_0.5/fixed/affected | 5 | 28.79 | -3.84 | [-5.17, -2.51] |
| different_class_text_0.5/fixed_plus_clean | 5 | 41.13 | -0.18 | [-0.88, +0.53] |
| different_class_text_0.5/fixed_plus_clean/affected | 5 | 30.79 | -1.84 | [-2.70, -0.98] |
| different_class_text_0.5/repair_both | 5 | 41.03 | -0.27 | [-1.34, +0.80] |
| different_class_text_0.5/repair_both/affected | 5 | 33.47 | +0.85 | [-0.66, +2.35] |
| different_class_text_0.5/repair_reconstruct | 5 | 41.18 | -0.13 | [-1.20, +0.94] |
| different_class_text_0.5/repair_reconstruct/affected | 5 | 33.59 | +0.97 | [-0.72, +2.65] |
| drop_image_0.1/baseline | 5 | 47.69 | +0.00 | [+0.00, +0.00] |
| drop_image_0.1/baseline/affected | 5 | 42.64 | +0.00 | [+0.00, +0.00] |
| drop_image_0.1/fixed | 5 | 48.21 | +0.52 | [+0.17, +0.87] |
| drop_image_0.1/fixed/affected | 5 | 41.67 | -0.97 | [-2.06, +0.13] |
| drop_image_0.1/fixed_plus_clean | 5 | 48.33 | +0.64 | [+0.09, +1.19] |
| drop_image_0.1/fixed_plus_clean/affected | 5 | 42.94 | +0.30 | [-0.56, +1.16] |
| drop_image_0.1/repair_both | 5 | 46.64 | -1.06 | [-2.17, +0.06] |
| drop_image_0.1/repair_both/affected | 5 | 41.52 | -1.12 | [-3.04, +0.81] |
| drop_image_0.1/repair_reconstruct | 5 | 47.21 | -0.48 | [-1.05, +0.10] |
| drop_image_0.1/repair_reconstruct/affected | 5 | 41.15 | -1.49 | [-2.96, -0.02] |
| drop_image_0.3/baseline | 5 | 46.77 | +0.00 | [+0.00, +0.00] |
| drop_image_0.3/baseline/affected | 5 | 41.66 | +0.00 | [+0.00, +0.00] |
| drop_image_0.3/fixed | 5 | 47.55 | +0.77 | [+0.46, +1.08] |
| drop_image_0.3/fixed/affected | 5 | 43.55 | +1.89 | [+0.73, +3.05] |
| drop_image_0.3/fixed_plus_clean | 5 | 47.66 | +0.88 | [+0.39, +1.38] |
| drop_image_0.3/fixed_plus_clean/affected | 5 | 43.16 | +1.50 | [+0.34, +2.67] |
| drop_image_0.3/repair_both | 5 | 45.53 | -1.25 | [-2.33, -0.16] |
| drop_image_0.3/repair_both/affected | 5 | 40.20 | -1.46 | [-3.08, +0.17] |
| drop_image_0.3/repair_reconstruct | 5 | 45.99 | -0.78 | [-1.43, -0.14] |
| drop_image_0.3/repair_reconstruct/affected | 5 | 39.68 | -1.97 | [-3.04, -0.91] |
| drop_image_0.5/baseline | 5 | 45.25 | +0.00 | [+0.00, +0.00] |
| drop_image_0.5/baseline/affected | 5 | 42.12 | +0.00 | [+0.00, +0.00] |
| drop_image_0.5/fixed | 5 | 46.25 | +1.00 | [+0.47, +1.53] |
| drop_image_0.5/fixed/affected | 5 | 44.42 | +2.29 | [+1.41, +3.18] |
| drop_image_0.5/fixed_plus_clean | 5 | 46.50 | +1.25 | [+0.78, +1.73] |
| drop_image_0.5/fixed_plus_clean/affected | 5 | 44.60 | +2.48 | [+2.16, +2.79] |
| drop_image_0.5/repair_both | 5 | 44.14 | -1.10 | [-2.10, -0.11] |
| drop_image_0.5/repair_both/affected | 5 | 40.77 | -1.36 | [-2.98, +0.26] |
| drop_image_0.5/repair_reconstruct | 5 | 44.38 | -0.87 | [-1.55, -0.18] |
| drop_image_0.5/repair_reconstruct/affected | 5 | 40.48 | -1.64 | [-3.30, +0.01] |
| drop_text_0.1/baseline | 5 | 47.29 | +0.00 | [+0.00, +0.00] |
| drop_text_0.1/baseline/affected | 5 | 37.58 | +0.00 | [+0.00, +0.00] |
| drop_text_0.1/fixed | 5 | 48.27 | +0.99 | [+0.30, +1.68] |
| drop_text_0.1/fixed/affected | 5 | 39.30 | +1.72 | [-0.13, +3.56] |
| drop_text_0.1/fixed_plus_clean | 5 | 48.03 | +0.74 | [-0.03, +1.51] |
| drop_text_0.1/fixed_plus_clean/affected | 5 | 39.94 | +2.36 | [+0.43, +4.30] |
| drop_text_0.1/repair_both | 5 | 46.49 | -0.80 | [-2.01, +0.41] |
| drop_text_0.1/repair_both/affected | 5 | 40.43 | +2.85 | [-0.04, +5.75] |
| drop_text_0.1/repair_reconstruct | 5 | 47.35 | +0.06 | [-0.55, +0.68] |
| drop_text_0.1/repair_reconstruct/affected | 5 | 40.32 | +2.74 | [+0.68, +4.81] |
| drop_text_0.3/baseline | 5 | 45.91 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/baseline/affected | 5 | 39.73 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/fixed | 5 | 46.94 | +1.03 | [+0.55, +1.50] |
| drop_text_0.3/fixed/affected | 5 | 40.22 | +0.49 | [-0.35, +1.34] |
| drop_text_0.3/fixed_plus_clean | 5 | 46.83 | +0.92 | [+0.51, +1.34] |
| drop_text_0.3/fixed_plus_clean/affected | 5 | 40.35 | +0.62 | [+0.19, +1.06] |
| drop_text_0.3/repair_both | 5 | 45.10 | -0.81 | [-1.84, +0.22] |
| drop_text_0.3/repair_both/affected | 5 | 39.43 | -0.30 | [-2.37, +1.77] |
| drop_text_0.3/repair_reconstruct | 5 | 45.54 | -0.37 | [-0.97, +0.23] |
| drop_text_0.3/repair_reconstruct/affected | 5 | 39.85 | +0.12 | [-0.93, +1.16] |
| drop_text_0.5/baseline | 5 | 44.59 | +0.00 | [+0.00, +0.00] |
| drop_text_0.5/baseline/affected | 5 | 40.73 | +0.00 | [+0.00, +0.00] |
| drop_text_0.5/fixed | 5 | 45.71 | +1.12 | [+0.36, +1.87] |
| drop_text_0.5/fixed/affected | 5 | 42.14 | +1.40 | [+0.56, +2.24] |
| drop_text_0.5/fixed_plus_clean | 5 | 45.80 | +1.21 | [+0.88, +1.54] |
| drop_text_0.5/fixed_plus_clean/affected | 5 | 42.13 | +1.39 | [+0.80, +1.99] |
| drop_text_0.5/repair_both | 5 | 43.96 | -0.63 | [-1.10, -0.16] |
| drop_text_0.5/repair_both/affected | 5 | 40.35 | -0.38 | [-1.22, +0.46] |
| drop_text_0.5/repair_reconstruct | 5 | 44.29 | -0.30 | [-1.08, +0.49] |
| drop_text_0.5/repair_reconstruct/affected | 5 | 40.41 | -0.32 | [-1.55, +0.91] |
| same_class_image_0.1/baseline | 5 | 50.03 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.1/baseline/affected | 5 | 63.61 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.1/fixed | 5 | 51.61 | +1.58 | [+0.93, +2.23] |
| same_class_image_0.1/fixed/affected | 5 | 74.54 | +10.93 | [+8.39, +13.46] |
| same_class_image_0.1/fixed_plus_clean | 5 | 51.36 | +1.34 | [+0.48, +2.19] |
| same_class_image_0.1/fixed_plus_clean/affected | 5 | 70.68 | +7.07 | [+5.18, +8.96] |
| same_class_image_0.1/repair_both | 5 | 49.18 | -0.85 | [-1.94, +0.24] |
| same_class_image_0.1/repair_both/affected | 5 | 62.85 | -0.76 | [-3.57, +2.04] |
| same_class_image_0.1/repair_reconstruct | 5 | 49.65 | -0.37 | [-1.23, +0.49] |
| same_class_image_0.1/repair_reconstruct/affected | 5 | 62.04 | -1.58 | [-4.47, +1.32] |
| same_class_image_0.3/baseline | 5 | 53.68 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.3/baseline/affected | 5 | 63.82 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.3/fixed | 5 | 57.12 | +3.44 | [+2.79, +4.08] |
| same_class_image_0.3/fixed/affected | 5 | 74.91 | +11.09 | [+9.96, +12.21] |
| same_class_image_0.3/fixed_plus_clean | 5 | 56.72 | +3.04 | [+2.36, +3.73] |
| same_class_image_0.3/fixed_plus_clean/affected | 5 | 72.49 | +8.67 | [+7.60, +9.73] |
| same_class_image_0.3/repair_both | 5 | 53.13 | -0.55 | [-1.39, +0.29] |
| same_class_image_0.3/repair_both/affected | 5 | 64.18 | +0.35 | [-0.68, +1.39] |
| same_class_image_0.3/repair_reconstruct | 5 | 53.31 | -0.38 | [-1.11, +0.36] |
| same_class_image_0.3/repair_reconstruct/affected | 5 | 63.75 | -0.07 | [-1.55, +1.41] |
| same_class_image_0.5/baseline | 5 | 57.70 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.5/baseline/affected | 5 | 66.37 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.5/fixed | 5 | 61.99 | +4.28 | [+3.73, +4.83] |
| same_class_image_0.5/fixed/affected | 5 | 75.36 | +9.00 | [+8.28, +9.71] |
| same_class_image_0.5/fixed_plus_clean | 5 | 61.35 | +3.65 | [+2.77, +4.54] |
| same_class_image_0.5/fixed_plus_clean/affected | 5 | 73.16 | +6.79 | [+5.82, +7.77] |
| same_class_image_0.5/repair_both | 5 | 57.31 | -0.39 | [-0.87, +0.09] |
| same_class_image_0.5/repair_both/affected | 5 | 66.20 | -0.17 | [-1.05, +0.71] |
| same_class_image_0.5/repair_reconstruct | 5 | 57.20 | -0.51 | [-1.30, +0.29] |
| same_class_image_0.5/repair_reconstruct/affected | 5 | 65.63 | -0.74 | [-1.68, +0.19] |
| same_class_text_0.1/baseline | 5 | 48.18 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.1/baseline/affected | 5 | 45.51 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.1/fixed | 5 | 49.81 | +1.63 | [+1.01, +2.24] |
| same_class_text_0.1/fixed/affected | 5 | 57.01 | +11.50 | [+8.44, +14.57] |
| same_class_text_0.1/fixed_plus_clean | 5 | 49.48 | +1.29 | [+0.77, +1.81] |
| same_class_text_0.1/fixed_plus_clean/affected | 5 | 52.55 | +7.04 | [+3.24, +10.83] |
| same_class_text_0.1/repair_both | 5 | 47.30 | -0.89 | [-1.93, +0.15] |
| same_class_text_0.1/repair_both/affected | 5 | 46.43 | +0.92 | [-2.62, +4.46] |
| same_class_text_0.1/repair_reconstruct | 5 | 48.31 | +0.13 | [-0.57, +0.82] |
| same_class_text_0.1/repair_reconstruct/affected | 5 | 49.00 | +3.49 | [-0.38, +7.35] |
| same_class_text_0.3/baseline | 5 | 49.03 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.3/baseline/affected | 5 | 49.86 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.3/fixed | 5 | 52.30 | +3.26 | [+2.90, +3.62] |
| same_class_text_0.3/fixed/affected | 5 | 59.85 | +9.98 | [+7.78, +12.19] |
| same_class_text_0.3/fixed_plus_clean | 5 | 51.64 | +2.61 | [+2.15, +3.07] |
| same_class_text_0.3/fixed_plus_clean/affected | 5 | 56.67 | +6.81 | [+5.29, +8.33] |
| same_class_text_0.3/repair_both | 5 | 48.38 | -0.65 | [-1.56, +0.25] |
| same_class_text_0.3/repair_both/affected | 5 | 50.29 | +0.43 | [-2.62, +3.48] |
| same_class_text_0.3/repair_reconstruct | 5 | 48.87 | -0.16 | [-0.85, +0.52] |
| same_class_text_0.3/repair_reconstruct/affected | 5 | 50.78 | +0.92 | [-0.51, +2.34] |
| same_class_text_0.5/baseline | 5 | 50.48 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.5/baseline/affected | 5 | 51.90 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.5/fixed | 5 | 55.73 | +5.25 | [+4.83, +5.67] |
| same_class_text_0.5/fixed/affected | 5 | 61.60 | +9.69 | [+9.40, +9.99] |
| same_class_text_0.5/fixed_plus_clean | 5 | 54.70 | +4.22 | [+3.92, +4.51] |
| same_class_text_0.5/fixed_plus_clean/affected | 5 | 59.07 | +7.17 | [+6.56, +7.78] |
| same_class_text_0.5/repair_both | 5 | 50.18 | -0.30 | [-1.04, +0.43] |
| same_class_text_0.5/repair_both/affected | 5 | 52.33 | +0.43 | [-0.96, +1.82] |
| same_class_text_0.5/repair_reconstruct | 5 | 50.58 | +0.10 | [-0.67, +0.87] |
| same_class_text_0.5/repair_reconstruct/affected | 5 | 52.49 | +0.59 | [-0.58, +1.76] |

### C07. Clean contribution at fixed retrieval

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 48.23 | +0.00 | [+0.00, +0.00] |
| clean_increment | 5 | 49.56 | +0.09 | [-0.15, +0.33] |
| local_tuned_blend | 5 | 49.56 | +1.33 | [+0.74, +1.92] |
| no_clean | 5 | 49.47 | +1.24 | [+0.81, +1.67] |
| tuned_fixed | 5 | 49.04 | +0.80 | [+0.21, +1.40] |
| tuned_rival | 5 | 49.82 | +1.59 | [+1.01, +2.18] |

### C08. Matched memory controls

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| different_class_text_0.3/repair_both | 5 | 31.98 | +0.79 | [-1.13, +2.70] |
| different_class_text_0.3/repair_memory | 5 | 31.89 | +0.70 | [-1.62, +3.02] |
| different_class_text_0.3/repair_random | 5 | 32.06 | +0.87 | [-0.90, +2.64] |
| repair_both | 5 | 47.17 | -1.06 | [-2.25, +0.13] |
| repair_memory | 5 | 47.13 | -1.10 | [-2.51, +0.31] |
| repair_random | 5 | 47.14 | -1.09 | [-2.25, +0.08] |

### C09. Reconstruction and task agreement

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| drop_image_0.3/matched_mse_both_vs_reconstruct | 5 | 38.43 | +0.63 | [-0.98, +2.23] |
| drop_image_0.3/repair_both | 5 | 40.20 | -1.46 | [-3.08, +0.17] |
| drop_image_0.3/repair_reconstruct | 5 | 39.68 | -1.97 | [-3.04, -0.91] |
| drop_image_0.3/repair_task | 5 | 39.84 | -1.82 | [-3.47, -0.17] |
| drop_text_0.3/matched_mse_both_vs_reconstruct | 5 | 39.26 | -0.54 | [-5.19, +4.10] |
| drop_text_0.3/repair_both | 5 | 39.43 | -0.30 | [-2.37, +1.77] |
| drop_text_0.3/repair_reconstruct | 5 | 39.85 | +0.12 | [-0.93, +1.16] |
| drop_text_0.3/repair_task | 5 | 40.57 | +0.84 | [-1.39, +3.07] |

### C10. Frozen split confirmation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 47.67 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/original_clean | 5 | 38.79 | -0.53 | [-1.33, +0.28] |
| reference/original_clean | 5 | 47.27 | -0.41 | [-0.76, -0.05] |
| selected/original_clean | 5 | 47.27 | -0.41 | [-0.76, -0.05] |
| selected_vs_reference | 5 | 47.27 | +0.00 | [+0.00, +0.00] |

### L01. Version comparison

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 48.23 | +0.00 | [+0.00, +0.00] |
| local_interaction | 5 | 48.73 | +0.50 | [+0.00, +0.99] |
| local_residual | 5 | 48.23 | +0.00 | [-0.64, +0.64] |
| original_local | 5 | 48.09 | -0.14 | [-0.52, +0.24] |

### L02. Unimodal and interaction controls

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| concat | 5 | 48.00 | -0.23 | [-0.82, +0.35] |
| image | 5 | 47.67 | -0.56 | [-1.19, +0.07] |
| interaction | 5 | 47.90 | -0.33 | [-0.93, +0.26] |
| interaction_vs_validation_image | 1 | 47.40 | +0.40 | — |
| interaction_vs_validation_text | 4 | 48.02 | -0.04 | [-0.72, +0.64] |
| text | 5 | 48.00 | -0.24 | [-0.57, +0.10] |

### L03. Auxiliary loss by modality dropout

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| auxFalse_dropFalse | 5 | 46.23 | -2.00 | [-3.72, -0.29] |
| auxFalse_dropTrue | 5 | 46.74 | -1.49 | [-2.87, -0.10] |
| auxTrue_dropFalse | 5 | 47.29 | -0.94 | [-2.21, +0.33] |
| auxTrue_dropTrue | 5 | 47.52 | -0.71 | [-1.74, +0.33] |

### L04. Paired interaction intervention

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| different_class_image_0.3/original_pair | 5 | 45.84 | -0.96 | [-2.53, +0.60] |
| different_class_image_0.3/swapped_interaction_only | 5 | 45.74 | -1.06 | [-3.14, +1.03] |
| different_class_text_0.3/original_pair | 5 | 45.36 | +0.07 | [-0.65, +0.78] |
| different_class_text_0.3/swapped_interaction_only | 5 | 45.60 | +0.31 | [-0.54, +1.16] |
| same_class_image_0.3/original_pair | 5 | 45.84 | -0.96 | [-2.53, +0.60] |
| same_class_image_0.3/swapped_interaction_only | 5 | 46.42 | -0.38 | [-2.23, +1.48] |
| same_class_text_0.3/original_pair | 5 | 45.36 | +0.07 | [-0.65, +0.78] |
| same_class_text_0.3/swapped_interaction_only | 5 | 44.68 | -0.61 | [-2.01, +0.80] |

### L05. Equal-coverage Local gates

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| constant | 5 | 47.90 | -0.33 | [-0.93, +0.26] |
| graph_0.1 | 5 | 47.97 | -0.26 | [-0.45, -0.08] |
| graph_0.25 | 5 | 47.95 | -0.28 | [-0.63, +0.08] |
| graph_0.5 | 5 | 47.79 | -0.44 | [-0.99, +0.11] |
| graph_0.75 | 5 | 47.84 | -0.39 | [-0.95, +0.17] |
| random_0.1 | 5 | 48.23 | -0.00 | [-0.17, +0.17] |
| random_0.25 | 5 | 48.08 | -0.15 | [-0.45, +0.16] |
| random_0.5 | 5 | 48.00 | -0.23 | [-0.68, +0.21] |
| random_0.75 | 5 | 48.00 | -0.23 | [-0.68, +0.22] |
| uncertainty_0.1 | 5 | 47.99 | -0.24 | [-0.85, +0.37] |
| uncertainty_0.25 | 5 | 47.90 | -0.33 | [-0.93, +0.26] |
| uncertainty_0.5 | 5 | 47.90 | -0.33 | [-0.93, +0.26] |
| uncertainty_0.75 | 5 | 47.90 | -0.33 | [-0.93, +0.26] |

### L06. Degree and disagreement subgroups

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| agree/concat | 5 | 50.71 | -0.45 | [-1.41, +0.51] |
| agree/image | 5 | 50.15 | -1.01 | [-1.66, -0.36] |
| agree/interaction | 5 | 50.90 | -0.26 | [-0.83, +0.31] |
| agree/text | 5 | 50.33 | -0.83 | [-1.20, -0.47] |
| disagree/concat | 5 | 45.63 | -0.25 | [-0.88, +0.38] |
| disagree/image | 5 | 45.49 | -0.40 | [-1.27, +0.47] |
| disagree/interaction | 5 | 45.50 | -0.39 | [-1.23, +0.45] |
| disagree/text | 5 | 45.95 | +0.06 | [-0.40, +0.53] |
| high_agreement/concat | 5 | 44.76 | +0.14 | [-1.81, +2.08] |
| high_agreement/image | 5 | 44.34 | -0.28 | [-1.97, +1.40] |
| high_agreement/interaction | 5 | 44.82 | +0.20 | [-0.79, +1.20] |
| high_agreement/text | 5 | 44.65 | +0.03 | [-1.23, +1.29] |
| high_degree/concat | 5 | 53.29 | -0.55 | [-1.85, +0.76] |
| high_degree/image | 5 | 52.89 | -0.95 | [-2.08, +0.19] |
| high_degree/interaction | 5 | 53.24 | -0.59 | [-1.48, +0.30] |
| high_degree/text | 5 | 53.34 | -0.50 | [-1.00, +0.01] |
| low_agreement/concat | 5 | 47.49 | -0.56 | [-1.71, +0.60] |
| low_agreement/image | 5 | 47.23 | -0.82 | [-1.96, +0.32] |
| low_agreement/interaction | 5 | 47.27 | -0.78 | [-1.78, +0.22] |
| low_agreement/text | 5 | 47.64 | -0.41 | [-0.84, +0.02] |
| low_degree/concat | 5 | 39.60 | -0.06 | [-1.38, +1.27] |
| low_degree/image | 5 | 39.37 | -0.29 | [-1.24, +0.66] |
| low_degree/interaction | 5 | 39.64 | -0.02 | [-0.86, +0.82] |
| low_degree/text | 5 | 39.55 | -0.11 | [-0.71, +0.50] |

### L07. Residual cap

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| cap_0.4 | 5 | 48.10 | -0.13 | [-0.46, +0.19] |
| cap_1.0 | 5 | 47.52 | -0.71 | [-1.74, +0.33] |
| cap_2.0 | 5 | 47.73 | -0.50 | [-1.22, +0.21] |

### L08. Independent versus joint ranking

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| independent_matched | 5 | 48.15 | -0.08 | [-0.92, +0.76] |
| joint_fixed | 5 | 47.24 | -0.99 | [-2.68, +0.69] |
| joint_rank | 5 | 46.85 | -1.38 | [-1.78, -0.98] |
| local_only_matched | 5 | 46.99 | -1.24 | [-2.93, +0.45] |

### L09. Missing-modality training

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/no_dropout | 5 | 47.29 | -0.94 | [-2.21, +0.33] |
| clean/original | 5 | 48.09 | -0.14 | [-0.52, +0.24] |
| clean/with_dropout | 5 | 47.52 | -0.71 | [-1.74, +0.33] |
| drop_image_0.1/no_dropout | 5 | 46.38 | -1.32 | [-2.54, -0.10] |
| drop_image_0.1/no_dropout/affected | 5 | 39.89 | -2.75 | [-3.79, -1.70] |
| drop_image_0.1/original | 5 | 47.61 | -0.09 | [-0.52, +0.35] |
| drop_image_0.1/original/affected | 5 | 42.81 | +0.17 | [-0.98, +1.31] |
| drop_image_0.1/with_dropout | 5 | 47.00 | -0.69 | [-1.58, +0.20] |
| drop_image_0.1/with_dropout/affected | 5 | 41.22 | -1.42 | [-2.83, +0.00] |
| drop_image_0.3/no_dropout | 5 | 45.07 | -1.71 | [-2.49, -0.93] |
| drop_image_0.3/no_dropout/affected | 5 | 37.83 | -3.82 | [-5.78, -1.86] |
| drop_image_0.3/original | 5 | 46.58 | -0.20 | [-0.70, +0.30] |
| drop_image_0.3/original/affected | 5 | 41.18 | -0.47 | [-0.79, -0.16] |
| drop_image_0.3/with_dropout | 5 | 45.93 | -0.84 | [-1.95, +0.26] |
| drop_image_0.3/with_dropout/affected | 5 | 40.39 | -1.26 | [-3.55, +1.02] |
| drop_image_0.5/no_dropout | 5 | 42.70 | -2.55 | [-3.22, -1.87] |
| drop_image_0.5/no_dropout/affected | 5 | 37.96 | -4.16 | [-4.80, -3.52] |
| drop_image_0.5/original | 5 | 44.81 | -0.43 | [-0.76, -0.11] |
| drop_image_0.5/original/affected | 5 | 41.71 | -0.42 | [-1.12, +0.29] |
| drop_image_0.5/with_dropout | 5 | 44.24 | -1.00 | [-2.05, +0.04] |
| drop_image_0.5/with_dropout/affected | 5 | 40.86 | -1.26 | [-2.80, +0.28] |
| drop_text_0.1/no_dropout | 5 | 46.80 | -0.48 | [-1.49, +0.52] |
| drop_text_0.1/no_dropout/affected | 5 | 38.01 | +0.43 | [-0.50, +1.36] |
| drop_text_0.1/original | 5 | 47.31 | +0.03 | [-0.32, +0.37] |
| drop_text_0.1/original/affected | 5 | 37.84 | +0.26 | [-0.49, +1.01] |
| drop_text_0.1/with_dropout | 5 | 46.88 | -0.40 | [-1.50, +0.69] |
| drop_text_0.1/with_dropout/affected | 5 | 37.86 | +0.28 | [-0.77, +1.33] |
| drop_text_0.3/no_dropout | 5 | 45.02 | -0.88 | [-1.98, +0.21] |
| drop_text_0.3/no_dropout/affected | 5 | 38.16 | -1.57 | [-3.68, +0.54] |
| drop_text_0.3/original | 5 | 45.81 | -0.10 | [-0.29, +0.10] |
| drop_text_0.3/original/affected | 5 | 38.68 | -1.05 | [-2.28, +0.18] |
| drop_text_0.3/with_dropout | 5 | 45.22 | -0.69 | [-1.95, +0.57] |
| drop_text_0.3/with_dropout/affected | 5 | 38.37 | -1.36 | [-3.78, +1.06] |
| drop_text_0.5/no_dropout | 5 | 43.30 | -1.29 | [-2.35, -0.22] |
| drop_text_0.5/no_dropout/affected | 5 | 37.94 | -2.79 | [-3.96, -1.61] |
| drop_text_0.5/original | 5 | 44.42 | -0.16 | [-0.70, +0.37] |
| drop_text_0.5/original/affected | 5 | 40.17 | -0.57 | [-1.39, +0.26] |
| drop_text_0.5/with_dropout | 5 | 43.82 | -0.76 | [-1.62, +0.09] |
| drop_text_0.5/with_dropout/affected | 5 | 38.84 | -1.89 | [-3.03, -0.75] |

### L10. Frozen split confirmation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 47.67 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/local_residual | 5 | 42.95 | -0.67 | [-1.84, +0.49] |
| drop_text_0.3/original_local | 5 | 42.85 | -0.77 | [-1.83, +0.30] |
| reference/original_local | 5 | 47.94 | +0.27 | [-0.32, +0.85] |
| selected/local_residual | 5 | 47.80 | +0.13 | [-0.63, +0.89] |
| selected_vs_reference | 5 | 47.80 | -0.14 | [-0.90, +0.62] |

### R01. Version comparison

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| adaptive | 5 | 48.29 | +0.06 | [-0.11, +0.23] |
| baseline | 5 | 48.23 | +0.00 | [+0.00, +0.00] |
| fixed | 5 | 49.04 | +0.80 | [+0.21, +1.40] |
| legacy | 5 | 49.04 | +0.80 | [+0.21, +1.40] |
| residual | 5 | 49.49 | +1.26 | [+0.65, +1.88] |
| rival | 5 | 49.82 | +1.59 | [+1.01, +2.18] |

### R02. Class prior

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| prior_0.0 | 5 | 48.29 | +0.05 | [-0.71, +0.82] |
| prior_0.25 | 5 | 49.04 | +0.80 | [+0.21, +1.40] |
| prior_0.5 | 5 | 49.60 | +1.37 | [+0.74, +1.99] |

### R03. Balanced rival control

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| balanced_from_rivals | 5 | 43.03 | +4.07 | [+2.75, +5.38] |
| global_from_rivals | 5 | 41.36 | +2.39 | [+1.00, +3.79] |
| rival_native | 5 | 49.82 | +1.59 | [+1.01, +2.18] |
| top_rivals | 5 | 49.82 | +1.59 | [+1.01, +2.18] |

### R04. Adaptive k and abstention

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| adaptive_k | 5 | 48.88 | +0.64 | [-0.04, +1.33] |
| adaptive_k_abstain | 5 | 48.69 | +0.46 | [-0.23, +1.15] |
| adaptive_k_abstain_hub | 5 | 48.67 | +0.44 | [-0.28, +1.15] |
| fixed_k | 5 | 49.04 | +0.80 | [+0.21, +1.40] |

### R05. Equal-coverage gates

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline_uncertainty_0.1 | 5 | 48.58 | +0.35 | [-0.04, +0.73] |
| baseline_uncertainty_0.25 | 5 | 48.98 | +0.75 | [+0.16, +1.35] |
| baseline_uncertainty_0.5 | 5 | 49.04 | +0.80 | [+0.21, +1.40] |
| baseline_uncertainty_0.75 | 5 | 49.04 | +0.80 | [+0.21, +1.40] |
| neighbor_quality_0.1 | 5 | 48.47 | +0.23 | [+0.11, +0.36] |
| neighbor_quality_0.25 | 5 | 48.67 | +0.44 | [+0.15, +0.73] |
| neighbor_quality_0.5 | 5 | 48.44 | +0.21 | [-0.20, +0.63] |
| neighbor_quality_0.75 | 5 | 48.69 | +0.45 | [-0.10, +1.01] |
| random_0.1 | 5 | 48.34 | +0.11 | [-0.02, +0.24] |
| random_0.25 | 5 | 48.38 | +0.15 | [-0.16, +0.46] |
| random_0.5 | 5 | 48.54 | +0.31 | [-0.23, +0.86] |
| random_0.75 | 5 | 48.63 | +0.40 | [-0.36, +1.16] |
| ungated | 5 | 49.04 | +0.80 | [+0.21, +1.40] |

### R06. OOF residual permutation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| label | 5 | 47.06 | -1.18 | [-1.57, -0.78] |
| residual | 5 | 49.49 | +1.26 | [+0.65, +1.88] |
| within_class_permuted | 5 | 49.59 | +1.36 | [+0.70, +2.02] |

### R07. Near, far and global bank

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| far | 5 | 47.84 | -0.56 | [-1.50, +0.38] |
| far_low_degree | 5 | 39.34 | -0.38 | [-1.99, +1.22] |
| global_matched | 5 | 49.33 | +0.92 | [+0.25, +1.59] |
| global_matched_low_degree | 5 | 40.78 | +1.05 | [+0.02, +2.08] |
| near | 5 | 50.42 | +2.02 | [+1.70, +2.34] |
| near_low_degree | 5 | 42.64 | +2.91 | [+1.95, +3.87] |

### R08. Modality fusion

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/by_quality | 5 | 49.23 | +1.00 | [+0.38, +1.62] |
| clean/fixed | 5 | 49.04 | +0.80 | [+0.21, +1.40] |
| clean/image | 5 | 49.02 | +0.79 | [+0.14, +1.45] |
| clean/text | 5 | 48.38 | +0.15 | [-0.65, +0.96] |
| different_class_image_0.3/by_quality | 5 | 40.93 | -1.22 | [-1.63, -0.81] |
| different_class_image_0.3/fixed | 5 | 41.31 | -0.85 | [-1.05, -0.64] |
| different_class_image_0.3/image | 5 | 37.91 | -4.24 | [-4.52, -3.97] |
| different_class_image_0.3/text | 5 | 42.77 | +0.61 | [+0.18, +1.05] |
| different_class_text_0.3/by_quality | 5 | 43.16 | -0.96 | [-1.52, -0.41] |
| different_class_text_0.3/fixed | 5 | 43.57 | -0.55 | [-1.23, +0.13] |
| different_class_text_0.3/image | 5 | 45.65 | +1.53 | [+1.07, +1.98] |
| different_class_text_0.3/text | 5 | 40.59 | -3.53 | [-4.26, -2.80] |

### R09. Projection width

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| 128/baseline | 5 | 45.63 | +0.00 | [+0.00, +0.00] |
| 128/fixed | 5 | 46.34 | +0.71 | [+0.32, +1.11] |
| 128/local_tuned_blend | 5 | 46.78 | +1.16 | [+0.80, +1.51] |
| 128/rival | 5 | 46.93 | +1.30 | [+0.82, +1.78] |
| 256/baseline | 5 | 48.23 | +0.00 | [+0.00, +0.00] |
| 256/fixed | 5 | 49.04 | +0.80 | [+0.21, +1.40] |
| 256/local_tuned_blend | 5 | 49.56 | +1.33 | [+0.74, +1.92] |
| 256/rival | 5 | 49.82 | +1.59 | [+1.01, +2.18] |
| 256_fixed_sample | 5 | 44.76 | +0.56 | [-0.63, +1.76] |
| 512/baseline | 5 | 47.93 | +0.00 | [+0.00, +0.00] |
| 512/fixed | 5 | 49.00 | +1.07 | [+0.52, +1.62] |
| 512/local_tuned_blend | 5 | 48.78 | +0.85 | [+0.31, +1.40] |
| 512/rival | 5 | 48.94 | +1.01 | [+0.37, +1.65] |
| projected_vs_raw_sample | 5 | 44.76 | -1.80 | [-2.06, -1.54] |
| raw_fixed_sample | 5 | 46.56 | +2.36 | [+0.97, +3.76] |

### R10. Frozen split and Movies transfer

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 47.67 | +0.00 | [+0.00, +0.00] |
| movies_frozen_rival | 5 | 49.48 | +0.41 | [-0.29, +1.12] |
| reference/fixed | 5 | 49.06 | +1.39 | [+0.72, +2.06] |
| selected/rival | 5 | 50.59 | +2.92 | [+2.30, +3.53] |
| selected_vs_reference | 5 | 50.59 | +1.53 | [+0.84, +2.21] |

## Reddit-M / qwen / split-42

### C01. Identity and legacy cleaners

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| identity | 5 | 81.51 | +0.00 | [+0.00, +0.00] |
| legacy_cross | 5 | 81.43 | -0.08 | [-0.17, +0.00] |
| legacy_unimodal | 5 | 81.39 | -0.12 | [-0.19, -0.05] |

### C02. Repair training objectives

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| repair_both | 5 | 82.05 | +0.29 | [+0.17, +0.42] |
| repair_reconstruct | 5 | 81.88 | +0.12 | [+0.02, +0.22] |
| repair_task | 5 | 82.24 | +0.48 | [+0.30, +0.66] |

### C03. Shared versus matched half

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| matched_half_without_alignment | 5 | 82.08 | +0.32 | [+0.14, +0.50] |
| repair_both | 5 | 82.05 | +0.29 | [+0.17, +0.42] |
| repair_private | 5 | 82.12 | +0.36 | [+0.20, +0.53] |
| shared_source_without_alignment | 5 | 82.08 | +0.32 | [+0.23, +0.41] |

### C04. Node versus graph-message repair

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| repair_both | 5 | 82.05 | +0.29 | [+0.17, +0.42] |
| repair_both_high_agreement | 5 | 82.01 | +0.35 | [+0.19, +0.51] |
| repair_both_high_degree | 5 | 83.33 | +0.11 | [-0.12, +0.33] |
| repair_both_low_agreement | 5 | 81.45 | +0.17 | [+0.03, +0.32] |
| repair_both_low_degree | 5 | 80.82 | +0.35 | [+0.14, +0.56] |
| repair_messages | 5 | 82.12 | +0.36 | [+0.19, +0.53] |
| repair_messages_high_agreement | 5 | 82.10 | +0.44 | [+0.26, +0.62] |
| repair_messages_high_degree | 5 | 83.40 | +0.18 | [-0.34, +0.70] |
| repair_messages_low_agreement | 5 | 81.52 | +0.23 | [-0.03, +0.50] |
| repair_messages_low_degree | 5 | 80.87 | +0.40 | [+0.17, +0.63] |

### C05. Strength and selective repair

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/always | 5 | 82.05 | +0.29 | [+0.17, +0.42] |
| clean/validation_gate | 5 | 82.06 | +0.30 | [+0.17, +0.42] |
| clean/weak_constant | 5 | 81.95 | +0.19 | [+0.12, +0.26] |
| different_class_image_0.3/always | 5 | 67.60 | -0.40 | [-0.56, -0.24] |
| different_class_image_0.3/validation_gate | 5 | 67.60 | -0.40 | [-0.57, -0.24] |
| different_class_image_0.3/weak_constant | 5 | 67.95 | -0.06 | [-0.18, +0.07] |
| different_class_text_0.3/always | 5 | 77.67 | +0.28 | [+0.08, +0.47] |
| different_class_text_0.3/validation_gate | 5 | 77.67 | +0.28 | [+0.08, +0.47] |
| different_class_text_0.3/weak_constant | 5 | 77.57 | +0.18 | [+0.10, +0.27] |

### C06. Corruption factorial

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| coordinates_image_0.1/baseline | 5 | 81.60 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.1/baseline/affected | 5 | 78.36 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.1/fixed | 5 | 81.66 | +0.05 | [-0.08, +0.19] |
| coordinates_image_0.1/fixed/affected | 5 | 78.91 | +0.54 | [+0.24, +0.84] |
| coordinates_image_0.1/fixed_plus_clean | 5 | 81.88 | +0.28 | [+0.19, +0.36] |
| coordinates_image_0.1/fixed_plus_clean/affected | 5 | 79.05 | +0.69 | [+0.40, +0.97] |
| coordinates_image_0.1/repair_both | 5 | 81.80 | +0.20 | [+0.02, +0.38] |
| coordinates_image_0.1/repair_both/affected | 5 | 78.28 | -0.08 | [-0.58, +0.41] |
| coordinates_image_0.1/repair_reconstruct | 5 | 81.68 | +0.07 | [-0.11, +0.26] |
| coordinates_image_0.1/repair_reconstruct/affected | 5 | 78.34 | -0.02 | [-0.51, +0.46] |
| coordinates_image_0.3/baseline | 5 | 81.32 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.3/baseline/affected | 5 | 79.99 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.3/fixed | 5 | 81.45 | +0.12 | [-0.00, +0.25] |
| coordinates_image_0.3/fixed/affected | 5 | 80.37 | +0.37 | [+0.29, +0.45] |
| coordinates_image_0.3/fixed_plus_clean | 5 | 81.61 | +0.28 | [+0.17, +0.40] |
| coordinates_image_0.3/fixed_plus_clean/affected | 5 | 80.49 | +0.50 | [+0.34, +0.65] |
| coordinates_image_0.3/repair_both | 5 | 81.49 | +0.17 | [+0.01, +0.32] |
| coordinates_image_0.3/repair_both/affected | 5 | 79.93 | -0.07 | [-0.29, +0.16] |
| coordinates_image_0.3/repair_reconstruct | 5 | 81.32 | +0.00 | [-0.14, +0.14] |
| coordinates_image_0.3/repair_reconstruct/affected | 5 | 79.89 | -0.10 | [-0.25, +0.05] |
| coordinates_image_0.5/baseline | 5 | 81.13 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.5/baseline/affected | 5 | 80.33 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.5/fixed | 5 | 81.27 | +0.14 | [+0.07, +0.22] |
| coordinates_image_0.5/fixed/affected | 5 | 80.63 | +0.29 | [+0.19, +0.40] |
| coordinates_image_0.5/fixed_plus_clean | 5 | 81.45 | +0.32 | [+0.24, +0.41] |
| coordinates_image_0.5/fixed_plus_clean/affected | 5 | 80.81 | +0.47 | [+0.32, +0.62] |
| coordinates_image_0.5/repair_both | 5 | 81.27 | +0.14 | [-0.05, +0.33] |
| coordinates_image_0.5/repair_both/affected | 5 | 80.38 | +0.05 | [-0.22, +0.31] |
| coordinates_image_0.5/repair_reconstruct | 5 | 81.16 | +0.02 | [-0.13, +0.18] |
| coordinates_image_0.5/repair_reconstruct/affected | 5 | 80.36 | +0.03 | [-0.17, +0.22] |
| coordinates_text_0.1/baseline | 5 | 81.76 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.1/baseline/affected | 5 | 81.44 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.1/fixed | 5 | 81.77 | +0.01 | [-0.12, +0.14] |
| coordinates_text_0.1/fixed/affected | 5 | 81.51 | +0.07 | [-0.14, +0.28] |
| coordinates_text_0.1/fixed_plus_clean | 5 | 81.98 | +0.22 | [+0.14, +0.29] |
| coordinates_text_0.1/fixed_plus_clean/affected | 5 | 81.64 | +0.21 | [-0.23, +0.64] |
| coordinates_text_0.1/repair_both | 5 | 82.00 | +0.24 | [+0.08, +0.39] |
| coordinates_text_0.1/repair_both/affected | 5 | 81.39 | -0.04 | [-0.36, +0.27] |
| coordinates_text_0.1/repair_reconstruct | 5 | 81.86 | +0.09 | [+0.00, +0.18] |
| coordinates_text_0.1/repair_reconstruct/affected | 5 | 81.59 | +0.15 | [-0.15, +0.45] |
| coordinates_text_0.3/baseline | 5 | 81.66 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.3/baseline/affected | 5 | 81.61 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.3/fixed | 5 | 81.68 | +0.02 | [-0.07, +0.11] |
| coordinates_text_0.3/fixed/affected | 5 | 81.70 | +0.09 | [-0.13, +0.30] |
| coordinates_text_0.3/fixed_plus_clean | 5 | 81.86 | +0.20 | [+0.13, +0.26] |
| coordinates_text_0.3/fixed_plus_clean/affected | 5 | 81.86 | +0.25 | [-0.05, +0.55] |
| coordinates_text_0.3/repair_both | 5 | 81.85 | +0.19 | [+0.06, +0.33] |
| coordinates_text_0.3/repair_both/affected | 5 | 81.73 | +0.12 | [-0.18, +0.42] |
| coordinates_text_0.3/repair_reconstruct | 5 | 81.74 | +0.08 | [-0.09, +0.24] |
| coordinates_text_0.3/repair_reconstruct/affected | 5 | 81.72 | +0.10 | [-0.22, +0.42] |
| coordinates_text_0.5/baseline | 5 | 81.44 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.5/baseline/affected | 5 | 81.06 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.5/fixed | 5 | 81.52 | +0.09 | [+0.01, +0.16] |
| coordinates_text_0.5/fixed/affected | 5 | 81.18 | +0.12 | [-0.01, +0.24] |
| coordinates_text_0.5/fixed_plus_clean | 5 | 81.68 | +0.24 | [+0.16, +0.32] |
| coordinates_text_0.5/fixed_plus_clean/affected | 5 | 81.33 | +0.27 | [+0.08, +0.46] |
| coordinates_text_0.5/repair_both | 5 | 81.71 | +0.27 | [+0.06, +0.48] |
| coordinates_text_0.5/repair_both/affected | 5 | 81.31 | +0.25 | [-0.03, +0.52] |
| coordinates_text_0.5/repair_reconstruct | 5 | 81.56 | +0.12 | [-0.01, +0.25] |
| coordinates_text_0.5/repair_reconstruct/affected | 5 | 81.18 | +0.12 | [-0.08, +0.33] |
| different_class_image_0.1/baseline | 5 | 77.36 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.1/baseline/affected | 5 | 35.33 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.1/fixed | 5 | 77.09 | -0.26 | [-0.43, -0.10] |
| different_class_image_0.1/fixed/affected | 5 | 32.48 | -2.85 | [-3.28, -2.42] |
| different_class_image_0.1/fixed_plus_clean | 5 | 77.33 | -0.02 | [-0.11, +0.06] |
| different_class_image_0.1/fixed_plus_clean/affected | 5 | 33.11 | -2.22 | [-2.47, -1.97] |
| different_class_image_0.1/repair_both | 5 | 77.41 | +0.06 | [-0.17, +0.28] |
| different_class_image_0.1/repair_both/affected | 5 | 33.80 | -1.53 | [-1.93, -1.13] |
| different_class_image_0.1/repair_reconstruct | 5 | 77.27 | -0.09 | [-0.31, +0.13] |
| different_class_image_0.1/repair_reconstruct/affected | 5 | 33.79 | -1.54 | [-2.76, -0.33] |
| different_class_image_0.3/baseline | 5 | 68.01 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.3/baseline/affected | 5 | 35.39 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.3/fixed | 5 | 67.30 | -0.70 | [-0.88, -0.53] |
| different_class_image_0.3/fixed/affected | 5 | 32.98 | -2.41 | [-2.68, -2.15] |
| different_class_image_0.3/fixed_plus_clean | 5 | 67.47 | -0.53 | [-0.68, -0.39] |
| different_class_image_0.3/fixed_plus_clean/affected | 5 | 33.28 | -2.12 | [-2.38, -1.86] |
| different_class_image_0.3/repair_both | 5 | 67.60 | -0.40 | [-0.56, -0.24] |
| different_class_image_0.3/repair_both/affected | 5 | 33.61 | -1.78 | [-2.10, -1.46] |
| different_class_image_0.3/repair_reconstruct | 5 | 67.54 | -0.46 | [-0.74, -0.19] |
| different_class_image_0.3/repair_reconstruct/affected | 5 | 33.92 | -1.48 | [-2.33, -0.62] |
| different_class_image_0.5/baseline | 5 | 58.66 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.5/baseline/affected | 5 | 35.39 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.5/fixed | 5 | 57.52 | -1.14 | [-1.27, -1.01] |
| different_class_image_0.5/fixed/affected | 5 | 33.07 | -2.32 | [-2.46, -2.18] |
| different_class_image_0.5/fixed_plus_clean | 5 | 57.77 | -0.90 | [-1.06, -0.74] |
| different_class_image_0.5/fixed_plus_clean/affected | 5 | 33.46 | -1.93 | [-2.13, -1.73] |
| different_class_image_0.5/repair_both | 5 | 57.96 | -0.71 | [-0.84, -0.57] |
| different_class_image_0.5/repair_both/affected | 5 | 33.84 | -1.55 | [-1.74, -1.35] |
| different_class_image_0.5/repair_reconstruct | 5 | 57.98 | -0.68 | [-1.11, -0.25] |
| different_class_image_0.5/repair_reconstruct/affected | 5 | 34.05 | -1.34 | [-2.22, -0.47] |
| different_class_text_0.1/baseline | 5 | 80.24 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.1/baseline/affected | 5 | 67.90 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.1/fixed | 5 | 80.14 | -0.10 | [-0.22, +0.02] |
| different_class_text_0.1/fixed/affected | 5 | 66.89 | -1.01 | [-1.23, -0.79] |
| different_class_text_0.1/fixed_plus_clean | 5 | 80.43 | +0.19 | [+0.10, +0.28] |
| different_class_text_0.1/fixed_plus_clean/affected | 5 | 67.60 | -0.31 | [-0.45, -0.17] |
| different_class_text_0.1/repair_both | 5 | 80.52 | +0.29 | [+0.10, +0.47] |
| different_class_text_0.1/repair_both/affected | 5 | 68.51 | +0.61 | [+0.25, +0.97] |
| different_class_text_0.1/repair_reconstruct | 5 | 80.36 | +0.13 | [+0.02, +0.23] |
| different_class_text_0.1/repair_reconstruct/affected | 5 | 68.31 | +0.41 | [+0.23, +0.58] |
| different_class_text_0.3/baseline | 5 | 77.39 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/baseline/affected | 5 | 68.43 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/fixed | 5 | 77.11 | -0.28 | [-0.38, -0.18] |
| different_class_text_0.3/fixed/affected | 5 | 67.45 | -0.99 | [-1.13, -0.85] |
| different_class_text_0.3/fixed_plus_clean | 5 | 77.42 | +0.03 | [-0.04, +0.11] |
| different_class_text_0.3/fixed_plus_clean/affected | 5 | 68.00 | -0.44 | [-0.63, -0.24] |
| different_class_text_0.3/repair_both | 5 | 77.67 | +0.28 | [+0.08, +0.47] |
| different_class_text_0.3/repair_both/affected | 5 | 68.76 | +0.32 | [-0.12, +0.77] |
| different_class_text_0.3/repair_reconstruct | 5 | 77.47 | +0.08 | [+0.00, +0.16] |
| different_class_text_0.3/repair_reconstruct/affected | 5 | 68.49 | +0.06 | [-0.09, +0.21] |
| different_class_text_0.5/baseline | 5 | 74.45 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.5/baseline/affected | 5 | 67.93 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.5/fixed | 5 | 74.01 | -0.43 | [-0.50, -0.37] |
| different_class_text_0.5/fixed/affected | 5 | 66.91 | -1.01 | [-1.11, -0.92] |
| different_class_text_0.5/fixed_plus_clean | 5 | 74.31 | -0.13 | [-0.23, -0.04] |
| different_class_text_0.5/fixed_plus_clean/affected | 5 | 67.39 | -0.53 | [-0.69, -0.38] |
| different_class_text_0.5/repair_both | 5 | 74.73 | +0.28 | [+0.21, +0.36] |
| different_class_text_0.5/repair_both/affected | 5 | 68.14 | +0.21 | [+0.01, +0.40] |
| different_class_text_0.5/repair_reconstruct | 5 | 74.49 | +0.04 | [-0.03, +0.12] |
| different_class_text_0.5/repair_reconstruct/affected | 5 | 67.90 | -0.03 | [-0.14, +0.08] |
| drop_image_0.1/baseline | 5 | 80.29 | +0.00 | [+0.00, +0.00] |
| drop_image_0.1/baseline/affected | 5 | 64.93 | +0.00 | [+0.00, +0.00] |
| drop_image_0.1/fixed | 5 | 80.38 | +0.09 | [-0.05, +0.24] |
| drop_image_0.1/fixed/affected | 5 | 65.83 | +0.91 | [+0.72, +1.09] |
| drop_image_0.1/fixed_plus_clean | 5 | 80.57 | +0.28 | [+0.21, +0.36] |
| drop_image_0.1/fixed_plus_clean/affected | 5 | 65.89 | +0.96 | [+0.64, +1.28] |
| drop_image_0.1/repair_both | 5 | 80.51 | +0.22 | [+0.08, +0.36] |
| drop_image_0.1/repair_both/affected | 5 | 64.68 | -0.25 | [-0.93, +0.44] |
| drop_image_0.1/repair_reconstruct | 5 | 80.40 | +0.11 | [-0.06, +0.29] |
| drop_image_0.1/repair_reconstruct/affected | 5 | 65.14 | +0.21 | [-0.06, +0.48] |
| drop_image_0.3/baseline | 5 | 77.26 | +0.00 | [+0.00, +0.00] |
| drop_image_0.3/baseline/affected | 5 | 66.14 | +0.00 | [+0.00, +0.00] |
| drop_image_0.3/fixed | 5 | 77.60 | +0.34 | [+0.22, +0.45] |
| drop_image_0.3/fixed/affected | 5 | 67.26 | +1.12 | [+0.91, +1.34] |
| drop_image_0.3/fixed_plus_clean | 5 | 77.68 | +0.42 | [+0.34, +0.49] |
| drop_image_0.3/fixed_plus_clean/affected | 5 | 67.16 | +1.02 | [+0.79, +1.25] |
| drop_image_0.3/repair_both | 5 | 77.24 | -0.03 | [-0.20, +0.14] |
| drop_image_0.3/repair_both/affected | 5 | 65.49 | -0.65 | [-1.20, -0.11] |
| drop_image_0.3/repair_reconstruct | 5 | 77.18 | -0.08 | [-0.25, +0.09] |
| drop_image_0.3/repair_reconstruct/affected | 5 | 65.78 | -0.36 | [-0.78, +0.06] |
| drop_image_0.5/baseline | 5 | 73.92 | +0.00 | [+0.00, +0.00] |
| drop_image_0.5/baseline/affected | 5 | 65.56 | +0.00 | [+0.00, +0.00] |
| drop_image_0.5/fixed | 5 | 74.41 | +0.49 | [+0.38, +0.61] |
| drop_image_0.5/fixed/affected | 5 | 66.54 | +0.98 | [+0.79, +1.16] |
| drop_image_0.5/fixed_plus_clean | 5 | 74.44 | +0.53 | [+0.46, +0.59] |
| drop_image_0.5/fixed_plus_clean/affected | 5 | 66.48 | +0.92 | [+0.69, +1.14] |
| drop_image_0.5/repair_both | 5 | 73.77 | -0.14 | [-0.33, +0.04] |
| drop_image_0.5/repair_both/affected | 5 | 65.10 | -0.46 | [-0.87, -0.05] |
| drop_image_0.5/repair_reconstruct | 5 | 73.77 | -0.15 | [-0.34, +0.04] |
| drop_image_0.5/repair_reconstruct/affected | 5 | 65.26 | -0.31 | [-0.77, +0.16] |
| drop_text_0.1/baseline | 5 | 81.23 | +0.00 | [+0.00, +0.00] |
| drop_text_0.1/baseline/affected | 5 | 75.14 | +0.00 | [+0.00, +0.00] |
| drop_text_0.1/fixed | 5 | 81.22 | -0.01 | [-0.11, +0.10] |
| drop_text_0.1/fixed/affected | 5 | 74.90 | -0.24 | [-0.52, +0.04] |
| drop_text_0.1/fixed_plus_clean | 5 | 81.48 | +0.25 | [+0.14, +0.36] |
| drop_text_0.1/fixed_plus_clean/affected | 5 | 75.49 | +0.34 | [-0.23, +0.92] |
| drop_text_0.1/repair_both | 5 | 81.52 | +0.29 | [+0.10, +0.49] |
| drop_text_0.1/repair_both/affected | 5 | 75.67 | +0.53 | [-0.14, +1.19] |
| drop_text_0.1/repair_reconstruct | 5 | 81.35 | +0.12 | [+0.07, +0.17] |
| drop_text_0.1/repair_reconstruct/affected | 5 | 75.45 | +0.31 | [-0.13, +0.74] |
| drop_text_0.3/baseline | 5 | 80.00 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/baseline/affected | 5 | 74.91 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/fixed | 5 | 79.91 | -0.09 | [-0.24, +0.06] |
| drop_text_0.3/fixed/affected | 5 | 74.55 | -0.36 | [-0.63, -0.09] |
| drop_text_0.3/fixed_plus_clean | 5 | 80.20 | +0.20 | [+0.08, +0.31] |
| drop_text_0.3/fixed_plus_clean/affected | 5 | 75.07 | +0.16 | [-0.07, +0.40] |
| drop_text_0.3/repair_both | 5 | 80.28 | +0.28 | [+0.13, +0.44] |
| drop_text_0.3/repair_both/affected | 5 | 75.24 | +0.33 | [+0.07, +0.59] |
| drop_text_0.3/repair_reconstruct | 5 | 80.07 | +0.07 | [-0.01, +0.15] |
| drop_text_0.3/repair_reconstruct/affected | 5 | 74.87 | -0.04 | [-0.18, +0.10] |
| drop_text_0.5/baseline | 5 | 78.54 | +0.00 | [+0.00, +0.00] |
| drop_text_0.5/baseline/affected | 5 | 74.39 | +0.00 | [+0.00, +0.00] |
| drop_text_0.5/fixed | 5 | 78.53 | -0.00 | [-0.16, +0.15] |
| drop_text_0.5/fixed/affected | 5 | 74.29 | -0.10 | [-0.38, +0.18] |
| drop_text_0.5/fixed_plus_clean | 5 | 78.82 | +0.28 | [+0.17, +0.39] |
| drop_text_0.5/fixed_plus_clean/affected | 5 | 74.68 | +0.30 | [+0.02, +0.58] |
| drop_text_0.5/repair_both | 5 | 78.86 | +0.32 | [+0.17, +0.48] |
| drop_text_0.5/repair_both/affected | 5 | 74.64 | +0.26 | [-0.10, +0.61] |
| drop_text_0.5/repair_reconstruct | 5 | 78.61 | +0.07 | [-0.03, +0.17] |
| drop_text_0.5/repair_reconstruct/affected | 5 | 74.35 | -0.04 | [-0.21, +0.13] |
| same_class_image_0.1/baseline | 5 | 82.13 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.1/baseline/affected | 5 | 83.71 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.1/fixed | 5 | 82.22 | +0.08 | [-0.05, +0.22] |
| same_class_image_0.1/fixed/affected | 5 | 84.09 | +0.38 | [+0.23, +0.53] |
| same_class_image_0.1/fixed_plus_clean | 5 | 82.43 | +0.30 | [+0.20, +0.40] |
| same_class_image_0.1/fixed_plus_clean/affected | 5 | 84.36 | +0.65 | [+0.31, +1.00] |
| same_class_image_0.1/repair_both | 5 | 82.45 | +0.31 | [+0.11, +0.51] |
| same_class_image_0.1/repair_both/affected | 5 | 84.33 | +0.62 | [+0.41, +0.82] |
| same_class_image_0.1/repair_reconstruct | 5 | 82.25 | +0.12 | [-0.05, +0.28] |
| same_class_image_0.1/repair_reconstruct/affected | 5 | 83.97 | +0.26 | [+0.05, +0.47] |
| same_class_image_0.3/baseline | 5 | 82.60 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.3/baseline/affected | 5 | 84.22 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.3/fixed | 5 | 82.96 | +0.35 | [+0.24, +0.47] |
| same_class_image_0.3/fixed/affected | 5 | 85.22 | +1.00 | [+0.81, +1.19] |
| same_class_image_0.3/fixed_plus_clean | 5 | 83.05 | +0.44 | [+0.35, +0.54] |
| same_class_image_0.3/fixed_plus_clean/affected | 5 | 85.19 | +0.97 | [+0.68, +1.27] |
| same_class_image_0.3/repair_both | 5 | 83.02 | +0.42 | [+0.26, +0.57] |
| same_class_image_0.3/repair_both/affected | 5 | 84.99 | +0.77 | [+0.54, +0.99] |
| same_class_image_0.3/repair_reconstruct | 5 | 82.75 | +0.15 | [-0.02, +0.33] |
| same_class_image_0.3/repair_reconstruct/affected | 5 | 84.63 | +0.41 | [+0.12, +0.70] |
| same_class_image_0.5/baseline | 5 | 83.27 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.5/baseline/affected | 5 | 84.54 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.5/fixed | 5 | 83.80 | +0.53 | [+0.46, +0.60] |
| same_class_image_0.5/fixed/affected | 5 | 85.47 | +0.92 | [+0.73, +1.12] |
| same_class_image_0.5/fixed_plus_clean | 5 | 83.88 | +0.61 | [+0.57, +0.66] |
| same_class_image_0.5/fixed_plus_clean/affected | 5 | 85.54 | +0.99 | [+0.83, +1.16] |
| same_class_image_0.5/repair_both | 5 | 83.71 | +0.44 | [+0.30, +0.57] |
| same_class_image_0.5/repair_both/affected | 5 | 85.17 | +0.63 | [+0.44, +0.81] |
| same_class_image_0.5/repair_reconstruct | 5 | 83.51 | +0.24 | [+0.00, +0.47] |
| same_class_image_0.5/repair_reconstruct/affected | 5 | 84.93 | +0.38 | [+0.01, +0.76] |
| same_class_text_0.1/baseline | 5 | 81.96 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.1/baseline/affected | 5 | 83.57 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.1/fixed | 5 | 82.29 | +0.33 | [+0.22, +0.44] |
| same_class_text_0.1/fixed/affected | 5 | 86.47 | +2.90 | [+2.51, +3.29] |
| same_class_text_0.1/fixed_plus_clean | 5 | 82.38 | +0.42 | [+0.31, +0.53] |
| same_class_text_0.1/fixed_plus_clean/affected | 5 | 85.53 | +1.95 | [+1.49, +2.42] |
| same_class_text_0.1/repair_both | 5 | 82.24 | +0.28 | [+0.08, +0.48] |
| same_class_text_0.1/repair_both/affected | 5 | 83.96 | +0.39 | [-0.10, +0.89] |
| same_class_text_0.1/repair_reconstruct | 5 | 82.04 | +0.08 | [-0.04, +0.20] |
| same_class_text_0.1/repair_reconstruct/affected | 5 | 83.57 | +0.00 | [-0.19, +0.20] |
| same_class_text_0.3/baseline | 5 | 82.48 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.3/baseline/affected | 5 | 84.30 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.3/fixed | 5 | 83.28 | +0.81 | [+0.72, +0.89] |
| same_class_text_0.3/fixed/affected | 5 | 86.78 | +2.48 | [+2.38, +2.58] |
| same_class_text_0.3/fixed_plus_clean | 5 | 83.22 | +0.75 | [+0.70, +0.79] |
| same_class_text_0.3/fixed_plus_clean/affected | 5 | 86.22 | +1.92 | [+1.72, +2.12] |
| same_class_text_0.3/repair_both | 5 | 82.80 | +0.32 | [+0.17, +0.48] |
| same_class_text_0.3/repair_both/affected | 5 | 84.85 | +0.55 | [+0.22, +0.88] |
| same_class_text_0.3/repair_reconstruct | 5 | 82.58 | +0.10 | [+0.03, +0.18] |
| same_class_text_0.3/repair_reconstruct/affected | 5 | 84.48 | +0.18 | [-0.09, +0.45] |
| same_class_text_0.5/baseline | 5 | 82.67 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.5/baseline/affected | 5 | 83.51 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.5/fixed | 5 | 84.02 | +1.35 | [+1.30, +1.41] |
| same_class_text_0.5/fixed/affected | 5 | 86.02 | +2.51 | [+2.43, +2.60] |
| same_class_text_0.5/fixed_plus_clean | 5 | 83.79 | +1.12 | [+1.02, +1.22] |
| same_class_text_0.5/fixed_plus_clean/affected | 5 | 85.49 | +1.98 | [+1.81, +2.15] |
| same_class_text_0.5/repair_both | 5 | 83.24 | +0.57 | [+0.43, +0.71] |
| same_class_text_0.5/repair_both/affected | 5 | 84.32 | +0.81 | [+0.59, +1.04] |
| same_class_text_0.5/repair_reconstruct | 5 | 82.91 | +0.24 | [+0.07, +0.41] |
| same_class_text_0.5/repair_reconstruct/affected | 5 | 83.88 | +0.37 | [+0.09, +0.64] |

### C07. Clean contribution at fixed retrieval

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 81.76 | +0.00 | [+0.00, +0.00] |
| clean_increment | 5 | 82.09 | +0.31 | [+0.26, +0.37] |
| local_tuned_blend | 5 | 82.09 | +0.33 | [+0.28, +0.37] |
| no_clean | 5 | 81.77 | +0.01 | [-0.02, +0.04] |
| tuned_fixed | 5 | 81.79 | +0.03 | [-0.11, +0.17] |
| tuned_rival | 5 | 81.85 | +0.09 | [-0.05, +0.23] |

### C08. Matched memory controls

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| different_class_text_0.3/repair_both | 5 | 68.76 | +0.32 | [-0.12, +0.77] |
| different_class_text_0.3/repair_memory | 5 | 68.75 | +0.32 | [-0.08, +0.71] |
| different_class_text_0.3/repair_random | 5 | 68.79 | +0.35 | [-0.01, +0.72] |
| repair_both | 5 | 82.05 | +0.29 | [+0.17, +0.42] |
| repair_memory | 5 | 82.11 | +0.35 | [+0.26, +0.43] |
| repair_random | 5 | 82.11 | +0.35 | [+0.21, +0.49] |

### C09. Reconstruction and task agreement

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| drop_image_0.3/matched_mse_both_vs_reconstruct | 5 | 62.63 | -0.49 | [-1.15, +0.17] |
| drop_image_0.3/repair_both | 5 | 65.49 | -0.65 | [-1.20, -0.11] |
| drop_image_0.3/repair_reconstruct | 5 | 65.78 | -0.36 | [-0.78, +0.06] |
| drop_image_0.3/repair_task | 5 | 65.52 | -0.63 | [-1.35, +0.10] |
| drop_text_0.3/matched_mse_both_vs_reconstruct | 5 | 73.33 | +0.41 | [+0.17, +0.66] |
| drop_text_0.3/repair_both | 5 | 75.24 | +0.33 | [+0.07, +0.59] |
| drop_text_0.3/repair_reconstruct | 5 | 74.87 | -0.04 | [-0.18, +0.10] |
| drop_text_0.3/repair_task | 5 | 75.40 | +0.49 | [+0.01, +0.98] |

### C10. Frozen split confirmation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 81.98 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/original_clean | 5 | 69.03 | +0.00 | [-0.13, +0.13] |
| different_class_text_0.3/repair_private | 5 | 68.07 | -0.95 | [-1.57, -0.33] |
| reference/original_clean | 5 | 81.76 | -0.22 | [-0.34, -0.10] |
| selected/repair_private | 5 | 82.33 | +0.36 | [+0.22, +0.49] |
| selected_vs_reference | 5 | 82.33 | +0.57 | [+0.36, +0.79] |

### L01. Version comparison

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 81.76 | +0.00 | [+0.00, +0.00] |
| local_interaction | 5 | 82.23 | +0.47 | [+0.32, +0.63] |
| local_residual | 5 | 81.97 | +0.21 | [+0.02, +0.39] |
| original_local | 5 | 81.96 | +0.20 | [+0.14, +0.27] |

### L02. Unimodal and interaction controls

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| concat | 5 | 81.97 | +0.21 | [+0.15, +0.27] |
| image | 5 | 81.98 | +0.22 | [+0.17, +0.26] |
| interaction | 5 | 81.99 | +0.23 | [+0.15, +0.30] |
| interaction_vs_validation_image | 2 | 82.02 | -0.00 | [-0.28, +0.27] |
| interaction_vs_validation_text | 3 | 81.96 | +0.14 | [+0.04, +0.24] |
| text | 5 | 81.83 | +0.07 | [+0.03, +0.11] |

### L03. Auxiliary loss by modality dropout

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| auxFalse_dropFalse | 5 | 81.85 | +0.09 | [-0.12, +0.30] |
| auxFalse_dropTrue | 5 | 81.80 | +0.04 | [-0.17, +0.25] |
| auxTrue_dropFalse | 5 | 82.29 | +0.53 | [+0.24, +0.82] |
| auxTrue_dropTrue | 5 | 82.25 | +0.49 | [+0.32, +0.66] |

### L04. Paired interaction intervention

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| different_class_image_0.3/original_pair | 5 | 81.98 | +0.52 | [+0.31, +0.74] |
| different_class_image_0.3/swapped_interaction_only | 5 | 81.77 | +0.31 | [-0.01, +0.62] |
| different_class_text_0.3/original_pair | 5 | 82.51 | +0.50 | [+0.13, +0.88] |
| different_class_text_0.3/swapped_interaction_only | 5 | 82.12 | +0.12 | [-0.07, +0.31] |
| same_class_image_0.3/original_pair | 5 | 81.98 | +0.52 | [+0.31, +0.74] |
| same_class_image_0.3/swapped_interaction_only | 5 | 81.76 | +0.30 | [+0.05, +0.55] |
| same_class_text_0.3/original_pair | 5 | 82.51 | +0.50 | [+0.13, +0.88] |
| same_class_text_0.3/swapped_interaction_only | 5 | 82.22 | +0.21 | [-0.10, +0.53] |

### L05. Equal-coverage Local gates

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| constant | 5 | 81.99 | +0.23 | [+0.15, +0.30] |
| graph_0.1 | 5 | 81.82 | +0.06 | [+0.03, +0.08] |
| graph_0.25 | 5 | 81.86 | +0.10 | [+0.04, +0.15] |
| graph_0.5 | 5 | 81.90 | +0.14 | [+0.07, +0.22] |
| graph_0.75 | 5 | 81.92 | +0.16 | [+0.12, +0.20] |
| random_0.1 | 5 | 81.77 | +0.01 | [-0.02, +0.05] |
| random_0.25 | 5 | 81.79 | +0.03 | [-0.02, +0.07] |
| random_0.5 | 5 | 81.85 | +0.09 | [+0.04, +0.14] |
| random_0.75 | 5 | 81.93 | +0.17 | [+0.13, +0.21] |
| uncertainty_0.1 | 5 | 81.99 | +0.23 | [+0.15, +0.30] |
| uncertainty_0.25 | 5 | 81.99 | +0.23 | [+0.15, +0.30] |
| uncertainty_0.5 | 5 | 81.99 | +0.23 | [+0.15, +0.30] |
| uncertainty_0.75 | 5 | 81.99 | +0.23 | [+0.15, +0.30] |

### L06. Degree and disagreement subgroups

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| agree/concat | 5 | 85.27 | -0.01 | [-0.13, +0.10] |
| agree/image | 5 | 85.34 | +0.05 | [-0.01, +0.11] |
| agree/interaction | 5 | 85.36 | +0.07 | [-0.20, +0.34] |
| agree/text | 5 | 85.32 | +0.03 | [-0.10, +0.16] |
| disagree/concat | 5 | 78.69 | +0.37 | [+0.26, +0.49] |
| disagree/image | 5 | 78.65 | +0.32 | [+0.26, +0.39] |
| disagree/interaction | 5 | 78.71 | +0.39 | [+0.28, +0.49] |
| disagree/text | 5 | 78.45 | +0.13 | [+0.11, +0.15] |
| high_agreement/concat | 5 | 81.75 | +0.09 | [-0.10, +0.27] |
| high_agreement/image | 5 | 81.79 | +0.13 | [-0.03, +0.29] |
| high_agreement/interaction | 5 | 81.81 | +0.14 | [-0.11, +0.40] |
| high_agreement/text | 5 | 81.78 | +0.12 | [+0.08, +0.16] |
| high_degree/concat | 5 | 83.27 | +0.05 | [-0.10, +0.19] |
| high_degree/image | 5 | 83.34 | +0.12 | [-0.03, +0.27] |
| high_degree/interaction | 5 | 83.28 | +0.07 | [-0.10, +0.24] |
| high_degree/text | 5 | 83.24 | +0.02 | [-0.10, +0.14] |
| low_agreement/concat | 5 | 81.57 | +0.29 | [+0.16, +0.41] |
| low_agreement/image | 5 | 81.58 | +0.30 | [+0.20, +0.39] |
| low_agreement/interaction | 5 | 81.57 | +0.29 | [+0.15, +0.43] |
| low_agreement/text | 5 | 81.30 | +0.02 | [-0.05, +0.09] |
| low_degree/concat | 5 | 80.76 | +0.29 | [+0.21, +0.37] |
| low_degree/image | 5 | 80.73 | +0.26 | [+0.15, +0.37] |
| low_degree/interaction | 5 | 80.78 | +0.31 | [+0.24, +0.38] |
| low_degree/text | 5 | 80.59 | +0.11 | [+0.04, +0.19] |

### L07. Residual cap

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| cap_0.4 | 5 | 82.27 | +0.51 | [+0.41, +0.61] |
| cap_1.0 | 5 | 82.25 | +0.49 | [+0.32, +0.66] |
| cap_2.0 | 5 | 82.09 | +0.33 | [+0.16, +0.49] |

### L08. Independent versus joint ranking

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| independent_matched | 5 | 82.23 | +0.47 | [+0.29, +0.65] |
| joint_fixed | 5 | 82.26 | +0.50 | [+0.30, +0.69] |
| joint_rank | 5 | 82.26 | +0.51 | [+0.36, +0.65] |
| local_only_matched | 5 | 82.15 | +0.39 | [+0.20, +0.57] |

### L09. Missing-modality training

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/no_dropout | 5 | 82.29 | +0.53 | [+0.24, +0.82] |
| clean/original | 5 | 81.96 | +0.20 | [+0.14, +0.27] |
| clean/with_dropout | 5 | 82.25 | +0.49 | [+0.32, +0.66] |
| drop_image_0.1/no_dropout | 5 | 80.85 | +0.56 | [+0.33, +0.80] |
| drop_image_0.1/no_dropout/affected | 5 | 65.83 | +0.90 | [+0.55, +1.24] |
| drop_image_0.1/original | 5 | 80.44 | +0.15 | [+0.09, +0.21] |
| drop_image_0.1/original/affected | 5 | 64.80 | -0.13 | [-0.40, +0.15] |
| drop_image_0.1/with_dropout | 5 | 80.82 | +0.53 | [+0.38, +0.69] |
| drop_image_0.1/with_dropout/affected | 5 | 65.92 | +1.00 | [+0.83, +1.16] |
| drop_image_0.3/no_dropout | 5 | 77.80 | +0.54 | [+0.37, +0.71] |
| drop_image_0.3/no_dropout/affected | 5 | 66.63 | +0.48 | [+0.29, +0.68] |
| drop_image_0.3/original | 5 | 77.30 | +0.04 | [-0.02, +0.10] |
| drop_image_0.3/original/affected | 5 | 65.87 | -0.27 | [-0.52, -0.02] |
| drop_image_0.3/with_dropout | 5 | 77.78 | +0.51 | [+0.33, +0.70] |
| drop_image_0.3/with_dropout/affected | 5 | 66.66 | +0.52 | [+0.33, +0.70] |
| drop_image_0.5/no_dropout | 5 | 74.57 | +0.66 | [+0.43, +0.88] |
| drop_image_0.5/no_dropout/affected | 5 | 66.39 | +0.83 | [+0.51, +1.14] |
| drop_image_0.5/original | 5 | 73.87 | -0.05 | [-0.13, +0.03] |
| drop_image_0.5/original/affected | 5 | 65.21 | -0.36 | [-0.54, -0.18] |
| drop_image_0.5/with_dropout | 5 | 74.51 | +0.60 | [+0.34, +0.86] |
| drop_image_0.5/with_dropout/affected | 5 | 66.32 | +0.76 | [+0.39, +1.13] |
| drop_text_0.1/no_dropout | 5 | 81.74 | +0.52 | [+0.26, +0.77] |
| drop_text_0.1/no_dropout/affected | 5 | 76.02 | +0.87 | [+0.37, +1.38] |
| drop_text_0.1/original | 5 | 81.39 | +0.16 | [+0.06, +0.25] |
| drop_text_0.1/original/affected | 5 | 75.31 | +0.17 | [-0.37, +0.70] |
| drop_text_0.1/with_dropout | 5 | 81.72 | +0.49 | [+0.41, +0.57] |
| drop_text_0.1/with_dropout/affected | 5 | 75.99 | +0.85 | [+0.14, +1.56] |
| drop_text_0.3/no_dropout | 5 | 80.53 | +0.53 | [+0.31, +0.76] |
| drop_text_0.3/no_dropout/affected | 5 | 75.45 | +0.54 | [+0.32, +0.75] |
| drop_text_0.3/original | 5 | 80.17 | +0.17 | [+0.09, +0.25] |
| drop_text_0.3/original/affected | 5 | 74.94 | +0.03 | [-0.26, +0.33] |
| drop_text_0.3/with_dropout | 5 | 80.49 | +0.49 | [+0.40, +0.59] |
| drop_text_0.3/with_dropout/affected | 5 | 75.51 | +0.60 | [+0.39, +0.81] |
| drop_text_0.5/no_dropout | 5 | 79.13 | +0.59 | [+0.39, +0.80] |
| drop_text_0.5/no_dropout/affected | 5 | 75.02 | +0.63 | [+0.44, +0.82] |
| drop_text_0.5/original | 5 | 78.66 | +0.12 | [+0.05, +0.19] |
| drop_text_0.5/original/affected | 5 | 74.32 | -0.07 | [-0.25, +0.10] |
| drop_text_0.5/with_dropout | 5 | 79.07 | +0.54 | [+0.43, +0.65] |
| drop_text_0.5/with_dropout/affected | 5 | 75.09 | +0.70 | [+0.54, +0.86] |

### L10. Frozen split confirmation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 81.98 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/local_interaction | 5 | 75.42 | +0.85 | [+0.49, +1.21] |
| drop_text_0.3/original_local | 5 | 74.60 | +0.03 | [-0.35, +0.41] |
| reference/original_local | 5 | 82.15 | +0.17 | [+0.11, +0.23] |
| selected/local_interaction | 5 | 82.30 | +0.32 | [+0.22, +0.41] |
| selected_vs_reference | 5 | 82.30 | +0.14 | [+0.07, +0.22] |

### R01. Version comparison

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| adaptive | 5 | 81.78 | +0.02 | [+0.00, +0.04] |
| baseline | 5 | 81.76 | +0.00 | [+0.00, +0.00] |
| fixed | 5 | 81.79 | +0.03 | [-0.11, +0.17] |
| legacy | 5 | 81.79 | +0.03 | [-0.11, +0.17] |
| residual | 5 | 81.79 | +0.03 | [+0.01, +0.06] |
| rival | 5 | 81.85 | +0.09 | [-0.05, +0.23] |

### R02. Class prior

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| prior_0.0 | 5 | 81.78 | +0.02 | [-0.12, +0.15] |
| prior_0.25 | 5 | 81.79 | +0.03 | [-0.11, +0.17] |
| prior_0.5 | 5 | 81.81 | +0.05 | [-0.06, +0.17] |

### R03. Balanced rival control

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| balanced_from_rivals | 5 | 52.91 | +1.65 | [+1.05, +2.25] |
| global_from_rivals | 5 | 52.54 | +1.28 | [+0.82, +1.74] |
| rival_native | 5 | 81.85 | +0.09 | [-0.05, +0.23] |
| top_rivals | 5 | 81.85 | +0.09 | [-0.05, +0.23] |

### R04. Adaptive k and abstention

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| adaptive_k | 5 | 81.72 | -0.04 | [-0.13, +0.05] |
| adaptive_k_abstain | 5 | 81.37 | -0.39 | [-0.52, -0.26] |
| adaptive_k_abstain_hub | 5 | 81.41 | -0.35 | [-0.48, -0.21] |
| fixed_k | 5 | 81.79 | +0.03 | [-0.11, +0.17] |

### R05. Equal-coverage gates

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline_uncertainty_0.1 | 5 | 81.80 | +0.04 | [-0.10, +0.17] |
| baseline_uncertainty_0.25 | 5 | 81.79 | +0.03 | [-0.11, +0.17] |
| baseline_uncertainty_0.5 | 5 | 81.79 | +0.03 | [-0.11, +0.17] |
| baseline_uncertainty_0.75 | 5 | 81.79 | +0.03 | [-0.11, +0.17] |
| neighbor_quality_0.1 | 5 | 81.76 | +0.00 | [-0.00, +0.01] |
| neighbor_quality_0.25 | 5 | 81.78 | +0.02 | [+0.01, +0.03] |
| neighbor_quality_0.5 | 5 | 81.82 | +0.06 | [+0.02, +0.09] |
| neighbor_quality_0.75 | 5 | 81.77 | +0.01 | [-0.07, +0.08] |
| random_0.1 | 5 | 81.73 | -0.03 | [-0.05, -0.01] |
| random_0.25 | 5 | 81.74 | -0.02 | [-0.06, +0.02] |
| random_0.5 | 5 | 81.73 | -0.03 | [-0.10, +0.04] |
| random_0.75 | 5 | 81.77 | +0.01 | [-0.10, +0.11] |
| ungated | 5 | 81.79 | +0.03 | [-0.11, +0.17] |

### R06. OOF residual permutation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| label | 5 | 81.80 | +0.04 | [+0.02, +0.06] |
| residual | 5 | 81.79 | +0.03 | [+0.01, +0.06] |
| within_class_permuted | 5 | 81.79 | +0.03 | [+0.02, +0.05] |

### R07. Near, far and global bank

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| far | 5 | 82.32 | -0.24 | [-0.35, -0.14] |
| far_low_degree | 5 | 81.12 | -0.21 | [-0.34, -0.08] |
| global_matched | 5 | 82.40 | -0.16 | [-0.27, -0.05] |
| global_matched_low_degree | 5 | 81.20 | -0.13 | [-0.25, -0.01] |
| near | 5 | 83.73 | +1.16 | [+0.99, +1.33] |
| near_low_degree | 5 | 82.88 | +1.55 | [+1.43, +1.67] |

### R08. Modality fusion

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/by_quality | 5 | 81.82 | +0.07 | [-0.09, +0.22] |
| clean/fixed | 5 | 81.79 | +0.03 | [-0.11, +0.17] |
| clean/image | 5 | 81.66 | -0.10 | [-0.20, -0.00] |
| clean/text | 5 | 81.73 | -0.03 | [-0.07, +0.00] |
| different_class_image_0.3/by_quality | 5 | 67.21 | -0.80 | [-0.96, -0.63] |
| different_class_image_0.3/fixed | 5 | 67.30 | -0.70 | [-0.88, -0.53] |
| different_class_image_0.3/image | 5 | 66.11 | -1.90 | [-2.08, -1.72] |
| different_class_image_0.3/text | 5 | 68.30 | +0.30 | [+0.19, +0.41] |
| different_class_text_0.3/by_quality | 5 | 77.08 | -0.31 | [-0.40, -0.21] |
| different_class_text_0.3/fixed | 5 | 77.11 | -0.28 | [-0.38, -0.18] |
| different_class_text_0.3/image | 5 | 77.50 | +0.11 | [+0.02, +0.19] |
| different_class_text_0.3/text | 5 | 76.32 | -1.07 | [-1.12, -1.03] |

### R09. Projection width

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| 128/baseline | 5 | 79.61 | +0.00 | [+0.00, +0.00] |
| 128/fixed | 5 | 79.65 | +0.04 | [-0.09, +0.17] |
| 128/local_tuned_blend | 5 | 80.50 | +0.89 | [+0.77, +1.00] |
| 128/rival | 5 | 79.96 | +0.35 | [+0.28, +0.41] |
| 256/baseline | 5 | 81.76 | +0.00 | [+0.00, +0.00] |
| 256/fixed | 5 | 81.79 | +0.03 | [-0.11, +0.17] |
| 256/local_tuned_blend | 5 | 82.09 | +0.33 | [+0.28, +0.37] |
| 256/rival | 5 | 81.85 | +0.09 | [-0.05, +0.23] |
| 256_fixed_sample | 5 | 81.47 | +0.74 | [+0.21, +1.28] |
| 512/baseline | 5 | 83.02 | +0.00 | [+0.00, +0.00] |
| 512/fixed | 5 | 82.98 | -0.03 | [-0.13, +0.06] |
| 512/local_tuned_blend | 5 | 83.26 | +0.24 | [+0.08, +0.40] |
| 512/rival | 5 | 83.07 | +0.05 | [-0.05, +0.16] |
| projected_vs_raw_sample | 5 | 81.47 | +0.27 | [-0.28, +0.83] |
| raw_fixed_sample | 5 | 81.19 | +0.47 | [+0.32, +0.62] |

### R10. Frozen split and Movies transfer

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 81.98 | +0.00 | [+0.00, +0.00] |
| movies_frozen_rival | 5 | 82.22 | +0.24 | [+0.13, +0.36] |
| reference/fixed | 5 | 81.98 | +0.00 | [-0.09, +0.10] |
| selected/adaptive | 5 | 82.05 | +0.07 | [+0.01, +0.14] |
| selected_vs_reference | 5 | 82.05 | +0.07 | [-0.05, +0.19] |

## Reddit-M / roberta-clip / split-42

### C01. Identity and legacy cleaners

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| identity | 5 | 82.05 | +0.00 | [+0.00, +0.00] |
| legacy_cross | 5 | 82.02 | -0.03 | [-0.09, +0.03] |
| legacy_unimodal | 5 | 82.04 | -0.01 | [-0.10, +0.08] |

### C02. Repair training objectives

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| repair_both | 5 | 82.05 | -0.09 | [-0.27, +0.09] |
| repair_reconstruct | 5 | 82.02 | -0.11 | [-0.29, +0.06] |
| repair_task | 5 | 82.06 | -0.07 | [-0.24, +0.09] |

### C03. Shared versus matched half

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| matched_half_without_alignment | 5 | 82.03 | -0.10 | [-0.26, +0.06] |
| repair_both | 5 | 82.05 | -0.09 | [-0.27, +0.09] |
| repair_private | 5 | 82.04 | -0.09 | [-0.26, +0.07] |
| shared_source_without_alignment | 5 | 82.06 | -0.08 | [-0.25, +0.09] |

### C04. Node versus graph-message repair

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| repair_both | 5 | 82.05 | -0.09 | [-0.27, +0.09] |
| repair_both_high_agreement | 5 | 81.61 | -0.09 | [-0.42, +0.23] |
| repair_both_high_degree | 5 | 82.93 | -0.03 | [-0.29, +0.23] |
| repair_both_low_agreement | 5 | 81.98 | -0.06 | [-0.18, +0.05] |
| repair_both_low_degree | 5 | 80.94 | -0.15 | [-0.35, +0.05] |
| repair_messages | 5 | 82.01 | -0.12 | [-0.28, +0.04] |
| repair_messages_high_agreement | 5 | 81.61 | -0.09 | [-0.45, +0.26] |
| repair_messages_high_degree | 5 | 82.93 | -0.03 | [-0.35, +0.29] |
| repair_messages_low_agreement | 5 | 81.92 | -0.12 | [-0.18, -0.06] |
| repair_messages_low_degree | 5 | 80.91 | -0.18 | [-0.35, -0.01] |

### C05. Strength and selective repair

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/always | 5 | 82.05 | -0.09 | [-0.27, +0.09] |
| clean/validation_gate | 5 | 82.05 | -0.09 | [-0.27, +0.09] |
| clean/weak_constant | 5 | 82.14 | +0.00 | [-0.05, +0.06] |
| different_class_image_0.3/always | 5 | 65.97 | -0.31 | [-0.71, +0.10] |
| different_class_image_0.3/validation_gate | 5 | 65.97 | -0.31 | [-0.71, +0.10] |
| different_class_image_0.3/weak_constant | 5 | 66.21 | -0.06 | [-0.19, +0.06] |
| different_class_text_0.3/always | 5 | 77.95 | -0.15 | [-0.22, -0.07] |
| different_class_text_0.3/validation_gate | 5 | 77.95 | -0.15 | [-0.22, -0.07] |
| different_class_text_0.3/weak_constant | 5 | 78.11 | +0.01 | [-0.04, +0.06] |

### C06. Corruption factorial

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| coordinates_image_0.1/baseline | 5 | 82.00 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.1/baseline/affected | 5 | 80.22 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.1/fixed | 5 | 82.24 | +0.25 | [+0.16, +0.34] |
| coordinates_image_0.1/fixed/affected | 5 | 80.64 | +0.42 | [+0.15, +0.68] |
| coordinates_image_0.1/fixed_plus_clean | 5 | 82.22 | +0.22 | [+0.05, +0.40] |
| coordinates_image_0.1/fixed_plus_clean/affected | 5 | 80.76 | +0.54 | [+0.14, +0.95] |
| coordinates_image_0.1/repair_both | 5 | 81.87 | -0.13 | [-0.31, +0.05] |
| coordinates_image_0.1/repair_both/affected | 5 | 79.81 | -0.41 | [-0.96, +0.15] |
| coordinates_image_0.1/repair_reconstruct | 5 | 81.83 | -0.17 | [-0.38, +0.05] |
| coordinates_image_0.1/repair_reconstruct/affected | 5 | 79.72 | -0.50 | [-1.35, +0.36] |
| coordinates_image_0.3/baseline | 5 | 81.65 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.3/baseline/affected | 5 | 80.73 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.3/fixed | 5 | 81.93 | +0.28 | [+0.17, +0.39] |
| coordinates_image_0.3/fixed/affected | 5 | 81.11 | +0.38 | [+0.27, +0.49] |
| coordinates_image_0.3/fixed_plus_clean | 5 | 81.90 | +0.26 | [+0.10, +0.42] |
| coordinates_image_0.3/fixed_plus_clean/affected | 5 | 81.15 | +0.43 | [+0.31, +0.54] |
| coordinates_image_0.3/repair_both | 5 | 81.51 | -0.13 | [-0.32, +0.05] |
| coordinates_image_0.3/repair_both/affected | 5 | 80.53 | -0.20 | [-0.46, +0.06] |
| coordinates_image_0.3/repair_reconstruct | 5 | 81.49 | -0.15 | [-0.32, +0.02] |
| coordinates_image_0.3/repair_reconstruct/affected | 5 | 80.46 | -0.27 | [-0.64, +0.10] |
| coordinates_image_0.5/baseline | 5 | 81.43 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.5/baseline/affected | 5 | 80.93 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.5/fixed | 5 | 81.64 | +0.22 | [+0.13, +0.31] |
| coordinates_image_0.5/fixed/affected | 5 | 81.15 | +0.22 | [+0.13, +0.30] |
| coordinates_image_0.5/fixed_plus_clean | 5 | 81.67 | +0.24 | [+0.14, +0.34] |
| coordinates_image_0.5/fixed_plus_clean/affected | 5 | 81.20 | +0.27 | [+0.23, +0.30] |
| coordinates_image_0.5/repair_both | 5 | 81.30 | -0.13 | [-0.30, +0.04] |
| coordinates_image_0.5/repair_both/affected | 5 | 80.74 | -0.20 | [-0.38, -0.01] |
| coordinates_image_0.5/repair_reconstruct | 5 | 81.30 | -0.12 | [-0.31, +0.06] |
| coordinates_image_0.5/repair_reconstruct/affected | 5 | 80.70 | -0.24 | [-0.55, +0.08] |
| coordinates_text_0.1/baseline | 5 | 82.14 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.1/baseline/affected | 5 | 81.88 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.1/fixed | 5 | 82.37 | +0.23 | [+0.10, +0.35] |
| coordinates_text_0.1/fixed/affected | 5 | 82.48 | +0.59 | [+0.16, +1.03] |
| coordinates_text_0.1/fixed_plus_clean | 5 | 82.35 | +0.21 | [+0.05, +0.38] |
| coordinates_text_0.1/fixed_plus_clean/affected | 5 | 82.37 | +0.48 | [+0.19, +0.78] |
| coordinates_text_0.1/repair_both | 5 | 82.03 | -0.11 | [-0.29, +0.06] |
| coordinates_text_0.1/repair_both/affected | 5 | 81.72 | -0.16 | [-0.81, +0.49] |
| coordinates_text_0.1/repair_reconstruct | 5 | 82.04 | -0.11 | [-0.28, +0.07] |
| coordinates_text_0.1/repair_reconstruct/affected | 5 | 81.99 | +0.10 | [-0.11, +0.32] |
| coordinates_text_0.3/baseline | 5 | 82.07 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.3/baseline/affected | 5 | 82.52 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.3/fixed | 5 | 82.25 | +0.19 | [+0.09, +0.28] |
| coordinates_text_0.3/fixed/affected | 5 | 82.78 | +0.26 | [+0.09, +0.44] |
| coordinates_text_0.3/fixed_plus_clean | 5 | 82.27 | +0.21 | [+0.01, +0.40] |
| coordinates_text_0.3/fixed_plus_clean/affected | 5 | 82.93 | +0.40 | [+0.34, +0.47] |
| coordinates_text_0.3/repair_both | 5 | 81.93 | -0.14 | [-0.34, +0.07] |
| coordinates_text_0.3/repair_both/affected | 5 | 82.35 | -0.18 | [-0.31, -0.04] |
| coordinates_text_0.3/repair_reconstruct | 5 | 81.97 | -0.10 | [-0.26, +0.07] |
| coordinates_text_0.3/repair_reconstruct/affected | 5 | 82.57 | +0.04 | [-0.16, +0.24] |
| coordinates_text_0.5/baseline | 5 | 81.98 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.5/baseline/affected | 5 | 81.92 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.5/fixed | 5 | 82.15 | +0.16 | [+0.00, +0.32] |
| coordinates_text_0.5/fixed/affected | 5 | 82.06 | +0.14 | [-0.03, +0.31] |
| coordinates_text_0.5/fixed_plus_clean | 5 | 82.15 | +0.16 | [+0.05, +0.28] |
| coordinates_text_0.5/fixed_plus_clean/affected | 5 | 82.14 | +0.22 | [+0.06, +0.38] |
| coordinates_text_0.5/repair_both | 5 | 81.81 | -0.17 | [-0.28, -0.06] |
| coordinates_text_0.5/repair_both/affected | 5 | 81.64 | -0.28 | [-0.42, -0.14] |
| coordinates_text_0.5/repair_reconstruct | 5 | 81.89 | -0.10 | [-0.22, +0.02] |
| coordinates_text_0.5/repair_reconstruct/affected | 5 | 81.80 | -0.12 | [-0.23, -0.01] |
| different_class_image_0.1/baseline | 5 | 77.05 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.1/baseline/affected | 5 | 30.86 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.1/fixed | 5 | 77.09 | +0.04 | [-0.07, +0.15] |
| different_class_image_0.1/fixed/affected | 5 | 29.07 | -1.80 | [-2.46, -1.13] |
| different_class_image_0.1/fixed_plus_clean | 5 | 77.08 | +0.03 | [-0.18, +0.23] |
| different_class_image_0.1/fixed_plus_clean/affected | 5 | 29.39 | -1.48 | [-2.20, -0.75] |
| different_class_image_0.1/repair_both | 5 | 76.85 | -0.21 | [-0.44, +0.03] |
| different_class_image_0.1/repair_both/affected | 5 | 29.81 | -1.05 | [-2.23, +0.13] |
| different_class_image_0.1/repair_reconstruct | 5 | 76.73 | -0.33 | [-0.63, -0.03] |
| different_class_image_0.1/repair_reconstruct/affected | 5 | 28.95 | -1.91 | [-4.30, +0.47] |
| different_class_image_0.3/baseline | 5 | 66.28 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.3/baseline/affected | 5 | 29.83 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.3/fixed | 5 | 65.97 | -0.30 | [-0.40, -0.20] |
| different_class_image_0.3/fixed/affected | 5 | 28.22 | -1.61 | [-1.85, -1.37] |
| different_class_image_0.3/fixed_plus_clean | 5 | 66.04 | -0.24 | [-0.47, -0.00] |
| different_class_image_0.3/fixed_plus_clean/affected | 5 | 28.55 | -1.28 | [-1.67, -0.90] |
| different_class_image_0.3/repair_both | 5 | 65.97 | -0.31 | [-0.71, +0.10] |
| different_class_image_0.3/repair_both/affected | 5 | 28.97 | -0.86 | [-1.89, +0.18] |
| different_class_image_0.3/repair_reconstruct | 5 | 65.71 | -0.57 | [-1.13, -0.00] |
| different_class_image_0.3/repair_reconstruct/affected | 5 | 28.13 | -1.70 | [-3.56, +0.17] |
| different_class_image_0.5/baseline | 5 | 55.27 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.5/baseline/affected | 5 | 28.69 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.5/fixed | 5 | 54.69 | -0.59 | [-0.65, -0.53] |
| different_class_image_0.5/fixed/affected | 5 | 27.25 | -1.43 | [-1.51, -1.35] |
| different_class_image_0.5/fixed_plus_clean | 5 | 54.82 | -0.46 | [-0.70, -0.21] |
| different_class_image_0.5/fixed_plus_clean/affected | 5 | 27.52 | -1.16 | [-1.49, -0.84] |
| different_class_image_0.5/repair_both | 5 | 54.91 | -0.37 | [-0.91, +0.18] |
| different_class_image_0.5/repair_both/affected | 5 | 27.98 | -0.71 | [-1.59, +0.18] |
| different_class_image_0.5/repair_reconstruct | 5 | 54.54 | -0.74 | [-1.62, +0.15] |
| different_class_image_0.5/repair_reconstruct/affected | 5 | 27.17 | -1.52 | [-3.28, +0.24] |
| different_class_text_0.1/baseline | 5 | 80.87 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.1/baseline/affected | 5 | 70.55 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.1/fixed | 5 | 80.53 | -0.34 | [-0.47, -0.21] |
| different_class_text_0.1/fixed/affected | 5 | 65.87 | -4.68 | [-4.96, -4.41] |
| different_class_text_0.1/fixed_plus_clean | 5 | 80.73 | -0.15 | [-0.29, -0.01] |
| different_class_text_0.1/fixed_plus_clean/affected | 5 | 67.60 | -2.95 | [-3.27, -2.64] |
| different_class_text_0.1/repair_both | 5 | 80.71 | -0.16 | [-0.31, -0.01] |
| different_class_text_0.1/repair_both/affected | 5 | 70.06 | -0.49 | [-1.30, +0.32] |
| different_class_text_0.1/repair_reconstruct | 5 | 80.70 | -0.18 | [-0.34, -0.01] |
| different_class_text_0.1/repair_reconstruct/affected | 5 | 70.16 | -0.39 | [-0.69, -0.09] |
| different_class_text_0.3/baseline | 5 | 78.10 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/baseline/affected | 5 | 70.37 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/fixed | 5 | 76.80 | -1.29 | [-1.39, -1.20] |
| different_class_text_0.3/fixed/affected | 5 | 65.94 | -4.42 | [-4.58, -4.27] |
| different_class_text_0.3/fixed_plus_clean | 5 | 77.28 | -0.82 | [-0.96, -0.69] |
| different_class_text_0.3/fixed_plus_clean/affected | 5 | 67.48 | -2.88 | [-3.13, -2.64] |
| different_class_text_0.3/repair_both | 5 | 77.95 | -0.15 | [-0.22, -0.07] |
| different_class_text_0.3/repair_both/affected | 5 | 70.05 | -0.32 | [-0.67, +0.03] |
| different_class_text_0.3/repair_reconstruct | 5 | 77.91 | -0.19 | [-0.27, -0.10] |
| different_class_text_0.3/repair_reconstruct/affected | 5 | 70.06 | -0.31 | [-0.61, -0.01] |
| different_class_text_0.5/baseline | 5 | 75.52 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.5/baseline/affected | 5 | 69.69 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.5/fixed | 5 | 73.36 | -2.16 | [-2.27, -2.04] |
| different_class_text_0.5/fixed/affected | 5 | 65.34 | -4.35 | [-4.45, -4.25] |
| different_class_text_0.5/fixed_plus_clean | 5 | 74.15 | -1.37 | [-1.44, -1.31] |
| different_class_text_0.5/fixed_plus_clean/affected | 5 | 66.93 | -2.76 | [-2.94, -2.59] |
| different_class_text_0.5/repair_both | 5 | 75.39 | -0.13 | [-0.16, -0.10] |
| different_class_text_0.5/repair_both/affected | 5 | 69.45 | -0.24 | [-0.48, -0.01] |
| different_class_text_0.5/repair_reconstruct | 5 | 75.36 | -0.16 | [-0.25, -0.08] |
| different_class_text_0.5/repair_reconstruct/affected | 5 | 69.44 | -0.25 | [-0.48, -0.03] |
| drop_image_0.1/baseline | 5 | 80.50 | +0.00 | [+0.00, +0.00] |
| drop_image_0.1/baseline/affected | 5 | 64.42 | +0.00 | [+0.00, +0.00] |
| drop_image_0.1/fixed | 5 | 80.74 | +0.24 | [+0.15, +0.33] |
| drop_image_0.1/fixed/affected | 5 | 64.95 | +0.53 | [+0.34, +0.72] |
| drop_image_0.1/fixed_plus_clean | 5 | 80.80 | +0.30 | [+0.16, +0.43] |
| drop_image_0.1/fixed_plus_clean/affected | 5 | 65.55 | +1.12 | [+0.93, +1.32] |
| drop_image_0.1/repair_both | 5 | 80.37 | -0.13 | [-0.26, +0.00] |
| drop_image_0.1/repair_both/affected | 5 | 64.22 | -0.20 | [-0.77, +0.37] |
| drop_image_0.1/repair_reconstruct | 5 | 80.29 | -0.21 | [-0.39, -0.04] |
| drop_image_0.1/repair_reconstruct/affected | 5 | 63.79 | -0.63 | [-1.27, +0.00] |
| drop_image_0.3/baseline | 5 | 77.26 | +0.00 | [+0.00, +0.00] |
| drop_image_0.3/baseline/affected | 5 | 65.83 | +0.00 | [+0.00, +0.00] |
| drop_image_0.3/fixed | 5 | 77.39 | +0.13 | [+0.07, +0.20] |
| drop_image_0.3/fixed/affected | 5 | 65.72 | -0.10 | [-0.29, +0.08] |
| drop_image_0.3/fixed_plus_clean | 5 | 77.57 | +0.31 | [+0.19, +0.44] |
| drop_image_0.3/fixed_plus_clean/affected | 5 | 66.35 | +0.52 | [+0.16, +0.88] |
| drop_image_0.3/repair_both | 5 | 76.95 | -0.31 | [-0.51, -0.11] |
| drop_image_0.3/repair_both/affected | 5 | 65.01 | -0.81 | [-1.53, -0.10] |
| drop_image_0.3/repair_reconstruct | 5 | 76.87 | -0.39 | [-0.54, -0.24] |
| drop_image_0.3/repair_reconstruct/affected | 5 | 64.76 | -1.06 | [-1.74, -0.39] |
| drop_image_0.5/baseline | 5 | 73.64 | +0.00 | [+0.00, +0.00] |
| drop_image_0.5/baseline/affected | 5 | 65.07 | +0.00 | [+0.00, +0.00] |
| drop_image_0.5/fixed | 5 | 73.52 | -0.12 | [-0.21, -0.03] |
| drop_image_0.5/fixed/affected | 5 | 64.61 | -0.47 | [-0.59, -0.34] |
| drop_image_0.5/fixed_plus_clean | 5 | 73.87 | +0.23 | [+0.16, +0.30] |
| drop_image_0.5/fixed_plus_clean/affected | 5 | 65.27 | +0.20 | [+0.04, +0.35] |
| drop_image_0.5/repair_both | 5 | 73.18 | -0.46 | [-0.76, -0.15] |
| drop_image_0.5/repair_both/affected | 5 | 64.24 | -0.83 | [-1.49, -0.17] |
| drop_image_0.5/repair_reconstruct | 5 | 73.12 | -0.52 | [-0.82, -0.23] |
| drop_image_0.5/repair_reconstruct/affected | 5 | 64.04 | -1.03 | [-1.73, -0.34] |
| drop_text_0.1/baseline | 5 | 81.71 | +0.00 | [+0.00, +0.00] |
| drop_text_0.1/baseline/affected | 5 | 76.29 | +0.00 | [+0.00, +0.00] |
| drop_text_0.1/fixed | 5 | 81.81 | +0.10 | [-0.02, +0.21] |
| drop_text_0.1/fixed/affected | 5 | 76.12 | -0.17 | [-0.40, +0.06] |
| drop_text_0.1/fixed_plus_clean | 5 | 81.87 | +0.16 | [-0.00, +0.32] |
| drop_text_0.1/fixed_plus_clean/affected | 5 | 76.31 | +0.02 | [-0.18, +0.23] |
| drop_text_0.1/repair_both | 5 | 81.61 | -0.10 | [-0.30, +0.09] |
| drop_text_0.1/repair_both/affected | 5 | 76.16 | -0.13 | [-0.38, +0.12] |
| drop_text_0.1/repair_reconstruct | 5 | 81.61 | -0.10 | [-0.28, +0.07] |
| drop_text_0.1/repair_reconstruct/affected | 5 | 76.51 | +0.22 | [-0.05, +0.50] |
| drop_text_0.3/baseline | 5 | 80.66 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/baseline/affected | 5 | 76.51 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/fixed | 5 | 80.52 | -0.14 | [-0.29, +0.01] |
| drop_text_0.3/fixed/affected | 5 | 76.37 | -0.14 | [-0.33, +0.05] |
| drop_text_0.3/fixed_plus_clean | 5 | 80.66 | +0.00 | [-0.20, +0.20] |
| drop_text_0.3/fixed_plus_clean/affected | 5 | 76.67 | +0.16 | [-0.08, +0.40] |
| drop_text_0.3/repair_both | 5 | 80.58 | -0.08 | [-0.32, +0.15] |
| drop_text_0.3/repair_both/affected | 5 | 76.59 | +0.08 | [-0.31, +0.47] |
| drop_text_0.3/repair_reconstruct | 5 | 80.57 | -0.09 | [-0.26, +0.08] |
| drop_text_0.3/repair_reconstruct/affected | 5 | 76.63 | +0.12 | [-0.33, +0.56] |
| drop_text_0.5/baseline | 5 | 79.45 | +0.00 | [+0.00, +0.00] |
| drop_text_0.5/baseline/affected | 5 | 75.89 | +0.00 | [+0.00, +0.00] |
| drop_text_0.5/fixed | 5 | 79.19 | -0.26 | [-0.42, -0.10] |
| drop_text_0.5/fixed/affected | 5 | 75.69 | -0.20 | [-0.32, -0.08] |
| drop_text_0.5/fixed_plus_clean | 5 | 79.37 | -0.08 | [-0.24, +0.08] |
| drop_text_0.5/fixed_plus_clean/affected | 5 | 75.93 | +0.04 | [-0.10, +0.19] |
| drop_text_0.5/repair_both | 5 | 79.42 | -0.02 | [-0.17, +0.12] |
| drop_text_0.5/repair_both/affected | 5 | 75.93 | +0.04 | [-0.24, +0.32] |
| drop_text_0.5/repair_reconstruct | 5 | 79.43 | -0.02 | [-0.22, +0.18] |
| drop_text_0.5/repair_reconstruct/affected | 5 | 75.92 | +0.03 | [-0.31, +0.36] |
| same_class_image_0.1/baseline | 5 | 82.59 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.1/baseline/affected | 5 | 85.29 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.1/fixed | 5 | 82.92 | +0.33 | [+0.22, +0.43] |
| same_class_image_0.1/fixed/affected | 5 | 86.65 | +1.37 | [+1.01, +1.72] |
| same_class_image_0.1/fixed_plus_clean | 5 | 82.84 | +0.25 | [+0.09, +0.41] |
| same_class_image_0.1/fixed_plus_clean/affected | 5 | 86.17 | +0.88 | [+0.44, +1.32] |
| same_class_image_0.1/repair_both | 5 | 82.47 | -0.12 | [-0.28, +0.04] |
| same_class_image_0.1/repair_both/affected | 5 | 85.13 | -0.16 | [-0.41, +0.08] |
| same_class_image_0.1/repair_reconstruct | 5 | 82.43 | -0.16 | [-0.28, -0.04] |
| same_class_image_0.1/repair_reconstruct/affected | 5 | 84.95 | -0.34 | [-0.95, +0.27] |
| same_class_image_0.3/baseline | 5 | 83.41 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.3/baseline/affected | 5 | 86.14 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.3/fixed | 5 | 83.99 | +0.58 | [+0.47, +0.69] |
| same_class_image_0.3/fixed/affected | 5 | 87.53 | +1.39 | [+1.19, +1.58] |
| same_class_image_0.3/fixed_plus_clean | 5 | 83.85 | +0.44 | [+0.28, +0.61] |
| same_class_image_0.3/fixed_plus_clean/affected | 5 | 87.21 | +1.07 | [+0.82, +1.31] |
| same_class_image_0.3/repair_both | 5 | 83.32 | -0.09 | [-0.26, +0.08] |
| same_class_image_0.3/repair_both/affected | 5 | 86.12 | -0.02 | [-0.15, +0.10] |
| same_class_image_0.3/repair_reconstruct | 5 | 83.31 | -0.10 | [-0.21, +0.01] |
| same_class_image_0.3/repair_reconstruct/affected | 5 | 86.03 | -0.11 | [-0.44, +0.22] |
| same_class_image_0.5/baseline | 5 | 84.25 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.5/baseline/affected | 5 | 86.23 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.5/fixed | 5 | 85.04 | +0.79 | [+0.68, +0.90] |
| same_class_image_0.5/fixed/affected | 5 | 87.62 | +1.38 | [+1.25, +1.52] |
| same_class_image_0.5/fixed_plus_clean | 5 | 84.87 | +0.62 | [+0.51, +0.72] |
| same_class_image_0.5/fixed_plus_clean/affected | 5 | 87.30 | +1.06 | [+0.92, +1.20] |
| same_class_image_0.5/repair_both | 5 | 84.20 | -0.05 | [-0.21, +0.12] |
| same_class_image_0.5/repair_both/affected | 5 | 86.26 | +0.02 | [-0.05, +0.10] |
| same_class_image_0.5/repair_reconstruct | 5 | 84.21 | -0.04 | [-0.22, +0.13] |
| same_class_image_0.5/repair_reconstruct/affected | 5 | 86.20 | -0.04 | [-0.32, +0.25] |
| same_class_text_0.1/baseline | 5 | 82.47 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.1/baseline/affected | 5 | 84.69 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.1/fixed | 5 | 83.33 | +0.85 | [+0.73, +0.97] |
| same_class_text_0.1/fixed/affected | 5 | 91.12 | +6.43 | [+6.13, +6.74] |
| same_class_text_0.1/fixed_plus_clean | 5 | 83.15 | +0.68 | [+0.51, +0.84] |
| same_class_text_0.1/fixed_plus_clean/affected | 5 | 89.44 | +4.75 | [+4.45, +5.05] |
| same_class_text_0.1/repair_both | 5 | 82.33 | -0.15 | [-0.40, +0.10] |
| same_class_text_0.1/repair_both/affected | 5 | 84.37 | -0.32 | [-0.73, +0.10] |
| same_class_text_0.1/repair_reconstruct | 5 | 82.30 | -0.17 | [-0.36, +0.01] |
| same_class_text_0.1/repair_reconstruct/affected | 5 | 84.20 | -0.49 | [-0.98, +0.00] |
| same_class_text_0.3/baseline | 5 | 82.74 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.3/baseline/affected | 5 | 84.60 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.3/fixed | 5 | 84.83 | +2.09 | [+1.98, +2.20] |
| same_class_text_0.3/fixed/affected | 5 | 91.03 | +6.43 | [+6.37, +6.50] |
| same_class_text_0.3/fixed_plus_clean | 5 | 84.27 | +1.53 | [+1.37, +1.68] |
| same_class_text_0.3/fixed_plus_clean/affected | 5 | 89.20 | +4.61 | [+4.47, +4.75] |
| same_class_text_0.3/repair_both | 5 | 82.59 | -0.15 | [-0.37, +0.07] |
| same_class_text_0.3/repair_both/affected | 5 | 84.35 | -0.25 | [-0.61, +0.11] |
| same_class_text_0.3/repair_reconstruct | 5 | 82.58 | -0.17 | [-0.30, -0.03] |
| same_class_text_0.3/repair_reconstruct/affected | 5 | 84.31 | -0.29 | [-0.50, -0.08] |
| same_class_text_0.5/baseline | 5 | 83.30 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.5/baseline/affected | 5 | 84.47 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.5/fixed | 5 | 86.61 | +3.32 | [+3.25, +3.38] |
| same_class_text_0.5/fixed/affected | 5 | 90.82 | +6.36 | [+6.30, +6.41] |
| same_class_text_0.5/fixed_plus_clean | 5 | 85.66 | +2.36 | [+2.25, +2.48] |
| same_class_text_0.5/fixed_plus_clean/affected | 5 | 89.00 | +4.53 | [+4.38, +4.68] |
| same_class_text_0.5/repair_both | 5 | 83.16 | -0.14 | [-0.29, +0.01] |
| same_class_text_0.5/repair_both/affected | 5 | 84.24 | -0.23 | [-0.47, +0.00] |
| same_class_text_0.5/repair_reconstruct | 5 | 83.12 | -0.18 | [-0.30, -0.05] |
| same_class_text_0.5/repair_reconstruct/affected | 5 | 84.14 | -0.33 | [-0.52, -0.14] |

### C07. Clean contribution at fixed retrieval

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 82.14 | +0.00 | [+0.00, +0.00] |
| clean_increment | 5 | 82.25 | -0.05 | [-0.16, +0.05] |
| local_tuned_blend | 5 | 82.25 | +0.11 | [-0.01, +0.24] |
| no_clean | 5 | 82.30 | +0.17 | [+0.12, +0.21] |
| tuned_fixed | 5 | 82.39 | +0.26 | [+0.14, +0.37] |
| tuned_rival | 5 | 82.39 | +0.26 | [+0.17, +0.35] |

### C08. Matched memory controls

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| different_class_text_0.3/repair_both | 5 | 70.05 | -0.32 | [-0.67, +0.03] |
| different_class_text_0.3/repair_memory | 5 | 69.95 | -0.42 | [-0.64, -0.20] |
| different_class_text_0.3/repair_random | 5 | 70.11 | -0.25 | [-0.49, -0.01] |
| repair_both | 5 | 82.05 | -0.09 | [-0.27, +0.09] |
| repair_memory | 5 | 82.08 | -0.05 | [-0.19, +0.08] |
| repair_random | 5 | 82.02 | -0.11 | [-0.29, +0.07] |

### C09. Reconstruction and task agreement

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| drop_image_0.3/matched_mse_both_vs_reconstruct | 5 | 63.72 | +0.15 | [-0.41, +0.70] |
| drop_image_0.3/repair_both | 5 | 65.01 | -0.81 | [-1.53, -0.10] |
| drop_image_0.3/repair_reconstruct | 5 | 64.76 | -1.06 | [-1.74, -0.39] |
| drop_image_0.3/repair_task | 5 | 65.20 | -0.63 | [-1.04, -0.22] |
| drop_text_0.3/matched_mse_both_vs_reconstruct | 5 | 75.69 | +0.10 | [-0.16, +0.36] |
| drop_text_0.3/repair_both | 5 | 76.59 | +0.08 | [-0.31, +0.47] |
| drop_text_0.3/repair_reconstruct | 5 | 76.63 | +0.12 | [-0.33, +0.56] |
| drop_text_0.3/repair_task | 5 | 76.72 | +0.21 | [+0.01, +0.41] |

### C10. Frozen split confirmation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 82.43 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/original_clean | 5 | 70.80 | +0.18 | [+0.08, +0.28] |
| different_class_text_0.3/repair_both | 5 | 70.15 | -0.46 | [-0.73, -0.20] |
| reference/original_clean | 5 | 82.20 | -0.23 | [-0.30, -0.16] |
| selected/repair_both | 5 | 82.50 | +0.07 | [-0.04, +0.18] |
| selected_vs_reference | 5 | 82.50 | +0.30 | [+0.20, +0.41] |

### L01. Version comparison

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 82.14 | +0.00 | [+0.00, +0.00] |
| local_interaction | 5 | 82.41 | +0.28 | [+0.15, +0.41] |
| local_residual | 5 | 82.15 | +0.02 | [-0.15, +0.19] |
| original_local | 5 | 82.21 | +0.07 | [-0.08, +0.23] |

### L02. Unimodal and interaction controls

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| concat | 5 | 82.19 | +0.05 | [-0.07, +0.18] |
| image | 5 | 82.24 | +0.11 | [+0.03, +0.18] |
| interaction | 5 | 82.19 | +0.06 | [+0.01, +0.10] |
| interaction_vs_validation_image | 4 | 82.18 | -0.05 | [-0.12, +0.02] |
| interaction_vs_validation_text | 1 | 82.24 | -0.01 | — |
| text | 5 | 82.20 | +0.07 | [+0.04, +0.09] |

### L03. Auxiliary loss by modality dropout

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| auxFalse_dropFalse | 5 | 82.11 | -0.03 | [-0.09, +0.04] |
| auxFalse_dropTrue | 5 | 82.10 | -0.03 | [-0.24, +0.17] |
| auxTrue_dropFalse | 5 | 82.31 | +0.18 | [+0.03, +0.32] |
| auxTrue_dropTrue | 5 | 82.41 | +0.28 | [+0.15, +0.41] |

### L04. Paired interaction intervention

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| different_class_image_0.3/original_pair | 5 | 82.51 | +0.15 | [+0.02, +0.28] |
| different_class_image_0.3/swapped_interaction_only | 5 | 82.45 | +0.10 | [-0.06, +0.26] |
| different_class_text_0.3/original_pair | 5 | 83.17 | +0.35 | [-0.02, +0.72] |
| different_class_text_0.3/swapped_interaction_only | 5 | 82.87 | +0.05 | [-0.16, +0.26] |
| same_class_image_0.3/original_pair | 5 | 82.51 | +0.15 | [+0.02, +0.28] |
| same_class_image_0.3/swapped_interaction_only | 5 | 82.28 | -0.07 | [-0.35, +0.21] |
| same_class_text_0.3/original_pair | 5 | 83.17 | +0.35 | [-0.02, +0.72] |
| same_class_text_0.3/swapped_interaction_only | 5 | 82.87 | +0.04 | [-0.11, +0.19] |

### L05. Equal-coverage Local gates

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| constant | 5 | 82.19 | +0.06 | [+0.01, +0.10] |
| graph_0.1 | 5 | 82.14 | +0.01 | [-0.02, +0.04] |
| graph_0.25 | 5 | 82.19 | +0.05 | [+0.00, +0.10] |
| graph_0.5 | 5 | 82.22 | +0.08 | [+0.00, +0.16] |
| graph_0.75 | 5 | 82.21 | +0.07 | [+0.02, +0.12] |
| random_0.1 | 5 | 82.15 | +0.01 | [-0.01, +0.04] |
| random_0.25 | 5 | 82.17 | +0.04 | [+0.00, +0.07] |
| random_0.5 | 5 | 82.20 | +0.06 | [+0.00, +0.12] |
| random_0.75 | 5 | 82.20 | +0.06 | [+0.02, +0.11] |
| uncertainty_0.1 | 5 | 82.19 | +0.06 | [+0.01, +0.10] |
| uncertainty_0.25 | 5 | 82.19 | +0.06 | [+0.01, +0.10] |
| uncertainty_0.5 | 5 | 82.19 | +0.06 | [+0.01, +0.10] |
| uncertainty_0.75 | 5 | 82.19 | +0.06 | [+0.01, +0.10] |

### L06. Degree and disagreement subgroups

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| agree/concat | 5 | 85.50 | -0.14 | [-0.36, +0.09] |
| agree/image | 5 | 85.55 | -0.09 | [-0.27, +0.08] |
| agree/interaction | 5 | 85.58 | -0.06 | [-0.42, +0.29] |
| agree/text | 5 | 85.65 | +0.01 | [-0.10, +0.12] |
| disagree/concat | 5 | 79.67 | +0.08 | [-0.08, +0.25] |
| disagree/image | 5 | 79.73 | +0.15 | [+0.03, +0.27] |
| disagree/interaction | 5 | 79.68 | +0.10 | [-0.03, +0.23] |
| disagree/text | 5 | 79.68 | +0.10 | [+0.04, +0.16] |
| high_agreement/concat | 5 | 81.66 | -0.05 | [-0.16, +0.07] |
| high_agreement/image | 5 | 81.78 | +0.08 | [-0.05, +0.21] |
| high_agreement/interaction | 5 | 81.65 | -0.05 | [-0.17, +0.08] |
| high_agreement/text | 5 | 81.74 | +0.03 | [-0.03, +0.10] |
| high_degree/concat | 5 | 82.97 | +0.01 | [-0.18, +0.21] |
| high_degree/image | 5 | 83.04 | +0.08 | [-0.00, +0.16] |
| high_degree/interaction | 5 | 82.94 | -0.02 | [-0.16, +0.12] |
| high_degree/text | 5 | 83.04 | +0.08 | [+0.03, +0.13] |
| low_agreement/concat | 5 | 82.20 | +0.16 | [-0.03, +0.34] |
| low_agreement/image | 5 | 82.18 | +0.14 | [+0.04, +0.24] |
| low_agreement/interaction | 5 | 82.23 | +0.18 | [+0.04, +0.32] |
| low_agreement/text | 5 | 82.16 | +0.11 | [+0.06, +0.16] |
| low_degree/concat | 5 | 81.15 | +0.06 | [-0.06, +0.18] |
| low_degree/image | 5 | 81.19 | +0.11 | [+0.02, +0.19] |
| low_degree/interaction | 5 | 81.19 | +0.10 | [+0.03, +0.17] |
| low_degree/text | 5 | 81.16 | +0.08 | [+0.04, +0.12] |

### L07. Residual cap

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| cap_0.4 | 5 | 82.29 | +0.16 | [-0.04, +0.36] |
| cap_1.0 | 5 | 82.41 | +0.28 | [+0.15, +0.41] |
| cap_2.0 | 5 | 82.23 | +0.10 | [+0.02, +0.17] |

### L08. Independent versus joint ranking

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| independent_matched | 5 | 82.44 | +0.31 | [+0.21, +0.40] |
| joint_fixed | 5 | 82.36 | +0.23 | [+0.12, +0.33] |
| joint_rank | 5 | 82.35 | +0.21 | [+0.11, +0.30] |
| local_only_matched | 5 | 82.27 | +0.13 | [-0.02, +0.28] |

### L09. Missing-modality training

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/no_dropout | 5 | 82.31 | +0.18 | [+0.03, +0.32] |
| clean/original | 5 | 82.21 | +0.07 | [-0.08, +0.23] |
| clean/with_dropout | 5 | 82.41 | +0.28 | [+0.15, +0.41] |
| drop_image_0.1/no_dropout | 5 | 80.67 | +0.17 | [+0.02, +0.31] |
| drop_image_0.1/no_dropout/affected | 5 | 64.87 | +0.45 | [-0.16, +1.07] |
| drop_image_0.1/original | 5 | 80.57 | +0.07 | [-0.04, +0.18] |
| drop_image_0.1/original/affected | 5 | 64.44 | +0.02 | [-0.17, +0.21] |
| drop_image_0.1/with_dropout | 5 | 80.76 | +0.25 | [+0.14, +0.36] |
| drop_image_0.1/with_dropout/affected | 5 | 64.90 | +0.48 | [-0.10, +1.06] |
| drop_image_0.3/no_dropout | 5 | 77.33 | +0.07 | [+0.02, +0.12] |
| drop_image_0.3/no_dropout/affected | 5 | 65.58 | -0.25 | [-0.54, +0.05] |
| drop_image_0.3/original | 5 | 77.24 | -0.02 | [-0.08, +0.04] |
| drop_image_0.3/original/affected | 5 | 65.57 | -0.26 | [-0.30, -0.21] |
| drop_image_0.3/with_dropout | 5 | 77.41 | +0.15 | [+0.04, +0.26] |
| drop_image_0.3/with_dropout/affected | 5 | 65.62 | -0.21 | [-0.63, +0.22] |
| drop_image_0.5/no_dropout | 5 | 73.58 | -0.06 | [-0.16, +0.03] |
| drop_image_0.5/no_dropout/affected | 5 | 64.79 | -0.29 | [-0.44, -0.13] |
| drop_image_0.5/original | 5 | 73.49 | -0.14 | [-0.25, -0.04] |
| drop_image_0.5/original/affected | 5 | 64.71 | -0.36 | [-0.45, -0.28] |
| drop_image_0.5/with_dropout | 5 | 73.67 | +0.03 | [-0.10, +0.15] |
| drop_image_0.5/with_dropout/affected | 5 | 64.91 | -0.16 | [-0.35, +0.03] |
| drop_text_0.1/no_dropout | 5 | 81.91 | +0.20 | [+0.07, +0.33] |
| drop_text_0.1/no_dropout/affected | 5 | 76.85 | +0.56 | [+0.14, +0.97] |
| drop_text_0.1/original | 5 | 81.78 | +0.07 | [-0.03, +0.17] |
| drop_text_0.1/original/affected | 5 | 76.36 | +0.07 | [-0.27, +0.41] |
| drop_text_0.1/with_dropout | 5 | 81.96 | +0.25 | [+0.13, +0.37] |
| drop_text_0.1/with_dropout/affected | 5 | 76.75 | +0.46 | [+0.00, +0.92] |
| drop_text_0.3/no_dropout | 5 | 80.90 | +0.24 | [-0.01, +0.48] |
| drop_text_0.3/no_dropout/affected | 5 | 76.85 | +0.34 | [+0.05, +0.63] |
| drop_text_0.3/original | 5 | 80.64 | -0.03 | [-0.14, +0.09] |
| drop_text_0.3/original/affected | 5 | 76.31 | -0.20 | [-0.33, -0.08] |
| drop_text_0.3/with_dropout | 5 | 80.89 | +0.22 | [+0.08, +0.36] |
| drop_text_0.3/with_dropout/affected | 5 | 76.71 | +0.20 | [-0.04, +0.45] |
| drop_text_0.5/no_dropout | 5 | 79.68 | +0.23 | [+0.06, +0.40] |
| drop_text_0.5/no_dropout/affected | 5 | 76.24 | +0.35 | [+0.12, +0.57] |
| drop_text_0.5/original | 5 | 79.44 | -0.00 | [-0.16, +0.15] |
| drop_text_0.5/original/affected | 5 | 75.80 | -0.08 | [-0.20, +0.03] |
| drop_text_0.5/with_dropout | 5 | 79.69 | +0.25 | [+0.08, +0.41] |
| drop_text_0.5/with_dropout/affected | 5 | 76.20 | +0.31 | [+0.03, +0.58] |

### L10. Frozen split confirmation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 82.43 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/original_local | 5 | 76.01 | -0.08 | [-0.43, +0.26] |
| reference/original_local | 5 | 82.53 | +0.10 | [+0.03, +0.17] |
| selected/original_local | 5 | 82.53 | +0.10 | [+0.03, +0.17] |
| selected_vs_reference | 5 | 82.53 | +0.00 | [+0.00, +0.00] |

### R01. Version comparison

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| adaptive | 5 | 82.24 | +0.11 | [+0.06, +0.15] |
| baseline | 5 | 82.14 | +0.00 | [+0.00, +0.00] |
| fixed | 5 | 82.39 | +0.26 | [+0.14, +0.37] |
| legacy | 5 | 82.39 | +0.26 | [+0.14, +0.37] |
| residual | 5 | 82.19 | +0.05 | [-0.05, +0.15] |
| rival | 5 | 82.39 | +0.26 | [+0.17, +0.35] |

### R02. Class prior

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| prior_0.0 | 5 | 82.38 | +0.25 | [+0.16, +0.33] |
| prior_0.25 | 5 | 82.39 | +0.26 | [+0.12, +0.39] |
| prior_0.5 | 5 | 82.39 | +0.26 | [+0.14, +0.37] |

### R03. Balanced rival control

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| balanced_from_rivals | 5 | 38.27 | -1.99 | [-3.16, -0.82] |
| global_from_rivals | 5 | 41.89 | +1.63 | [+0.62, +2.65] |
| rival_native | 5 | 82.39 | +0.26 | [+0.17, +0.35] |
| top_rivals | 5 | 82.39 | +0.26 | [+0.17, +0.35] |

### R04. Adaptive k and abstention

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| adaptive_k | 5 | 82.40 | +0.26 | [+0.17, +0.36] |
| adaptive_k_abstain | 5 | 82.41 | +0.28 | [+0.17, +0.39] |
| adaptive_k_abstain_hub | 5 | 82.41 | +0.28 | [+0.20, +0.36] |
| fixed_k | 5 | 82.39 | +0.26 | [+0.14, +0.37] |

### R05. Equal-coverage gates

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline_uncertainty_0.1 | 5 | 82.41 | +0.27 | [+0.14, +0.40] |
| baseline_uncertainty_0.25 | 5 | 82.39 | +0.26 | [+0.14, +0.37] |
| baseline_uncertainty_0.5 | 5 | 82.39 | +0.26 | [+0.14, +0.37] |
| baseline_uncertainty_0.75 | 5 | 82.39 | +0.26 | [+0.14, +0.37] |
| neighbor_quality_0.1 | 5 | 82.15 | +0.02 | [+0.00, +0.03] |
| neighbor_quality_0.25 | 5 | 82.19 | +0.06 | [+0.03, +0.08] |
| neighbor_quality_0.5 | 5 | 82.21 | +0.07 | [+0.05, +0.10] |
| neighbor_quality_0.75 | 5 | 82.26 | +0.12 | [+0.05, +0.19] |
| random_0.1 | 5 | 82.13 | -0.01 | [-0.05, +0.03] |
| random_0.25 | 5 | 82.16 | +0.03 | [-0.05, +0.10] |
| random_0.5 | 5 | 82.22 | +0.09 | [-0.01, +0.18] |
| random_0.75 | 5 | 82.29 | +0.15 | [+0.04, +0.27] |
| ungated | 5 | 82.39 | +0.26 | [+0.14, +0.37] |

### R06. OOF residual permutation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| label | 5 | 82.27 | +0.14 | [+0.08, +0.19] |
| residual | 5 | 82.19 | +0.05 | [-0.05, +0.15] |
| within_class_permuted | 5 | 82.24 | +0.11 | [+0.02, +0.19] |

### R07. Near, far and global bank

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| far | 5 | 82.61 | -0.24 | [-0.36, -0.12] |
| far_low_degree | 5 | 81.73 | -0.25 | [-0.53, +0.03] |
| global_matched | 5 | 82.73 | -0.12 | [-0.25, +0.01] |
| global_matched_low_degree | 5 | 81.86 | -0.12 | [-0.40, +0.15] |
| near | 5 | 84.34 | +1.50 | [+1.42, +1.57] |
| near_low_degree | 5 | 83.91 | +1.93 | [+1.77, +2.08] |

### R08. Modality fusion

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/by_quality | 5 | 82.44 | +0.30 | [+0.19, +0.41] |
| clean/fixed | 5 | 82.39 | +0.26 | [+0.14, +0.37] |
| clean/image | 5 | 81.98 | -0.16 | [-0.28, -0.03] |
| clean/text | 5 | 82.15 | +0.02 | [-0.05, +0.09] |
| different_class_image_0.3/by_quality | 5 | 65.16 | -1.12 | [-1.21, -1.02] |
| different_class_image_0.3/fixed | 5 | 65.97 | -0.30 | [-0.40, -0.20] |
| different_class_image_0.3/image | 5 | 64.01 | -2.26 | [-2.39, -2.14] |
| different_class_image_0.3/text | 5 | 66.28 | +0.01 | [-0.06, +0.07] |
| different_class_text_0.3/by_quality | 5 | 77.30 | -0.80 | [-0.86, -0.74] |
| different_class_text_0.3/fixed | 5 | 76.80 | -1.29 | [-1.39, -1.20] |
| different_class_text_0.3/image | 5 | 78.15 | +0.05 | [-0.12, +0.23] |
| different_class_text_0.3/text | 5 | 76.08 | -2.02 | [-2.10, -1.93] |

### R09. Projection width

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| 128/baseline | 5 | 80.72 | +0.00 | [+0.00, +0.00] |
| 128/fixed | 5 | 80.80 | +0.08 | [-0.00, +0.17] |
| 128/local_tuned_blend | 5 | 81.11 | +0.39 | [+0.28, +0.51] |
| 128/rival | 5 | 80.99 | +0.27 | [+0.20, +0.35] |
| 256/baseline | 5 | 82.14 | +0.00 | [+0.00, +0.00] |
| 256/fixed | 5 | 82.39 | +0.26 | [+0.14, +0.37] |
| 256/local_tuned_blend | 5 | 82.25 | +0.11 | [-0.01, +0.24] |
| 256/rival | 5 | 82.39 | +0.26 | [+0.17, +0.35] |
| 256_fixed_sample | 5 | 82.76 | +0.45 | [+0.29, +0.61] |
| 512/baseline | 5 | 83.21 | +0.00 | [+0.00, +0.00] |
| 512/fixed | 5 | 83.41 | +0.19 | [+0.15, +0.24] |
| 512/local_tuned_blend | 5 | 83.26 | +0.05 | [-0.14, +0.23] |
| 512/rival | 5 | 83.36 | +0.15 | [+0.02, +0.28] |
| projected_vs_raw_sample | 5 | 82.76 | +0.04 | [-0.25, +0.34] |
| raw_fixed_sample | 5 | 82.71 | +0.41 | [+0.04, +0.78] |

### R10. Frozen split and Movies transfer

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 82.43 | +0.00 | [+0.00, +0.00] |
| movies_frozen_rival | 5 | 82.71 | +0.22 | [+0.11, +0.33] |
| reference/fixed | 5 | 82.49 | +0.06 | [-0.04, +0.17] |
| selected/rival | 5 | 82.71 | +0.28 | [+0.18, +0.39] |
| selected_vs_reference | 5 | 82.71 | +0.22 | [+0.11, +0.33] |

## Toys / qwen / split-42

### C01. Identity and legacy cleaners

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| identity | 5 | 78.92 | +0.00 | [+0.00, +0.00] |
| legacy_cross | 5 | 78.69 | -0.23 | [-0.44, -0.02] |
| legacy_unimodal | 5 | 78.81 | -0.12 | [-0.28, +0.04] |

### C02. Repair training objectives

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| repair_both | 5 | 78.79 | -0.15 | [-0.41, +0.11] |
| repair_reconstruct | 5 | 78.88 | -0.06 | [-0.38, +0.25] |
| repair_task | 5 | 78.79 | -0.15 | [-0.74, +0.45] |

### C03. Shared versus matched half

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| matched_half_without_alignment | 5 | 78.83 | -0.11 | [-0.44, +0.22] |
| repair_both | 5 | 78.79 | -0.15 | [-0.41, +0.11] |
| repair_private | 5 | 78.78 | -0.16 | [-0.47, +0.15] |
| shared_source_without_alignment | 5 | 78.79 | -0.15 | [-0.62, +0.32] |

### C04. Node versus graph-message repair

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| repair_both | 5 | 78.79 | -0.15 | [-0.41, +0.11] |
| repair_both_high_agreement | 5 | 77.08 | -0.20 | [-0.89, +0.48] |
| repair_both_high_degree | 5 | 82.17 | +0.07 | [-0.39, +0.54] |
| repair_both_low_agreement | 5 | 80.19 | -0.11 | [-0.52, +0.30] |
| repair_both_low_degree | 5 | 76.57 | -0.28 | [-0.72, +0.17] |
| repair_messages | 5 | 78.81 | -0.13 | [-0.44, +0.18] |
| repair_messages_high_agreement | 5 | 77.09 | -0.19 | [-0.64, +0.26] |
| repair_messages_high_degree | 5 | 82.26 | +0.16 | [-0.30, +0.62] |
| repair_messages_low_agreement | 5 | 80.23 | -0.07 | [-0.51, +0.36] |
| repair_messages_low_degree | 5 | 76.54 | -0.30 | [-0.71, +0.10] |

### C05. Strength and selective repair

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/always | 5 | 78.79 | -0.15 | [-0.41, +0.11] |
| clean/validation_gate | 5 | 78.80 | -0.14 | [-0.38, +0.10] |
| clean/weak_constant | 5 | 78.90 | -0.04 | [-0.09, +0.01] |
| different_class_image_0.3/always | 5 | 75.37 | -0.26 | [-0.73, +0.22] |
| different_class_image_0.3/validation_gate | 5 | 75.38 | -0.25 | [-0.70, +0.20] |
| different_class_image_0.3/weak_constant | 5 | 75.61 | -0.03 | [-0.15, +0.10] |
| different_class_text_0.3/always | 5 | 71.71 | -0.41 | [-0.83, +0.01] |
| different_class_text_0.3/validation_gate | 5 | 71.73 | -0.39 | [-0.75, -0.03] |
| different_class_text_0.3/weak_constant | 5 | 72.07 | -0.06 | [-0.18, +0.07] |

### C06. Corruption factorial

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| coordinates_image_0.1/baseline | 5 | 78.95 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.1/baseline/affected | 5 | 78.23 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.1/fixed | 5 | 79.74 | +0.79 | [+0.66, +0.91] |
| coordinates_image_0.1/fixed/affected | 5 | 79.13 | +0.90 | [-0.17, +1.97] |
| coordinates_image_0.1/fixed_plus_clean | 5 | 79.39 | +0.44 | [+0.29, +0.58] |
| coordinates_image_0.1/fixed_plus_clean/affected | 5 | 79.01 | +0.78 | [+0.18, +1.39] |
| coordinates_image_0.1/repair_both | 5 | 78.78 | -0.17 | [-0.55, +0.20] |
| coordinates_image_0.1/repair_both/affected | 5 | 78.02 | -0.21 | [-1.29, +0.86] |
| coordinates_image_0.1/repair_reconstruct | 5 | 78.91 | -0.04 | [-0.34, +0.26] |
| coordinates_image_0.1/repair_reconstruct/affected | 5 | 78.42 | +0.19 | [-0.84, +1.22] |
| coordinates_image_0.3/baseline | 5 | 78.99 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.3/baseline/affected | 5 | 77.51 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.3/fixed | 5 | 79.74 | +0.75 | [+0.55, +0.95] |
| coordinates_image_0.3/fixed/affected | 5 | 79.04 | +1.53 | [+1.02, +2.05] |
| coordinates_image_0.3/fixed_plus_clean | 5 | 79.47 | +0.48 | [+0.32, +0.64] |
| coordinates_image_0.3/fixed_plus_clean/affected | 5 | 78.89 | +1.39 | [+0.93, +1.85] |
| coordinates_image_0.3/repair_both | 5 | 78.70 | -0.29 | [-0.79, +0.21] |
| coordinates_image_0.3/repair_both/affected | 5 | 77.52 | +0.01 | [-0.43, +0.45] |
| coordinates_image_0.3/repair_reconstruct | 5 | 78.88 | -0.11 | [-0.43, +0.22] |
| coordinates_image_0.3/repair_reconstruct/affected | 5 | 77.55 | +0.04 | [-0.35, +0.43] |
| coordinates_image_0.5/baseline | 5 | 78.62 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.5/baseline/affected | 5 | 77.41 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.5/fixed | 5 | 79.61 | +0.99 | [+0.86, +1.11] |
| coordinates_image_0.5/fixed/affected | 5 | 78.76 | +1.35 | [+1.25, +1.45] |
| coordinates_image_0.5/fixed_plus_clean | 5 | 79.29 | +0.67 | [+0.47, +0.86] |
| coordinates_image_0.5/fixed_plus_clean/affected | 5 | 78.43 | +1.02 | [+0.67, +1.37] |
| coordinates_image_0.5/repair_both | 5 | 78.45 | -0.18 | [-0.65, +0.30] |
| coordinates_image_0.5/repair_both/affected | 5 | 77.39 | -0.02 | [-0.38, +0.34] |
| coordinates_image_0.5/repair_reconstruct | 5 | 78.61 | -0.01 | [-0.28, +0.26] |
| coordinates_image_0.5/repair_reconstruct/affected | 5 | 77.47 | +0.06 | [-0.27, +0.39] |
| coordinates_text_0.1/baseline | 5 | 78.67 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.1/baseline/affected | 5 | 78.34 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.1/fixed | 5 | 79.50 | +0.83 | [+0.56, +1.09] |
| coordinates_text_0.1/fixed/affected | 5 | 80.05 | +1.71 | [+1.20, +2.22] |
| coordinates_text_0.1/fixed_plus_clean | 5 | 79.17 | +0.50 | [+0.28, +0.72] |
| coordinates_text_0.1/fixed_plus_clean/affected | 5 | 80.12 | +1.78 | [+1.25, +2.31] |
| coordinates_text_0.1/repair_both | 5 | 78.51 | -0.16 | [-0.51, +0.19] |
| coordinates_text_0.1/repair_both/affected | 5 | 77.66 | -0.68 | [-2.45, +1.10] |
| coordinates_text_0.1/repair_reconstruct | 5 | 78.61 | -0.06 | [-0.27, +0.15] |
| coordinates_text_0.1/repair_reconstruct/affected | 5 | 78.02 | -0.32 | [-0.89, +0.24] |
| coordinates_text_0.3/baseline | 5 | 78.62 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.3/baseline/affected | 5 | 78.66 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.3/fixed | 5 | 79.27 | +0.65 | [+0.49, +0.81] |
| coordinates_text_0.3/fixed/affected | 5 | 79.40 | +0.74 | [+0.31, +1.18] |
| coordinates_text_0.3/fixed_plus_clean | 5 | 79.09 | +0.47 | [+0.36, +0.58] |
| coordinates_text_0.3/fixed_plus_clean/affected | 5 | 79.61 | +0.95 | [+0.75, +1.14] |
| coordinates_text_0.3/repair_both | 5 | 78.28 | -0.34 | [-0.93, +0.25] |
| coordinates_text_0.3/repair_both/affected | 5 | 78.34 | -0.32 | [-1.54, +0.89] |
| coordinates_text_0.3/repair_reconstruct | 5 | 78.47 | -0.15 | [-0.33, +0.03] |
| coordinates_text_0.3/repair_reconstruct/affected | 5 | 78.60 | -0.06 | [-0.51, +0.38] |
| coordinates_text_0.5/baseline | 5 | 78.15 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.5/baseline/affected | 5 | 78.43 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.5/fixed | 5 | 79.06 | +0.91 | [+0.70, +1.12] |
| coordinates_text_0.5/fixed/affected | 5 | 79.54 | +1.10 | [+0.71, +1.50] |
| coordinates_text_0.5/fixed_plus_clean | 5 | 78.82 | +0.67 | [+0.48, +0.87] |
| coordinates_text_0.5/fixed_plus_clean/affected | 5 | 79.45 | +1.02 | [+0.69, +1.34] |
| coordinates_text_0.5/repair_both | 5 | 77.80 | -0.35 | [-0.91, +0.21] |
| coordinates_text_0.5/repair_both/affected | 5 | 78.01 | -0.43 | [-1.49, +0.64] |
| coordinates_text_0.5/repair_reconstruct | 5 | 77.91 | -0.24 | [-0.48, -0.01] |
| coordinates_text_0.5/repair_reconstruct/affected | 5 | 78.15 | -0.29 | [-0.66, +0.09] |
| different_class_image_0.1/baseline | 5 | 77.91 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.1/baseline/affected | 5 | 67.24 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.1/fixed | 5 | 78.25 | +0.34 | [+0.22, +0.46] |
| different_class_image_0.1/fixed/affected | 5 | 62.72 | -4.52 | [-6.56, -2.49] |
| different_class_image_0.1/fixed_plus_clean | 5 | 78.11 | +0.20 | [+0.14, +0.26] |
| different_class_image_0.1/fixed_plus_clean/affected | 5 | 65.53 | -1.72 | [-3.53, +0.10] |
| different_class_image_0.1/repair_both | 5 | 77.78 | -0.13 | [-0.34, +0.07] |
| different_class_image_0.1/repair_both/affected | 5 | 67.52 | +0.28 | [-0.87, +1.43] |
| different_class_image_0.1/repair_reconstruct | 5 | 77.92 | +0.01 | [-0.12, +0.13] |
| different_class_image_0.1/repair_reconstruct/affected | 5 | 67.92 | +0.67 | [-0.73, +2.07] |
| different_class_image_0.3/baseline | 5 | 75.63 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.3/baseline/affected | 5 | 65.89 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.3/fixed | 5 | 75.26 | -0.37 | [-0.59, -0.15] |
| different_class_image_0.3/fixed/affected | 5 | 63.33 | -2.55 | [-3.20, -1.91] |
| different_class_image_0.3/fixed_plus_clean | 5 | 75.32 | -0.31 | [-0.50, -0.13] |
| different_class_image_0.3/fixed_plus_clean/affected | 5 | 64.48 | -1.41 | [-2.20, -0.62] |
| different_class_image_0.3/repair_both | 5 | 75.37 | -0.26 | [-0.73, +0.22] |
| different_class_image_0.3/repair_both/affected | 5 | 65.98 | +0.09 | [-0.36, +0.53] |
| different_class_image_0.3/repair_reconstruct | 5 | 75.52 | -0.11 | [-0.40, +0.17] |
| different_class_image_0.3/repair_reconstruct/affected | 5 | 65.80 | -0.08 | [-0.53, +0.36] |
| different_class_image_0.5/baseline | 5 | 72.88 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.5/baseline/affected | 5 | 65.43 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.5/fixed | 5 | 71.90 | -0.98 | [-1.32, -0.63] |
| different_class_image_0.5/fixed/affected | 5 | 62.63 | -2.80 | [-3.29, -2.31] |
| different_class_image_0.5/fixed_plus_clean | 5 | 72.35 | -0.53 | [-0.82, -0.24] |
| different_class_image_0.5/fixed_plus_clean/affected | 5 | 63.98 | -1.46 | [-2.05, -0.86] |
| different_class_image_0.5/repair_both | 5 | 72.64 | -0.24 | [-0.79, +0.31] |
| different_class_image_0.5/repair_both/affected | 5 | 65.32 | -0.11 | [-0.72, +0.50] |
| different_class_image_0.5/repair_reconstruct | 5 | 72.86 | -0.02 | [-0.26, +0.22] |
| different_class_image_0.5/repair_reconstruct/affected | 5 | 65.48 | +0.04 | [-0.35, +0.43] |
| different_class_text_0.1/baseline | 5 | 76.56 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.1/baseline/affected | 5 | 58.28 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.1/fixed | 5 | 76.98 | +0.42 | [+0.26, +0.58] |
| different_class_text_0.1/fixed/affected | 5 | 55.46 | -2.82 | [-4.00, -1.64] |
| different_class_text_0.1/fixed_plus_clean | 5 | 76.72 | +0.16 | [-0.06, +0.38] |
| different_class_text_0.1/fixed_plus_clean/affected | 5 | 56.05 | -2.22 | [-3.39, -1.06] |
| different_class_text_0.1/repair_both | 5 | 76.43 | -0.13 | [-0.35, +0.09] |
| different_class_text_0.1/repair_both/affected | 5 | 57.81 | -0.46 | [-1.24, +0.31] |
| different_class_text_0.1/repair_reconstruct | 5 | 76.52 | -0.04 | [-0.22, +0.13] |
| different_class_text_0.1/repair_reconstruct/affected | 5 | 57.96 | -0.32 | [-0.58, -0.06] |
| different_class_text_0.3/baseline | 5 | 72.13 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/baseline/affected | 5 | 57.20 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/fixed | 5 | 71.78 | -0.35 | [-0.51, -0.19] |
| different_class_text_0.3/fixed/affected | 5 | 54.72 | -2.47 | [-3.00, -1.95] |
| different_class_text_0.3/fixed_plus_clean | 5 | 71.80 | -0.33 | [-0.58, -0.08] |
| different_class_text_0.3/fixed_plus_clean/affected | 5 | 55.54 | -1.66 | [-2.32, -0.99] |
| different_class_text_0.3/repair_both | 5 | 71.71 | -0.41 | [-0.83, +0.01] |
| different_class_text_0.3/repair_both/affected | 5 | 56.75 | -0.45 | [-1.05, +0.15] |
| different_class_text_0.3/repair_reconstruct | 5 | 71.89 | -0.23 | [-0.45, -0.02] |
| different_class_text_0.3/repair_reconstruct/affected | 5 | 56.90 | -0.29 | [-0.53, -0.06] |
| different_class_text_0.5/baseline | 5 | 67.49 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.5/baseline/affected | 5 | 57.06 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.5/fixed | 5 | 66.58 | -0.91 | [-1.10, -0.71] |
| different_class_text_0.5/fixed/affected | 5 | 54.51 | -2.55 | [-3.07, -2.03] |
| different_class_text_0.5/fixed_plus_clean | 5 | 66.78 | -0.70 | [-0.95, -0.46] |
| different_class_text_0.5/fixed_plus_clean/affected | 5 | 55.25 | -1.81 | [-2.43, -1.19] |
| different_class_text_0.5/repair_both | 5 | 67.16 | -0.33 | [-0.81, +0.16] |
| different_class_text_0.5/repair_both/affected | 5 | 56.74 | -0.32 | [-1.42, +0.77] |
| different_class_text_0.5/repair_reconstruct | 5 | 67.31 | -0.18 | [-0.32, -0.04] |
| different_class_text_0.5/repair_reconstruct/affected | 5 | 56.94 | -0.12 | [-0.35, +0.11] |
| drop_image_0.1/baseline | 5 | 78.46 | +0.00 | [+0.00, +0.00] |
| drop_image_0.1/baseline/affected | 5 | 73.24 | +0.00 | [+0.00, +0.00] |
| drop_image_0.1/fixed | 5 | 79.65 | +1.19 | [+1.01, +1.37] |
| drop_image_0.1/fixed/affected | 5 | 77.80 | +4.55 | [+3.37, +5.74] |
| drop_image_0.1/fixed_plus_clean | 5 | 79.26 | +0.80 | [+0.63, +0.96] |
| drop_image_0.1/fixed_plus_clean/affected | 5 | 77.23 | +3.99 | [+3.03, +4.95] |
| drop_image_0.1/repair_both | 5 | 78.42 | -0.05 | [-0.29, +0.19] |
| drop_image_0.1/repair_both/affected | 5 | 73.84 | +0.60 | [-0.38, +1.58] |
| drop_image_0.1/repair_reconstruct | 5 | 78.50 | +0.03 | [-0.19, +0.26] |
| drop_image_0.1/repair_reconstruct/affected | 5 | 73.68 | +0.43 | [-0.95, +1.82] |
| drop_image_0.3/baseline | 5 | 77.76 | +0.00 | [+0.00, +0.00] |
| drop_image_0.3/baseline/affected | 5 | 73.30 | +0.00 | [+0.00, +0.00] |
| drop_image_0.3/fixed | 5 | 79.43 | +1.67 | [+1.34, +2.01] |
| drop_image_0.3/fixed/affected | 5 | 77.97 | +4.67 | [+3.84, +5.50] |
| drop_image_0.3/fixed_plus_clean | 5 | 79.15 | +1.39 | [+1.30, +1.48] |
| drop_image_0.3/fixed_plus_clean/affected | 5 | 77.80 | +4.49 | [+3.63, +5.36] |
| drop_image_0.3/repair_both | 5 | 77.60 | -0.16 | [-0.42, +0.09] |
| drop_image_0.3/repair_both/affected | 5 | 73.66 | +0.36 | [-0.55, +1.26] |
| drop_image_0.3/repair_reconstruct | 5 | 77.60 | -0.15 | [-0.44, +0.13] |
| drop_image_0.3/repair_reconstruct/affected | 5 | 73.15 | -0.15 | [-0.78, +0.47] |
| drop_image_0.5/baseline | 5 | 76.93 | +0.00 | [+0.00, +0.00] |
| drop_image_0.5/baseline/affected | 5 | 73.79 | +0.00 | [+0.00, +0.00] |
| drop_image_0.5/fixed | 5 | 79.15 | +2.22 | [+1.80, +2.64] |
| drop_image_0.5/fixed/affected | 5 | 77.66 | +3.87 | [+3.21, +4.53] |
| drop_image_0.5/fixed_plus_clean | 5 | 78.91 | +1.98 | [+1.57, +2.38] |
| drop_image_0.5/fixed_plus_clean/affected | 5 | 77.46 | +3.67 | [+2.80, +4.53] |
| drop_image_0.5/repair_both | 5 | 76.69 | -0.24 | [-0.61, +0.14] |
| drop_image_0.5/repair_both/affected | 5 | 73.64 | -0.15 | [-0.57, +0.27] |
| drop_image_0.5/repair_reconstruct | 5 | 76.78 | -0.15 | [-0.41, +0.11] |
| drop_image_0.5/repair_reconstruct/affected | 5 | 73.49 | -0.30 | [-0.83, +0.23] |
| drop_text_0.1/baseline | 5 | 77.82 | +0.00 | [+0.00, +0.00] |
| drop_text_0.1/baseline/affected | 5 | 70.26 | +0.00 | [+0.00, +0.00] |
| drop_text_0.1/fixed | 5 | 79.08 | +1.27 | [+1.01, +1.52] |
| drop_text_0.1/fixed/affected | 5 | 76.02 | +5.76 | [+4.08, +7.44] |
| drop_text_0.1/fixed_plus_clean | 5 | 78.63 | +0.81 | [+0.49, +1.13] |
| drop_text_0.1/fixed_plus_clean/affected | 5 | 74.82 | +4.56 | [+2.18, +6.94] |
| drop_text_0.1/repair_both | 5 | 77.64 | -0.18 | [-0.66, +0.29] |
| drop_text_0.1/repair_both/affected | 5 | 68.98 | -1.28 | [-5.17, +2.61] |
| drop_text_0.1/repair_reconstruct | 5 | 77.77 | -0.05 | [-0.39, +0.29] |
| drop_text_0.1/repair_reconstruct/affected | 5 | 69.64 | -0.62 | [-2.80, +1.56] |
| drop_text_0.3/baseline | 5 | 75.65 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/baseline/affected | 5 | 68.69 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/fixed | 5 | 77.97 | +2.32 | [+2.04, +2.61] |
| drop_text_0.3/fixed/affected | 5 | 75.30 | +6.61 | [+5.65, +7.57] |
| drop_text_0.3/fixed_plus_clean | 5 | 77.19 | +1.54 | [+1.14, +1.94] |
| drop_text_0.3/fixed_plus_clean/affected | 5 | 73.20 | +4.51 | [+3.17, +5.85] |
| drop_text_0.3/repair_both | 5 | 75.16 | -0.49 | [-1.26, +0.29] |
| drop_text_0.3/repair_both/affected | 5 | 67.70 | -0.99 | [-3.10, +1.11] |
| drop_text_0.3/repair_reconstruct | 5 | 75.42 | -0.22 | [-0.50, +0.06] |
| drop_text_0.3/repair_reconstruct/affected | 5 | 68.21 | -0.49 | [-1.21, +0.23] |
| drop_text_0.5/baseline | 5 | 73.57 | +0.00 | [+0.00, +0.00] |
| drop_text_0.5/baseline/affected | 5 | 68.95 | +0.00 | [+0.00, +0.00] |
| drop_text_0.5/fixed | 5 | 76.73 | +3.16 | [+2.83, +3.49] |
| drop_text_0.5/fixed/affected | 5 | 74.97 | +6.02 | [+5.25, +6.79] |
| drop_text_0.5/fixed_plus_clean | 5 | 75.86 | +2.29 | [+1.72, +2.87] |
| drop_text_0.5/fixed_plus_clean/affected | 5 | 73.41 | +4.46 | [+3.27, +5.66] |
| drop_text_0.5/repair_both | 5 | 72.89 | -0.68 | [-1.80, +0.44] |
| drop_text_0.5/repair_both/affected | 5 | 67.81 | -1.14 | [-3.48, +1.20] |
| drop_text_0.5/repair_reconstruct | 5 | 73.27 | -0.30 | [-0.77, +0.18] |
| drop_text_0.5/repair_reconstruct/affected | 5 | 68.50 | -0.45 | [-1.19, +0.29] |
| same_class_image_0.1/baseline | 5 | 79.41 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.1/baseline/affected | 5 | 83.01 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.1/fixed | 5 | 80.45 | +1.03 | [+0.84, +1.22] |
| same_class_image_0.1/fixed/affected | 5 | 86.34 | +3.34 | [+2.79, +3.88] |
| same_class_image_0.1/fixed_plus_clean | 5 | 80.00 | +0.59 | [+0.34, +0.83] |
| same_class_image_0.1/fixed_plus_clean/affected | 5 | 85.16 | +2.15 | [+0.98, +3.32] |
| same_class_image_0.1/repair_both | 5 | 79.24 | -0.17 | [-0.54, +0.19] |
| same_class_image_0.1/repair_both/affected | 5 | 82.65 | -0.35 | [-1.32, +0.62] |
| same_class_image_0.1/repair_reconstruct | 5 | 79.36 | -0.05 | [-0.41, +0.31] |
| same_class_image_0.1/repair_reconstruct/affected | 5 | 82.73 | -0.27 | [-1.47, +0.92] |
| same_class_image_0.3/baseline | 5 | 80.37 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.3/baseline/affected | 5 | 82.33 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.3/fixed | 5 | 81.92 | +1.56 | [+1.21, +1.90] |
| same_class_image_0.3/fixed/affected | 5 | 86.53 | +4.20 | [+3.51, +4.88] |
| same_class_image_0.3/fixed_plus_clean | 5 | 81.34 | +0.98 | [+0.79, +1.16] |
| same_class_image_0.3/fixed_plus_clean/affected | 5 | 85.36 | +3.03 | [+2.41, +3.64] |
| same_class_image_0.3/repair_both | 5 | 80.16 | -0.21 | [-0.55, +0.13] |
| same_class_image_0.3/repair_both/affected | 5 | 82.60 | +0.26 | [-0.37, +0.89] |
| same_class_image_0.3/repair_reconstruct | 5 | 80.27 | -0.10 | [-0.46, +0.25] |
| same_class_image_0.3/repair_reconstruct/affected | 5 | 82.33 | -0.00 | [-0.59, +0.58] |
| same_class_image_0.5/baseline | 5 | 81.17 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.5/baseline/affected | 5 | 82.46 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.5/fixed | 5 | 83.51 | +2.35 | [+2.10, +2.60] |
| same_class_image_0.5/fixed/affected | 5 | 86.65 | +4.19 | [+3.98, +4.40] |
| same_class_image_0.5/fixed_plus_clean | 5 | 82.83 | +1.66 | [+1.60, +1.72] |
| same_class_image_0.5/fixed_plus_clean/affected | 5 | 85.54 | +3.07 | [+2.86, +3.29] |
| same_class_image_0.5/repair_both | 5 | 81.08 | -0.09 | [-0.20, +0.03] |
| same_class_image_0.5/repair_both/affected | 5 | 82.72 | +0.26 | [-0.38, +0.91] |
| same_class_image_0.5/repair_reconstruct | 5 | 81.15 | -0.01 | [-0.27, +0.24] |
| same_class_image_0.5/repair_reconstruct/affected | 5 | 82.49 | +0.03 | [-0.32, +0.38] |
| same_class_text_0.1/baseline | 5 | 79.78 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.1/baseline/affected | 5 | 87.66 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.1/fixed | 5 | 80.86 | +1.07 | [+0.84, +1.31] |
| same_class_text_0.1/fixed/affected | 5 | 91.15 | +3.49 | [+2.82, +4.16] |
| same_class_text_0.1/fixed_plus_clean | 5 | 80.43 | +0.65 | [+0.48, +0.82] |
| same_class_text_0.1/fixed_plus_clean/affected | 5 | 90.28 | +2.62 | [+1.80, +3.44] |
| same_class_text_0.1/repair_both | 5 | 79.68 | -0.10 | [-0.31, +0.10] |
| same_class_text_0.1/repair_both/affected | 5 | 87.53 | -0.13 | [-0.64, +0.37] |
| same_class_text_0.1/repair_reconstruct | 5 | 79.76 | -0.02 | [-0.18, +0.14] |
| same_class_text_0.1/repair_reconstruct/affected | 5 | 87.65 | -0.01 | [-0.38, +0.36] |
| same_class_text_0.3/baseline | 5 | 81.21 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.3/baseline/affected | 5 | 86.60 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.3/fixed | 5 | 82.98 | +1.77 | [+1.53, +2.01] |
| same_class_text_0.3/fixed/affected | 5 | 90.85 | +4.25 | [+3.38, +5.12] |
| same_class_text_0.3/fixed_plus_clean | 5 | 82.42 | +1.21 | [+0.96, +1.46] |
| same_class_text_0.3/fixed_plus_clean/affected | 5 | 89.82 | +3.21 | [+2.64, +3.79] |
| same_class_text_0.3/repair_both | 5 | 81.05 | -0.16 | [-0.63, +0.31] |
| same_class_text_0.3/repair_both/affected | 5 | 86.85 | +0.25 | [-0.27, +0.77] |
| same_class_text_0.3/repair_reconstruct | 5 | 81.17 | -0.04 | [-0.36, +0.28] |
| same_class_text_0.3/repair_reconstruct/affected | 5 | 86.75 | +0.14 | [-0.35, +0.64] |
| same_class_text_0.5/baseline | 5 | 82.18 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.5/baseline/affected | 5 | 86.41 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.5/fixed | 5 | 84.51 | +2.33 | [+1.97, +2.69] |
| same_class_text_0.5/fixed/affected | 5 | 90.46 | +4.06 | [+3.24, +4.87] |
| same_class_text_0.5/fixed_plus_clean | 5 | 83.93 | +1.75 | [+1.46, +2.03] |
| same_class_text_0.5/fixed_plus_clean/affected | 5 | 89.55 | +3.15 | [+2.58, +3.71] |
| same_class_text_0.5/repair_both | 5 | 82.09 | -0.10 | [-0.49, +0.30] |
| same_class_text_0.5/repair_both/affected | 5 | 86.51 | +0.11 | [-0.46, +0.68] |
| same_class_text_0.5/repair_reconstruct | 5 | 82.16 | -0.02 | [-0.30, +0.26] |
| same_class_text_0.5/repair_reconstruct/affected | 5 | 86.52 | +0.12 | [-0.29, +0.52] |

### C07. Clean contribution at fixed retrieval

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 78.94 | +0.00 | [+0.00, +0.00] |
| clean_increment | 5 | 79.30 | +0.10 | [-0.10, +0.29] |
| local_tuned_blend | 5 | 79.30 | +0.36 | [+0.27, +0.44] |
| no_clean | 5 | 79.20 | +0.26 | [+0.02, +0.50] |
| tuned_fixed | 5 | 79.70 | +0.76 | [+0.57, +0.95] |
| tuned_rival | 5 | 79.52 | +0.58 | [+0.45, +0.72] |

### C08. Matched memory controls

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| different_class_text_0.3/repair_both | 5 | 56.75 | -0.45 | [-1.05, +0.15] |
| different_class_text_0.3/repair_memory | 5 | 57.06 | -0.14 | [-0.36, +0.08] |
| different_class_text_0.3/repair_random | 5 | 56.82 | -0.38 | [-0.80, +0.05] |
| repair_both | 5 | 78.79 | -0.15 | [-0.41, +0.11] |
| repair_memory | 5 | 78.87 | -0.07 | [-0.19, +0.05] |
| repair_random | 5 | 78.76 | -0.18 | [-0.54, +0.18] |

### C09. Reconstruction and task agreement

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| drop_image_0.3/matched_mse_both_vs_reconstruct | 5 | 73.30 | +0.43 | [-0.15, +1.01] |
| drop_image_0.3/repair_both | 5 | 73.66 | +0.36 | [-0.55, +1.26] |
| drop_image_0.3/repair_reconstruct | 5 | 73.15 | -0.15 | [-0.78, +0.47] |
| drop_image_0.3/repair_task | 5 | 73.20 | -0.10 | [-1.14, +0.94] |
| drop_text_0.3/matched_mse_both_vs_reconstruct | 5 | 68.17 | -0.55 | [-1.95, +0.86] |
| drop_text_0.3/repair_both | 5 | 67.70 | -0.99 | [-3.10, +1.11] |
| drop_text_0.3/repair_reconstruct | 5 | 68.21 | -0.49 | [-1.21, +0.23] |
| drop_text_0.3/repair_task | 5 | 67.54 | -1.16 | [-3.41, +1.09] |

### C10. Frozen split confirmation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 76.54 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/original_clean | 5 | 54.68 | +0.52 | [+0.24, +0.81] |
| different_class_text_0.3/repair_task | 5 | 52.57 | -1.58 | [-2.63, -0.53] |
| reference/original_clean | 5 | 76.66 | +0.12 | [-0.12, +0.36] |
| selected/repair_task | 5 | 76.25 | -0.29 | [-0.70, +0.13] |
| selected_vs_reference | 5 | 76.25 | -0.41 | [-0.75, -0.07] |

### L01. Version comparison

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 78.94 | +0.00 | [+0.00, +0.00] |
| local_interaction | 5 | 78.68 | -0.26 | [-0.85, +0.34] |
| local_residual | 5 | 78.77 | -0.17 | [-0.64, +0.30] |
| original_local | 5 | 79.10 | +0.16 | [-0.01, +0.33] |

### L02. Unimodal and interaction controls

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| concat | 5 | 79.20 | +0.26 | [+0.09, +0.42] |
| image | 5 | 78.89 | -0.05 | [-0.24, +0.14] |
| interaction | 5 | 79.12 | +0.18 | [+0.07, +0.29] |
| interaction_vs_validation_text | 5 | 79.12 | -0.24 | [-0.62, +0.14] |
| text | 5 | 79.36 | +0.42 | [+0.11, +0.73] |

### L03. Auxiliary loss by modality dropout

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| auxFalse_dropFalse | 5 | 78.58 | -0.36 | [-0.70, -0.02] |
| auxFalse_dropTrue | 5 | 78.55 | -0.39 | [-0.69, -0.08] |
| auxTrue_dropFalse | 5 | 79.19 | +0.25 | [-0.23, +0.74] |
| auxTrue_dropTrue | 5 | 79.18 | +0.24 | [-0.07, +0.54] |

### L04. Paired interaction intervention

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| different_class_image_0.3/original_pair | 5 | 78.70 | +1.40 | [+0.66, +2.13] |
| different_class_image_0.3/swapped_interaction_only | 5 | 78.19 | +0.89 | [-0.29, +2.07] |
| different_class_text_0.3/original_pair | 5 | 80.06 | +0.38 | [-0.47, +1.23] |
| different_class_text_0.3/swapped_interaction_only | 5 | 79.86 | +0.18 | [-0.98, +1.35] |
| same_class_image_0.3/original_pair | 5 | 78.70 | +1.40 | [+0.66, +2.13] |
| same_class_image_0.3/swapped_interaction_only | 5 | 78.13 | +0.83 | [+0.08, +1.58] |
| same_class_text_0.3/original_pair | 5 | 80.06 | +0.38 | [-0.47, +1.23] |
| same_class_text_0.3/swapped_interaction_only | 5 | 80.02 | +0.34 | [-0.53, +1.21] |

### L05. Equal-coverage Local gates

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| constant | 5 | 79.12 | +0.18 | [+0.07, +0.29] |
| graph_0.1 | 5 | 79.00 | +0.05 | [-0.01, +0.12] |
| graph_0.25 | 5 | 79.02 | +0.08 | [-0.11, +0.28] |
| graph_0.5 | 5 | 79.02 | +0.08 | [-0.14, +0.30] |
| graph_0.75 | 5 | 79.06 | +0.12 | [-0.06, +0.30] |
| random_0.1 | 5 | 78.95 | +0.01 | [-0.08, +0.10] |
| random_0.25 | 5 | 79.00 | +0.06 | [-0.09, +0.21] |
| random_0.5 | 5 | 79.10 | +0.16 | [+0.01, +0.30] |
| random_0.75 | 5 | 79.12 | +0.18 | [+0.08, +0.27] |
| uncertainty_0.1 | 5 | 79.12 | +0.18 | [+0.07, +0.29] |
| uncertainty_0.25 | 5 | 79.12 | +0.18 | [+0.07, +0.29] |
| uncertainty_0.5 | 5 | 79.12 | +0.18 | [+0.07, +0.29] |
| uncertainty_0.75 | 5 | 79.12 | +0.18 | [+0.07, +0.29] |

### L06. Degree and disagreement subgroups

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| agree/concat | 5 | 84.93 | +0.07 | [-0.40, +0.55] |
| agree/image | 5 | 84.88 | +0.02 | [-0.39, +0.44] |
| agree/interaction | 5 | 84.91 | +0.05 | [-0.30, +0.41] |
| agree/text | 5 | 85.01 | +0.16 | [-0.32, +0.63] |
| disagree/concat | 5 | 65.39 | +0.56 | [-0.03, +1.15] |
| disagree/image | 5 | 64.58 | -0.25 | [-1.16, +0.66] |
| disagree/interaction | 5 | 65.17 | +0.34 | [-0.23, +0.90] |
| disagree/text | 5 | 65.71 | +0.88 | [+0.52, +1.23] |
| high_agreement/concat | 5 | 77.50 | +0.21 | [-0.26, +0.68] |
| high_agreement/image | 5 | 77.30 | +0.02 | [-0.40, +0.43] |
| high_agreement/interaction | 5 | 77.50 | +0.21 | [-0.13, +0.55] |
| high_agreement/text | 5 | 77.87 | +0.58 | [+0.02, +1.15] |
| high_degree/concat | 5 | 82.61 | +0.51 | [+0.25, +0.77] |
| high_degree/image | 5 | 82.10 | +0.00 | [-0.21, +0.21] |
| high_degree/interaction | 5 | 82.64 | +0.54 | [+0.03, +1.04] |
| high_degree/text | 5 | 82.51 | +0.41 | [-0.16, +0.97] |
| low_agreement/concat | 5 | 80.61 | +0.31 | [+0.06, +0.57] |
| low_agreement/image | 5 | 80.21 | -0.08 | [-0.34, +0.17] |
| low_agreement/interaction | 5 | 80.46 | +0.16 | [-0.28, +0.60] |
| low_agreement/text | 5 | 80.58 | +0.28 | [-0.10, +0.66] |
| low_degree/concat | 5 | 76.95 | +0.11 | [-0.23, +0.44] |
| low_degree/image | 5 | 76.79 | -0.06 | [-0.39, +0.28] |
| low_degree/interaction | 5 | 76.84 | -0.00 | [-0.21, +0.21] |
| low_degree/text | 5 | 77.33 | +0.49 | [+0.02, +0.95] |

### L07. Residual cap

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| cap_0.4 | 5 | 79.27 | +0.33 | [-0.19, +0.84] |
| cap_1.0 | 5 | 79.18 | +0.24 | [-0.07, +0.54] |
| cap_2.0 | 5 | 78.78 | -0.16 | [-0.84, +0.51] |

### L08. Independent versus joint ranking

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| independent_matched | 5 | 79.57 | +0.63 | [+0.19, +1.07] |
| joint_fixed | 5 | 79.20 | +0.25 | [-0.30, +0.81] |
| joint_rank | 5 | 79.00 | +0.06 | [-0.05, +0.16] |
| local_only_matched | 5 | 79.15 | +0.21 | [-0.33, +0.75] |

### L09. Missing-modality training

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/no_dropout | 5 | 79.19 | +0.25 | [-0.23, +0.74] |
| clean/original | 5 | 79.10 | +0.16 | [-0.01, +0.33] |
| clean/with_dropout | 5 | 79.18 | +0.24 | [-0.07, +0.54] |
| drop_image_0.1/no_dropout | 5 | 78.86 | +0.39 | [-0.03, +0.82] |
| drop_image_0.1/no_dropout/affected | 5 | 74.25 | +1.00 | [-0.71, +2.72] |
| drop_image_0.1/original | 5 | 78.63 | +0.16 | [-0.16, +0.49] |
| drop_image_0.1/original/affected | 5 | 73.39 | +0.15 | [-0.41, +0.71] |
| drop_image_0.1/with_dropout | 5 | 78.75 | +0.29 | [+0.14, +0.43] |
| drop_image_0.1/with_dropout/affected | 5 | 74.68 | +1.44 | [+0.07, +2.81] |
| drop_image_0.3/no_dropout | 5 | 78.00 | +0.25 | [-0.30, +0.79] |
| drop_image_0.3/no_dropout/affected | 5 | 74.70 | +1.39 | [+0.70, +2.09] |
| drop_image_0.3/original | 5 | 77.84 | +0.09 | [-0.10, +0.27] |
| drop_image_0.3/original/affected | 5 | 73.46 | +0.15 | [+0.02, +0.28] |
| drop_image_0.3/with_dropout | 5 | 77.93 | +0.17 | [+0.07, +0.28] |
| drop_image_0.3/with_dropout/affected | 5 | 74.53 | +1.23 | [+0.58, +1.88] |
| drop_image_0.5/no_dropout | 5 | 77.59 | +0.65 | [+0.13, +1.18] |
| drop_image_0.5/no_dropout/affected | 5 | 75.46 | +1.67 | [+1.05, +2.28] |
| drop_image_0.5/original | 5 | 77.12 | +0.19 | [-0.24, +0.62] |
| drop_image_0.5/original/affected | 5 | 74.00 | +0.21 | [-0.43, +0.84] |
| drop_image_0.5/with_dropout | 5 | 77.44 | +0.51 | [+0.24, +0.77] |
| drop_image_0.5/with_dropout/affected | 5 | 75.23 | +1.44 | [+0.80, +2.07] |
| drop_text_0.1/no_dropout | 5 | 78.40 | +0.58 | [+0.00, +1.16] |
| drop_text_0.1/no_dropout/affected | 5 | 72.88 | +2.62 | [-0.40, +5.64] |
| drop_text_0.1/original | 5 | 77.95 | +0.13 | [-0.07, +0.34] |
| drop_text_0.1/original/affected | 5 | 70.22 | -0.04 | [-0.94, +0.86] |
| drop_text_0.1/with_dropout | 5 | 78.17 | +0.35 | [+0.02, +0.69] |
| drop_text_0.1/with_dropout/affected | 5 | 71.81 | +1.55 | [-0.14, +3.24] |
| drop_text_0.3/no_dropout | 5 | 76.46 | +0.81 | [+0.33, +1.29] |
| drop_text_0.3/no_dropout/affected | 5 | 71.26 | +2.56 | [+1.18, +3.95] |
| drop_text_0.3/original | 5 | 75.87 | +0.23 | [-0.02, +0.47] |
| drop_text_0.3/original/affected | 5 | 69.01 | +0.32 | [-0.37, +1.01] |
| drop_text_0.3/with_dropout | 5 | 76.33 | +0.68 | [+0.37, +0.99] |
| drop_text_0.3/with_dropout/affected | 5 | 70.53 | +1.84 | [+1.11, +2.57] |
| drop_text_0.5/no_dropout | 5 | 74.76 | +1.19 | [+0.61, +1.78] |
| drop_text_0.5/no_dropout/affected | 5 | 71.00 | +2.05 | [+0.99, +3.11] |
| drop_text_0.5/original | 5 | 73.83 | +0.26 | [-0.11, +0.62] |
| drop_text_0.5/original/affected | 5 | 69.18 | +0.24 | [-0.51, +0.98] |
| drop_text_0.5/with_dropout | 5 | 74.51 | +0.94 | [+0.43, +1.46] |
| drop_text_0.5/with_dropout/affected | 5 | 70.53 | +1.58 | [+0.74, +2.42] |

### L10. Frozen split confirmation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 76.54 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/original_local | 5 | 66.71 | -0.59 | [-1.02, -0.15] |
| reference/original_local | 5 | 76.66 | +0.12 | [-0.09, +0.33] |
| selected/original_local | 5 | 76.66 | +0.12 | [-0.09, +0.33] |
| selected_vs_reference | 5 | 76.66 | +0.00 | [+0.00, +0.00] |

### R01. Version comparison

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| adaptive | 5 | 79.82 | +0.88 | [+0.76, +1.01] |
| baseline | 5 | 78.94 | +0.00 | [+0.00, +0.00] |
| fixed | 5 | 79.70 | +0.76 | [+0.57, +0.95] |
| legacy | 5 | 79.70 | +0.76 | [+0.57, +0.95] |
| residual | 5 | 79.46 | +0.52 | [+0.26, +0.78] |
| rival | 5 | 79.52 | +0.58 | [+0.45, +0.72] |

### R02. Class prior

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| prior_0.0 | 5 | 79.55 | +0.61 | [+0.44, +0.78] |
| prior_0.25 | 5 | 79.70 | +0.76 | [+0.57, +0.95] |
| prior_0.5 | 5 | 79.69 | +0.75 | [+0.48, +1.03] |

### R03. Balanced rival control

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| balanced_from_rivals | 5 | 55.01 | +3.36 | [+2.50, +4.21] |
| global_from_rivals | 5 | 55.07 | +3.42 | [+2.56, +4.29] |
| rival_native | 5 | 79.52 | +0.58 | [+0.45, +0.72] |
| top_rivals | 5 | 79.52 | +0.58 | [+0.45, +0.72] |

### R04. Adaptive k and abstention

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| adaptive_k | 5 | 79.73 | +0.79 | [+0.62, +0.96] |
| adaptive_k_abstain | 5 | 79.85 | +0.91 | [+0.74, +1.07] |
| adaptive_k_abstain_hub | 5 | 79.82 | +0.88 | [+0.76, +1.01] |
| fixed_k | 5 | 79.70 | +0.76 | [+0.57, +0.95] |

### R05. Equal-coverage gates

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline_uncertainty_0.1 | 5 | 79.49 | +0.55 | [+0.32, +0.79] |
| baseline_uncertainty_0.25 | 5 | 79.70 | +0.76 | [+0.57, +0.95] |
| baseline_uncertainty_0.5 | 5 | 79.70 | +0.76 | [+0.57, +0.95] |
| baseline_uncertainty_0.75 | 5 | 79.70 | +0.76 | [+0.57, +0.95] |
| neighbor_quality_0.1 | 5 | 78.92 | -0.02 | [-0.05, +0.02] |
| neighbor_quality_0.25 | 5 | 79.05 | +0.11 | [+0.08, +0.13] |
| neighbor_quality_0.5 | 5 | 79.31 | +0.37 | [+0.22, +0.53] |
| neighbor_quality_0.75 | 5 | 79.37 | +0.43 | [+0.25, +0.61] |
| random_0.1 | 5 | 79.13 | +0.19 | [+0.08, +0.30] |
| random_0.25 | 5 | 79.25 | +0.31 | [+0.20, +0.42] |
| random_0.5 | 5 | 79.53 | +0.59 | [+0.42, +0.75] |
| random_0.75 | 5 | 79.67 | +0.73 | [+0.60, +0.86] |
| ungated | 5 | 79.70 | +0.76 | [+0.57, +0.95] |

### R06. OOF residual permutation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| label | 5 | 79.54 | +0.60 | [+0.32, +0.89] |
| residual | 5 | 79.46 | +0.52 | [+0.26, +0.78] |
| within_class_permuted | 5 | 79.33 | +0.39 | [+0.18, +0.60] |

### R07. Near, far and global bank

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| far | 5 | 78.83 | -0.17 | [-0.39, +0.05] |
| far_low_degree | 5 | 76.93 | +0.03 | [-0.45, +0.51] |
| global_matched | 5 | 79.95 | +0.95 | [+0.62, +1.27] |
| global_matched_low_degree | 5 | 78.11 | +1.21 | [+0.62, +1.81] |
| near | 5 | 80.59 | +1.59 | [+1.25, +1.92] |
| near_low_degree | 5 | 79.42 | +2.52 | [+2.06, +2.98] |

### R08. Modality fusion

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/by_quality | 5 | 79.74 | +0.80 | [+0.59, +1.01] |
| clean/fixed | 5 | 79.70 | +0.76 | [+0.57, +0.95] |
| clean/image | 5 | 79.27 | +0.33 | [+0.12, +0.54] |
| clean/text | 5 | 79.54 | +0.60 | [+0.48, +0.72] |
| different_class_image_0.3/by_quality | 5 | 74.85 | -0.78 | [-0.96, -0.61] |
| different_class_image_0.3/fixed | 5 | 75.26 | -0.37 | [-0.59, -0.15] |
| different_class_image_0.3/image | 5 | 72.09 | -3.54 | [-3.72, -3.36] |
| different_class_image_0.3/text | 5 | 76.85 | +1.22 | [+1.04, +1.40] |
| different_class_text_0.3/by_quality | 5 | 71.41 | -0.72 | [-1.02, -0.41] |
| different_class_text_0.3/fixed | 5 | 71.78 | -0.35 | [-0.51, -0.19] |
| different_class_text_0.3/image | 5 | 73.82 | +1.70 | [+1.37, +2.02] |
| different_class_text_0.3/text | 5 | 68.84 | -3.29 | [-3.52, -3.06] |

### R09. Projection width

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| 128/baseline | 5 | 78.01 | +0.00 | [+0.00, +0.00] |
| 128/fixed | 5 | 79.04 | +1.02 | [+0.68, +1.37] |
| 128/local_tuned_blend | 5 | 78.99 | +0.98 | [+0.71, +1.24] |
| 128/rival | 5 | 79.11 | +1.10 | [+0.81, +1.38] |
| 256/baseline | 5 | 78.94 | +0.00 | [+0.00, +0.00] |
| 256/fixed | 5 | 79.70 | +0.76 | [+0.57, +0.95] |
| 256/local_tuned_blend | 5 | 79.30 | +0.36 | [+0.27, +0.44] |
| 256/rival | 5 | 79.52 | +0.58 | [+0.45, +0.72] |
| 256_fixed_sample | 5 | 80.63 | +0.79 | [+0.33, +1.24] |
| 512/baseline | 5 | 78.78 | +0.00 | [+0.00, +0.00] |
| 512/fixed | 5 | 79.96 | +1.17 | [+0.76, +1.58] |
| 512/local_tuned_blend | 5 | 79.63 | +0.84 | [+0.69, +0.99] |
| 512/rival | 5 | 79.81 | +1.02 | [+0.84, +1.20] |
| projected_vs_raw_sample | 5 | 80.63 | -0.52 | [-0.83, -0.22] |
| raw_fixed_sample | 5 | 81.16 | +1.31 | [+0.80, +1.81] |

### R10. Frozen split and Movies transfer

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 76.54 | +0.00 | [+0.00, +0.00] |
| movies_frozen_rival | 5 | 76.87 | -0.22 | [-0.49, +0.05] |
| reference/fixed | 5 | 77.09 | +0.55 | [+0.32, +0.78] |
| selected/adaptive | 5 | 77.18 | +0.64 | [+0.37, +0.91] |
| selected_vs_reference | 5 | 77.18 | +0.09 | [-0.10, +0.28] |

## Toys / roberta-clip / split-42

### C01. Identity and legacy cleaners

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| identity | 5 | 74.24 | +0.00 | [+0.00, +0.00] |
| legacy_cross | 5 | 74.25 | +0.01 | [-0.42, +0.45] |
| legacy_unimodal | 5 | 73.96 | -0.28 | [-0.51, -0.05] |

### C02. Repair training objectives

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| repair_both | 5 | 73.95 | -0.34 | [-0.86, +0.19] |
| repair_reconstruct | 5 | 74.12 | -0.17 | [-0.41, +0.07] |
| repair_task | 5 | 74.20 | -0.09 | [-0.69, +0.52] |

### C03. Shared versus matched half

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| matched_half_without_alignment | 5 | 73.95 | -0.34 | [-0.85, +0.18] |
| repair_both | 5 | 73.95 | -0.34 | [-0.86, +0.19] |
| repair_private | 5 | 73.95 | -0.34 | [-0.83, +0.16] |
| shared_source_without_alignment | 5 | 73.95 | -0.34 | [-0.86, +0.19] |

### C04. Node versus graph-message repair

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| repair_both | 5 | 73.95 | -0.34 | [-0.86, +0.19] |
| repair_both_high_agreement | 5 | 70.95 | -0.14 | [-1.03, +0.74] |
| repair_both_high_degree | 5 | 79.60 | -0.80 | [-1.52, -0.07] |
| repair_both_low_agreement | 5 | 76.83 | -0.48 | [-0.91, -0.05] |
| repair_both_low_degree | 5 | 70.29 | -0.05 | [-0.73, +0.62] |
| repair_messages | 5 | 73.93 | -0.36 | [-0.77, +0.05] |
| repair_messages_high_agreement | 5 | 70.92 | -0.17 | [-1.09, +0.76] |
| repair_messages_high_degree | 5 | 79.62 | -0.78 | [-1.39, -0.17] |
| repair_messages_low_agreement | 5 | 76.82 | -0.49 | [-0.85, -0.13] |
| repair_messages_low_degree | 5 | 70.25 | -0.10 | [-0.81, +0.62] |

### C05. Strength and selective repair

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/always | 5 | 73.95 | -0.34 | [-0.86, +0.19] |
| clean/validation_gate | 5 | 73.95 | -0.34 | [-0.86, +0.19] |
| clean/weak_constant | 5 | 74.26 | -0.02 | [-0.27, +0.23] |
| different_class_image_0.3/always | 5 | 67.79 | -0.20 | [-0.62, +0.22] |
| different_class_image_0.3/validation_gate | 5 | 67.80 | -0.19 | [-0.61, +0.23] |
| different_class_image_0.3/weak_constant | 5 | 67.92 | -0.07 | [-0.29, +0.15] |
| different_class_text_0.3/always | 5 | 68.69 | -0.43 | [-0.57, -0.29] |
| different_class_text_0.3/validation_gate | 5 | 68.70 | -0.43 | [-0.56, -0.29] |
| different_class_text_0.3/weak_constant | 5 | 69.04 | -0.09 | [-0.18, +0.01] |

### C06. Corruption factorial

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| coordinates_image_0.1/baseline | 5 | 74.21 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.1/baseline/affected | 5 | 69.85 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.1/fixed | 5 | 75.10 | +0.90 | [+0.61, +1.18] |
| coordinates_image_0.1/fixed/affected | 5 | 71.03 | +1.18 | [+0.30, +2.06] |
| coordinates_image_0.1/fixed_plus_clean | 5 | 75.20 | +0.99 | [+0.58, +1.41] |
| coordinates_image_0.1/fixed_plus_clean/affected | 5 | 70.71 | +0.86 | [-0.03, +1.74] |
| coordinates_image_0.1/repair_both | 5 | 73.96 | -0.25 | [-0.71, +0.22] |
| coordinates_image_0.1/repair_both/affected | 5 | 69.56 | -0.29 | [-0.96, +0.38] |
| coordinates_image_0.1/repair_reconstruct | 5 | 74.05 | -0.15 | [-0.36, +0.05] |
| coordinates_image_0.1/repair_reconstruct/affected | 5 | 69.39 | -0.47 | [-1.59, +0.66] |
| coordinates_image_0.3/baseline | 5 | 74.04 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.3/baseline/affected | 5 | 73.41 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.3/fixed | 5 | 75.09 | +1.05 | [+0.72, +1.37] |
| coordinates_image_0.3/fixed/affected | 5 | 74.15 | +0.74 | [+0.49, +0.98] |
| coordinates_image_0.3/fixed_plus_clean | 5 | 75.12 | +1.08 | [+0.76, +1.40] |
| coordinates_image_0.3/fixed_plus_clean/affected | 5 | 73.93 | +0.52 | [+0.02, +1.02] |
| coordinates_image_0.3/repair_both | 5 | 73.84 | -0.20 | [-0.52, +0.11] |
| coordinates_image_0.3/repair_both/affected | 5 | 72.95 | -0.46 | [-1.03, +0.10] |
| coordinates_image_0.3/repair_reconstruct | 5 | 73.85 | -0.19 | [-0.31, -0.07] |
| coordinates_image_0.3/repair_reconstruct/affected | 5 | 72.78 | -0.63 | [-1.10, -0.17] |
| coordinates_image_0.5/baseline | 5 | 73.85 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.5/baseline/affected | 5 | 72.63 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.5/fixed | 5 | 75.11 | +1.26 | [+0.97, +1.55] |
| coordinates_image_0.5/fixed/affected | 5 | 74.54 | +1.91 | [+1.56, +2.27] |
| coordinates_image_0.5/fixed_plus_clean | 5 | 74.95 | +1.10 | [+0.79, +1.41] |
| coordinates_image_0.5/fixed_plus_clean/affected | 5 | 73.99 | +1.37 | [+0.85, +1.88] |
| coordinates_image_0.5/repair_both | 5 | 73.49 | -0.36 | [-0.66, -0.06] |
| coordinates_image_0.5/repair_both/affected | 5 | 72.30 | -0.33 | [-0.86, +0.21] |
| coordinates_image_0.5/repair_reconstruct | 5 | 73.56 | -0.29 | [-0.54, -0.05] |
| coordinates_image_0.5/repair_reconstruct/affected | 5 | 72.26 | -0.37 | [-1.07, +0.34] |
| coordinates_text_0.1/baseline | 5 | 74.10 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.1/baseline/affected | 5 | 68.25 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.1/fixed | 5 | 75.17 | +1.07 | [+0.71, +1.43] |
| coordinates_text_0.1/fixed/affected | 5 | 73.30 | +5.04 | [+4.05, +6.04] |
| coordinates_text_0.1/fixed_plus_clean | 5 | 75.16 | +1.06 | [+0.63, +1.49] |
| coordinates_text_0.1/fixed_plus_clean/affected | 5 | 71.80 | +3.55 | [+2.12, +4.98] |
| coordinates_text_0.1/repair_both | 5 | 73.80 | -0.30 | [-0.78, +0.18] |
| coordinates_text_0.1/repair_both/affected | 5 | 69.13 | +0.88 | [-1.66, +3.41] |
| coordinates_text_0.1/repair_reconstruct | 5 | 73.92 | -0.18 | [-0.34, -0.02] |
| coordinates_text_0.1/repair_reconstruct/affected | 5 | 69.33 | +1.08 | [-0.26, +2.42] |
| coordinates_text_0.3/baseline | 5 | 73.80 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.3/baseline/affected | 5 | 73.40 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.3/fixed | 5 | 75.16 | +1.36 | [+1.02, +1.69] |
| coordinates_text_0.3/fixed/affected | 5 | 76.69 | +3.29 | [+2.74, +3.84] |
| coordinates_text_0.3/fixed_plus_clean | 5 | 74.91 | +1.10 | [+0.69, +1.52] |
| coordinates_text_0.3/fixed_plus_clean/affected | 5 | 75.50 | +2.09 | [+1.25, +2.94] |
| coordinates_text_0.3/repair_both | 5 | 73.41 | -0.40 | [-0.82, +0.03] |
| coordinates_text_0.3/repair_both/affected | 5 | 73.06 | -0.34 | [-1.68, +1.01] |
| coordinates_text_0.3/repair_reconstruct | 5 | 73.57 | -0.23 | [-0.41, -0.05] |
| coordinates_text_0.3/repair_reconstruct/affected | 5 | 73.41 | +0.01 | [-1.05, +1.07] |
| coordinates_text_0.5/baseline | 5 | 73.52 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.5/baseline/affected | 5 | 73.12 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.5/fixed | 5 | 74.88 | +1.36 | [+1.01, +1.71] |
| coordinates_text_0.5/fixed/affected | 5 | 75.67 | +2.54 | [+1.90, +3.19] |
| coordinates_text_0.5/fixed_plus_clean | 5 | 74.66 | +1.14 | [+0.82, +1.46] |
| coordinates_text_0.5/fixed_plus_clean/affected | 5 | 74.99 | +1.87 | [+1.25, +2.48] |
| coordinates_text_0.5/repair_both | 5 | 73.14 | -0.38 | [-0.81, +0.04] |
| coordinates_text_0.5/repair_both/affected | 5 | 72.91 | -0.21 | [-1.25, +0.83] |
| coordinates_text_0.5/repair_reconstruct | 5 | 73.31 | -0.21 | [-0.39, -0.03] |
| coordinates_text_0.5/repair_reconstruct/affected | 5 | 73.15 | +0.03 | [-0.80, +0.86] |
| different_class_image_0.1/baseline | 5 | 72.51 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.1/baseline/affected | 5 | 53.21 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.1/fixed | 5 | 72.10 | -0.40 | [-0.75, -0.06] |
| different_class_image_0.1/fixed/affected | 5 | 42.37 | -10.84 | [-12.41, -9.27] |
| different_class_image_0.1/fixed_plus_clean | 5 | 72.90 | +0.39 | [-0.09, +0.88] |
| different_class_image_0.1/fixed_plus_clean/affected | 5 | 48.31 | -4.90 | [-6.45, -3.36] |
| different_class_image_0.1/repair_both | 5 | 72.20 | -0.30 | [-0.72, +0.12] |
| different_class_image_0.1/repair_both/affected | 5 | 52.82 | -0.39 | [-1.16, +0.38] |
| different_class_image_0.1/repair_reconstruct | 5 | 72.31 | -0.19 | [-0.40, +0.01] |
| different_class_image_0.1/repair_reconstruct/affected | 5 | 52.87 | -0.35 | [-1.03, +0.34] |
| different_class_image_0.3/baseline | 5 | 67.99 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.3/baseline/affected | 5 | 52.78 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.3/fixed | 5 | 65.21 | -2.78 | [-3.07, -2.49] |
| different_class_image_0.3/fixed/affected | 5 | 40.84 | -11.94 | [-13.12, -10.77] |
| different_class_image_0.3/fixed_plus_clean | 5 | 67.28 | -0.71 | [-1.05, -0.37] |
| different_class_image_0.3/fixed_plus_clean/affected | 5 | 47.39 | -5.39 | [-5.78, -5.00] |
| different_class_image_0.3/repair_both | 5 | 67.79 | -0.20 | [-0.62, +0.22] |
| different_class_image_0.3/repair_both/affected | 5 | 52.85 | +0.07 | [-0.96, +1.10] |
| different_class_image_0.3/repair_reconstruct | 5 | 67.81 | -0.18 | [-0.48, +0.12] |
| different_class_image_0.3/repair_reconstruct/affected | 5 | 52.66 | -0.12 | [-0.52, +0.29] |
| different_class_image_0.5/baseline | 5 | 63.88 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.5/baseline/affected | 5 | 52.41 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.5/fixed | 5 | 58.39 | -5.49 | [-5.98, -4.99] |
| different_class_image_0.5/fixed/affected | 5 | 40.47 | -11.94 | [-12.78, -11.10] |
| different_class_image_0.5/fixed_plus_clean | 5 | 61.81 | -2.07 | [-2.49, -1.64] |
| different_class_image_0.5/fixed_plus_clean/affected | 5 | 47.21 | -5.20 | [-5.50, -4.91] |
| different_class_image_0.5/repair_both | 5 | 63.78 | -0.10 | [-0.44, +0.24] |
| different_class_image_0.5/repair_both/affected | 5 | 52.72 | +0.31 | [-0.33, +0.96] |
| different_class_image_0.5/repair_reconstruct | 5 | 63.79 | -0.09 | [-0.34, +0.16] |
| different_class_image_0.5/repair_reconstruct/affected | 5 | 52.53 | +0.12 | [-0.24, +0.48] |
| different_class_text_0.1/baseline | 5 | 72.81 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.1/baseline/affected | 5 | 55.75 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.1/fixed | 5 | 72.54 | -0.28 | [-0.59, +0.04] |
| different_class_text_0.1/fixed/affected | 5 | 47.34 | -8.41 | [-9.29, -7.53] |
| different_class_text_0.1/fixed_plus_clean | 5 | 73.25 | +0.43 | [+0.18, +0.69] |
| different_class_text_0.1/fixed_plus_clean/affected | 5 | 52.11 | -3.64 | [-4.93, -2.34] |
| different_class_text_0.1/repair_both | 5 | 72.38 | -0.44 | [-0.65, -0.23] |
| different_class_text_0.1/repair_both/affected | 5 | 54.87 | -0.87 | [-1.28, -0.46] |
| different_class_text_0.1/repair_reconstruct | 5 | 72.48 | -0.34 | [-0.41, -0.27] |
| different_class_text_0.1/repair_reconstruct/affected | 5 | 55.05 | -0.70 | [-1.09, -0.30] |
| different_class_text_0.3/baseline | 5 | 69.12 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/baseline/affected | 5 | 58.66 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/fixed | 5 | 67.08 | -2.04 | [-2.46, -1.63] |
| different_class_text_0.3/fixed/affected | 5 | 50.63 | -8.03 | [-9.02, -7.03] |
| different_class_text_0.3/fixed_plus_clean | 5 | 68.48 | -0.64 | [-0.97, -0.32] |
| different_class_text_0.3/fixed_plus_clean/affected | 5 | 54.86 | -3.80 | [-4.79, -2.80] |
| different_class_text_0.3/repair_both | 5 | 68.69 | -0.43 | [-0.57, -0.29] |
| different_class_text_0.3/repair_both/affected | 5 | 57.97 | -0.68 | [-1.50, +0.13] |
| different_class_text_0.3/repair_reconstruct | 5 | 68.79 | -0.33 | [-0.39, -0.27] |
| different_class_text_0.3/repair_reconstruct/affected | 5 | 58.19 | -0.47 | [-1.31, +0.36] |
| different_class_text_0.5/baseline | 5 | 65.66 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.5/baseline/affected | 5 | 57.71 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.5/fixed | 5 | 61.31 | -4.35 | [-4.76, -3.94] |
| different_class_text_0.5/fixed/affected | 5 | 49.07 | -8.64 | [-9.33, -7.95] |
| different_class_text_0.5/fixed_plus_clean | 5 | 63.72 | -1.94 | [-2.35, -1.52] |
| different_class_text_0.5/fixed_plus_clean/affected | 5 | 53.50 | -4.20 | [-4.91, -3.50] |
| different_class_text_0.5/repair_both | 5 | 65.08 | -0.58 | [-0.82, -0.34] |
| different_class_text_0.5/repair_both/affected | 5 | 57.17 | -0.54 | [-1.34, +0.27] |
| different_class_text_0.5/repair_reconstruct | 5 | 65.19 | -0.47 | [-0.55, -0.40] |
| different_class_text_0.5/repair_reconstruct/affected | 5 | 57.37 | -0.34 | [-1.01, +0.33] |
| drop_image_0.1/baseline | 5 | 73.90 | +0.00 | [+0.00, +0.00] |
| drop_image_0.1/baseline/affected | 5 | 66.71 | +0.00 | [+0.00, +0.00] |
| drop_image_0.1/fixed | 5 | 74.76 | +0.86 | [+0.50, +1.23] |
| drop_image_0.1/fixed/affected | 5 | 67.36 | +0.65 | [-0.49, +1.79] |
| drop_image_0.1/fixed_plus_clean | 5 | 75.02 | +1.13 | [+0.70, +1.56] |
| drop_image_0.1/fixed_plus_clean/affected | 5 | 68.45 | +1.74 | [+0.55, +2.92] |
| drop_image_0.1/repair_both | 5 | 73.67 | -0.22 | [-0.72, +0.27] |
| drop_image_0.1/repair_both/affected | 5 | 66.51 | -0.20 | [-1.99, +1.59] |
| drop_image_0.1/repair_reconstruct | 5 | 73.74 | -0.16 | [-0.39, +0.07] |
| drop_image_0.1/repair_reconstruct/affected | 5 | 66.24 | -0.48 | [-1.89, +0.94] |
| drop_image_0.3/baseline | 5 | 72.53 | +0.00 | [+0.00, +0.00] |
| drop_image_0.3/baseline/affected | 5 | 68.06 | +0.00 | [+0.00, +0.00] |
| drop_image_0.3/fixed | 5 | 73.88 | +1.35 | [+1.00, +1.69] |
| drop_image_0.3/fixed/affected | 5 | 69.96 | +1.89 | [+0.87, +2.92] |
| drop_image_0.3/fixed_plus_clean | 5 | 74.26 | +1.72 | [+1.43, +2.02] |
| drop_image_0.3/fixed_plus_clean/affected | 5 | 70.80 | +2.73 | [+2.03, +3.44] |
| drop_image_0.3/repair_both | 5 | 72.46 | -0.07 | [-0.47, +0.33] |
| drop_image_0.3/repair_both/affected | 5 | 67.84 | -0.23 | [-1.63, +1.17] |
| drop_image_0.3/repair_reconstruct | 5 | 72.51 | -0.03 | [-0.39, +0.33] |
| drop_image_0.3/repair_reconstruct/affected | 5 | 67.87 | -0.20 | [-1.39, +1.00] |
| drop_image_0.5/baseline | 5 | 71.45 | +0.00 | [+0.00, +0.00] |
| drop_image_0.5/baseline/affected | 5 | 67.62 | +0.00 | [+0.00, +0.00] |
| drop_image_0.5/fixed | 5 | 73.19 | +1.74 | [+1.42, +2.05] |
| drop_image_0.5/fixed/affected | 5 | 70.74 | +3.12 | [+2.33, +3.92] |
| drop_image_0.5/fixed_plus_clean | 5 | 73.37 | +1.91 | [+1.45, +2.38] |
| drop_image_0.5/fixed_plus_clean/affected | 5 | 70.79 | +3.17 | [+2.43, +3.92] |
| drop_image_0.5/repair_both | 5 | 71.13 | -0.33 | [-0.83, +0.18] |
| drop_image_0.5/repair_both/affected | 5 | 67.17 | -0.45 | [-1.42, +0.52] |
| drop_image_0.5/repair_reconstruct | 5 | 71.24 | -0.21 | [-0.58, +0.15] |
| drop_image_0.5/repair_reconstruct/affected | 5 | 67.32 | -0.30 | [-1.10, +0.50] |
| drop_text_0.1/baseline | 5 | 73.67 | +0.00 | [+0.00, +0.00] |
| drop_text_0.1/baseline/affected | 5 | 64.91 | +0.00 | [+0.00, +0.00] |
| drop_text_0.1/fixed | 5 | 74.65 | +0.99 | [+0.63, +1.34] |
| drop_text_0.1/fixed/affected | 5 | 68.61 | +3.71 | [+3.16, +4.25] |
| drop_text_0.1/fixed_plus_clean | 5 | 74.77 | +1.10 | [+0.78, +1.41] |
| drop_text_0.1/fixed_plus_clean/affected | 5 | 67.97 | +3.06 | [+2.10, +4.02] |
| drop_text_0.1/repair_both | 5 | 73.30 | -0.36 | [-0.74, +0.01] |
| drop_text_0.1/repair_both/affected | 5 | 64.97 | +0.07 | [-2.04, +2.17] |
| drop_text_0.1/repair_reconstruct | 5 | 73.35 | -0.32 | [-0.47, -0.16] |
| drop_text_0.1/repair_reconstruct/affected | 5 | 64.51 | -0.39 | [-1.97, +1.18] |
| drop_text_0.3/baseline | 5 | 71.99 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/baseline/affected | 5 | 67.79 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/fixed | 5 | 73.36 | +1.37 | [+0.85, +1.88] |
| drop_text_0.3/fixed/affected | 5 | 70.94 | +3.16 | [+2.04, +4.28] |
| drop_text_0.3/fixed_plus_clean | 5 | 73.64 | +1.64 | [+1.23, +2.06] |
| drop_text_0.3/fixed_plus_clean/affected | 5 | 71.62 | +3.83 | [+2.91, +4.75] |
| drop_text_0.3/repair_both | 5 | 71.58 | -0.41 | [-0.70, -0.13] |
| drop_text_0.3/repair_both/affected | 5 | 67.19 | -0.60 | [-1.35, +0.15] |
| drop_text_0.3/repair_reconstruct | 5 | 71.59 | -0.40 | [-0.58, -0.21] |
| drop_text_0.3/repair_reconstruct/affected | 5 | 67.08 | -0.70 | [-1.80, +0.40] |
| drop_text_0.5/baseline | 5 | 70.65 | +0.00 | [+0.00, +0.00] |
| drop_text_0.5/baseline/affected | 5 | 67.70 | +0.00 | [+0.00, +0.00] |
| drop_text_0.5/fixed | 5 | 72.14 | +1.49 | [+1.04, +1.94] |
| drop_text_0.5/fixed/affected | 5 | 70.55 | +2.85 | [+1.92, +3.79] |
| drop_text_0.5/fixed_plus_clean | 5 | 72.57 | +1.92 | [+1.61, +2.23] |
| drop_text_0.5/fixed_plus_clean/affected | 5 | 71.15 | +3.45 | [+2.63, +4.27] |
| drop_text_0.5/repair_both | 5 | 70.09 | -0.56 | [-0.99, -0.13] |
| drop_text_0.5/repair_both/affected | 5 | 67.14 | -0.56 | [-1.06, -0.06] |
| drop_text_0.5/repair_reconstruct | 5 | 70.20 | -0.45 | [-0.93, +0.03] |
| drop_text_0.5/repair_reconstruct/affected | 5 | 67.20 | -0.50 | [-1.26, +0.27] |
| same_class_image_0.1/baseline | 5 | 75.23 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.1/baseline/affected | 5 | 81.11 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.1/fixed | 5 | 77.21 | +1.98 | [+1.65, +2.31] |
| same_class_image_0.1/fixed/affected | 5 | 93.38 | +12.27 | [+11.19, +13.35] |
| same_class_image_0.1/fixed_plus_clean | 5 | 77.02 | +1.80 | [+1.34, +2.26] |
| same_class_image_0.1/fixed_plus_clean/affected | 5 | 89.69 | +8.58 | [+6.81, +10.35] |
| same_class_image_0.1/repair_both | 5 | 74.99 | -0.24 | [-0.85, +0.37] |
| same_class_image_0.1/repair_both/affected | 5 | 80.96 | -0.15 | [-1.72, +1.43] |
| same_class_image_0.1/repair_reconstruct | 5 | 75.09 | -0.14 | [-0.52, +0.24] |
| same_class_image_0.1/repair_reconstruct/affected | 5 | 81.03 | -0.08 | [-1.90, +1.73] |
| same_class_image_0.3/baseline | 5 | 76.39 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.3/baseline/affected | 5 | 81.66 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.3/fixed | 5 | 80.60 | +4.21 | [+3.78, +4.64] |
| same_class_image_0.3/fixed/affected | 5 | 93.21 | +11.55 | [+10.55, +12.56] |
| same_class_image_0.3/fixed_plus_clean | 5 | 79.85 | +3.46 | [+2.89, +4.03] |
| same_class_image_0.3/fixed_plus_clean/affected | 5 | 90.22 | +8.56 | [+7.29, +9.84] |
| same_class_image_0.3/repair_both | 5 | 76.38 | -0.01 | [-0.87, +0.86] |
| same_class_image_0.3/repair_both/affected | 5 | 81.71 | +0.05 | [-1.75, +1.85] |
| same_class_image_0.3/repair_reconstruct | 5 | 76.46 | +0.07 | [-0.60, +0.74] |
| same_class_image_0.3/repair_reconstruct/affected | 5 | 81.79 | +0.13 | [-1.26, +1.53] |
| same_class_image_0.5/baseline | 5 | 78.34 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.5/baseline/affected | 5 | 81.68 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.5/fixed | 5 | 84.66 | +6.32 | [+5.98, +6.65] |
| same_class_image_0.5/fixed/affected | 5 | 93.78 | +12.10 | [+11.50, +12.69] |
| same_class_image_0.5/fixed_plus_clean | 5 | 83.13 | +4.79 | [+4.19, +5.39] |
| same_class_image_0.5/fixed_plus_clean/affected | 5 | 90.45 | +8.77 | [+7.76, +9.77] |
| same_class_image_0.5/repair_both | 5 | 78.19 | -0.14 | [-0.83, +0.54] |
| same_class_image_0.5/repair_both/affected | 5 | 81.70 | +0.02 | [-0.97, +1.01] |
| same_class_image_0.5/repair_reconstruct | 5 | 78.20 | -0.13 | [-0.74, +0.47] |
| same_class_image_0.5/repair_reconstruct/affected | 5 | 81.58 | -0.10 | [-1.07, +0.87] |
| same_class_text_0.1/baseline | 5 | 75.34 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.1/baseline/affected | 5 | 79.96 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.1/fixed | 5 | 77.22 | +1.88 | [+1.45, +2.31] |
| same_class_text_0.1/fixed/affected | 5 | 91.70 | +11.74 | [+10.16, +13.32] |
| same_class_text_0.1/fixed_plus_clean | 5 | 76.95 | +1.61 | [+1.18, +2.04] |
| same_class_text_0.1/fixed_plus_clean/affected | 5 | 88.12 | +8.16 | [+6.88, +9.45] |
| same_class_text_0.1/repair_both | 5 | 74.97 | -0.37 | [-0.59, -0.14] |
| same_class_text_0.1/repair_both/affected | 5 | 80.24 | +0.28 | [-0.84, +1.41] |
| same_class_text_0.1/repair_reconstruct | 5 | 75.08 | -0.26 | [-0.43, -0.09] |
| same_class_text_0.1/repair_reconstruct/affected | 5 | 80.31 | +0.35 | [-0.97, +1.67] |
| same_class_text_0.3/baseline | 5 | 75.95 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.3/baseline/affected | 5 | 80.29 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.3/fixed | 5 | 79.81 | +3.85 | [+3.44, +4.26] |
| same_class_text_0.3/fixed/affected | 5 | 91.05 | +10.76 | [+9.99, +11.53] |
| same_class_text_0.3/fixed_plus_clean | 5 | 78.93 | +2.97 | [+2.68, +3.27] |
| same_class_text_0.3/fixed_plus_clean/affected | 5 | 88.07 | +7.78 | [+7.14, +8.41] |
| same_class_text_0.3/repair_both | 5 | 75.77 | -0.18 | [-0.39, +0.02] |
| same_class_text_0.3/repair_both/affected | 5 | 80.50 | +0.20 | [-0.54, +0.95] |
| same_class_text_0.3/repair_reconstruct | 5 | 75.82 | -0.13 | [-0.40, +0.14] |
| same_class_text_0.3/repair_reconstruct/affected | 5 | 80.56 | +0.27 | [-0.38, +0.92] |
| same_class_text_0.5/baseline | 5 | 77.16 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.5/baseline/affected | 5 | 80.14 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.5/fixed | 5 | 82.63 | +5.47 | [+4.97, +5.97] |
| same_class_text_0.5/fixed/affected | 5 | 90.94 | +10.80 | [+10.02, +11.58] |
| same_class_text_0.5/fixed_plus_clean | 5 | 81.23 | +4.06 | [+3.75, +4.37] |
| same_class_text_0.5/fixed_plus_clean/affected | 5 | 87.94 | +7.79 | [+7.18, +8.41] |
| same_class_text_0.5/repair_both | 5 | 76.90 | -0.26 | [-0.68, +0.16] |
| same_class_text_0.5/repair_both/affected | 5 | 80.31 | +0.17 | [-0.46, +0.79] |
| same_class_text_0.5/repair_reconstruct | 5 | 77.00 | -0.17 | [-0.57, +0.24] |
| same_class_text_0.5/repair_reconstruct/affected | 5 | 80.36 | +0.22 | [-0.52, +0.95] |

### C07. Clean contribution at fixed retrieval

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 74.29 | +0.00 | [+0.00, +0.00] |
| clean_increment | 5 | 75.10 | +0.08 | [-0.05, +0.22] |
| local_tuned_blend | 5 | 75.10 | +0.81 | [+0.37, +1.24] |
| no_clean | 5 | 75.01 | +0.72 | [+0.39, +1.06] |
| tuned_fixed | 5 | 75.23 | +0.94 | [+0.62, +1.26] |
| tuned_rival | 5 | 75.12 | +0.83 | [+0.59, +1.07] |

### C08. Matched memory controls

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| different_class_text_0.3/repair_both | 5 | 57.97 | -0.68 | [-1.50, +0.13] |
| different_class_text_0.3/repair_memory | 5 | 57.93 | -0.73 | [-1.53, +0.08] |
| different_class_text_0.3/repair_random | 5 | 57.95 | -0.71 | [-1.57, +0.15] |
| repair_both | 5 | 73.95 | -0.34 | [-0.86, +0.19] |
| repair_memory | 5 | 73.97 | -0.32 | [-0.83, +0.19] |
| repair_random | 5 | 73.95 | -0.34 | [-0.84, +0.16] |

### C09. Reconstruction and task agreement

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| drop_image_0.3/matched_mse_both_vs_reconstruct | 5 | 68.14 | -0.28 | [-1.28, +0.72] |
| drop_image_0.3/repair_both | 5 | 67.84 | -0.23 | [-1.63, +1.17] |
| drop_image_0.3/repair_reconstruct | 5 | 67.87 | -0.20 | [-1.39, +1.00] |
| drop_image_0.3/repair_task | 5 | 68.18 | +0.12 | [-1.24, +1.47] |
| drop_text_0.3/matched_mse_both_vs_reconstruct | 5 | 65.30 | +0.10 | [-0.60, +0.80] |
| drop_text_0.3/repair_both | 5 | 67.19 | -0.60 | [-1.35, +0.15] |
| drop_text_0.3/repair_reconstruct | 5 | 67.08 | -0.70 | [-1.80, +0.40] |
| drop_text_0.3/repair_task | 5 | 67.10 | -0.69 | [-1.44, +0.06] |

### C10. Frozen split confirmation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 74.15 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/original_clean | 5 | 54.53 | +0.31 | [-0.56, +1.18] |
| different_class_text_0.3/repair_task | 5 | 53.85 | -0.36 | [-0.76, +0.03] |
| reference/original_clean | 5 | 74.30 | +0.15 | [-0.08, +0.38] |
| selected/repair_task | 5 | 74.15 | -0.00 | [-0.49, +0.49] |
| selected_vs_reference | 5 | 74.15 | -0.15 | [-0.69, +0.39] |

### L01. Version comparison

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 74.29 | +0.00 | [+0.00, +0.00] |
| local_interaction | 5 | 74.25 | -0.04 | [-0.50, +0.42] |
| local_residual | 5 | 74.18 | -0.10 | [-0.60, +0.40] |
| original_local | 5 | 73.48 | -0.81 | [-1.46, -0.16] |

### L02. Unimodal and interaction controls

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| concat | 5 | 73.93 | -0.36 | [-0.77, +0.06] |
| image | 5 | 74.15 | -0.14 | [-0.44, +0.15] |
| interaction | 5 | 73.73 | -0.56 | [-0.95, -0.16] |
| interaction_vs_validation_text | 5 | 73.73 | -0.30 | [-0.84, +0.24] |
| text | 5 | 74.03 | -0.26 | [-0.72, +0.20] |

### L03. Auxiliary loss by modality dropout

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| auxFalse_dropFalse | 5 | 74.00 | -0.29 | [-0.56, -0.02] |
| auxFalse_dropTrue | 5 | 73.95 | -0.34 | [-0.66, -0.02] |
| auxTrue_dropFalse | 5 | 73.64 | -0.64 | [-1.20, -0.09] |
| auxTrue_dropTrue | 5 | 73.93 | -0.36 | [-0.72, +0.01] |

### L04. Paired interaction intervention

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| different_class_image_0.3/original_pair | 5 | 73.34 | -0.98 | [-1.96, -0.01] |
| different_class_image_0.3/swapped_interaction_only | 5 | 73.62 | -0.70 | [-1.28, -0.13] |
| different_class_text_0.3/original_pair | 5 | 75.08 | +0.09 | [-0.64, +0.82] |
| different_class_text_0.3/swapped_interaction_only | 5 | 74.79 | -0.19 | [-0.78, +0.39] |
| same_class_image_0.3/original_pair | 5 | 73.34 | -0.98 | [-1.96, -0.01] |
| same_class_image_0.3/swapped_interaction_only | 5 | 73.72 | -0.60 | [-1.48, +0.27] |
| same_class_text_0.3/original_pair | 5 | 75.08 | +0.09 | [-0.64, +0.82] |
| same_class_text_0.3/swapped_interaction_only | 5 | 74.74 | -0.25 | [-0.97, +0.47] |

### L05. Equal-coverage Local gates

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| constant | 5 | 73.73 | -0.56 | [-0.95, -0.16] |
| graph_0.1 | 5 | 74.13 | -0.16 | [-0.29, -0.04] |
| graph_0.25 | 5 | 74.04 | -0.25 | [-0.32, -0.17] |
| graph_0.5 | 5 | 73.68 | -0.61 | [-0.83, -0.38] |
| graph_0.75 | 5 | 73.81 | -0.48 | [-0.79, -0.18] |
| random_0.1 | 5 | 74.27 | -0.02 | [-0.22, +0.19] |
| random_0.25 | 5 | 74.23 | -0.06 | [-0.33, +0.22] |
| random_0.5 | 5 | 74.18 | -0.10 | [-0.47, +0.26] |
| random_0.75 | 5 | 73.82 | -0.47 | [-0.82, -0.11] |
| uncertainty_0.1 | 5 | 73.71 | -0.58 | [-0.84, -0.31] |
| uncertainty_0.25 | 5 | 73.73 | -0.56 | [-0.95, -0.16] |
| uncertainty_0.5 | 5 | 73.73 | -0.56 | [-0.95, -0.16] |
| uncertainty_0.75 | 5 | 73.73 | -0.56 | [-0.95, -0.16] |

### L06. Degree and disagreement subgroups

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| agree/concat | 5 | 81.06 | -0.37 | [-0.99, +0.25] |
| agree/image | 5 | 81.09 | -0.34 | [-0.59, -0.10] |
| agree/interaction | 5 | 81.07 | -0.36 | [-0.63, -0.09] |
| agree/text | 5 | 81.11 | -0.32 | [-0.92, +0.28] |
| disagree/concat | 5 | 64.30 | -0.53 | [-1.33, +0.27] |
| disagree/image | 5 | 64.78 | -0.05 | [-0.56, +0.47] |
| disagree/interaction | 5 | 63.97 | -0.85 | [-1.68, -0.02] |
| disagree/text | 5 | 64.57 | -0.26 | [-0.80, +0.29] |
| high_agreement/concat | 5 | 71.40 | +0.31 | [-0.17, +0.79] |
| high_agreement/image | 5 | 71.11 | +0.02 | [-0.43, +0.47] |
| high_agreement/interaction | 5 | 71.19 | +0.10 | [-0.59, +0.79] |
| high_agreement/text | 5 | 71.50 | +0.41 | [-0.18, +0.99] |
| high_degree/concat | 5 | 79.38 | -1.01 | [-2.10, +0.08] |
| high_degree/image | 5 | 79.98 | -0.41 | [-0.72, -0.11] |
| high_degree/interaction | 5 | 79.28 | -1.12 | [-1.69, -0.55] |
| high_degree/text | 5 | 79.31 | -1.09 | [-1.70, -0.47] |
| low_agreement/concat | 5 | 76.33 | -0.98 | [-1.73, -0.23] |
| low_agreement/image | 5 | 77.04 | -0.27 | [-0.59, +0.05] |
| low_agreement/interaction | 5 | 76.08 | -1.23 | [-1.72, -0.73] |
| low_agreement/text | 5 | 76.36 | -0.95 | [-1.45, -0.45] |
| low_degree/concat | 5 | 70.43 | +0.09 | [-0.46, +0.63] |
| low_degree/image | 5 | 70.42 | +0.08 | [-0.31, +0.46] |
| low_degree/interaction | 5 | 70.12 | -0.23 | [-0.60, +0.15] |
| low_degree/text | 5 | 70.59 | +0.24 | [-0.30, +0.79] |

### L07. Residual cap

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| cap_0.4 | 5 | 74.12 | -0.17 | [-0.70, +0.36] |
| cap_1.0 | 5 | 73.93 | -0.36 | [-0.72, +0.01] |
| cap_2.0 | 5 | 74.03 | -0.25 | [-1.19, +0.68] |

### L08. Independent versus joint ranking

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| independent_matched | 5 | 74.66 | +0.38 | [-0.24, +0.99] |
| joint_fixed | 5 | 74.34 | +0.05 | [-0.46, +0.56] |
| joint_rank | 5 | 73.96 | -0.33 | [-0.68, +0.02] |
| local_only_matched | 5 | 73.83 | -0.46 | [-0.98, +0.06] |

### L09. Missing-modality training

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/no_dropout | 5 | 73.64 | -0.64 | [-1.20, -0.09] |
| clean/original | 5 | 73.48 | -0.81 | [-1.46, -0.16] |
| clean/with_dropout | 5 | 73.93 | -0.36 | [-0.72, +0.01] |
| drop_image_0.1/no_dropout | 5 | 73.32 | -0.58 | [-1.06, -0.10] |
| drop_image_0.1/no_dropout/affected | 5 | 66.29 | -0.42 | [-1.73, +0.89] |
| drop_image_0.1/original | 5 | 73.02 | -0.88 | [-1.47, -0.29] |
| drop_image_0.1/original/affected | 5 | 65.27 | -1.44 | [-2.83, -0.05] |
| drop_image_0.1/with_dropout | 5 | 73.60 | -0.29 | [-0.57, -0.01] |
| drop_image_0.1/with_dropout/affected | 5 | 66.24 | -0.48 | [-0.95, -0.00] |
| drop_image_0.3/no_dropout | 5 | 72.20 | -0.33 | [-0.74, +0.07] |
| drop_image_0.3/no_dropout/affected | 5 | 68.40 | +0.34 | [-0.40, +1.07] |
| drop_image_0.3/original | 5 | 71.37 | -1.16 | [-1.59, -0.73] |
| drop_image_0.3/original/affected | 5 | 66.02 | -2.04 | [-3.22, -0.87] |
| drop_image_0.3/with_dropout | 5 | 72.57 | +0.04 | [-0.17, +0.24] |
| drop_image_0.3/with_dropout/affected | 5 | 68.53 | +0.46 | [-0.14, +1.06] |
| drop_image_0.5/no_dropout | 5 | 71.27 | -0.18 | [-0.56, +0.19] |
| drop_image_0.5/no_dropout/affected | 5 | 68.06 | +0.44 | [-0.03, +0.90] |
| drop_image_0.5/original | 5 | 70.00 | -1.45 | [-2.15, -0.76] |
| drop_image_0.5/original/affected | 5 | 65.47 | -2.14 | [-3.58, -0.71] |
| drop_image_0.5/with_dropout | 5 | 71.53 | +0.07 | [-0.37, +0.52] |
| drop_image_0.5/with_dropout/affected | 5 | 68.09 | +0.47 | [-0.31, +1.26] |
| drop_text_0.1/no_dropout | 5 | 73.06 | -0.61 | [-1.21, -0.02] |
| drop_text_0.1/no_dropout/affected | 5 | 64.96 | +0.06 | [-1.46, +1.57] |
| drop_text_0.1/original | 5 | 72.76 | -0.91 | [-1.49, -0.32] |
| drop_text_0.1/original/affected | 5 | 63.78 | -1.13 | [-2.55, +0.30] |
| drop_text_0.1/with_dropout | 5 | 73.32 | -0.35 | [-0.76, +0.05] |
| drop_text_0.1/with_dropout/affected | 5 | 65.05 | +0.14 | [-1.12, +1.40] |
| drop_text_0.3/no_dropout | 5 | 71.54 | -0.46 | [-1.18, +0.27] |
| drop_text_0.3/no_dropout/affected | 5 | 68.16 | +0.38 | [-0.68, +1.43] |
| drop_text_0.3/original | 5 | 70.87 | -1.12 | [-1.77, -0.47] |
| drop_text_0.3/original/affected | 5 | 66.12 | -1.66 | [-2.76, -0.56] |
| drop_text_0.3/with_dropout | 5 | 71.75 | -0.24 | [-0.76, +0.29] |
| drop_text_0.3/with_dropout/affected | 5 | 68.20 | +0.41 | [-0.50, +1.31] |
| drop_text_0.5/no_dropout | 5 | 70.44 | -0.21 | [-0.85, +0.43] |
| drop_text_0.5/no_dropout/affected | 5 | 68.09 | +0.39 | [-0.56, +1.34] |
| drop_text_0.5/original | 5 | 69.62 | -1.03 | [-1.57, -0.49] |
| drop_text_0.5/original/affected | 5 | 66.63 | -1.07 | [-1.83, -0.31] |
| drop_text_0.5/with_dropout | 5 | 70.55 | -0.09 | [-0.49, +0.30] |
| drop_text_0.5/with_dropout/affected | 5 | 68.03 | +0.33 | [-0.32, +0.98] |

### L10. Frozen split confirmation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 74.15 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/local_residual | 5 | 67.10 | -0.28 | [-1.11, +0.55] |
| drop_text_0.3/original_local | 5 | 66.85 | -0.53 | [-1.08, +0.01] |
| reference/original_local | 5 | 74.24 | +0.09 | [-0.40, +0.57] |
| selected/local_residual | 5 | 74.18 | +0.03 | [-0.06, +0.12] |
| selected_vs_reference | 5 | 74.18 | -0.05 | [-0.60, +0.49] |

### R01. Version comparison

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| adaptive | 5 | 74.95 | +0.66 | [+0.48, +0.85] |
| baseline | 5 | 74.29 | +0.00 | [+0.00, +0.00] |
| fixed | 5 | 75.23 | +0.94 | [+0.62, +1.26] |
| legacy | 5 | 75.23 | +0.94 | [+0.62, +1.26] |
| residual | 5 | 74.85 | +0.56 | [+0.32, +0.79] |
| rival | 5 | 75.12 | +0.83 | [+0.59, +1.07] |

### R02. Class prior

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| prior_0.0 | 5 | 75.15 | +0.87 | [+0.51, +1.22] |
| prior_0.25 | 5 | 75.23 | +0.94 | [+0.62, +1.26] |
| prior_0.5 | 5 | 75.25 | +0.97 | [+0.52, +1.41] |

### R03. Balanced rival control

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| balanced_from_rivals | 5 | 52.49 | +4.10 | [+2.53, +5.68] |
| global_from_rivals | 5 | 51.87 | +3.48 | [+1.85, +5.12] |
| rival_native | 5 | 75.12 | +0.83 | [+0.59, +1.07] |
| top_rivals | 5 | 75.12 | +0.83 | [+0.59, +1.07] |

### R04. Adaptive k and abstention

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| adaptive_k | 5 | 75.25 | +0.96 | [+0.50, +1.42] |
| adaptive_k_abstain | 5 | 74.56 | +0.27 | [-0.03, +0.57] |
| adaptive_k_abstain_hub | 5 | 74.65 | +0.36 | [+0.08, +0.64] |
| fixed_k | 5 | 75.23 | +0.94 | [+0.62, +1.26] |

### R05. Equal-coverage gates

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline_uncertainty_0.1 | 5 | 74.64 | +0.36 | [+0.12, +0.60] |
| baseline_uncertainty_0.25 | 5 | 75.25 | +0.96 | [+0.66, +1.27] |
| baseline_uncertainty_0.5 | 5 | 75.25 | +0.96 | [+0.64, +1.28] |
| baseline_uncertainty_0.75 | 5 | 75.23 | +0.94 | [+0.62, +1.26] |
| neighbor_quality_0.1 | 5 | 74.65 | +0.36 | [+0.24, +0.48] |
| neighbor_quality_0.25 | 5 | 74.81 | +0.52 | [+0.32, +0.72] |
| neighbor_quality_0.5 | 5 | 75.06 | +0.77 | [+0.53, +1.01] |
| neighbor_quality_0.75 | 5 | 75.12 | +0.83 | [+0.51, +1.14] |
| random_0.1 | 5 | 74.44 | +0.15 | [+0.02, +0.28] |
| random_0.25 | 5 | 74.55 | +0.27 | [+0.10, +0.43] |
| random_0.5 | 5 | 74.80 | +0.52 | [+0.27, +0.77] |
| random_0.75 | 5 | 75.09 | +0.80 | [+0.57, +1.03] |
| ungated | 5 | 75.23 | +0.94 | [+0.62, +1.26] |

### R06. OOF residual permutation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| label | 5 | 75.03 | +0.74 | [+0.36, +1.12] |
| residual | 5 | 74.85 | +0.56 | [+0.32, +0.79] |
| within_class_permuted | 5 | 74.63 | +0.34 | [+0.05, +0.63] |

### R07. Near, far and global bank

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| far | 5 | 73.70 | -0.77 | [-1.11, -0.42] |
| far_low_degree | 5 | 70.89 | +0.37 | [+0.00, +0.73] |
| global_matched | 5 | 75.21 | +0.74 | [+0.25, +1.23] |
| global_matched_low_degree | 5 | 72.43 | +1.91 | [+1.33, +2.48] |
| near | 5 | 77.61 | +3.14 | [+2.67, +3.60] |
| near_low_degree | 5 | 74.80 | +4.28 | [+3.65, +4.90] |

### R08. Modality fusion

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/by_quality | 5 | 75.50 | +1.21 | [+0.91, +1.50] |
| clean/fixed | 5 | 75.23 | +0.94 | [+0.62, +1.26] |
| clean/image | 5 | 73.52 | -0.76 | [-0.91, -0.62] |
| clean/text | 5 | 74.60 | +0.31 | [-0.16, +0.78] |
| different_class_image_0.3/by_quality | 5 | 64.12 | -3.87 | [-4.13, -3.61] |
| different_class_image_0.3/fixed | 5 | 65.21 | -2.78 | [-3.07, -2.49] |
| different_class_image_0.3/image | 5 | 52.03 | -15.96 | [-16.11, -15.82] |
| different_class_image_0.3/text | 5 | 70.15 | +2.16 | [+1.73, +2.59] |
| different_class_text_0.3/by_quality | 5 | 65.24 | -3.88 | [-4.37, -3.39] |
| different_class_text_0.3/fixed | 5 | 67.08 | -2.04 | [-2.46, -1.63] |
| different_class_text_0.3/image | 5 | 70.39 | +1.27 | [+1.05, +1.49] |
| different_class_text_0.3/text | 5 | 55.06 | -14.06 | [-14.73, -13.39] |

### R09. Projection width

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| 128/baseline | 5 | 74.62 | +0.00 | [+0.00, +0.00] |
| 128/fixed | 5 | 75.08 | +0.45 | [+0.38, +0.52] |
| 128/local_tuned_blend | 5 | 75.29 | +0.66 | [+0.33, +0.99] |
| 128/rival | 5 | 75.30 | +0.67 | [+0.43, +0.91] |
| 256/baseline | 5 | 74.29 | +0.00 | [+0.00, +0.00] |
| 256/fixed | 5 | 75.23 | +0.94 | [+0.62, +1.26] |
| 256/local_tuned_blend | 5 | 75.10 | +0.81 | [+0.37, +1.24] |
| 256/rival | 5 | 75.12 | +0.83 | [+0.59, +1.07] |
| 256_fixed_sample | 5 | 76.57 | +2.19 | [+1.44, +2.94] |
| 512/baseline | 5 | 75.45 | +0.00 | [+0.00, +0.00] |
| 512/fixed | 5 | 75.77 | +0.33 | [+0.11, +0.55] |
| 512/local_tuned_blend | 5 | 75.92 | +0.47 | [+0.17, +0.78] |
| 512/rival | 5 | 76.03 | +0.59 | [+0.19, +0.99] |
| projected_vs_raw_sample | 5 | 76.57 | -0.79 | [-1.30, -0.28] |
| raw_fixed_sample | 5 | 77.36 | +2.98 | [+2.71, +3.25] |

### R10. Frozen split and Movies transfer

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 74.15 | +0.00 | [+0.00, +0.00] |
| movies_frozen_rival | 5 | 74.74 | -0.80 | [-1.32, -0.29] |
| reference/fixed | 5 | 75.54 | +1.39 | [+0.95, +1.83] |
| selected/fixed | 5 | 75.54 | +1.39 | [+0.95, +1.83] |
| selected_vs_reference | 5 | 75.54 | +0.00 | [+0.00, +0.00] |
