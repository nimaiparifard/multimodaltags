# SIGN component experiments

Per-row results average training seeds. Macro-F1 and paired differences are percentage points.
Intervals describe seed variation within a split. The repeat split resamples the same MAGB graphs.
Delta uses the comparator of each experimental row. Affected rows share the same corruption mask.
Separate datasets and encoders are reported without pooling their node counts.

## Movies / llama11b / split-42

### C01. Identity and legacy cleaners

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| identity | 5 | 50.11 | +0.00 | [+0.00, +0.00] |
| legacy_cross | 5 | 50.26 | +0.15 | [-0.24, +0.55] |
| legacy_unimodal | 5 | 50.09 | -0.02 | [-0.23, +0.20] |

### C02. Repair training objectives

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| repair_both | 5 | 50.48 | -0.19 | [-1.22, +0.83] |
| repair_reconstruct | 5 | 51.00 | +0.32 | [-0.54, +1.19] |
| repair_task | 5 | 49.76 | -0.92 | [-2.23, +0.39] |

### C03. Shared versus matched half

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| matched_half_without_alignment | 5 | 50.66 | -0.01 | [-1.32, +1.29] |
| repair_both | 5 | 50.48 | -0.19 | [-1.22, +0.83] |
| repair_private | 5 | 50.01 | -0.67 | [-2.21, +0.87] |
| shared_source_without_alignment | 5 | 50.39 | -0.29 | [-1.33, +0.76] |

### C04. Node versus graph-message repair

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| repair_both | 5 | 50.48 | -0.19 | [-1.22, +0.83] |
| repair_both_high_agreement | 5 | 49.01 | -1.04 | [-2.29, +0.20] |
| repair_both_high_degree | 5 | 54.45 | +0.18 | [-0.93, +1.30] |
| repair_both_low_agreement | 5 | 49.00 | +0.17 | [-1.47, +1.81] |
| repair_both_low_degree | 5 | 44.08 | -0.41 | [-1.73, +0.91] |
| repair_messages | 5 | 50.05 | -0.63 | [-1.66, +0.41] |
| repair_messages_high_agreement | 5 | 48.13 | -1.91 | [-4.66, +0.83] |
| repair_messages_high_degree | 5 | 54.43 | +0.17 | [-1.05, +1.38] |
| repair_messages_low_agreement | 5 | 48.72 | -0.11 | [-1.26, +1.03] |
| repair_messages_low_degree | 5 | 43.05 | -1.45 | [-3.61, +0.71] |

### C05. Strength and selective repair

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/always | 5 | 50.48 | -0.19 | [-1.22, +0.83] |
| clean/validation_gate | 5 | 51.01 | +0.34 | [-0.44, +1.11] |
| clean/weak_constant | 5 | 51.03 | +0.36 | [-0.28, +1.00] |
| different_class_image_0.3/always | 5 | 43.97 | -0.72 | [-2.80, +1.36] |
| different_class_image_0.3/validation_gate | 5 | 44.69 | -0.00 | [-1.68, +1.67] |
| different_class_image_0.3/weak_constant | 5 | 45.11 | +0.42 | [-0.20, +1.04] |
| different_class_text_0.3/always | 5 | 45.94 | -0.74 | [-1.24, -0.24] |
| different_class_text_0.3/validation_gate | 5 | 46.42 | -0.27 | [-0.83, +0.30] |
| different_class_text_0.3/weak_constant | 5 | 46.91 | +0.23 | [-0.34, +0.80] |

### C06. Corruption factorial

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| coordinates_image_0.1/baseline | 5 | 50.46 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.1/baseline/affected | 5 | 52.58 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.1/fixed | 5 | 51.90 | +1.44 | [+0.69, +2.19] |
| coordinates_image_0.1/fixed/affected | 5 | 55.54 | +2.96 | [+1.47, +4.45] |
| coordinates_image_0.1/fixed_plus_clean | 5 | 52.29 | +1.83 | [+1.04, +2.63] |
| coordinates_image_0.1/fixed_plus_clean/affected | 5 | 55.23 | +2.65 | [+0.78, +4.52] |
| coordinates_image_0.1/repair_both | 5 | 50.15 | -0.31 | [-1.13, +0.51] |
| coordinates_image_0.1/repair_both/affected | 5 | 51.50 | -1.08 | [-1.80, -0.35] |
| coordinates_image_0.1/repair_reconstruct | 5 | 50.92 | +0.46 | [-0.51, +1.42] |
| coordinates_image_0.1/repair_reconstruct/affected | 5 | 54.38 | +1.80 | [-1.64, +5.24] |
| coordinates_image_0.3/baseline | 5 | 49.92 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.3/baseline/affected | 5 | 46.81 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.3/fixed | 5 | 51.50 | +1.58 | [+0.79, +2.37] |
| coordinates_image_0.3/fixed/affected | 5 | 52.19 | +5.38 | [+3.46, +7.30] |
| coordinates_image_0.3/fixed_plus_clean | 5 | 51.85 | +1.93 | [+0.91, +2.94] |
| coordinates_image_0.3/fixed_plus_clean/affected | 5 | 51.01 | +4.20 | [+1.89, +6.51] |
| coordinates_image_0.3/repair_both | 5 | 50.00 | +0.08 | [-0.94, +1.11] |
| coordinates_image_0.3/repair_both/affected | 5 | 48.53 | +1.72 | [+0.74, +2.70] |
| coordinates_image_0.3/repair_reconstruct | 5 | 50.70 | +0.79 | [-0.31, +1.88] |
| coordinates_image_0.3/repair_reconstruct/affected | 5 | 48.94 | +2.14 | [-1.37, +5.64] |
| coordinates_image_0.5/baseline | 5 | 49.88 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.5/baseline/affected | 5 | 48.15 | +0.00 | [+0.00, +0.00] |
| coordinates_image_0.5/fixed | 5 | 51.47 | +1.59 | [+0.62, +2.56] |
| coordinates_image_0.5/fixed/affected | 5 | 51.45 | +3.30 | [+1.96, +4.64] |
| coordinates_image_0.5/fixed_plus_clean | 5 | 51.81 | +1.93 | [+0.80, +3.06] |
| coordinates_image_0.5/fixed_plus_clean/affected | 5 | 51.10 | +2.95 | [+1.60, +4.31] |
| coordinates_image_0.5/repair_both | 5 | 49.47 | -0.40 | [-1.47, +0.67] |
| coordinates_image_0.5/repair_both/affected | 5 | 48.06 | -0.09 | [-0.97, +0.79] |
| coordinates_image_0.5/repair_reconstruct | 5 | 50.37 | +0.50 | [-0.87, +1.86] |
| coordinates_image_0.5/repair_reconstruct/affected | 5 | 49.38 | +1.23 | [-0.48, +2.95] |
| coordinates_text_0.1/baseline | 5 | 50.65 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.1/baseline/affected | 5 | 44.96 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.1/fixed | 5 | 51.88 | +1.23 | [+0.83, +1.64] |
| coordinates_text_0.1/fixed/affected | 5 | 54.35 | +9.39 | [+6.41, +12.37] |
| coordinates_text_0.1/fixed_plus_clean | 5 | 52.30 | +1.65 | [+0.87, +2.43] |
| coordinates_text_0.1/fixed_plus_clean/affected | 5 | 49.86 | +4.90 | [+2.45, +7.35] |
| coordinates_text_0.1/repair_both | 5 | 50.49 | -0.17 | [-1.03, +0.70] |
| coordinates_text_0.1/repair_both/affected | 5 | 48.12 | +3.16 | [+1.32, +5.00] |
| coordinates_text_0.1/repair_reconstruct | 5 | 51.09 | +0.44 | [-0.42, +1.30] |
| coordinates_text_0.1/repair_reconstruct/affected | 5 | 45.90 | +0.93 | [-1.62, +3.48] |
| coordinates_text_0.3/baseline | 5 | 50.35 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.3/baseline/affected | 5 | 45.73 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.3/fixed | 5 | 51.29 | +0.94 | [+0.43, +1.46] |
| coordinates_text_0.3/fixed/affected | 5 | 49.05 | +3.32 | [+1.74, +4.90] |
| coordinates_text_0.3/fixed_plus_clean | 5 | 51.99 | +1.64 | [+0.80, +2.49] |
| coordinates_text_0.3/fixed_plus_clean/affected | 5 | 48.69 | +2.96 | [+1.89, +4.03] |
| coordinates_text_0.3/repair_both | 5 | 50.08 | -0.27 | [-1.06, +0.52] |
| coordinates_text_0.3/repair_both/affected | 5 | 47.33 | +1.61 | [-0.50, +3.72] |
| coordinates_text_0.3/repair_reconstruct | 5 | 50.80 | +0.44 | [-0.40, +1.29] |
| coordinates_text_0.3/repair_reconstruct/affected | 5 | 46.96 | +1.23 | [+0.11, +2.35] |
| coordinates_text_0.5/baseline | 5 | 49.71 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.5/baseline/affected | 5 | 46.52 | +0.00 | [+0.00, +0.00] |
| coordinates_text_0.5/fixed | 5 | 51.14 | +1.43 | [+0.88, +1.99] |
| coordinates_text_0.5/fixed/affected | 5 | 48.89 | +2.37 | [+1.98, +2.76] |
| coordinates_text_0.5/fixed_plus_clean | 5 | 51.69 | +1.98 | [+1.14, +2.83] |
| coordinates_text_0.5/fixed_plus_clean/affected | 5 | 49.01 | +2.49 | [+1.72, +3.27] |
| coordinates_text_0.5/repair_both | 5 | 49.80 | +0.09 | [-0.52, +0.70] |
| coordinates_text_0.5/repair_both/affected | 5 | 47.52 | +1.00 | [-0.63, +2.64] |
| coordinates_text_0.5/repair_reconstruct | 5 | 50.20 | +0.49 | [-0.29, +1.28] |
| coordinates_text_0.5/repair_reconstruct/affected | 5 | 47.91 | +1.39 | [+0.43, +2.35] |
| different_class_image_0.1/baseline | 5 | 48.02 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.1/baseline/affected | 5 | 28.16 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.1/fixed | 5 | 48.47 | +0.45 | [+0.00, +0.89] |
| different_class_image_0.1/fixed/affected | 5 | 23.03 | -5.13 | [-6.55, -3.71] |
| different_class_image_0.1/fixed_plus_clean | 5 | 49.29 | +1.27 | [+0.34, +2.19] |
| different_class_image_0.1/fixed_plus_clean/affected | 5 | 26.09 | -2.07 | [-5.30, +1.17] |
| different_class_image_0.1/repair_both | 5 | 48.00 | -0.02 | [-1.13, +1.09] |
| different_class_image_0.1/repair_both/affected | 5 | 30.67 | +2.51 | [-0.98, +6.00] |
| different_class_image_0.1/repair_reconstruct | 5 | 48.25 | +0.23 | [-0.62, +1.08] |
| different_class_image_0.1/repair_reconstruct/affected | 5 | 29.40 | +1.25 | [-0.74, +3.23] |
| different_class_image_0.3/baseline | 5 | 44.69 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.3/baseline/affected | 5 | 30.08 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.3/fixed | 5 | 41.84 | -2.85 | [-3.38, -2.32] |
| different_class_image_0.3/fixed/affected | 5 | 21.82 | -8.25 | [-9.59, -6.91] |
| different_class_image_0.3/fixed_plus_clean | 5 | 44.00 | -0.69 | [-1.81, +0.43] |
| different_class_image_0.3/fixed_plus_clean/affected | 5 | 26.10 | -3.98 | [-6.53, -1.43] |
| different_class_image_0.3/repair_both | 5 | 43.97 | -0.72 | [-2.80, +1.36] |
| different_class_image_0.3/repair_both/affected | 5 | 30.03 | -0.04 | [-4.45, +4.37] |
| different_class_image_0.3/repair_reconstruct | 5 | 44.64 | -0.05 | [-1.02, +0.92] |
| different_class_image_0.3/repair_reconstruct/affected | 5 | 30.30 | +0.22 | [-1.64, +2.09] |
| different_class_image_0.5/baseline | 5 | 41.51 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.5/baseline/affected | 5 | 31.68 | +0.00 | [+0.00, +0.00] |
| different_class_image_0.5/fixed | 5 | 36.13 | -5.38 | [-5.87, -4.90] |
| different_class_image_0.5/fixed/affected | 5 | 21.28 | -10.40 | [-10.95, -9.85] |
| different_class_image_0.5/fixed_plus_clean | 5 | 39.41 | -2.10 | [-3.15, -1.05] |
| different_class_image_0.5/fixed_plus_clean/affected | 5 | 26.66 | -5.02 | [-6.41, -3.64] |
| different_class_image_0.5/repair_both | 5 | 40.84 | -0.67 | [-2.41, +1.07] |
| different_class_image_0.5/repair_both/affected | 5 | 31.14 | -0.54 | [-3.15, +2.06] |
| different_class_image_0.5/repair_reconstruct | 5 | 41.39 | -0.12 | [-1.40, +1.16] |
| different_class_image_0.5/repair_reconstruct/affected | 5 | 31.96 | +0.28 | [-1.23, +1.78] |
| different_class_text_0.1/baseline | 5 | 49.41 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.1/baseline/affected | 5 | 30.84 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.1/fixed | 5 | 48.92 | -0.49 | [-0.83, -0.15] |
| different_class_text_0.1/fixed/affected | 5 | 21.47 | -9.37 | [-10.83, -7.92] |
| different_class_text_0.1/fixed_plus_clean | 5 | 50.00 | +0.59 | [-0.15, +1.33] |
| different_class_text_0.1/fixed_plus_clean/affected | 5 | 25.27 | -5.57 | [-6.89, -4.25] |
| different_class_text_0.1/repair_both | 5 | 48.72 | -0.69 | [-1.56, +0.17] |
| different_class_text_0.1/repair_both/affected | 5 | 28.71 | -2.14 | [-3.81, -0.46] |
| different_class_text_0.1/repair_reconstruct | 5 | 49.62 | +0.22 | [-0.44, +0.87] |
| different_class_text_0.1/repair_reconstruct/affected | 5 | 31.68 | +0.84 | [-1.26, +2.93] |
| different_class_text_0.3/baseline | 5 | 46.68 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/baseline/affected | 5 | 30.91 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/fixed | 5 | 44.05 | -2.64 | [-2.92, -2.35] |
| different_class_text_0.3/fixed/affected | 5 | 22.84 | -8.07 | [-8.70, -7.44] |
| different_class_text_0.3/fixed_plus_clean | 5 | 45.93 | -0.76 | [-1.47, -0.04] |
| different_class_text_0.3/fixed_plus_clean/affected | 5 | 26.30 | -4.61 | [-5.97, -3.25] |
| different_class_text_0.3/repair_both | 5 | 45.94 | -0.74 | [-1.24, -0.24] |
| different_class_text_0.3/repair_both/affected | 5 | 31.09 | +0.18 | [-0.79, +1.14] |
| different_class_text_0.3/repair_reconstruct | 5 | 47.00 | +0.32 | [-0.69, +1.33] |
| different_class_text_0.3/repair_reconstruct/affected | 5 | 32.85 | +1.94 | [-0.54, +4.41] |
| different_class_text_0.5/baseline | 5 | 43.62 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.5/baseline/affected | 5 | 33.27 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.5/fixed | 5 | 38.27 | -5.34 | [-6.17, -4.52] |
| different_class_text_0.5/fixed/affected | 5 | 22.77 | -10.50 | [-11.24, -9.77] |
| different_class_text_0.5/fixed_plus_clean | 5 | 41.64 | -1.98 | [-2.53, -1.42] |
| different_class_text_0.5/fixed_plus_clean/affected | 5 | 27.97 | -5.31 | [-5.90, -4.71] |
| different_class_text_0.5/repair_both | 5 | 43.28 | -0.34 | [-1.07, +0.40] |
| different_class_text_0.5/repair_both/affected | 5 | 33.41 | +0.14 | [-1.19, +1.46] |
| different_class_text_0.5/repair_reconstruct | 5 | 44.05 | +0.43 | [-0.41, +1.27] |
| different_class_text_0.5/repair_reconstruct/affected | 5 | 34.82 | +1.55 | [-0.11, +3.20] |
| drop_image_0.1/baseline | 5 | 49.65 | +0.00 | [+0.00, +0.00] |
| drop_image_0.1/baseline/affected | 5 | 44.46 | +0.00 | [+0.00, +0.00] |
| drop_image_0.1/fixed | 5 | 50.83 | +1.18 | [+0.75, +1.61] |
| drop_image_0.1/fixed/affected | 5 | 44.07 | -0.38 | [-1.64, +0.88] |
| drop_image_0.1/fixed_plus_clean | 5 | 51.22 | +1.58 | [+0.66, +2.50] |
| drop_image_0.1/fixed_plus_clean/affected | 5 | 44.02 | -0.44 | [-2.07, +1.19] |
| drop_image_0.1/repair_both | 5 | 49.30 | -0.35 | [-1.25, +0.55] |
| drop_image_0.1/repair_both/affected | 5 | 42.33 | -2.13 | [-3.07, -1.19] |
| drop_image_0.1/repair_reconstruct | 5 | 49.62 | -0.03 | [-0.91, +0.86] |
| drop_image_0.1/repair_reconstruct/affected | 5 | 42.76 | -1.69 | [-3.27, -0.11] |
| drop_image_0.3/baseline | 5 | 48.45 | +0.00 | [+0.00, +0.00] |
| drop_image_0.3/baseline/affected | 5 | 42.36 | +0.00 | [+0.00, +0.00] |
| drop_image_0.3/fixed | 5 | 49.01 | +0.56 | [+0.18, +0.95] |
| drop_image_0.3/fixed/affected | 5 | 44.64 | +2.28 | [+1.20, +3.35] |
| drop_image_0.3/fixed_plus_clean | 5 | 49.88 | +1.43 | [+0.58, +2.28] |
| drop_image_0.3/fixed_plus_clean/affected | 5 | 45.12 | +2.76 | [+2.06, +3.47] |
| drop_image_0.3/repair_both | 5 | 48.37 | -0.08 | [-1.21, +1.06] |
| drop_image_0.3/repair_both/affected | 5 | 43.35 | +0.99 | [-0.59, +2.57] |
| drop_image_0.3/repair_reconstruct | 5 | 48.52 | +0.08 | [-1.14, +1.29] |
| drop_image_0.3/repair_reconstruct/affected | 5 | 42.28 | -0.08 | [-1.21, +1.04] |
| drop_image_0.5/baseline | 5 | 47.61 | +0.00 | [+0.00, +0.00] |
| drop_image_0.5/baseline/affected | 5 | 43.98 | +0.00 | [+0.00, +0.00] |
| drop_image_0.5/fixed | 5 | 48.60 | +0.99 | [+0.38, +1.59] |
| drop_image_0.5/fixed/affected | 5 | 46.10 | +2.13 | [+1.07, +3.18] |
| drop_image_0.5/fixed_plus_clean | 5 | 49.41 | +1.80 | [+1.00, +2.60] |
| drop_image_0.5/fixed_plus_clean/affected | 5 | 46.76 | +2.78 | [+2.21, +3.35] |
| drop_image_0.5/repair_both | 5 | 47.31 | -0.31 | [-1.34, +0.72] |
| drop_image_0.5/repair_both/affected | 5 | 43.86 | -0.12 | [-1.37, +1.13] |
| drop_image_0.5/repair_reconstruct | 5 | 47.26 | -0.36 | [-1.70, +0.99] |
| drop_image_0.5/repair_reconstruct/affected | 5 | 43.69 | -0.29 | [-1.35, +0.78] |
| drop_text_0.1/baseline | 5 | 50.33 | +0.00 | [+0.00, +0.00] |
| drop_text_0.1/baseline/affected | 5 | 40.75 | +0.00 | [+0.00, +0.00] |
| drop_text_0.1/fixed | 5 | 51.69 | +1.35 | [+0.90, +1.80] |
| drop_text_0.1/fixed/affected | 5 | 52.84 | +12.09 | [+9.45, +14.73] |
| drop_text_0.1/fixed_plus_clean | 5 | 51.93 | +1.60 | [+0.69, +2.50] |
| drop_text_0.1/fixed_plus_clean/affected | 5 | 48.84 | +8.09 | [+3.75, +12.44] |
| drop_text_0.1/repair_both | 5 | 49.83 | -0.51 | [-1.43, +0.41] |
| drop_text_0.1/repair_both/affected | 5 | 40.41 | -0.34 | [-2.73, +2.06] |
| drop_text_0.1/repair_reconstruct | 5 | 50.68 | +0.35 | [-0.24, +0.94] |
| drop_text_0.1/repair_reconstruct/affected | 5 | 42.40 | +1.65 | [-0.90, +4.20] |
| drop_text_0.3/baseline | 5 | 49.21 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/baseline/affected | 5 | 42.23 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/fixed | 5 | 50.05 | +0.84 | [+0.45, +1.23] |
| drop_text_0.3/fixed/affected | 5 | 45.83 | +3.61 | [+1.32, +5.90] |
| drop_text_0.3/fixed_plus_clean | 5 | 51.01 | +1.80 | [+0.93, +2.67] |
| drop_text_0.3/fixed_plus_clean/affected | 5 | 46.20 | +3.97 | [+2.58, +5.36] |
| drop_text_0.3/repair_both | 5 | 48.66 | -0.55 | [-1.12, +0.02] |
| drop_text_0.3/repair_both/affected | 5 | 42.07 | -0.15 | [-4.00, +3.69] |
| drop_text_0.3/repair_reconstruct | 5 | 49.38 | +0.17 | [-0.29, +0.63] |
| drop_text_0.3/repair_reconstruct/affected | 5 | 42.75 | +0.52 | [-2.13, +3.18] |
| drop_text_0.5/baseline | 5 | 47.37 | +0.00 | [+0.00, +0.00] |
| drop_text_0.5/baseline/affected | 5 | 42.08 | +0.00 | [+0.00, +0.00] |
| drop_text_0.5/fixed | 5 | 48.40 | +1.03 | [+0.48, +1.57] |
| drop_text_0.5/fixed/affected | 5 | 43.22 | +1.14 | [+0.47, +1.81] |
| drop_text_0.5/fixed_plus_clean | 5 | 49.63 | +2.25 | [+1.48, +3.03] |
| drop_text_0.5/fixed_plus_clean/affected | 5 | 44.81 | +2.72 | [+2.09, +3.36] |
| drop_text_0.5/repair_both | 5 | 47.14 | -0.23 | [-1.18, +0.72] |
| drop_text_0.5/repair_both/affected | 5 | 42.01 | -0.07 | [-2.14, +1.99] |
| drop_text_0.5/repair_reconstruct | 5 | 47.44 | +0.06 | [-0.46, +0.58] |
| drop_text_0.5/repair_reconstruct/affected | 5 | 42.25 | +0.16 | [-1.66, +1.99] |
| same_class_image_0.1/baseline | 5 | 51.83 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.1/baseline/affected | 5 | 61.82 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.1/fixed | 5 | 54.57 | +2.74 | [+2.32, +3.16] |
| same_class_image_0.1/fixed/affected | 5 | 80.22 | +18.40 | [+16.54, +20.25] |
| same_class_image_0.1/fixed_plus_clean | 5 | 54.50 | +2.67 | [+1.84, +3.50] |
| same_class_image_0.1/fixed_plus_clean/affected | 5 | 75.26 | +13.44 | [+11.63, +15.26] |
| same_class_image_0.1/repair_both | 5 | 51.44 | -0.39 | [-1.64, +0.86] |
| same_class_image_0.1/repair_both/affected | 5 | 63.31 | +1.49 | [+0.07, +2.91] |
| same_class_image_0.1/repair_reconstruct | 5 | 52.17 | +0.34 | [-0.71, +1.39] |
| same_class_image_0.1/repair_reconstruct/affected | 5 | 64.01 | +2.19 | [+0.97, +3.40] |
| same_class_image_0.3/baseline | 5 | 55.21 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.3/baseline/affected | 5 | 63.87 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.3/fixed | 5 | 61.34 | +6.14 | [+5.76, +6.51] |
| same_class_image_0.3/fixed/affected | 5 | 84.69 | +20.82 | [+20.46, +21.19] |
| same_class_image_0.3/fixed_plus_clean | 5 | 60.53 | +5.32 | [+4.86, +5.78] |
| same_class_image_0.3/fixed_plus_clean/affected | 5 | 79.91 | +16.04 | [+14.84, +17.24] |
| same_class_image_0.3/repair_both | 5 | 55.22 | +0.01 | [-0.87, +0.89] |
| same_class_image_0.3/repair_both/affected | 5 | 65.07 | +1.20 | [+0.67, +1.73] |
| same_class_image_0.3/repair_reconstruct | 5 | 55.53 | +0.32 | [-0.46, +1.10] |
| same_class_image_0.3/repair_reconstruct/affected | 5 | 64.59 | +0.72 | [-0.43, +1.88] |
| same_class_image_0.5/baseline | 5 | 58.90 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.5/baseline/affected | 5 | 66.35 | +0.00 | [+0.00, +0.00] |
| same_class_image_0.5/fixed | 5 | 69.15 | +10.25 | [+9.63, +10.88] |
| same_class_image_0.5/fixed/affected | 5 | 86.23 | +19.89 | [+18.99, +20.79] |
| same_class_image_0.5/fixed_plus_clean | 5 | 66.37 | +7.47 | [+6.56, +8.38] |
| same_class_image_0.5/fixed_plus_clean/affected | 5 | 80.12 | +13.77 | [+13.35, +14.20] |
| same_class_image_0.5/repair_both | 5 | 58.68 | -0.22 | [-0.86, +0.42] |
| same_class_image_0.5/repair_both/affected | 5 | 66.24 | -0.10 | [-0.90, +0.69] |
| same_class_image_0.5/repair_reconstruct | 5 | 58.74 | -0.16 | [-0.97, +0.65] |
| same_class_image_0.5/repair_reconstruct/affected | 5 | 65.94 | -0.40 | [-1.50, +0.69] |
| same_class_text_0.1/baseline | 5 | 51.42 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.1/baseline/affected | 5 | 53.20 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.1/fixed | 5 | 54.80 | +3.38 | [+2.77, +3.98] |
| same_class_text_0.1/fixed/affected | 5 | 82.77 | +29.57 | [+25.67, +33.47] |
| same_class_text_0.1/fixed_plus_clean | 5 | 54.13 | +2.71 | [+1.70, +3.73] |
| same_class_text_0.1/fixed_plus_clean/affected | 5 | 70.03 | +16.83 | [+10.83, +22.83] |
| same_class_text_0.1/repair_both | 5 | 51.20 | -0.22 | [-0.84, +0.40] |
| same_class_text_0.1/repair_both/affected | 5 | 53.68 | +0.47 | [-3.38, +4.32] |
| same_class_text_0.1/repair_reconstruct | 5 | 51.61 | +0.19 | [-0.72, +1.10] |
| same_class_text_0.1/repair_reconstruct/affected | 5 | 52.34 | -0.86 | [-3.98, +2.26] |
| same_class_text_0.3/baseline | 5 | 52.70 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.3/baseline/affected | 5 | 54.13 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.3/fixed | 5 | 59.83 | +7.14 | [+6.90, +7.37] |
| same_class_text_0.3/fixed/affected | 5 | 82.22 | +28.09 | [+26.89, +29.29] |
| same_class_text_0.3/fixed_plus_clean | 5 | 58.07 | +5.37 | [+4.46, +6.28] |
| same_class_text_0.3/fixed_plus_clean/affected | 5 | 71.22 | +17.09 | [+13.63, +20.55] |
| same_class_text_0.3/repair_both | 5 | 52.84 | +0.15 | [-0.82, +1.12] |
| same_class_text_0.3/repair_both/affected | 5 | 56.34 | +2.21 | [-0.63, +5.05] |
| same_class_text_0.3/repair_reconstruct | 5 | 53.18 | +0.48 | [-0.50, +1.46] |
| same_class_text_0.3/repair_reconstruct/affected | 5 | 55.65 | +1.52 | [-0.03, +3.07] |
| same_class_text_0.5/baseline | 5 | 54.11 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.5/baseline/affected | 5 | 56.38 | +0.00 | [+0.00, +0.00] |
| same_class_text_0.5/fixed | 5 | 65.87 | +11.76 | [+11.28, +12.24] |
| same_class_text_0.5/fixed/affected | 5 | 80.26 | +23.87 | [+23.38, +24.36] |
| same_class_text_0.5/fixed_plus_clean | 5 | 61.85 | +7.75 | [+6.65, +8.84] |
| same_class_text_0.5/fixed_plus_clean/affected | 5 | 71.22 | +14.84 | [+13.39, +16.29] |
| same_class_text_0.5/repair_both | 5 | 54.43 | +0.33 | [-0.87, +1.52] |
| same_class_text_0.5/repair_both/affected | 5 | 57.26 | +0.87 | [-0.78, +2.53] |
| same_class_text_0.5/repair_reconstruct | 5 | 54.24 | +0.13 | [-0.88, +1.15] |
| same_class_text_0.5/repair_reconstruct/affected | 5 | 56.69 | +0.31 | [-0.75, +1.37] |

### C07. Clean contribution at fixed retrieval

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 50.68 | +0.00 | [+0.00, +0.00] |
| clean_increment | 5 | 52.06 | +0.66 | [-0.37, +1.69] |
| local_tuned_blend | 5 | 52.06 | +1.38 | [+0.52, +2.24] |
| no_clean | 5 | 51.39 | +0.72 | [+0.23, +1.21] |
| tuned_fixed | 5 | 51.86 | +1.18 | [+0.63, +1.73] |
| tuned_rival | 5 | 51.56 | +0.89 | [+0.11, +1.66] |

### C08. Matched memory controls

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| different_class_text_0.3/repair_both | 5 | 31.09 | +0.18 | [-0.79, +1.14] |
| different_class_text_0.3/repair_memory | 5 | 30.97 | +0.06 | [-2.25, +2.37] |
| different_class_text_0.3/repair_random | 5 | 31.68 | +0.76 | [-1.68, +3.21] |
| repair_both | 5 | 50.48 | -0.19 | [-1.22, +0.83] |
| repair_memory | 5 | 49.82 | -0.86 | [-1.70, -0.01] |
| repair_random | 5 | 50.53 | -0.14 | [-1.44, +1.15] |

### C09. Reconstruction and task agreement

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| drop_image_0.3/matched_mse_both_vs_reconstruct | 5 | 39.01 | -0.20 | [-2.88, +2.48] |
| drop_image_0.3/repair_both | 5 | 43.35 | +0.99 | [-0.59, +2.57] |
| drop_image_0.3/repair_reconstruct | 5 | 42.28 | -0.08 | [-1.21, +1.04] |
| drop_image_0.3/repair_task | 5 | 43.02 | +0.66 | [-0.70, +2.03] |
| drop_text_0.3/matched_mse_both_vs_reconstruct | 5 | 36.79 | +0.98 | [-1.68, +3.63] |
| drop_text_0.3/repair_both | 5 | 42.07 | -0.15 | [-4.00, +3.69] |
| drop_text_0.3/repair_reconstruct | 5 | 42.75 | +0.52 | [-2.13, +3.18] |
| drop_text_0.3/repair_task | 5 | 40.15 | -2.07 | [-5.66, +1.51] |

### C10. Frozen split confirmation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 50.60 | +0.00 | [+0.00, +0.00] |
| different_class_text_0.3/original_clean | 5 | 38.31 | +0.35 | [-0.76, +1.46] |
| different_class_text_0.3/repair_reconstruct | 5 | 37.08 | -0.88 | [-2.67, +0.91] |
| reference/original_clean | 5 | 50.58 | -0.01 | [-0.70, +0.68] |
| selected/repair_reconstruct | 5 | 51.34 | +0.74 | [-0.01, +1.49] |
| selected_vs_reference | 5 | 51.34 | +0.75 | [+0.24, +1.27] |

### L01. Version comparison

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 50.68 | +0.00 | [+0.00, +0.00] |
| local_interaction | 5 | 50.07 | -0.60 | [-1.48, +0.28] |
| local_residual | 5 | 50.87 | +0.20 | [-0.84, +1.23] |
| original_local | 5 | 50.82 | +0.14 | [-0.29, +0.57] |

### L02. Unimodal and interaction controls

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| concat | 5 | 50.76 | +0.09 | [-0.30, +0.47] |
| image | 5 | 50.36 | -0.32 | [-0.62, -0.02] |
| interaction | 5 | 50.78 | +0.10 | [-0.72, +0.92] |
| interaction_vs_validation_image | 1 | 51.59 | +0.76 | — |
| interaction_vs_validation_text | 4 | 50.57 | -0.39 | [-0.94, +0.16] |
| text | 5 | 51.00 | +0.33 | [-0.35, +1.00] |

### L03. Auxiliary loss by modality dropout

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| auxFalse_dropFalse | 5 | 50.53 | -0.15 | [-1.36, +1.07] |
| auxFalse_dropTrue | 5 | 50.38 | -0.30 | [-1.69, +1.10] |
| auxTrue_dropFalse | 5 | 50.48 | -0.20 | [-0.81, +0.42] |
| auxTrue_dropTrue | 5 | 50.17 | -0.50 | [-1.11, +0.11] |

### L04. Paired interaction intervention

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| different_class_image_0.3/original_pair | 5 | 48.69 | -0.54 | [-2.43, +1.36] |
| different_class_image_0.3/swapped_interaction_only | 5 | 47.82 | -1.41 | [-3.40, +0.59] |
| different_class_text_0.3/original_pair | 5 | 46.90 | -0.78 | [-2.58, +1.03] |
| different_class_text_0.3/swapped_interaction_only | 5 | 48.15 | +0.46 | [-2.68, +3.61] |
| same_class_image_0.3/original_pair | 5 | 48.69 | -0.54 | [-2.43, +1.36] |
| same_class_image_0.3/swapped_interaction_only | 5 | 50.27 | +1.05 | [-2.13, +4.22] |
| same_class_text_0.3/original_pair | 5 | 46.90 | -0.78 | [-2.58, +1.03] |
| same_class_text_0.3/swapped_interaction_only | 5 | 48.02 | +0.34 | [-1.99, +2.67] |

### L05. Equal-coverage Local gates

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| constant | 5 | 50.78 | +0.10 | [-0.72, +0.92] |
| graph_0.1 | 5 | 50.82 | +0.15 | [-0.12, +0.41] |
| graph_0.25 | 5 | 50.92 | +0.24 | [-0.04, +0.53] |
| graph_0.5 | 5 | 50.86 | +0.19 | [-0.23, +0.60] |
| graph_0.75 | 5 | 50.73 | +0.05 | [-0.62, +0.73] |
| random_0.1 | 5 | 50.68 | +0.01 | [-0.10, +0.12] |
| random_0.25 | 5 | 50.55 | -0.12 | [-0.42, +0.18] |
| random_0.5 | 5 | 50.57 | -0.11 | [-0.51, +0.30] |
| random_0.75 | 5 | 50.78 | +0.11 | [-0.38, +0.60] |
| uncertainty_0.1 | 5 | 50.79 | +0.12 | [-0.63, +0.87] |
| uncertainty_0.25 | 5 | 50.78 | +0.10 | [-0.72, +0.92] |
| uncertainty_0.5 | 5 | 50.78 | +0.10 | [-0.72, +0.92] |
| uncertainty_0.75 | 5 | 50.78 | +0.10 | [-0.72, +0.92] |

### L06. Degree and disagreement subgroups

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| agree/concat | 5 | 52.91 | +0.68 | [-0.10, +1.45] |
| agree/image | 5 | 52.43 | +0.19 | [-0.23, +0.61] |
| agree/interaction | 5 | 52.70 | +0.46 | [-0.24, +1.16] |
| agree/text | 5 | 52.57 | +0.33 | [-0.30, +0.97] |
| disagree/concat | 5 | 47.63 | -0.15 | [-0.62, +0.32] |
| disagree/image | 5 | 47.22 | -0.56 | [-0.95, -0.16] |
| disagree/interaction | 5 | 47.75 | -0.03 | [-1.09, +1.03] |
| disagree/text | 5 | 48.07 | +0.30 | [-0.62, +1.21] |
| high_agreement/concat | 5 | 50.43 | +0.38 | [-0.80, +1.56] |
| high_agreement/image | 5 | 49.34 | -0.70 | [-1.65, +0.24] |
| high_agreement/interaction | 5 | 50.07 | +0.02 | [-1.24, +1.28] |
| high_agreement/text | 5 | 50.46 | +0.41 | [-0.59, +1.41] |
| high_degree/concat | 5 | 54.60 | +0.33 | [-0.51, +1.17] |
| high_degree/image | 5 | 54.20 | -0.07 | [-0.71, +0.57] |
| high_degree/interaction | 5 | 54.46 | +0.19 | [-0.54, +0.92] |
| high_degree/text | 5 | 54.54 | +0.27 | [-0.57, +1.11] |
| low_agreement/concat | 5 | 48.82 | -0.01 | [-0.82, +0.80] |
| low_agreement/image | 5 | 48.74 | -0.09 | [-0.51, +0.33] |
| low_agreement/interaction | 5 | 49.03 | +0.20 | [-0.64, +1.04] |
| low_agreement/text | 5 | 49.07 | +0.25 | [-0.76, +1.25] |
| low_degree/concat | 5 | 44.47 | -0.03 | [-0.85, +0.79] |
| low_degree/image | 5 | 43.71 | -0.79 | [-1.99, +0.40] |
| low_degree/interaction | 5 | 44.33 | -0.17 | [-1.57, +1.23] |
| low_degree/text | 5 | 44.84 | +0.35 | [-0.75, +1.44] |

### L07. Residual cap

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| cap_0.4 | 5 | 50.98 | +0.31 | [-0.26, +0.88] |
| cap_1.0 | 5 | 50.17 | -0.50 | [-1.11, +0.11] |
| cap_2.0 | 5 | 49.95 | -0.73 | [-1.83, +0.38] |

### L08. Independent versus joint ranking

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| independent_matched | 5 | 51.58 | +0.90 | [-0.05, +1.86] |
| joint_fixed | 5 | 51.46 | +0.79 | [+0.40, +1.18] |
| joint_rank | 5 | 50.78 | +0.11 | [-0.38, +0.59] |
| local_only_matched | 5 | 50.32 | -0.36 | [-1.70, +0.98] |

### L09. Missing-modality training

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/no_dropout | 5 | 50.48 | -0.20 | [-0.81, +0.42] |
| clean/original | 5 | 50.82 | +0.14 | [-0.29, +0.57] |
| clean/with_dropout | 5 | 50.17 | -0.50 | [-1.11, +0.11] |
| drop_image_0.1/no_dropout | 5 | 49.33 | -0.32 | [-0.71, +0.07] |
| drop_image_0.1/no_dropout/affected | 5 | 41.83 | -2.62 | [-4.67, -0.57] |
| drop_image_0.1/original | 5 | 49.71 | +0.07 | [-0.58, +0.71] |
| drop_image_0.1/original/affected | 5 | 44.11 | -0.34 | [-2.23, +1.54] |
| drop_image_0.1/with_dropout | 5 | 49.20 | -0.45 | [-1.32, +0.42] |
| drop_image_0.1/with_dropout/affected | 5 | 42.92 | -1.54 | [-4.20, +1.12] |
| drop_image_0.3/no_dropout | 5 | 47.88 | -0.57 | [-1.57, +0.43] |
| drop_image_0.3/no_dropout/affected | 5 | 40.57 | -1.79 | [-3.69, +0.12] |
| drop_image_0.3/original | 5 | 48.45 | +0.00 | [-0.50, +0.50] |
| drop_image_0.3/original/affected | 5 | 42.16 | -0.20 | [-1.15, +0.75] |
| drop_image_0.3/with_dropout | 5 | 48.02 | -0.43 | [-1.61, +0.76] |
| drop_image_0.3/with_dropout/affected | 5 | 41.71 | -0.65 | [-2.03, +0.72] |
| drop_image_0.5/no_dropout | 5 | 46.88 | -0.73 | [-1.74, +0.28] |
| drop_image_0.5/no_dropout/affected | 5 | 42.67 | -1.31 | [-2.81, +0.19] |
| drop_image_0.5/original | 5 | 47.87 | +0.25 | [-0.18, +0.69] |
| drop_image_0.5/original/affected | 5 | 44.30 | +0.33 | [-0.12, +0.77] |
| drop_image_0.5/with_dropout | 5 | 46.81 | -0.80 | [-1.76, +0.15] |
| drop_image_0.5/with_dropout/affected | 5 | 43.53 | -0.44 | [-1.35, +0.46] |
| drop_text_0.1/no_dropout | 5 | 49.95 | -0.39 | [-1.01, +0.24] |
| drop_text_0.1/no_dropout/affected | 5 | 37.98 | -2.76 | [-6.05, +0.53] |
| drop_text_0.1/original | 5 | 50.41 | +0.08 | [-0.34, +0.50] |
| drop_text_0.1/original/affected | 5 | 39.33 | -1.42 | [-3.49, +0.65] |
| drop_text_0.1/with_dropout | 5 | 49.90 | -0.43 | [-1.17, +0.31] |
| drop_text_0.1/with_dropout/affected | 5 | 40.37 | -0.38 | [-3.66, +2.90] |
| drop_text_0.3/no_dropout | 5 | 48.81 | -0.40 | [-1.25, +0.45] |
| drop_text_0.3/no_dropout/affected | 5 | 40.59 | -1.64 | [-4.88, +1.60] |
| drop_text_0.3/original | 5 | 49.40 | +0.19 | [-0.18, +0.55] |
| drop_text_0.3/original/affected | 5 | 41.68 | -0.55 | [-2.26, +1.16] |
| drop_text_0.3/with_dropout | 5 | 48.88 | -0.33 | [-1.00, +0.34] |
| drop_text_0.3/with_dropout/affected | 5 | 41.41 | -0.82 | [-3.81, +2.17] |
| drop_text_0.5/no_dropout | 5 | 46.39 | -0.98 | [-1.99, +0.02] |
| drop_text_0.5/no_dropout/affected | 5 | 39.48 | -2.60 | [-4.12, -1.09] |
| drop_text_0.5/original | 5 | 47.12 | -0.26 | [-0.76, +0.24] |
| drop_text_0.5/original/affected | 5 | 41.56 | -0.52 | [-1.70, +0.65] |
| drop_text_0.5/with_dropout | 5 | 46.71 | -0.66 | [-1.68, +0.36] |
| drop_text_0.5/with_dropout/affected | 5 | 39.92 | -2.17 | [-3.15, -1.19] |

### L10. Frozen split confirmation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 50.60 | +0.00 | [+0.00, +0.00] |
| drop_text_0.3/local_residual | 5 | 44.67 | +0.32 | [-0.98, +1.62] |
| drop_text_0.3/original_local | 5 | 44.06 | -0.28 | [-1.36, +0.80] |
| reference/original_local | 5 | 51.17 | +0.57 | [+0.13, +1.01] |
| selected/local_residual | 5 | 51.51 | +0.91 | [+0.41, +1.42] |
| selected_vs_reference | 5 | 51.51 | +0.34 | [-0.42, +1.10] |

### R01. Version comparison

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| adaptive | 5 | 50.62 | -0.06 | [-0.49, +0.37] |
| baseline | 5 | 50.68 | +0.00 | [+0.00, +0.00] |
| fixed | 5 | 51.86 | +1.18 | [+0.63, +1.73] |
| legacy | 5 | 51.86 | +1.18 | [+0.63, +1.73] |
| residual | 5 | 52.72 | +2.05 | [+1.39, +2.70] |
| rival | 5 | 51.56 | +0.89 | [+0.11, +1.66] |

### R02. Class prior

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| prior_0.0 | 5 | 50.90 | +0.23 | [-0.31, +0.76] |
| prior_0.25 | 5 | 51.86 | +1.18 | [+0.63, +1.73] |
| prior_0.5 | 5 | 52.32 | +1.64 | [+1.08, +2.21] |

### R03. Balanced rival control

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| balanced_from_rivals | 5 | 38.89 | -0.37 | [-1.56, +0.83] |
| global_from_rivals | 5 | 38.89 | -0.37 | [-1.56, +0.83] |
| rival_native | 5 | 51.56 | +0.89 | [+0.11, +1.66] |
| top_rivals | 5 | 51.56 | +0.89 | [+0.11, +1.66] |

### R04. Adaptive k and abstention

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| adaptive_k | 5 | 52.07 | +1.39 | [+0.64, +2.14] |
| adaptive_k_abstain | 5 | 50.06 | -0.61 | [-0.98, -0.24] |
| adaptive_k_abstain_hub | 5 | 50.62 | -0.06 | [-0.49, +0.37] |
| fixed_k | 5 | 51.86 | +1.18 | [+0.63, +1.73] |

### R05. Equal-coverage gates

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline_uncertainty_0.1 | 5 | 51.31 | +0.63 | [+0.30, +0.96] |
| baseline_uncertainty_0.25 | 5 | 51.69 | +1.01 | [+0.45, +1.57] |
| baseline_uncertainty_0.5 | 5 | 51.66 | +0.98 | [+0.43, +1.53] |
| baseline_uncertainty_0.75 | 5 | 51.75 | +1.07 | [+0.52, +1.62] |
| neighbor_quality_0.1 | 5 | 50.69 | +0.02 | [-0.08, +0.11] |
| neighbor_quality_0.25 | 5 | 51.25 | +0.58 | [+0.41, +0.74] |
| neighbor_quality_0.5 | 5 | 52.30 | +1.63 | [+1.29, +1.96] |
| neighbor_quality_0.75 | 5 | 52.27 | +1.59 | [+1.23, +1.95] |
| random_0.1 | 5 | 50.84 | +0.17 | [-0.01, +0.34] |
| random_0.25 | 5 | 50.76 | +0.08 | [-0.18, +0.35] |
| random_0.5 | 5 | 51.26 | +0.59 | [+0.33, +0.85] |
| random_0.75 | 5 | 51.51 | +0.84 | [+0.34, +1.34] |
| ungated | 5 | 51.86 | +1.18 | [+0.63, +1.73] |

### R06. OOF residual permutation

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| label | 5 | 51.86 | +1.18 | [+0.63, +1.73] |
| residual | 5 | 52.72 | +2.05 | [+1.39, +2.70] |
| within_class_permuted | 5 | 52.60 | +1.92 | [+1.19, +2.66] |

### R07. Near, far and global bank

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| far | 5 | 48.79 | -2.27 | [-2.57, -1.98] |
| far_low_degree | 5 | 43.44 | -1.62 | [-2.39, -0.85] |
| global_matched | 5 | 52.20 | +1.14 | [+0.61, +1.67] |
| global_matched_low_degree | 5 | 46.78 | +1.72 | [+1.04, +2.40] |
| near | 5 | 51.26 | +0.21 | [-0.06, +0.47] |
| near_low_degree | 5 | 44.99 | -0.07 | [-0.45, +0.30] |

### R08. Modality fusion

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| clean/by_quality | 5 | 52.19 | +1.52 | [+1.40, +1.64] |
| clean/fixed | 5 | 51.86 | +1.18 | [+0.63, +1.73] |
| clean/image | 5 | 49.91 | -0.77 | [-1.76, +0.23] |
| clean/text | 5 | 51.00 | +0.33 | [+0.14, +0.52] |
| different_class_image_0.3/by_quality | 5 | 40.53 | -4.16 | [-4.64, -3.68] |
| different_class_image_0.3/fixed | 5 | 41.84 | -2.85 | [-3.38, -2.32] |
| different_class_image_0.3/image | 5 | 33.86 | -10.83 | [-11.61, -10.05] |
| different_class_image_0.3/text | 5 | 46.57 | +1.88 | [+1.59, +2.17] |
| different_class_text_0.3/by_quality | 5 | 42.68 | -4.00 | [-4.65, -3.36] |
| different_class_text_0.3/fixed | 5 | 44.05 | -2.64 | [-2.92, -2.35] |
| different_class_text_0.3/image | 5 | 46.90 | +0.22 | [-0.08, +0.51] |
| different_class_text_0.3/text | 5 | 38.39 | -8.29 | [-8.47, -8.12] |

### R09. Projection width

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| 128/baseline | 5 | 49.28 | +0.00 | [+0.00, +0.00] |
| 128/fixed | 5 | 51.43 | +2.15 | [+1.65, +2.65] |
| 128/local_tuned_blend | 5 | 51.01 | +1.72 | [+0.80, +2.65] |
| 128/rival | 5 | 50.22 | +0.94 | [+0.07, +1.80] |
| 256/baseline | 5 | 50.68 | +0.00 | [+0.00, +0.00] |
| 256/fixed | 5 | 51.86 | +1.18 | [+0.63, +1.73] |
| 256/local_tuned_blend | 5 | 52.06 | +1.38 | [+0.52, +2.24] |
| 256/rival | 5 | 51.56 | +0.89 | [+0.11, +1.66] |
| 256_fixed_sample | 5 | 49.29 | +2.40 | [+1.76, +3.03] |
| 512/baseline | 5 | 53.18 | +0.00 | [+0.00, +0.00] |
| 512/fixed | 5 | 54.32 | +1.14 | [+0.69, +1.59] |
| 512/local_tuned_blend | 5 | 53.91 | +0.74 | [+0.35, +1.13] |
| 512/rival | 5 | 53.30 | +0.12 | [-0.70, +0.94] |
| projected_vs_raw_sample | 5 | 49.29 | -0.76 | [-1.46, -0.06] |
| raw_fixed_sample | 5 | 50.05 | +3.16 | [+2.28, +4.03] |

### R10. Frozen split and Movies transfer

| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |
| --- | ---: | ---: | ---: | --- |
| baseline | 5 | 50.60 | +0.00 | [+0.00, +0.00] |
| movies_frozen_rival | 5 | 52.44 | -0.61 | [-1.28, +0.06] |
| reference/fixed | 5 | 53.05 | +2.45 | [+1.95, +2.96] |
| selected/fixed | 5 | 53.05 | +2.45 | [+1.95, +2.96] |
| selected_vs_reference | 5 | 53.05 | +0.00 | [+0.00, +0.00] |
