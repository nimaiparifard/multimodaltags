# Adaptive Evidence Fusion

Five model seeds per complete setting. The new holdout excludes earlier validation and test rows.
All scores are percentages. Paired test intervals use modeling seeds.

| Setting | Arm | Macro-F1 | Accuracy | Δ F1 vs static masked (pp) | Δ Acc. vs static masked (pp) |
| --- | --- | ---: | ---: | --- | --- |
| Grocery / llama11b | static_matched | 79.13 | 84.88 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Grocery / llama11b | static_masked | 79.13 | 84.88 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Grocery / llama11b | static_tuned | 78.35 | 84.41 | -0.78 [-1.93, +0.37] | -0.47 [-0.90, -0.03] |
| Grocery / llama11b | adaptive_probabilities | 79.49 | 85.02 | +0.36 [-0.40, +1.12] | +0.14 [-0.20, +0.48] |
| Grocery / llama11b | adaptive_evidence | 79.28 | 84.84 | +0.14 [-0.84, +1.13] | -0.04 [-0.46, +0.38] |
| Grocery / llama11b | adaptive_unshrunk | 78.90 | 84.66 | -0.24 [-1.61, +1.13] | -0.22 [-0.73, +0.29] |
| Grocery / llama11b | adaptive_selected | 79.30 | 84.82 | +0.17 [-0.85, +1.19] | -0.06 [-0.47, +0.35] |
| Grocery / llama11b | anchor | 76.27 | 83.34 | -2.86 [-3.72, -2.01] | -1.54 [-1.95, -1.14] |
| Grocery / llama11b | tuned_retrieval | 79.20 | 85.01 | +0.07 [-0.52, +0.65] | +0.12 [-0.21, +0.46] |
| Grocery / qwen | static_matched | 77.14 | 83.89 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Grocery / qwen | static_masked | 77.14 | 83.89 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Grocery / qwen | static_tuned | 77.02 | 83.71 | -0.12 [-0.46, +0.22] | -0.18 [-0.49, +0.12] |
| Grocery / qwen | adaptive_probabilities | 77.29 | 83.86 | +0.15 [-0.50, +0.81] | -0.03 [-0.22, +0.15] |
| Grocery / qwen | adaptive_evidence | 77.43 | 83.92 | +0.29 [-0.25, +0.83] | +0.03 [-0.08, +0.15] |
| Grocery / qwen | adaptive_unshrunk | 77.25 | 83.82 | +0.11 [-0.53, +0.76] | -0.07 [-0.21, +0.07] |
| Grocery / qwen | adaptive_selected | 77.06 | 83.75 | -0.08 [-0.48, +0.33] | -0.14 [-0.44, +0.16] |
| Grocery / qwen | anchor | 76.68 | 83.71 | -0.46 [-0.74, -0.17] | -0.18 [-0.53, +0.16] |
| Grocery / qwen | tuned_retrieval | 77.91 | 84.34 | +0.77 [+0.54, +1.00] | +0.45 [+0.27, +0.63] |
| Grocery / roberta-clip | static_matched | 73.41 | 80.91 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Grocery / roberta-clip | static_masked | 73.41 | 80.91 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Grocery / roberta-clip | static_tuned | 73.40 | 80.82 | -0.01 [-0.51, +0.50] | -0.08 [-0.73, +0.56] |
| Grocery / roberta-clip | adaptive_probabilities | 72.80 | 80.53 | -0.60 [-1.24, +0.03] | -0.37 [-0.79, +0.04] |
| Grocery / roberta-clip | adaptive_evidence | 72.61 | 80.42 | -0.80 [-1.36, -0.24] | -0.48 [-0.70, -0.27] |
| Grocery / roberta-clip | adaptive_unshrunk | 72.70 | 80.42 | -0.70 [-1.37, -0.03] | -0.48 [-0.73, -0.24] |
| Grocery / roberta-clip | adaptive_selected | 72.90 | 80.59 | -0.50 [-1.22, +0.21] | -0.32 [-0.79, +0.16] |
| Grocery / roberta-clip | anchor | 70.19 | 79.21 | -3.21 [-4.04, -2.38] | -1.70 [-2.27, -1.13] |
| Grocery / roberta-clip | tuned_retrieval | 72.24 | 79.78 | -1.17 [-2.01, -0.33] | -1.12 [-1.75, -0.50] |
| Movies / llama11b | static_matched | 50.41 | 57.01 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Movies / llama11b | static_masked | 50.41 | 57.01 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Movies / llama11b | static_tuned | 50.36 | 56.79 | -0.05 [-1.27, +1.16] | -0.22 [-1.02, +0.58] |
| Movies / llama11b | adaptive_probabilities | 50.22 | 56.50 | -0.19 [-1.09, +0.71] | -0.51 [-1.34, +0.33] |
| Movies / llama11b | adaptive_evidence | 50.35 | 56.74 | -0.07 [-0.59, +0.46] | -0.26 [-0.78, +0.25] |
| Movies / llama11b | adaptive_unshrunk | 50.18 | 56.66 | -0.23 [-0.59, +0.13] | -0.35 [-0.77, +0.07] |
| Movies / llama11b | adaptive_selected | 50.39 | 56.44 | -0.02 [-1.12, +1.08] | -0.57 [-1.52, +0.39] |
| Movies / llama11b | anchor | 50.51 | 56.92 | +0.10 [-0.70, +0.90] | -0.09 [-0.64, +0.47] |
| Movies / llama11b | tuned_retrieval | 50.56 | 56.97 | +0.15 [-0.72, +1.01] | -0.03 [-0.65, +0.58] |
| Movies / qwen | static_matched | 50.78 | 57.98 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Movies / qwen | static_masked | 50.78 | 57.98 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Movies / qwen | static_tuned | 51.13 | 58.04 | +0.35 [+0.08, +0.63] | +0.06 [-0.22, +0.34] |
| Movies / qwen | adaptive_probabilities | 51.15 | 58.05 | +0.37 [-0.16, +0.90] | +0.07 [-0.40, +0.54] |
| Movies / qwen | adaptive_evidence | 50.47 | 57.82 | -0.31 [-0.76, +0.14] | -0.17 [-0.41, +0.08] |
| Movies / qwen | adaptive_unshrunk | 51.17 | 58.30 | +0.39 [-0.44, +1.22] | +0.31 [-0.34, +0.97] |
| Movies / qwen | adaptive_selected | 50.82 | 57.98 | +0.04 [-0.84, +0.92] | +0.00 [-0.48, +0.48] |
| Movies / qwen | anchor | 50.66 | 57.55 | -0.12 [-0.90, +0.65] | -0.44 [-0.76, -0.11] |
| Movies / qwen | tuned_retrieval | 51.05 | 57.92 | +0.27 [-0.20, +0.75] | -0.06 [-0.32, +0.20] |
| Movies / roberta-clip | static_matched | 47.90 | 54.39 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Movies / roberta-clip | static_masked | 47.90 | 54.39 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Movies / roberta-clip | static_tuned | 48.07 | 54.47 | +0.17 [-0.18, +0.52] | +0.09 [-0.09, +0.27] |
| Movies / roberta-clip | adaptive_probabilities | 48.21 | 54.60 | +0.31 [-0.38, +0.99] | +0.22 [-0.18, +0.61] |
| Movies / roberta-clip | adaptive_evidence | 48.12 | 54.53 | +0.22 [-0.22, +0.65] | +0.14 [-0.26, +0.54] |
| Movies / roberta-clip | adaptive_unshrunk | 48.12 | 54.53 | +0.22 [-0.22, +0.65] | +0.14 [-0.26, +0.54] |
| Movies / roberta-clip | adaptive_selected | 48.04 | 54.53 | +0.14 [-0.44, +0.71] | +0.14 [-0.26, +0.54] |
| Movies / roberta-clip | anchor | 46.90 | 54.02 | -1.00 [-1.91, -0.10] | -0.37 [-0.77, +0.03] |
| Movies / roberta-clip | tuned_retrieval | 48.34 | 54.81 | +0.44 [-0.48, +1.36] | +0.43 [-0.10, +0.96] |
| Reddit-M / llama11b | static_matched | 83.13 | 86.33 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Reddit-M / llama11b | static_masked | 83.13 | 86.33 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Reddit-M / llama11b | static_tuned | 83.10 | 86.28 | -0.02 [-0.07, +0.02] | -0.05 [-0.11, +0.00] |
| Reddit-M / llama11b | adaptive_probabilities | 83.09 | 86.28 | -0.03 [-0.11, +0.04] | -0.05 [-0.11, +0.02] |
| Reddit-M / llama11b | adaptive_evidence | 83.07 | 86.28 | -0.05 [-0.14, +0.03] | -0.05 [-0.10, +0.01] |
| Reddit-M / llama11b | adaptive_unshrunk | 83.06 | 86.27 | -0.07 [-0.16, +0.03] | -0.05 [-0.14, +0.04] |
| Reddit-M / llama11b | adaptive_selected | 83.07 | 86.28 | -0.06 [-0.15, +0.04] | -0.05 [-0.12, +0.02] |
| Reddit-M / llama11b | anchor | 82.89 | 86.10 | -0.23 [-0.32, -0.15] | -0.23 [-0.34, -0.13] |
| Reddit-M / llama11b | tuned_retrieval | 83.00 | 86.18 | -0.13 [-0.25, -0.01] | -0.15 [-0.26, -0.04] |
| Reddit-M / qwen | static_matched | 82.41 | 85.90 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Reddit-M / qwen | static_masked | 82.41 | 85.90 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Reddit-M / qwen | static_tuned | 82.50 | 85.86 | +0.09 [-0.10, +0.28] | -0.04 [-0.15, +0.07] |
| Reddit-M / qwen | adaptive_probabilities | 82.51 | 85.92 | +0.10 [-0.14, +0.34] | +0.02 [-0.13, +0.17] |
| Reddit-M / qwen | adaptive_evidence | 82.44 | 85.87 | +0.03 [-0.09, +0.16] | -0.03 [-0.12, +0.06] |
| Reddit-M / qwen | adaptive_unshrunk | 82.48 | 85.88 | +0.07 [-0.09, +0.22] | -0.02 [-0.11, +0.08] |
| Reddit-M / qwen | adaptive_selected | 82.41 | 85.85 | +0.00 [-0.12, +0.13] | -0.05 [-0.14, +0.04] |
| Reddit-M / qwen | anchor | 81.95 | 85.41 | -0.46 [-0.62, -0.31] | -0.50 [-0.58, -0.41] |
| Reddit-M / qwen | tuned_retrieval | 81.95 | 85.51 | -0.46 [-0.55, -0.38] | -0.39 [-0.42, -0.35] |
| Reddit-M / roberta-clip | static_matched | 82.05 | 85.41 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Reddit-M / roberta-clip | static_masked | 82.05 | 85.41 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Reddit-M / roberta-clip | static_tuned | 82.28 | 85.44 | +0.23 [+0.10, +0.37] | +0.03 [-0.13, +0.19] |
| Reddit-M / roberta-clip | adaptive_probabilities | 82.28 | 85.49 | +0.24 [+0.04, +0.43] | +0.08 [-0.06, +0.22] |
| Reddit-M / roberta-clip | adaptive_evidence | 82.33 | 85.50 | +0.28 [+0.15, +0.42] | +0.10 [-0.02, +0.21] |
| Reddit-M / roberta-clip | adaptive_unshrunk | 82.31 | 85.49 | +0.26 [+0.07, +0.45] | +0.08 [-0.06, +0.23] |
| Reddit-M / roberta-clip | adaptive_selected | 82.27 | 85.48 | +0.23 [+0.11, +0.35] | +0.07 [-0.04, +0.18] |
| Reddit-M / roberta-clip | anchor | 81.87 | 85.09 | -0.18 [-0.53, +0.17] | -0.31 [-0.51, -0.12] |
| Reddit-M / roberta-clip | tuned_retrieval | 81.73 | 85.20 | -0.32 [-0.65, +0.01] | -0.21 [-0.41, -0.01] |
| Toys / llama11b | static_matched | 78.55 | 80.95 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Toys / llama11b | static_masked | 78.55 | 80.95 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Toys / llama11b | static_tuned | 78.68 | 81.10 | +0.13 [-0.31, +0.58] | +0.15 [-0.19, +0.50] |
| Toys / llama11b | adaptive_probabilities | 78.81 | 81.12 | +0.26 [-0.15, +0.68] | +0.17 [-0.19, +0.53] |
| Toys / llama11b | adaptive_evidence | 78.59 | 81.05 | +0.04 [-0.49, +0.57] | +0.10 [-0.33, +0.53] |
| Toys / llama11b | adaptive_unshrunk | 78.55 | 80.98 | +0.00 [-0.65, +0.65] | +0.04 [-0.45, +0.52] |
| Toys / llama11b | adaptive_selected | 78.57 | 81.01 | +0.02 [-0.44, +0.49] | +0.06 [-0.27, +0.39] |
| Toys / llama11b | anchor | 77.67 | 80.44 | -0.88 [-1.45, -0.31] | -0.51 [-0.95, -0.08] |
| Toys / llama11b | tuned_retrieval | 78.96 | 81.58 | +0.41 [-0.01, +0.82] | +0.63 [+0.37, +0.88] |
| Toys / qwen | static_matched | 78.48 | 81.20 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Toys / qwen | static_masked | 78.48 | 81.20 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Toys / qwen | static_tuned | 78.03 | 81.08 | -0.45 [-0.65, -0.25] | -0.12 [-0.28, +0.04] |
| Toys / qwen | adaptive_probabilities | 78.01 | 80.93 | -0.47 [-0.58, -0.36] | -0.27 [-0.47, -0.06] |
| Toys / qwen | adaptive_evidence | 77.99 | 81.03 | -0.49 [-0.66, -0.32] | -0.16 [-0.32, -0.01] |
| Toys / qwen | adaptive_unshrunk | 77.97 | 81.02 | -0.52 [-0.82, -0.22] | -0.18 [-0.42, +0.07] |
| Toys / qwen | adaptive_selected | 77.99 | 80.91 | -0.50 [-0.65, -0.34] | -0.29 [-0.50, -0.08] |
| Toys / qwen | anchor | 77.45 | 80.22 | -1.03 [-1.38, -0.68] | -0.98 [-1.23, -0.72] |
| Toys / qwen | tuned_retrieval | 78.32 | 81.00 | -0.16 [-0.36, +0.03] | -0.20 [-0.33, -0.07] |
| Toys / roberta-clip | static_matched | 74.77 | 78.28 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Toys / roberta-clip | static_masked | 74.77 | 78.28 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Toys / roberta-clip | static_tuned | 74.31 | 77.83 | -0.46 [-1.15, +0.23] | -0.45 [-0.81, -0.09] |
| Toys / roberta-clip | adaptive_probabilities | 74.70 | 78.16 | -0.07 [-0.31, +0.18] | -0.12 [-0.31, +0.07] |
| Toys / roberta-clip | adaptive_evidence | 74.57 | 78.13 | -0.20 [-0.72, +0.32] | -0.15 [-0.58, +0.28] |
| Toys / roberta-clip | adaptive_unshrunk | 74.50 | 78.03 | -0.27 [-0.71, +0.17] | -0.25 [-0.65, +0.15] |
| Toys / roberta-clip | adaptive_selected | 74.57 | 78.13 | -0.20 [-0.72, +0.32] | -0.15 [-0.58, +0.28] |
| Toys / roberta-clip | anchor | 73.40 | 76.69 | -1.37 [-1.78, -0.96] | -1.58 [-1.78, -1.38] |
| Toys / roberta-clip | tuned_retrieval | 74.69 | 78.29 | -0.08 [-0.36, +0.20] | +0.01 [-0.11, +0.14] |

## Equal-weight aggregate

| Group | Settings present | Arm | Δ F1 vs static masked (pp) | Δ Acc. vs static masked (pp) |
| --- | ---: | --- | --- | --- |
| Primary | 8 | static_matched | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Primary | 8 | static_masked | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Primary | 8 | static_tuned | -0.02 [-0.21, +0.16] | -0.09 [-0.21, +0.03] |
| Primary | 8 | adaptive_probabilities | +0.00 [-0.19, +0.19] | -0.05 [-0.17, +0.07] |
| Primary | 8 | adaptive_evidence | -0.12 [-0.24, -0.00] | -0.09 [-0.16, -0.02] |
| Primary | 8 | adaptive_unshrunk | -0.06 [-0.29, +0.18] | -0.06 [-0.16, +0.05] |
| Primary | 8 | adaptive_selected | -0.11 [-0.21, -0.01] | -0.09 [-0.16, -0.03] |
| Primary | 8 | anchor | -0.98 [-1.14, -0.82] | -0.76 [-0.88, -0.64] |
| Primary | 8 | tuned_retrieval | -0.09 [-0.30, +0.12] | -0.14 [-0.25, -0.02] |
| Llama 11B | 4 | static_matched | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Llama 11B | 4 | static_masked | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Llama 11B | 4 | static_tuned | -0.18 [-0.47, +0.11] | -0.15 [-0.27, -0.02] |
| Llama 11B | 4 | adaptive_probabilities | +0.10 [-0.12, +0.32] | -0.06 [-0.22, +0.10] |
| Llama 11B | 4 | adaptive_evidence | +0.01 [-0.12, +0.15] | -0.06 [-0.15, +0.02] |
| Llama 11B | 4 | adaptive_unshrunk | -0.13 [-0.51, +0.24] | -0.15 [-0.24, -0.05] |
| Llama 11B | 4 | adaptive_selected | +0.03 [-0.17, +0.22] | -0.15 [-0.34, +0.03] |
| Llama 11B | 4 | anchor | -0.97 [-1.16, -0.78] | -0.59 [-0.69, -0.50] |
| Llama 11B | 4 | tuned_retrieval | +0.12 [-0.06, +0.30] | +0.14 [-0.02, +0.30] |

## Validation-selected gate configurations

| Setting | Seed | Selected arm | Gate features | Trials | Gate strength | Gate fallback | Candidate epoch | Candidate temperature | Candidate config |
| --- | ---: | --- | --- | ---: | ---: | --- | ---: | ---: | --- |
| Grocery / llama11b | 42 | adaptive_evidence | full | 24 | 1.00 | — | 80 | 0.75 | width=16, depth=1, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.0, reference=matched |
| Grocery / llama11b | 43 | adaptive_evidence | full | 24 | 1.00 | — | 40 | 0.75 | width=16, depth=2, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.0, penalty=0.1, reference=calibrated |
| Grocery / llama11b | 44 | adaptive_evidence | full | 24 | 1.00 | — | 40 | 1.00 | width=16, depth=2, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Grocery / llama11b | 45 | adaptive_probabilities | prob | 24 | 0.50 | — | 40 | 1.00 | width=16, depth=2, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.0, penalty=0.1, reference=calibrated |
| Grocery / llama11b | 46 | adaptive_evidence | full | 24 | 0.25 | — | 80 | 1.00 | width=16, depth=2, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.0, penalty=0.1, reference=calibrated |
| Grocery / qwen | 42 | static_tuned | prob | 24 | 0.00 | matched | 80 | 1.00 | width=16, depth=1, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Grocery / qwen | 43 | adaptive_probabilities | prob | 24 | 1.00 | — | 80 | 1.00 | width=16, depth=1, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Grocery / qwen | 44 | adaptive_probabilities | prob | 24 | 0.50 | — | 20 | 0.75 | width=16, depth=1, activation=tanh, dropout=0.15, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Grocery / qwen | 45 | static_tuned | full | 24 | 1.00 | — | 80 | 1.50 | width=16, depth=2, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.0, penalty=0.1, reference=calibrated |
| Grocery / qwen | 46 | adaptive_probabilities | prob | 24 | 0.25 | — | 40 | 1.50 | width=16, depth=2, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Grocery / roberta-clip | 42 | static_tuned | full | 24 | 1.00 | — | 80 | 0.75 | width=8, depth=2, activation=gelu, dropout=0.15, lr=0.003, weight_decay=0.0, penalty=0.1, reference=matched |
| Grocery / roberta-clip | 43 | adaptive_probabilities | prob | 24 | 1.00 | — | 40 | 0.75 | width=16, depth=1, activation=gelu, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Grocery / roberta-clip | 44 | adaptive_probabilities | prob | 24 | 0.50 | — | 80 | 1.00 | width=16, depth=2, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.0, penalty=0.1, reference=calibrated |
| Grocery / roberta-clip | 45 | adaptive_probabilities | prob | 24 | 1.00 | — | 40 | 1.00 | width=16, depth=2, activation=gelu, dropout=0.0, lr=0.01, weight_decay=0.0, penalty=0.01, reference=matched |
| Grocery / roberta-clip | 46 | adaptive_evidence | full | 24 | 0.50 | — | 40 | 0.75 | width=16, depth=1, activation=tanh, dropout=0.3, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Movies / llama11b | 42 | adaptive_probabilities | prob | 24 | 1.00 | — | 40 | 0.75 | width=16, depth=2, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.0, penalty=0.1, reference=calibrated |
| Movies / llama11b | 43 | adaptive_probabilities | prob | 24 | 1.00 | — | 80 | 1.00 | width=16, depth=1, activation=gelu, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Movies / llama11b | 44 | static_tuned | full | 24 | 0.75 | — | 80 | 1.00 | width=8, depth=1, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Movies / llama11b | 45 | adaptive_evidence | full | 24 | 1.00 | — | 80 | 1.00 | width=16, depth=1, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.1, reference=matched |
| Movies / llama11b | 46 | adaptive_probabilities | prob | 24 | 0.25 | — | 40 | 1.50 | width=32, depth=1, activation=gelu, dropout=0.15, lr=0.003, weight_decay=0.01, penalty=0.1, reference=calibrated |
| Movies / qwen | 42 | adaptive_probabilities | prob | 24 | 0.25 | — | 80 | 0.75 | width=8, depth=1, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Movies / qwen | 43 | adaptive_evidence | full | 24 | 0.25 | — | 80 | 0.75 | width=16, depth=2, activation=gelu, dropout=0.0, lr=0.01, weight_decay=0.0, penalty=0.01, reference=matched |
| Movies / qwen | 44 | adaptive_probabilities | prob | 24 | 0.75 | — | 80 | 0.75 | width=16, depth=2, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.0, penalty=0.1, reference=calibrated |
| Movies / qwen | 45 | adaptive_evidence | full | 24 | 0.25 | — | 80 | 1.00 | width=16, depth=1, activation=tanh, dropout=0.3, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Movies / qwen | 46 | adaptive_probabilities | prob | 24 | 0.25 | — | 80 | 0.75 | width=16, depth=2, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Movies / roberta-clip | 42 | adaptive_evidence | full | 24 | 1.00 | — | 80 | 0.75 | width=16, depth=1, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Movies / roberta-clip | 43 | adaptive_evidence | full | 24 | 1.00 | — | 80 | 1.50 | width=16, depth=2, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Movies / roberta-clip | 44 | adaptive_probabilities | prob | 24 | 1.00 | — | 80 | 1.00 | width=16, depth=1, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.0, reference=matched |
| Movies / roberta-clip | 45 | adaptive_evidence | full | 24 | 1.00 | — | 20 | 1.50 | width=32, depth=1, activation=gelu, dropout=0.15, lr=0.003, weight_decay=0.01, penalty=0.1, reference=calibrated |
| Movies / roberta-clip | 46 | adaptive_evidence | full | 24 | 1.00 | — | 40 | 0.75 | width=16, depth=2, activation=gelu, dropout=0.0, lr=0.001, weight_decay=0.01, penalty=0.1, reference=calibrated |
| Reddit-M / llama11b | 42 | adaptive_evidence | full | 24 | 0.75 | — | 80 | 1.00 | width=16, depth=1, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.01, reference=calibrated |
| Reddit-M / llama11b | 43 | adaptive_evidence | full | 24 | 0.50 | — | 20 | 1.00 | width=16, depth=2, activation=gelu, dropout=0.0, lr=0.001, weight_decay=0.01, penalty=0.1, reference=calibrated |
| Reddit-M / llama11b | 44 | adaptive_probabilities | prob | 24 | 0.25 | — | 80 | 1.00 | width=16, depth=1, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Reddit-M / llama11b | 45 | adaptive_probabilities | prob | 24 | 0.75 | — | 20 | 0.75 | width=32, depth=1, activation=gelu, dropout=0.3, lr=0.001, weight_decay=0.01, penalty=0.01, reference=calibrated |
| Reddit-M / llama11b | 46 | adaptive_evidence | full | 24 | 1.00 | — | 40 | 0.75 | width=16, depth=2, activation=gelu, dropout=0.0, lr=0.01, weight_decay=0.0, penalty=0.01, reference=matched |
| Reddit-M / qwen | 42 | static_tuned | full | 24 | 1.00 | — | 80 | 0.75 | width=16, depth=1, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.01, reference=calibrated |
| Reddit-M / qwen | 43 | adaptive_evidence | full | 24 | 1.00 | — | 40 | 0.75 | width=16, depth=2, activation=gelu, dropout=0.0, lr=0.001, weight_decay=0.01, penalty=0.1, reference=calibrated |
| Reddit-M / qwen | 44 | adaptive_probabilities | prob | 24 | 1.00 | — | 20 | 0.75 | width=8, depth=1, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Reddit-M / qwen | 45 | adaptive_evidence | full | 24 | 0.75 | — | 40 | 0.75 | width=32, depth=1, activation=gelu, dropout=0.3, lr=0.001, weight_decay=0.01, penalty=0.01, reference=calibrated |
| Reddit-M / qwen | 46 | adaptive_evidence | full | 24 | 0.50 | — | 40 | 0.75 | width=16, depth=2, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Reddit-M / roberta-clip | 42 | adaptive_evidence | full | 24 | 1.00 | — | 20 | 0.75 | width=16, depth=2, activation=gelu, dropout=0.0, lr=0.001, weight_decay=0.01, penalty=0.1, reference=calibrated |
| Reddit-M / roberta-clip | 43 | adaptive_probabilities | prob | 24 | 0.25 | — | 40 | 0.75 | width=8, depth=1, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Reddit-M / roberta-clip | 44 | adaptive_probabilities | prob | 24 | 0.75 | — | 80 | 1.00 | width=16, depth=1, activation=gelu, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Reddit-M / roberta-clip | 45 | adaptive_evidence | full | 24 | 0.50 | — | 20 | 0.75 | width=16, depth=2, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Reddit-M / roberta-clip | 46 | adaptive_probabilities | prob | 24 | 0.75 | — | 80 | 1.50 | width=16, depth=1, activation=tanh, dropout=0.3, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Toys / llama11b | 42 | adaptive_probabilities | prob | 24 | 1.00 | — | 40 | 1.50 | width=16, depth=1, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.0, reference=matched |
| Toys / llama11b | 43 | adaptive_evidence | full | 24 | 1.00 | — | 40 | 1.50 | width=8, depth=1, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Toys / llama11b | 44 | adaptive_probabilities | prob | 24 | 0.50 | — | 80 | 1.50 | width=16, depth=1, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.0, reference=matched |
| Toys / llama11b | 45 | adaptive_evidence | full | 24 | 0.75 | — | 80 | 0.75 | width=16, depth=1, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.1, reference=matched |
| Toys / llama11b | 46 | adaptive_evidence | full | 24 | 0.50 | — | 80 | 1.00 | width=8, depth=1, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Toys / qwen | 42 | adaptive_probabilities | prob | 24 | 1.00 | — | 40 | 1.00 | width=16, depth=2, activation=gelu, dropout=0.0, lr=0.01, weight_decay=0.0, penalty=0.01, reference=matched |
| Toys / qwen | 43 | adaptive_probabilities | prob | 24 | 1.00 | — | 80 | 1.50 | width=16, depth=2, activation=gelu, dropout=0.0, lr=0.01, weight_decay=0.0, penalty=0.01, reference=matched |
| Toys / qwen | 44 | adaptive_probabilities | prob | 24 | 0.50 | — | 40 | 1.00 | width=16, depth=1, activation=gelu, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Toys / qwen | 45 | adaptive_probabilities | prob | 24 | 0.50 | — | 80 | 1.00 | width=8, depth=1, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Toys / qwen | 46 | adaptive_evidence | full | 24 | 0.50 | — | 80 | 0.75 | width=32, depth=1, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Toys / roberta-clip | 42 | adaptive_evidence | full | 24 | 0.75 | — | 80 | 0.75 | width=16, depth=1, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.1, reference=matched |
| Toys / roberta-clip | 43 | adaptive_evidence | full | 24 | 0.50 | — | 40 | 1.50 | width=32, depth=1, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Toys / roberta-clip | 44 | adaptive_evidence | full | 24 | 0.75 | — | 20 | 0.75 | width=16, depth=1, activation=gelu, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.01, reference=matched |
| Toys / roberta-clip | 45 | adaptive_evidence | full | 24 | 0.75 | — | 80 | 1.50 | width=16, depth=1, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.1, reference=matched |
| Toys / roberta-clip | 46 | adaptive_evidence | full | 24 | 1.00 | — | 80 | 0.75 | width=16, depth=1, activation=tanh, dropout=0.0, lr=0.01, weight_decay=0.01, penalty=0.1, reference=matched |

## Corruption on affected nodes

| Setting | Intervention | Arm | F1 | Accuracy | Δ Accuracy vs static masked (pp) |
| --- | --- | --- | ---: | ---: | --- |
| Grocery / llama11b | drop_text_0.3 | static_masked | 68.35 | 75.25 | +0.00 [+0.00, +0.00] |
| Grocery / llama11b | drop_text_0.3 | static_tuned | 67.69 | 74.17 | -1.08 [-2.14, -0.03] |
| Grocery / llama11b | drop_text_0.3 | tuned_retrieval | 67.86 | 75.75 | +0.50 [+0.19, +0.81] |
| Grocery / llama11b | drop_text_0.3 | adaptive_probabilities | 68.36 | 75.42 | +0.17 [-1.03, +1.36] |
| Grocery / llama11b | drop_text_0.3 | adaptive_evidence | 68.59 | 75.67 | +0.42 [-0.57, +1.40] |
| Grocery / llama11b | drop_text_0.3 | adaptive_selected | 68.52 | 75.58 | +0.33 [-0.72, +1.39] |
| Grocery / llama11b | drop_text_0.3 | adaptive_unshrunk | 68.47 | 75.50 | +0.25 [-0.16, +0.66] |
| Grocery / llama11b | drop_image_0.3 | static_masked | 73.40 | 82.92 | +0.00 [+0.00, +0.00] |
| Grocery / llama11b | drop_image_0.3 | static_tuned | 73.39 | 82.50 | -0.42 [-0.80, -0.03] |
| Grocery / llama11b | drop_image_0.3 | tuned_retrieval | 73.65 | 82.56 | -0.36 [-0.59, -0.13] |
| Grocery / llama11b | drop_image_0.3 | adaptive_probabilities | 74.36 | 83.08 | +0.17 [-0.26, +0.60] |
| Grocery / llama11b | drop_image_0.3 | adaptive_evidence | 75.03 | 82.78 | -0.14 [-0.46, +0.18] |
| Grocery / llama11b | drop_image_0.3 | adaptive_selected | 75.23 | 82.92 | -0.00 [-0.32, +0.32] |
| Grocery / llama11b | drop_image_0.3 | adaptive_unshrunk | 74.78 | 82.67 | -0.25 [-0.81, +0.31] |
| Grocery / llama11b | coordinates_text_0.3 | static_masked | 74.73 | 82.06 | +0.00 [+0.00, +0.00] |
| Grocery / llama11b | coordinates_text_0.3 | static_tuned | 73.65 | 80.94 | -1.11 [-1.80, -0.42] |
| Grocery / llama11b | coordinates_text_0.3 | tuned_retrieval | 75.42 | 83.08 | +1.03 [+0.53, +1.52] |
| Grocery / llama11b | coordinates_text_0.3 | adaptive_probabilities | 75.47 | 82.56 | +0.50 [+0.10, +0.90] |
| Grocery / llama11b | coordinates_text_0.3 | adaptive_evidence | 74.66 | 81.83 | -0.22 [-1.61, +1.16] |
| Grocery / llama11b | coordinates_text_0.3 | adaptive_selected | 74.74 | 81.89 | -0.17 [-1.55, +1.22] |
| Grocery / llama11b | coordinates_text_0.3 | adaptive_unshrunk | 74.74 | 81.75 | -0.31 [-1.58, +0.97] |
| Grocery / llama11b | coordinates_image_0.3 | static_masked | 75.97 | 83.17 | +0.00 [+0.00, +0.00] |
| Grocery / llama11b | coordinates_image_0.3 | static_tuned | 75.04 | 82.50 | -0.67 [-1.30, -0.03] |
| Grocery / llama11b | coordinates_image_0.3 | tuned_retrieval | 75.31 | 82.72 | -0.44 [-0.95, +0.06] |
| Grocery / llama11b | coordinates_image_0.3 | adaptive_probabilities | 76.27 | 83.33 | +0.17 [-0.14, +0.48] |
| Grocery / llama11b | coordinates_image_0.3 | adaptive_evidence | 76.02 | 83.28 | +0.11 [-0.47, +0.69] |
| Grocery / llama11b | coordinates_image_0.3 | adaptive_selected | 76.01 | 83.33 | +0.17 [-0.33, +0.66] |
| Grocery / llama11b | coordinates_image_0.3 | adaptive_unshrunk | 75.83 | 83.22 | +0.06 [-0.54, +0.65] |
| Grocery / llama11b | different_class_text_0.3 | static_masked | 42.23 | 50.58 | +0.00 [+0.00, +0.00] |
| Grocery / llama11b | different_class_text_0.3 | static_tuned | 44.00 | 52.19 | +1.61 [-0.18, +3.41] |
| Grocery / llama11b | different_class_text_0.3 | tuned_retrieval | 42.43 | 50.69 | +0.11 [-0.59, +0.82] |
| Grocery / llama11b | different_class_text_0.3 | adaptive_probabilities | 40.52 | 49.19 | -1.39 [-2.42, -0.35] |
| Grocery / llama11b | different_class_text_0.3 | adaptive_evidence | 40.00 | 48.50 | -2.08 [-3.90, -0.26] |
| Grocery / llama11b | different_class_text_0.3 | adaptive_selected | 39.61 | 48.19 | -2.39 [-3.71, -1.07] |
| Grocery / llama11b | different_class_text_0.3 | adaptive_unshrunk | 39.54 | 47.94 | -2.64 [-3.82, -1.46] |
| Grocery / llama11b | different_class_image_0.3 | static_masked | 60.72 | 72.00 | +0.00 [+0.00, +0.00] |
| Grocery / llama11b | different_class_image_0.3 | static_tuned | 61.55 | 72.53 | +0.53 [-0.28, +1.33] |
| Grocery / llama11b | different_class_image_0.3 | tuned_retrieval | 60.08 | 71.50 | -0.50 [-1.31, +0.31] |
| Grocery / llama11b | different_class_image_0.3 | adaptive_probabilities | 59.73 | 71.17 | -0.83 [-1.81, +0.14] |
| Grocery / llama11b | different_class_image_0.3 | adaptive_evidence | 59.71 | 70.94 | -1.06 [-2.41, +0.30] |
| Grocery / llama11b | different_class_image_0.3 | adaptive_selected | 59.60 | 70.89 | -1.11 [-2.33, +0.11] |
| Grocery / llama11b | different_class_image_0.3 | adaptive_unshrunk | 59.58 | 70.69 | -1.31 [-2.09, -0.52] |
| Grocery / qwen | drop_text_0.3 | static_masked | 65.48 | 72.11 | +0.00 [+0.00, +0.00] |
| Grocery / qwen | drop_text_0.3 | static_tuned | 64.90 | 72.17 | +0.06 [-0.70, +0.81] |
| Grocery / qwen | drop_text_0.3 | tuned_retrieval | 67.64 | 75.58 | +3.47 [+2.67, +4.27] |
| Grocery / qwen | drop_text_0.3 | adaptive_probabilities | 64.24 | 71.19 | -0.92 [-2.76, +0.93] |
| Grocery / qwen | drop_text_0.3 | adaptive_evidence | 64.96 | 72.11 | +0.00 [-0.12, +0.12] |
| Grocery / qwen | drop_text_0.3 | adaptive_selected | 64.38 | 71.67 | -0.44 [-1.64, +0.75] |
| Grocery / qwen | drop_text_0.3 | adaptive_unshrunk | 64.80 | 72.00 | -0.11 [-0.26, +0.03] |
| Grocery / qwen | drop_image_0.3 | static_masked | 73.65 | 80.78 | +0.00 [+0.00, +0.00] |
| Grocery / qwen | drop_image_0.3 | static_tuned | 72.91 | 80.53 | -0.25 [-0.76, +0.26] |
| Grocery / qwen | drop_image_0.3 | tuned_retrieval | 73.77 | 82.17 | +1.39 [+0.86, +1.92] |
| Grocery / qwen | drop_image_0.3 | adaptive_probabilities | 72.65 | 80.14 | -0.64 [-1.39, +0.11] |
| Grocery / qwen | drop_image_0.3 | adaptive_evidence | 72.63 | 80.22 | -0.56 [-1.31, +0.20] |
| Grocery / qwen | drop_image_0.3 | adaptive_selected | 72.65 | 80.28 | -0.50 [-1.17, +0.17] |
| Grocery / qwen | drop_image_0.3 | adaptive_unshrunk | 72.79 | 80.19 | -0.58 [-1.39, +0.22] |
| Grocery / qwen | coordinates_text_0.3 | static_masked | 74.21 | 80.97 | +0.00 [+0.00, +0.00] |
| Grocery / qwen | coordinates_text_0.3 | static_tuned | 75.06 | 81.25 | +0.28 [-0.40, +0.96] |
| Grocery / qwen | coordinates_text_0.3 | tuned_retrieval | 74.79 | 81.42 | +0.44 [+0.19, +0.70] |
| Grocery / qwen | coordinates_text_0.3 | adaptive_probabilities | 74.40 | 81.03 | +0.06 [-0.04, +0.15] |
| Grocery / qwen | coordinates_text_0.3 | adaptive_evidence | 74.03 | 80.78 | -0.19 [-0.55, +0.16] |
| Grocery / qwen | coordinates_text_0.3 | adaptive_selected | 74.58 | 81.06 | +0.08 [-0.18, +0.34] |
| Grocery / qwen | coordinates_text_0.3 | adaptive_unshrunk | 73.99 | 80.86 | -0.11 [-0.52, +0.30] |
| Grocery / qwen | coordinates_image_0.3 | static_masked | 74.83 | 82.42 | +0.00 [+0.00, +0.00] |
| Grocery / qwen | coordinates_image_0.3 | static_tuned | 74.32 | 82.11 | -0.31 [-0.84, +0.23] |
| Grocery / qwen | coordinates_image_0.3 | tuned_retrieval | 75.03 | 83.03 | +0.61 [+0.18, +1.04] |
| Grocery / qwen | coordinates_image_0.3 | adaptive_probabilities | 74.82 | 82.28 | -0.14 [-0.35, +0.07] |
| Grocery / qwen | coordinates_image_0.3 | adaptive_evidence | 74.85 | 82.28 | -0.14 [-0.54, +0.27] |
| Grocery / qwen | coordinates_image_0.3 | adaptive_selected | 74.68 | 82.22 | -0.19 [-0.55, +0.16] |
| Grocery / qwen | coordinates_image_0.3 | adaptive_unshrunk | 74.43 | 82.00 | -0.42 [-0.76, -0.07] |
| Grocery / qwen | different_class_text_0.3 | static_masked | 44.22 | 51.19 | +0.00 [+0.00, +0.00] |
| Grocery / qwen | different_class_text_0.3 | static_tuned | 44.48 | 51.39 | +0.19 [-1.35, +1.74] |
| Grocery / qwen | different_class_text_0.3 | tuned_retrieval | 39.39 | 46.58 | -4.61 [-5.63, -3.59] |
| Grocery / qwen | different_class_text_0.3 | adaptive_probabilities | 43.62 | 51.00 | -0.19 [-0.46, +0.07] |
| Grocery / qwen | different_class_text_0.3 | adaptive_evidence | 43.63 | 51.19 | -0.00 [-0.50, +0.50] |
| Grocery / qwen | different_class_text_0.3 | adaptive_selected | 44.05 | 51.31 | +0.11 [-1.24, +1.46] |
| Grocery / qwen | different_class_text_0.3 | adaptive_unshrunk | 43.50 | 51.28 | +0.08 [-0.57, +0.74] |
| Grocery / qwen | different_class_image_0.3 | static_masked | 62.04 | 72.97 | +0.00 [+0.00, +0.00] |
| Grocery / qwen | different_class_image_0.3 | static_tuned | 63.00 | 73.33 | +0.36 [-0.60, +1.32] |
| Grocery / qwen | different_class_image_0.3 | tuned_retrieval | 62.70 | 74.14 | +1.17 [+0.34, +1.99] |
| Grocery / qwen | different_class_image_0.3 | adaptive_probabilities | 62.07 | 73.19 | +0.22 [-0.33, +0.78] |
| Grocery / qwen | different_class_image_0.3 | adaptive_evidence | 62.02 | 73.14 | +0.17 [-0.36, +0.69] |
| Grocery / qwen | different_class_image_0.3 | adaptive_selected | 62.21 | 73.42 | +0.44 [-0.55, +1.44] |
| Grocery / qwen | different_class_image_0.3 | adaptive_unshrunk | 61.67 | 72.97 | +0.00 [-0.90, +0.90] |
| Grocery / roberta-clip | drop_text_0.3 | static_masked | 64.81 | 73.25 | +0.00 [+0.00, +0.00] |
| Grocery / roberta-clip | drop_text_0.3 | static_tuned | 63.85 | 72.08 | -1.17 [-2.68, +0.34] |
| Grocery / roberta-clip | drop_text_0.3 | tuned_retrieval | 63.72 | 72.94 | -0.31 [-1.34, +0.73] |
| Grocery / roberta-clip | drop_text_0.3 | adaptive_probabilities | 62.62 | 71.64 | -1.61 [-3.59, +0.37] |
| Grocery / roberta-clip | drop_text_0.3 | adaptive_evidence | 62.02 | 70.83 | -2.42 [-5.67, +0.84] |
| Grocery / roberta-clip | drop_text_0.3 | adaptive_selected | 62.01 | 71.14 | -2.11 [-3.60, -0.62] |
| Grocery / roberta-clip | drop_text_0.3 | adaptive_unshrunk | 61.58 | 70.25 | -3.00 [-5.81, -0.19] |
| Grocery / roberta-clip | drop_image_0.3 | static_masked | 67.08 | 75.78 | +0.00 [+0.00, +0.00] |
| Grocery / roberta-clip | drop_image_0.3 | static_tuned | 65.12 | 74.25 | -1.53 [-3.36, +0.31] |
| Grocery / roberta-clip | drop_image_0.3 | tuned_retrieval | 64.23 | 73.78 | -2.00 [-2.58, -1.42] |
| Grocery / roberta-clip | drop_image_0.3 | adaptive_probabilities | 65.97 | 75.44 | -0.33 [-1.37, +0.71] |
| Grocery / roberta-clip | drop_image_0.3 | adaptive_evidence | 65.06 | 74.53 | -1.25 [-5.35, +2.85] |
| Grocery / roberta-clip | drop_image_0.3 | adaptive_selected | 64.91 | 74.50 | -1.28 [-2.77, +0.21] |
| Grocery / roberta-clip | drop_image_0.3 | adaptive_unshrunk | 65.01 | 74.42 | -1.36 [-5.42, +2.70] |
| Grocery / roberta-clip | coordinates_text_0.3 | static_masked | 70.74 | 77.42 | +0.00 [+0.00, +0.00] |
| Grocery / roberta-clip | coordinates_text_0.3 | static_tuned | 70.73 | 77.75 | +0.33 [-1.72, +2.38] |
| Grocery / roberta-clip | coordinates_text_0.3 | tuned_retrieval | 70.15 | 77.89 | +0.47 [+0.02, +0.92] |
| Grocery / roberta-clip | coordinates_text_0.3 | adaptive_probabilities | 70.20 | 77.17 | -0.25 [-1.35, +0.85] |
| Grocery / roberta-clip | coordinates_text_0.3 | adaptive_evidence | 70.32 | 77.36 | -0.06 [-0.84, +0.73] |
| Grocery / roberta-clip | coordinates_text_0.3 | adaptive_selected | 70.65 | 77.58 | +0.17 [-1.46, +1.80] |
| Grocery / roberta-clip | coordinates_text_0.3 | adaptive_unshrunk | 70.00 | 77.25 | -0.17 [-0.69, +0.36] |
| Grocery / roberta-clip | coordinates_image_0.3 | static_masked | 70.04 | 79.17 | +0.00 [+0.00, +0.00] |
| Grocery / roberta-clip | coordinates_image_0.3 | static_tuned | 69.73 | 79.03 | -0.14 [-0.80, +0.52] |
| Grocery / roberta-clip | coordinates_image_0.3 | tuned_retrieval | 67.99 | 77.31 | -1.86 [-2.17, -1.55] |
| Grocery / roberta-clip | coordinates_image_0.3 | adaptive_probabilities | 69.12 | 78.33 | -0.83 [-1.47, -0.20] |
| Grocery / roberta-clip | coordinates_image_0.3 | adaptive_evidence | 68.77 | 78.36 | -0.81 [-1.28, -0.33] |
| Grocery / roberta-clip | coordinates_image_0.3 | adaptive_selected | 69.03 | 78.39 | -0.78 [-1.65, +0.09] |
| Grocery / roberta-clip | coordinates_image_0.3 | adaptive_unshrunk | 68.61 | 78.25 | -0.92 [-1.41, -0.42] |
| Grocery / roberta-clip | different_class_text_0.3 | static_masked | 40.33 | 49.56 | +0.00 [+0.00, +0.00] |
| Grocery / roberta-clip | different_class_text_0.3 | static_tuned | 39.13 | 48.31 | -1.25 [-6.97, +4.47] |
| Grocery / roberta-clip | different_class_text_0.3 | tuned_retrieval | 33.46 | 42.89 | -6.67 [-7.69, -5.64] |
| Grocery / roberta-clip | different_class_text_0.3 | adaptive_probabilities | 39.47 | 48.50 | -1.06 [-2.34, +0.23] |
| Grocery / roberta-clip | different_class_text_0.3 | adaptive_evidence | 39.27 | 48.47 | -1.08 [-2.54, +0.38] |
| Grocery / roberta-clip | different_class_text_0.3 | adaptive_selected | 38.03 | 47.22 | -2.33 [-5.12, +0.45] |
| Grocery / roberta-clip | different_class_text_0.3 | adaptive_unshrunk | 39.36 | 48.53 | -1.03 [-2.54, +0.49] |
| Grocery / roberta-clip | different_class_image_0.3 | static_masked | 41.52 | 51.81 | +0.00 [+0.00, +0.00] |
| Grocery / roberta-clip | different_class_image_0.3 | static_tuned | 39.32 | 49.36 | -2.44 [-10.17, +5.28] |
| Grocery / roberta-clip | different_class_image_0.3 | tuned_retrieval | 29.45 | 39.03 | -12.78 [-14.19, -11.36] |
| Grocery / roberta-clip | different_class_image_0.3 | adaptive_probabilities | 39.64 | 49.08 | -2.72 [-5.43, -0.01] |
| Grocery / roberta-clip | different_class_image_0.3 | adaptive_evidence | 39.07 | 49.14 | -2.67 [-5.74, +0.40] |
| Grocery / roberta-clip | different_class_image_0.3 | adaptive_selected | 37.96 | 47.61 | -4.19 [-8.16, -0.23] |
| Grocery / roberta-clip | different_class_image_0.3 | adaptive_unshrunk | 39.00 | 48.92 | -2.89 [-5.94, +0.16] |
| Movies / llama11b | drop_text_0.3 | static_masked | 43.79 | 49.61 | +0.00 [+0.00, +0.00] |
| Movies / llama11b | drop_text_0.3 | static_tuned | 43.20 | 49.32 | -0.29 [-1.03, +0.44] |
| Movies / llama11b | drop_text_0.3 | tuned_retrieval | 43.40 | 49.23 | -0.38 [-1.44, +0.68] |
| Movies / llama11b | drop_text_0.3 | adaptive_probabilities | 42.67 | 49.23 | -0.38 [-1.36, +0.60] |
| Movies / llama11b | drop_text_0.3 | adaptive_evidence | 43.17 | 49.17 | -0.44 [-2.35, +1.48] |
| Movies / llama11b | drop_text_0.3 | adaptive_selected | 42.68 | 49.02 | -0.58 [-2.09, +0.93] |
| Movies / llama11b | drop_text_0.3 | adaptive_unshrunk | 42.10 | 48.09 | -1.51 [-2.78, -0.24] |
| Movies / llama11b | drop_image_0.3 | static_masked | 42.05 | 51.88 | +0.00 [+0.00, +0.00] |
| Movies / llama11b | drop_image_0.3 | static_tuned | 41.26 | 50.95 | -0.93 [-2.66, +0.80] |
| Movies / llama11b | drop_image_0.3 | tuned_retrieval | 40.64 | 51.94 | +0.06 [-1.11, +1.23] |
| Movies / llama11b | drop_image_0.3 | adaptive_probabilities | 41.19 | 50.92 | -0.96 [-2.39, +0.47] |
| Movies / llama11b | drop_image_0.3 | adaptive_evidence | 40.51 | 50.80 | -1.08 [-2.04, -0.12] |
| Movies / llama11b | drop_image_0.3 | adaptive_selected | 41.46 | 50.92 | -0.96 [-2.45, +0.53] |
| Movies / llama11b | drop_image_0.3 | adaptive_unshrunk | 40.18 | 50.19 | -1.69 [-2.74, -0.64] |
| Movies / llama11b | coordinates_text_0.3 | static_masked | 46.07 | 52.46 | +0.00 [+0.00, +0.00] |
| Movies / llama11b | coordinates_text_0.3 | static_tuned | 46.39 | 52.31 | -0.15 [-1.88, +1.59] |
| Movies / llama11b | coordinates_text_0.3 | tuned_retrieval | 46.77 | 52.84 | +0.38 [-0.34, +1.10] |
| Movies / llama11b | coordinates_text_0.3 | adaptive_probabilities | 46.33 | 52.26 | -0.20 [-1.04, +0.63] |
| Movies / llama11b | coordinates_text_0.3 | adaptive_evidence | 46.14 | 52.31 | -0.15 [-0.99, +0.70] |
| Movies / llama11b | coordinates_text_0.3 | adaptive_selected | 46.39 | 52.34 | -0.12 [-1.60, +1.37] |
| Movies / llama11b | coordinates_text_0.3 | adaptive_unshrunk | 46.13 | 52.37 | -0.09 [-1.43, +1.26] |
| Movies / llama11b | coordinates_image_0.3 | static_masked | 48.19 | 54.99 | +0.00 [+0.00, +0.00] |
| Movies / llama11b | coordinates_image_0.3 | static_tuned | 48.11 | 54.76 | -0.23 [-1.26, +0.79] |
| Movies / llama11b | coordinates_image_0.3 | tuned_retrieval | 48.25 | 56.19 | +1.19 [+0.21, +2.18] |
| Movies / llama11b | coordinates_image_0.3 | adaptive_probabilities | 48.60 | 54.59 | -0.41 [-0.82, +0.00] |
| Movies / llama11b | coordinates_image_0.3 | adaptive_evidence | 48.76 | 54.82 | -0.17 [-0.77, +0.42] |
| Movies / llama11b | coordinates_image_0.3 | adaptive_selected | 48.92 | 54.85 | -0.15 [-0.83, +0.54] |
| Movies / llama11b | coordinates_image_0.3 | adaptive_unshrunk | 48.20 | 54.79 | -0.20 [-0.88, +0.47] |
| Movies / llama11b | different_class_text_0.3 | static_masked | 29.91 | 36.59 | +0.00 [+0.00, +0.00] |
| Movies / llama11b | different_class_text_0.3 | static_tuned | 30.57 | 37.12 | +0.52 [-3.84, +4.89] |
| Movies / llama11b | different_class_text_0.3 | tuned_retrieval | 23.12 | 28.36 | -8.24 [-9.13, -7.35] |
| Movies / llama11b | different_class_text_0.3 | adaptive_probabilities | 30.78 | 37.96 | +1.37 [-0.79, +3.52] |
| Movies / llama11b | different_class_text_0.3 | adaptive_evidence | 30.09 | 37.18 | +0.58 [-0.24, +1.40] |
| Movies / llama11b | different_class_text_0.3 | adaptive_selected | 29.98 | 36.89 | +0.29 [-3.71, +4.29] |
| Movies / llama11b | different_class_text_0.3 | adaptive_unshrunk | 30.24 | 37.32 | +0.73 [-1.09, +2.54] |
| Movies / llama11b | different_class_image_0.3 | static_masked | 24.35 | 33.60 | +0.00 [+0.00, +0.00] |
| Movies / llama11b | different_class_image_0.3 | static_tuned | 24.87 | 34.35 | +0.76 [-2.34, +3.85] |
| Movies / llama11b | different_class_image_0.3 | tuned_retrieval | 16.67 | 26.29 | -7.31 [-8.19, -6.43] |
| Movies / llama11b | different_class_image_0.3 | adaptive_probabilities | 25.72 | 34.88 | +1.28 [-0.47, +3.03] |
| Movies / llama11b | different_class_image_0.3 | adaptive_evidence | 24.44 | 34.29 | +0.70 [-0.71, +2.11] |
| Movies / llama11b | different_class_image_0.3 | adaptive_selected | 24.94 | 34.35 | +0.76 [-2.12, +3.63] |
| Movies / llama11b | different_class_image_0.3 | adaptive_unshrunk | 24.06 | 34.21 | +0.61 [-1.94, +3.16] |
| Movies / qwen | drop_text_0.3 | static_masked | 42.27 | 48.88 | +0.00 [+0.00, +0.00] |
| Movies / qwen | drop_text_0.3 | static_tuned | 42.12 | 49.14 | +0.26 [-1.07, +1.59] |
| Movies / qwen | drop_text_0.3 | tuned_retrieval | 41.67 | 48.59 | -0.29 [-0.71, +0.13] |
| Movies / qwen | drop_text_0.3 | adaptive_probabilities | 43.08 | 49.40 | +0.52 [-0.29, +1.34] |
| Movies / qwen | drop_text_0.3 | adaptive_evidence | 42.96 | 49.64 | +0.76 [-0.22, +1.73] |
| Movies / qwen | drop_text_0.3 | adaptive_selected | 42.80 | 49.55 | +0.67 [-0.27, +1.61] |
| Movies / qwen | drop_text_0.3 | adaptive_unshrunk | 44.36 | 49.55 | +0.67 [-1.17, +2.51] |
| Movies / qwen | drop_image_0.3 | static_masked | 34.65 | 48.73 | +0.00 [+0.00, +0.00] |
| Movies / qwen | drop_image_0.3 | static_tuned | 35.95 | 49.58 | +0.84 [-0.03, +1.71] |
| Movies / qwen | drop_image_0.3 | tuned_retrieval | 36.36 | 49.69 | +0.96 [+0.07, +1.85] |
| Movies / qwen | drop_image_0.3 | adaptive_probabilities | 37.81 | 49.52 | +0.79 [-0.39, +1.96] |
| Movies / qwen | drop_image_0.3 | adaptive_evidence | 37.19 | 49.40 | +0.67 [-1.53, +2.87] |
| Movies / qwen | drop_image_0.3 | adaptive_selected | 37.00 | 49.05 | +0.32 [-1.35, +1.99] |
| Movies / qwen | drop_image_0.3 | adaptive_unshrunk | 38.35 | 49.29 | +0.55 [-0.64, +1.75] |
| Movies / qwen | coordinates_text_0.3 | static_masked | 46.87 | 53.36 | +0.00 [+0.00, +0.00] |
| Movies / qwen | coordinates_text_0.3 | static_tuned | 47.31 | 53.13 | -0.23 [-1.23, +0.76] |
| Movies / qwen | coordinates_text_0.3 | tuned_retrieval | 46.84 | 52.78 | -0.58 [-1.26, +0.09] |
| Movies / qwen | coordinates_text_0.3 | adaptive_probabilities | 47.15 | 53.22 | -0.15 [-1.10, +0.81] |
| Movies / qwen | coordinates_text_0.3 | adaptive_evidence | 47.01 | 52.87 | -0.49 [-1.94, +0.95] |
| Movies / qwen | coordinates_text_0.3 | adaptive_selected | 47.04 | 53.16 | -0.20 [-0.92, +0.51] |
| Movies / qwen | coordinates_text_0.3 | adaptive_unshrunk | 48.49 | 53.80 | +0.44 [-0.62, +1.50] |
| Movies / qwen | coordinates_image_0.3 | static_masked | 46.90 | 55.34 | +0.00 [+0.00, +0.00] |
| Movies / qwen | coordinates_image_0.3 | static_tuned | 47.26 | 54.93 | -0.41 [-0.82, +0.00] |
| Movies / qwen | coordinates_image_0.3 | tuned_retrieval | 46.84 | 55.25 | -0.09 [-0.56, +0.38] |
| Movies / qwen | coordinates_image_0.3 | adaptive_probabilities | 46.15 | 54.67 | -0.67 [-1.46, +0.12] |
| Movies / qwen | coordinates_image_0.3 | adaptive_evidence | 46.31 | 54.61 | -0.73 [-1.24, -0.22] |
| Movies / qwen | coordinates_image_0.3 | adaptive_selected | 45.98 | 54.76 | -0.58 [-0.92, -0.24] |
| Movies / qwen | coordinates_image_0.3 | adaptive_unshrunk | 45.96 | 54.18 | -1.16 [-2.13, -0.20] |
| Movies / qwen | different_class_text_0.3 | static_masked | 25.05 | 34.21 | +0.00 [+0.00, +0.00] |
| Movies / qwen | different_class_text_0.3 | static_tuned | 25.95 | 35.31 | +1.11 [-1.41, +3.63] |
| Movies / qwen | different_class_text_0.3 | tuned_retrieval | 26.47 | 35.37 | +1.16 [+0.59, +1.74] |
| Movies / qwen | different_class_text_0.3 | adaptive_probabilities | 27.08 | 36.45 | +2.24 [-0.82, +5.30] |
| Movies / qwen | different_class_text_0.3 | adaptive_evidence | 24.31 | 33.30 | -0.90 [-2.84, +1.03] |
| Movies / qwen | different_class_text_0.3 | adaptive_selected | 25.26 | 34.41 | +0.20 [-0.53, +0.93] |
| Movies / qwen | different_class_text_0.3 | adaptive_unshrunk | 26.02 | 35.92 | +1.72 [-4.31, +7.74] |
| Movies / qwen | different_class_image_0.3 | static_masked | 15.82 | 30.42 | +0.00 [+0.00, +0.00] |
| Movies / qwen | different_class_image_0.3 | static_tuned | 17.78 | 31.44 | +1.02 [-1.98, +4.02] |
| Movies / qwen | different_class_image_0.3 | tuned_retrieval | 18.07 | 32.63 | +2.21 [+1.59, +2.83] |
| Movies / qwen | different_class_image_0.3 | adaptive_probabilities | 19.16 | 31.91 | +1.48 [-1.02, +3.99] |
| Movies / qwen | different_class_image_0.3 | adaptive_evidence | 16.99 | 31.50 | +1.08 [-0.49, +2.64] |
| Movies / qwen | different_class_image_0.3 | adaptive_selected | 17.80 | 31.38 | +0.96 [-0.78, +2.70] |
| Movies / qwen | different_class_image_0.3 | adaptive_unshrunk | 22.51 | 34.64 | +4.22 [+1.63, +6.81] |
| Movies / roberta-clip | drop_text_0.3 | static_masked | 43.16 | 47.51 | +0.00 [+0.00, +0.00] |
| Movies / roberta-clip | drop_text_0.3 | static_tuned | 43.64 | 47.51 | -0.00 [-1.07, +1.07] |
| Movies / roberta-clip | drop_text_0.3 | tuned_retrieval | 44.19 | 47.95 | +0.44 [-0.76, +1.63] |
| Movies / roberta-clip | drop_text_0.3 | adaptive_probabilities | 43.70 | 47.51 | +0.00 [-0.56, +0.56] |
| Movies / roberta-clip | drop_text_0.3 | adaptive_evidence | 43.87 | 47.77 | +0.26 [-0.52, +1.04] |
| Movies / roberta-clip | drop_text_0.3 | adaptive_selected | 43.65 | 47.54 | +0.03 [-0.44, +0.50] |
| Movies / roberta-clip | drop_text_0.3 | adaptive_unshrunk | 43.87 | 47.77 | +0.26 [-0.52, +1.04] |
| Movies / roberta-clip | drop_image_0.3 | static_masked | 38.18 | 50.48 | +0.00 [+0.00, +0.00] |
| Movies / roberta-clip | drop_image_0.3 | static_tuned | 39.67 | 50.39 | -0.09 [-0.50, +0.33] |
| Movies / roberta-clip | drop_image_0.3 | tuned_retrieval | 39.92 | 50.33 | -0.15 [-0.73, +0.44] |
| Movies / roberta-clip | drop_image_0.3 | adaptive_probabilities | 39.25 | 50.48 | +0.00 [-0.60, +0.60] |
| Movies / roberta-clip | drop_image_0.3 | adaptive_evidence | 40.04 | 50.48 | +0.00 [-0.66, +0.66] |
| Movies / roberta-clip | drop_image_0.3 | adaptive_selected | 39.07 | 50.31 | -0.17 [-0.87, +0.52] |
| Movies / roberta-clip | drop_image_0.3 | adaptive_unshrunk | 40.04 | 50.48 | +0.00 [-0.66, +0.66] |
| Movies / roberta-clip | coordinates_text_0.3 | static_masked | 48.11 | 50.83 | +0.00 [+0.00, +0.00] |
| Movies / roberta-clip | coordinates_text_0.3 | static_tuned | 48.44 | 50.95 | +0.12 [-0.55, +0.79] |
| Movies / roberta-clip | coordinates_text_0.3 | tuned_retrieval | 48.72 | 51.30 | +0.47 [-0.15, +1.08] |
| Movies / roberta-clip | coordinates_text_0.3 | adaptive_probabilities | 48.61 | 50.98 | +0.15 [-0.35, +0.64] |
| Movies / roberta-clip | coordinates_text_0.3 | adaptive_evidence | 49.27 | 51.30 | +0.47 [-0.08, +1.01] |
| Movies / roberta-clip | coordinates_text_0.3 | adaptive_selected | 49.02 | 51.24 | +0.41 [-0.11, +0.93] |
| Movies / roberta-clip | coordinates_text_0.3 | adaptive_unshrunk | 49.27 | 51.30 | +0.47 [-0.08, +1.01] |
| Movies / roberta-clip | coordinates_image_0.3 | static_masked | 45.08 | 54.21 | +0.00 [+0.00, +0.00] |
| Movies / roberta-clip | coordinates_image_0.3 | static_tuned | 45.22 | 54.15 | -0.06 [-0.36, +0.24] |
| Movies / roberta-clip | coordinates_image_0.3 | tuned_retrieval | 45.38 | 54.47 | +0.26 [-0.33, +0.85] |
| Movies / roberta-clip | coordinates_image_0.3 | adaptive_probabilities | 45.54 | 54.44 | +0.23 [-0.18, +0.65] |
| Movies / roberta-clip | coordinates_image_0.3 | adaptive_evidence | 45.30 | 54.29 | +0.09 [-0.07, +0.25] |
| Movies / roberta-clip | coordinates_image_0.3 | adaptive_selected | 45.34 | 54.26 | +0.06 [-0.10, +0.22] |
| Movies / roberta-clip | coordinates_image_0.3 | adaptive_unshrunk | 45.30 | 54.29 | +0.09 [-0.07, +0.25] |
| Movies / roberta-clip | different_class_text_0.3 | static_masked | 33.26 | 40.61 | +0.00 [+0.00, +0.00] |
| Movies / roberta-clip | different_class_text_0.3 | static_tuned | 32.66 | 40.26 | -0.35 [-1.45, +0.75] |
| Movies / roberta-clip | different_class_text_0.3 | tuned_retrieval | 31.59 | 39.42 | -1.19 [-1.46, -0.93] |
| Movies / roberta-clip | different_class_text_0.3 | adaptive_probabilities | 32.21 | 39.85 | -0.76 [-1.41, -0.10] |
| Movies / roberta-clip | different_class_text_0.3 | adaptive_evidence | 32.59 | 40.41 | -0.20 [-0.91, +0.50] |
| Movies / roberta-clip | different_class_text_0.3 | adaptive_selected | 32.62 | 40.44 | -0.17 [-0.81, +0.46] |
| Movies / roberta-clip | different_class_text_0.3 | adaptive_unshrunk | 32.59 | 40.41 | -0.20 [-0.91, +0.50] |
| Movies / roberta-clip | different_class_image_0.3 | static_masked | 18.72 | 32.29 | +0.00 [+0.00, +0.00] |
| Movies / roberta-clip | different_class_image_0.3 | static_tuned | 18.41 | 31.21 | -1.08 [-2.93, +0.78] |
| Movies / roberta-clip | different_class_image_0.3 | tuned_retrieval | 16.80 | 29.32 | -2.97 [-3.51, -2.43] |
| Movies / roberta-clip | different_class_image_0.3 | adaptive_probabilities | 17.75 | 30.66 | -1.63 [-3.53, +0.27] |
| Movies / roberta-clip | different_class_image_0.3 | adaptive_evidence | 17.98 | 31.15 | -1.14 [-2.62, +0.35] |
| Movies / roberta-clip | different_class_image_0.3 | adaptive_selected | 17.92 | 31.06 | -1.22 [-2.87, +0.43] |
| Movies / roberta-clip | different_class_image_0.3 | adaptive_unshrunk | 17.98 | 31.15 | -1.14 [-2.62, +0.35] |
| Reddit-M / llama11b | drop_text_0.3 | static_masked | 75.42 | 81.04 | +0.00 [+0.00, +0.00] |
| Reddit-M / llama11b | drop_text_0.3 | static_tuned | 75.39 | 80.95 | -0.09 [-0.38, +0.19] |
| Reddit-M / llama11b | drop_text_0.3 | tuned_retrieval | 75.34 | 81.01 | -0.03 [-0.14, +0.08] |
| Reddit-M / llama11b | drop_text_0.3 | adaptive_probabilities | 75.30 | 80.97 | -0.07 [-0.31, +0.16] |
| Reddit-M / llama11b | drop_text_0.3 | adaptive_evidence | 75.45 | 80.93 | -0.11 [-0.27, +0.05] |
| Reddit-M / llama11b | drop_text_0.3 | adaptive_selected | 75.33 | 80.90 | -0.14 [-0.37, +0.10] |
| Reddit-M / llama11b | drop_text_0.3 | adaptive_unshrunk | 75.43 | 80.91 | -0.13 [-0.29, +0.03] |
| Reddit-M / llama11b | drop_image_0.3 | static_masked | 69.38 | 72.48 | +0.00 [+0.00, +0.00] |
| Reddit-M / llama11b | drop_image_0.3 | static_tuned | 69.07 | 72.19 | -0.29 [-0.88, +0.31] |
| Reddit-M / llama11b | drop_image_0.3 | tuned_retrieval | 69.19 | 72.27 | -0.20 [-0.51, +0.10] |
| Reddit-M / llama11b | drop_image_0.3 | adaptive_probabilities | 69.38 | 72.46 | -0.02 [-0.24, +0.20] |
| Reddit-M / llama11b | drop_image_0.3 | adaptive_evidence | 68.89 | 71.99 | -0.49 [-1.12, +0.15] |
| Reddit-M / llama11b | drop_image_0.3 | adaptive_selected | 68.94 | 72.04 | -0.44 [-1.07, +0.20] |
| Reddit-M / llama11b | drop_image_0.3 | adaptive_unshrunk | 68.93 | 72.07 | -0.40 [-1.07, +0.26] |
| Reddit-M / llama11b | coordinates_text_0.3 | static_masked | 82.13 | 85.84 | +0.00 [+0.00, +0.00] |
| Reddit-M / llama11b | coordinates_text_0.3 | static_tuned | 82.14 | 85.79 | -0.04 [-0.09, +0.00] |
| Reddit-M / llama11b | coordinates_text_0.3 | tuned_retrieval | 82.13 | 85.78 | -0.06 [-0.25, +0.14] |
| Reddit-M / llama11b | coordinates_text_0.3 | adaptive_probabilities | 82.03 | 85.74 | -0.10 [-0.20, +0.01] |
| Reddit-M / llama11b | coordinates_text_0.3 | adaptive_evidence | 82.11 | 85.83 | -0.01 [-0.11, +0.09] |
| Reddit-M / llama11b | coordinates_text_0.3 | adaptive_selected | 82.05 | 85.78 | -0.05 [-0.19, +0.08] |
| Reddit-M / llama11b | coordinates_text_0.3 | adaptive_unshrunk | 82.15 | 85.85 | +0.01 [-0.10, +0.12] |
| Reddit-M / llama11b | coordinates_image_0.3 | static_masked | 82.00 | 85.12 | +0.00 [+0.00, +0.00] |
| Reddit-M / llama11b | coordinates_image_0.3 | static_tuned | 82.03 | 85.06 | -0.06 [-0.42, +0.30] |
| Reddit-M / llama11b | coordinates_image_0.3 | tuned_retrieval | 81.79 | 84.88 | -0.24 [-0.32, -0.16] |
| Reddit-M / llama11b | coordinates_image_0.3 | adaptive_probabilities | 81.87 | 85.00 | -0.12 [-0.25, +0.01] |
| Reddit-M / llama11b | coordinates_image_0.3 | adaptive_evidence | 81.84 | 84.99 | -0.13 [-0.28, +0.02] |
| Reddit-M / llama11b | coordinates_image_0.3 | adaptive_selected | 81.87 | 85.00 | -0.12 [-0.29, +0.05] |
| Reddit-M / llama11b | coordinates_image_0.3 | adaptive_unshrunk | 81.86 | 85.00 | -0.13 [-0.30, +0.05] |
| Reddit-M / llama11b | different_class_text_0.3 | static_masked | 66.38 | 69.88 | +0.00 [+0.00, +0.00] |
| Reddit-M / llama11b | different_class_text_0.3 | static_tuned | 66.78 | 70.21 | +0.33 [-0.89, +1.56] |
| Reddit-M / llama11b | different_class_text_0.3 | tuned_retrieval | 65.78 | 69.24 | -0.64 [-0.84, -0.44] |
| Reddit-M / llama11b | different_class_text_0.3 | adaptive_probabilities | 66.32 | 69.80 | -0.07 [-0.70, +0.55] |
| Reddit-M / llama11b | different_class_text_0.3 | adaptive_evidence | 66.19 | 69.69 | -0.18 [-0.94, +0.57] |
| Reddit-M / llama11b | different_class_text_0.3 | adaptive_selected | 66.30 | 69.81 | -0.07 [-0.91, +0.77] |
| Reddit-M / llama11b | different_class_text_0.3 | adaptive_unshrunk | 65.96 | 69.48 | -0.40 [-1.42, +0.63] |
| Reddit-M / llama11b | different_class_image_0.3 | static_masked | 34.80 | 36.22 | +0.00 [+0.00, +0.00] |
| Reddit-M / llama11b | different_class_image_0.3 | static_tuned | 34.30 | 35.67 | -0.55 [-2.52, +1.42] |
| Reddit-M / llama11b | different_class_image_0.3 | tuned_retrieval | 36.49 | 38.08 | +1.86 [+1.62, +2.11] |
| Reddit-M / llama11b | different_class_image_0.3 | adaptive_probabilities | 35.55 | 37.08 | +0.86 [-0.29, +2.01] |
| Reddit-M / llama11b | different_class_image_0.3 | adaptive_evidence | 35.02 | 36.45 | +0.23 [-1.80, +2.26] |
| Reddit-M / llama11b | different_class_image_0.3 | adaptive_selected | 34.94 | 36.35 | +0.13 [-1.96, +2.22] |
| Reddit-M / llama11b | different_class_image_0.3 | adaptive_unshrunk | 34.51 | 35.93 | -0.29 [-2.49, +1.91] |
| Reddit-M / qwen | drop_text_0.3 | static_masked | 74.81 | 80.67 | +0.00 [+0.00, +0.00] |
| Reddit-M / qwen | drop_text_0.3 | static_tuned | 74.83 | 80.60 | -0.07 [-0.22, +0.09] |
| Reddit-M / qwen | drop_text_0.3 | tuned_retrieval | 74.38 | 80.35 | -0.32 [-0.46, -0.18] |
| Reddit-M / qwen | drop_text_0.3 | adaptive_probabilities | 74.70 | 80.51 | -0.16 [-0.48, +0.17] |
| Reddit-M / qwen | drop_text_0.3 | adaptive_evidence | 74.76 | 80.54 | -0.13 [-0.39, +0.13] |
| Reddit-M / qwen | drop_text_0.3 | adaptive_selected | 74.70 | 80.52 | -0.15 [-0.45, +0.16] |
| Reddit-M / qwen | drop_text_0.3 | adaptive_unshrunk | 74.70 | 80.45 | -0.22 [-0.44, +0.00] |
| Reddit-M / qwen | drop_image_0.3 | static_masked | 67.24 | 71.29 | +0.00 [+0.00, +0.00] |
| Reddit-M / qwen | drop_image_0.3 | static_tuned | 67.32 | 71.16 | -0.13 [-0.39, +0.13] |
| Reddit-M / qwen | drop_image_0.3 | tuned_retrieval | 66.43 | 70.52 | -0.77 [-1.32, -0.22] |
| Reddit-M / qwen | drop_image_0.3 | adaptive_probabilities | 67.01 | 70.96 | -0.33 [-0.92, +0.25] |
| Reddit-M / qwen | drop_image_0.3 | adaptive_evidence | 67.04 | 70.98 | -0.31 [-0.58, -0.04] |
| Reddit-M / qwen | drop_image_0.3 | adaptive_selected | 67.06 | 70.99 | -0.31 [-0.61, -0.00] |
| Reddit-M / qwen | drop_image_0.3 | adaptive_unshrunk | 66.86 | 70.74 | -0.55 [-1.20, +0.10] |
| Reddit-M / qwen | coordinates_text_0.3 | static_masked | 81.70 | 85.40 | +0.00 [+0.00, +0.00] |
| Reddit-M / qwen | coordinates_text_0.3 | static_tuned | 81.66 | 85.22 | -0.18 [-0.50, +0.14] |
| Reddit-M / qwen | coordinates_text_0.3 | tuned_retrieval | 81.04 | 85.02 | -0.39 [-0.57, -0.21] |
| Reddit-M / qwen | coordinates_text_0.3 | adaptive_probabilities | 81.74 | 85.29 | -0.11 [-0.33, +0.11] |
| Reddit-M / qwen | coordinates_text_0.3 | adaptive_evidence | 81.79 | 85.34 | -0.07 [-0.13, -0.01] |
| Reddit-M / qwen | coordinates_text_0.3 | adaptive_selected | 81.64 | 85.21 | -0.19 [-0.43, +0.05] |
| Reddit-M / qwen | coordinates_text_0.3 | adaptive_unshrunk | 81.87 | 85.39 | -0.01 [-0.12, +0.10] |
| Reddit-M / qwen | coordinates_image_0.3 | static_masked | 81.53 | 84.80 | +0.00 [+0.00, +0.00] |
| Reddit-M / qwen | coordinates_image_0.3 | static_tuned | 81.38 | 84.49 | -0.31 [-0.59, -0.03] |
| Reddit-M / qwen | coordinates_image_0.3 | tuned_retrieval | 80.94 | 84.31 | -0.49 [-0.65, -0.33] |
| Reddit-M / qwen | coordinates_image_0.3 | adaptive_probabilities | 81.51 | 84.61 | -0.19 [-0.42, +0.03] |
| Reddit-M / qwen | coordinates_image_0.3 | adaptive_evidence | 81.54 | 84.72 | -0.08 [-0.35, +0.20] |
| Reddit-M / qwen | coordinates_image_0.3 | adaptive_selected | 81.49 | 84.62 | -0.18 [-0.55, +0.18] |
| Reddit-M / qwen | coordinates_image_0.3 | adaptive_unshrunk | 81.56 | 84.75 | -0.05 [-0.18, +0.08] |
| Reddit-M / qwen | different_class_text_0.3 | static_masked | 66.16 | 70.63 | +0.00 [+0.00, +0.00] |
| Reddit-M / qwen | different_class_text_0.3 | static_tuned | 66.85 | 71.03 | +0.40 [-0.35, +1.15] |
| Reddit-M / qwen | different_class_text_0.3 | tuned_retrieval | 66.56 | 71.04 | +0.41 [+0.06, +0.76] |
| Reddit-M / qwen | different_class_text_0.3 | adaptive_probabilities | 66.59 | 70.87 | +0.24 [-0.27, +0.75] |
| Reddit-M / qwen | different_class_text_0.3 | adaptive_evidence | 66.45 | 70.80 | +0.17 [-0.12, +0.47] |
| Reddit-M / qwen | different_class_text_0.3 | adaptive_selected | 66.41 | 70.71 | +0.08 [-0.27, +0.42] |
| Reddit-M / qwen | different_class_text_0.3 | adaptive_unshrunk | 66.50 | 70.83 | +0.20 [-0.06, +0.46] |
| Reddit-M / qwen | different_class_image_0.3 | static_masked | 32.05 | 33.88 | +0.00 [+0.00, +0.00] |
| Reddit-M / qwen | different_class_image_0.3 | static_tuned | 31.84 | 33.33 | -0.55 [-2.78, +1.67] |
| Reddit-M / qwen | different_class_image_0.3 | tuned_retrieval | 34.83 | 37.03 | +3.15 [+2.65, +3.64] |
| Reddit-M / qwen | different_class_image_0.3 | adaptive_probabilities | 31.93 | 33.45 | -0.43 [-2.24, +1.38] |
| Reddit-M / qwen | different_class_image_0.3 | adaptive_evidence | 31.64 | 33.16 | -0.72 [-2.63, +1.18] |
| Reddit-M / qwen | different_class_image_0.3 | adaptive_selected | 31.51 | 32.97 | -0.91 [-2.95, +1.13] |
| Reddit-M / qwen | different_class_image_0.3 | adaptive_unshrunk | 31.58 | 33.13 | -0.75 [-2.66, +1.16] |
| Reddit-M / roberta-clip | drop_text_0.3 | static_masked | 75.38 | 80.47 | +0.00 [+0.00, +0.00] |
| Reddit-M / roberta-clip | drop_text_0.3 | static_tuned | 76.23 | 81.43 | +0.97 [+0.75, +1.18] |
| Reddit-M / roberta-clip | drop_text_0.3 | tuned_retrieval | 75.59 | 81.09 | +0.62 [+0.26, +0.99] |
| Reddit-M / roberta-clip | drop_text_0.3 | adaptive_probabilities | 75.94 | 81.21 | +0.75 [+0.46, +1.04] |
| Reddit-M / roberta-clip | drop_text_0.3 | adaptive_evidence | 75.99 | 81.32 | +0.85 [+0.61, +1.10] |
| Reddit-M / roberta-clip | drop_text_0.3 | adaptive_selected | 75.83 | 81.16 | +0.69 [+0.41, +0.98] |
| Reddit-M / roberta-clip | drop_text_0.3 | adaptive_unshrunk | 75.92 | 81.31 | +0.85 [+0.62, +1.08] |
| Reddit-M / roberta-clip | drop_image_0.3 | static_masked | 62.17 | 66.09 | +0.00 [+0.00, +0.00] |
| Reddit-M / roberta-clip | drop_image_0.3 | static_tuned | 64.91 | 68.21 | +2.12 [+1.27, +2.97] |
| Reddit-M / roberta-clip | drop_image_0.3 | tuned_retrieval | 64.15 | 68.00 | +1.91 [+1.48, +2.35] |
| Reddit-M / roberta-clip | drop_image_0.3 | adaptive_probabilities | 64.84 | 68.33 | +2.24 [+1.83, +2.65] |
| Reddit-M / roberta-clip | drop_image_0.3 | adaptive_evidence | 64.96 | 68.37 | +2.28 [+1.75, +2.81] |
| Reddit-M / roberta-clip | drop_image_0.3 | adaptive_selected | 64.88 | 68.35 | +2.26 [+1.71, +2.80] |
| Reddit-M / roberta-clip | drop_image_0.3 | adaptive_unshrunk | 64.95 | 68.29 | +2.20 [+2.08, +2.31] |
| Reddit-M / roberta-clip | coordinates_text_0.3 | static_masked | 81.62 | 85.12 | +0.00 [+0.00, +0.00] |
| Reddit-M / roberta-clip | coordinates_text_0.3 | static_tuned | 81.92 | 85.26 | +0.14 [-0.05, +0.33] |
| Reddit-M / roberta-clip | coordinates_text_0.3 | tuned_retrieval | 81.53 | 85.11 | -0.00 [-0.45, +0.44] |
| Reddit-M / roberta-clip | coordinates_text_0.3 | adaptive_probabilities | 81.90 | 85.28 | +0.16 [+0.03, +0.30] |
| Reddit-M / roberta-clip | coordinates_text_0.3 | adaptive_evidence | 81.91 | 85.29 | +0.17 [+0.07, +0.27] |
| Reddit-M / roberta-clip | coordinates_text_0.3 | adaptive_selected | 81.88 | 85.28 | +0.16 [+0.03, +0.30] |
| Reddit-M / roberta-clip | coordinates_text_0.3 | adaptive_unshrunk | 81.92 | 85.30 | +0.18 [+0.07, +0.29] |
| Reddit-M / roberta-clip | coordinates_image_0.3 | static_masked | 80.63 | 83.84 | +0.00 [+0.00, +0.00] |
| Reddit-M / roberta-clip | coordinates_image_0.3 | static_tuned | 80.26 | 83.25 | -0.58 [-0.82, -0.35] |
| Reddit-M / roberta-clip | coordinates_image_0.3 | tuned_retrieval | 80.30 | 83.51 | -0.33 [-0.75, +0.10] |
| Reddit-M / roberta-clip | coordinates_image_0.3 | adaptive_probabilities | 80.41 | 83.47 | -0.36 [-0.74, +0.01] |
| Reddit-M / roberta-clip | coordinates_image_0.3 | adaptive_evidence | 80.45 | 83.49 | -0.34 [-0.63, -0.06] |
| Reddit-M / roberta-clip | coordinates_image_0.3 | adaptive_selected | 80.45 | 83.50 | -0.34 [-0.68, +0.00] |
| Reddit-M / roberta-clip | coordinates_image_0.3 | adaptive_unshrunk | 80.30 | 83.33 | -0.50 [-0.76, -0.25] |
| Reddit-M / roberta-clip | different_class_text_0.3 | static_masked | 65.54 | 69.54 | +0.00 [+0.00, +0.00] |
| Reddit-M / roberta-clip | different_class_text_0.3 | static_tuned | 68.56 | 72.22 | +2.68 [+1.95, +3.42] |
| Reddit-M / roberta-clip | different_class_text_0.3 | tuned_retrieval | 66.72 | 70.85 | +1.30 [+1.03, +1.58] |
| Reddit-M / roberta-clip | different_class_text_0.3 | adaptive_probabilities | 67.36 | 71.19 | +1.64 [+0.93, +2.36] |
| Reddit-M / roberta-clip | different_class_text_0.3 | adaptive_evidence | 67.86 | 71.57 | +2.03 [+0.85, +3.22] |
| Reddit-M / roberta-clip | different_class_text_0.3 | adaptive_selected | 67.54 | 71.33 | +1.79 [+0.76, +2.81] |
| Reddit-M / roberta-clip | different_class_text_0.3 | adaptive_unshrunk | 68.24 | 71.96 | +2.42 [+1.46, +3.38] |
| Reddit-M / roberta-clip | different_class_image_0.3 | static_masked | 19.78 | 21.01 | +0.00 [+0.00, +0.00] |
| Reddit-M / roberta-clip | different_class_image_0.3 | static_tuned | 24.09 | 25.37 | +4.35 [+2.85, +5.86] |
| Reddit-M / roberta-clip | different_class_image_0.3 | tuned_retrieval | 23.80 | 25.64 | +4.63 [+3.79, +5.46] |
| Reddit-M / roberta-clip | different_class_image_0.3 | adaptive_probabilities | 22.67 | 23.91 | +2.90 [+1.29, +4.52] |
| Reddit-M / roberta-clip | different_class_image_0.3 | adaptive_evidence | 23.04 | 24.30 | +3.28 [+1.09, +5.48] |
| Reddit-M / roberta-clip | different_class_image_0.3 | adaptive_selected | 22.86 | 24.13 | +3.12 [+1.22, +5.01] |
| Reddit-M / roberta-clip | different_class_image_0.3 | adaptive_unshrunk | 23.00 | 24.19 | +3.18 [+0.85, +5.51] |
| Toys / llama11b | drop_text_0.3 | static_masked | 70.06 | 72.45 | +0.00 [+0.00, +0.00] |
| Toys / llama11b | drop_text_0.3 | static_tuned | 69.74 | 72.38 | -0.07 [-0.82, +0.68] |
| Toys / llama11b | drop_text_0.3 | tuned_retrieval | 67.64 | 70.72 | -1.74 [-2.33, -1.14] |
| Toys / llama11b | drop_text_0.3 | adaptive_probabilities | 69.94 | 72.59 | +0.14 [-0.42, +0.70] |
| Toys / llama11b | drop_text_0.3 | adaptive_evidence | 70.14 | 72.87 | +0.42 [-0.05, +0.89] |
| Toys / llama11b | drop_text_0.3 | adaptive_selected | 70.24 | 72.85 | +0.40 [-0.11, +0.91] |
| Toys / llama11b | drop_text_0.3 | adaptive_unshrunk | 69.53 | 72.33 | -0.12 [-0.71, +0.47] |
| Toys / llama11b | drop_image_0.3 | static_masked | 79.41 | 82.34 | +0.00 [+0.00, +0.00] |
| Toys / llama11b | drop_image_0.3 | static_tuned | 78.73 | 81.83 | -0.52 [-0.97, -0.06] |
| Toys / llama11b | drop_image_0.3 | tuned_retrieval | 77.43 | 80.87 | -1.48 [-2.15, -0.81] |
| Toys / llama11b | drop_image_0.3 | adaptive_probabilities | 79.35 | 82.39 | +0.05 [-0.42, +0.51] |
| Toys / llama11b | drop_image_0.3 | adaptive_evidence | 78.95 | 82.13 | -0.21 [-0.69, +0.27] |
| Toys / llama11b | drop_image_0.3 | adaptive_selected | 79.08 | 82.27 | -0.07 [-0.49, +0.35] |
| Toys / llama11b | drop_image_0.3 | adaptive_unshrunk | 78.98 | 82.11 | -0.23 [-0.53, +0.06] |
| Toys / llama11b | coordinates_text_0.3 | static_masked | 78.53 | 79.04 | +0.00 [+0.00, +0.00] |
| Toys / llama11b | coordinates_text_0.3 | static_tuned | 78.26 | 79.04 | +0.00 [-0.65, +0.65] |
| Toys / llama11b | coordinates_text_0.3 | tuned_retrieval | 78.00 | 79.58 | +0.54 [+0.05, +1.03] |
| Toys / llama11b | coordinates_text_0.3 | adaptive_probabilities | 78.46 | 79.34 | +0.30 [-0.13, +0.74] |
| Toys / llama11b | coordinates_text_0.3 | adaptive_evidence | 78.34 | 79.30 | +0.26 [-0.34, +0.85] |
| Toys / llama11b | coordinates_text_0.3 | adaptive_selected | 78.30 | 79.20 | +0.16 [-0.31, +0.64] |
| Toys / llama11b | coordinates_text_0.3 | adaptive_unshrunk | 78.21 | 79.18 | +0.14 [-0.53, +0.81] |
| Toys / llama11b | coordinates_image_0.3 | static_masked | 80.12 | 83.07 | +0.00 [+0.00, +0.00] |
| Toys / llama11b | coordinates_image_0.3 | static_tuned | 80.20 | 83.17 | +0.09 [-0.64, +0.83] |
| Toys / llama11b | coordinates_image_0.3 | tuned_retrieval | 80.10 | 83.28 | +0.21 [-0.48, +0.90] |
| Toys / llama11b | coordinates_image_0.3 | adaptive_probabilities | 80.67 | 83.52 | +0.45 [+0.03, +0.86] |
| Toys / llama11b | coordinates_image_0.3 | adaptive_evidence | 80.53 | 83.40 | +0.33 [-0.19, +0.85] |
| Toys / llama11b | coordinates_image_0.3 | adaptive_selected | 80.54 | 83.40 | +0.33 [-0.10, +0.76] |
| Toys / llama11b | coordinates_image_0.3 | adaptive_unshrunk | 80.41 | 83.45 | +0.38 [-0.27, +1.02] |
| Toys / llama11b | different_class_text_0.3 | static_masked | 53.58 | 56.11 | +0.00 [+0.00, +0.00] |
| Toys / llama11b | different_class_text_0.3 | static_tuned | 51.42 | 54.47 | -1.64 [-5.51, +2.23] |
| Toys / llama11b | different_class_text_0.3 | tuned_retrieval | 50.84 | 54.28 | -1.83 [-3.49, -0.17] |
| Toys / llama11b | different_class_text_0.3 | adaptive_probabilities | 52.02 | 55.03 | -1.08 [-2.73, +0.57] |
| Toys / llama11b | different_class_text_0.3 | adaptive_evidence | 50.81 | 54.16 | -1.95 [-3.50, -0.39] |
| Toys / llama11b | different_class_text_0.3 | adaptive_selected | 51.45 | 54.75 | -1.36 [-3.41, +0.69] |
| Toys / llama11b | different_class_text_0.3 | adaptive_unshrunk | 50.61 | 54.00 | -2.11 [-3.71, -0.51] |
| Toys / llama11b | different_class_image_0.3 | static_masked | 64.54 | 67.62 | +0.00 [+0.00, +0.00] |
| Toys / llama11b | different_class_image_0.3 | static_tuned | 63.23 | 66.49 | -1.13 [-4.20, +1.95] |
| Toys / llama11b | different_class_image_0.3 | tuned_retrieval | 61.89 | 65.25 | -2.37 [-3.85, -0.89] |
| Toys / llama11b | different_class_image_0.3 | adaptive_probabilities | 63.85 | 67.03 | -0.59 [-2.35, +1.18] |
| Toys / llama11b | different_class_image_0.3 | adaptive_evidence | 64.69 | 67.78 | +0.16 [-2.40, +2.73] |
| Toys / llama11b | different_class_image_0.3 | adaptive_selected | 64.58 | 67.67 | +0.05 [-2.30, +2.40] |
| Toys / llama11b | different_class_image_0.3 | adaptive_unshrunk | 63.90 | 67.10 | -0.52 [-2.76, +1.73] |
| Toys / qwen | drop_text_0.3 | static_masked | 70.58 | 72.99 | +0.00 [+0.00, +0.00] |
| Toys / qwen | drop_text_0.3 | static_tuned | 67.30 | 70.43 | -2.56 [-3.03, -2.08] |
| Toys / qwen | drop_text_0.3 | tuned_retrieval | 71.38 | 73.39 | +0.40 [+0.06, +0.73] |
| Toys / qwen | drop_text_0.3 | adaptive_probabilities | 69.68 | 72.26 | -0.73 [-2.79, +1.34] |
| Toys / qwen | drop_text_0.3 | adaptive_evidence | 69.05 | 71.68 | -1.31 [-3.34, +0.71] |
| Toys / qwen | drop_text_0.3 | adaptive_selected | 68.79 | 71.68 | -1.31 [-3.16, +0.54] |
| Toys / qwen | drop_text_0.3 | adaptive_unshrunk | 68.22 | 71.32 | -1.66 [-3.80, +0.47] |
| Toys / qwen | drop_image_0.3 | static_masked | 77.54 | 80.96 | +0.00 [+0.00, +0.00] |
| Toys / qwen | drop_image_0.3 | static_tuned | 75.27 | 79.04 | -1.92 [-2.69, -1.16] |
| Toys / qwen | drop_image_0.3 | tuned_retrieval | 77.58 | 80.98 | +0.02 [-0.45, +0.50] |
| Toys / qwen | drop_image_0.3 | adaptive_probabilities | 76.78 | 80.35 | -0.61 [-1.38, +0.16] |
| Toys / qwen | drop_image_0.3 | adaptive_evidence | 76.59 | 80.12 | -0.84 [-2.26, +0.57] |
| Toys / qwen | drop_image_0.3 | adaptive_selected | 76.36 | 80.00 | -0.96 [-1.46, -0.46] |
| Toys / qwen | drop_image_0.3 | adaptive_unshrunk | 76.34 | 79.93 | -1.03 [-2.27, +0.21] |
| Toys / qwen | coordinates_text_0.3 | static_masked | 77.33 | 78.85 | +0.00 [+0.00, +0.00] |
| Toys / qwen | coordinates_text_0.3 | static_tuned | 77.87 | 79.20 | +0.35 [-0.56, +1.27] |
| Toys / qwen | coordinates_text_0.3 | tuned_retrieval | 77.26 | 78.69 | -0.16 [-0.58, +0.26] |
| Toys / qwen | coordinates_text_0.3 | adaptive_probabilities | 77.16 | 78.97 | +0.12 [-0.62, +0.85] |
| Toys / qwen | coordinates_text_0.3 | adaptive_evidence | 77.47 | 79.02 | +0.16 [-0.84, +1.17] |
| Toys / qwen | coordinates_text_0.3 | adaptive_selected | 77.13 | 78.97 | +0.12 [-0.62, +0.85] |
| Toys / qwen | coordinates_text_0.3 | adaptive_unshrunk | 77.11 | 78.64 | -0.21 [-1.09, +0.67] |
| Toys / qwen | coordinates_image_0.3 | static_masked | 78.91 | 82.65 | +0.00 [+0.00, +0.00] |
| Toys / qwen | coordinates_image_0.3 | static_tuned | 78.72 | 82.86 | +0.21 [+0.09, +0.33] |
| Toys / qwen | coordinates_image_0.3 | tuned_retrieval | 78.58 | 82.51 | -0.14 [-0.54, +0.26] |
| Toys / qwen | coordinates_image_0.3 | adaptive_probabilities | 78.38 | 82.34 | -0.30 [-0.94, +0.33] |
| Toys / qwen | coordinates_image_0.3 | adaptive_evidence | 78.65 | 82.60 | -0.05 [-0.41, +0.32] |
| Toys / qwen | coordinates_image_0.3 | adaptive_selected | 78.47 | 82.37 | -0.28 [-0.95, +0.38] |
| Toys / qwen | coordinates_image_0.3 | adaptive_unshrunk | 78.50 | 82.32 | -0.33 [-0.76, +0.10] |
| Toys / qwen | different_class_text_0.3 | static_masked | 49.50 | 52.22 | +0.00 [+0.00, +0.00] |
| Toys / qwen | different_class_text_0.3 | static_tuned | 45.18 | 48.16 | -4.06 [-5.26, -2.85] |
| Toys / qwen | different_class_text_0.3 | tuned_retrieval | 52.05 | 54.72 | +2.51 [+2.12, +2.90] |
| Toys / qwen | different_class_text_0.3 | adaptive_probabilities | 46.95 | 49.47 | -2.74 [-5.69, +0.20] |
| Toys / qwen | different_class_text_0.3 | adaptive_evidence | 46.43 | 49.17 | -3.05 [-4.85, -1.24] |
| Toys / qwen | different_class_text_0.3 | adaptive_selected | 46.72 | 49.24 | -2.98 [-5.77, -0.19] |
| Toys / qwen | different_class_text_0.3 | adaptive_unshrunk | 45.27 | 48.09 | -4.13 [-5.78, -2.47] |
| Toys / qwen | different_class_image_0.3 | static_masked | 62.63 | 66.73 | +0.00 [+0.00, +0.00] |
| Toys / qwen | different_class_image_0.3 | static_tuned | 58.06 | 62.27 | -4.45 [-5.95, -2.96] |
| Toys / qwen | different_class_image_0.3 | tuned_retrieval | 64.36 | 68.63 | +1.90 [+0.86, +2.94] |
| Toys / qwen | different_class_image_0.3 | adaptive_probabilities | 60.30 | 64.20 | -2.53 [-5.13, +0.07] |
| Toys / qwen | different_class_image_0.3 | adaptive_evidence | 61.76 | 65.81 | -0.91 [-2.30, +0.47] |
| Toys / qwen | different_class_image_0.3 | adaptive_selected | 60.14 | 64.06 | -2.67 [-5.05, -0.29] |
| Toys / qwen | different_class_image_0.3 | adaptive_unshrunk | 61.25 | 65.23 | -1.50 [-3.47, +0.47] |
| Toys / roberta-clip | drop_text_0.3 | static_masked | 68.99 | 72.50 | +0.00 [+0.00, +0.00] |
| Toys / roberta-clip | drop_text_0.3 | static_tuned | 67.61 | 71.21 | -1.29 [-3.40, +0.82] |
| Toys / roberta-clip | drop_text_0.3 | tuned_retrieval | 70.37 | 73.51 | +1.01 [+0.33, +1.69] |
| Toys / roberta-clip | drop_text_0.3 | adaptive_probabilities | 68.32 | 71.54 | -0.96 [-2.29, +0.37] |
| Toys / roberta-clip | drop_text_0.3 | adaptive_evidence | 66.59 | 69.71 | -2.79 [-4.96, -0.62] |
| Toys / roberta-clip | drop_text_0.3 | adaptive_selected | 66.59 | 69.71 | -2.79 [-4.96, -0.62] |
| Toys / roberta-clip | drop_text_0.3 | adaptive_unshrunk | 65.58 | 68.70 | -3.80 [-6.51, -1.08] |
| Toys / roberta-clip | drop_image_0.3 | static_masked | 69.32 | 74.11 | +0.00 [+0.00, +0.00] |
| Toys / roberta-clip | drop_image_0.3 | static_tuned | 67.67 | 72.59 | -1.52 [-3.69, +0.64] |
| Toys / roberta-clip | drop_image_0.3 | tuned_retrieval | 70.58 | 75.29 | +1.17 [+0.58, +1.76] |
| Toys / roberta-clip | drop_image_0.3 | adaptive_probabilities | 68.84 | 73.67 | -0.45 [-1.25, +0.35] |
| Toys / roberta-clip | drop_image_0.3 | adaptive_evidence | 65.69 | 71.23 | -2.88 [-6.45, +0.68] |
| Toys / roberta-clip | drop_image_0.3 | adaptive_selected | 65.69 | 71.23 | -2.88 [-6.45, +0.68] |
| Toys / roberta-clip | drop_image_0.3 | adaptive_unshrunk | 65.03 | 70.62 | -3.49 [-6.96, -0.03] |
| Toys / roberta-clip | coordinates_text_0.3 | static_masked | 74.75 | 77.02 | +0.00 [+0.00, +0.00] |
| Toys / roberta-clip | coordinates_text_0.3 | static_tuned | 73.92 | 76.51 | -0.52 [-1.29, +0.26] |
| Toys / roberta-clip | coordinates_text_0.3 | tuned_retrieval | 74.64 | 77.14 | +0.12 [-0.24, +0.47] |
| Toys / roberta-clip | coordinates_text_0.3 | adaptive_probabilities | 74.51 | 76.86 | -0.16 [-0.41, +0.08] |
| Toys / roberta-clip | coordinates_text_0.3 | adaptive_evidence | 74.34 | 76.67 | -0.35 [-1.31, +0.60] |
| Toys / roberta-clip | coordinates_text_0.3 | adaptive_selected | 74.34 | 76.67 | -0.35 [-1.31, +0.60] |
| Toys / roberta-clip | coordinates_text_0.3 | adaptive_unshrunk | 74.25 | 76.62 | -0.40 [-1.44, +0.64] |
| Toys / roberta-clip | coordinates_image_0.3 | static_masked | 74.41 | 79.51 | +0.00 [+0.00, +0.00] |
| Toys / roberta-clip | coordinates_image_0.3 | static_tuned | 74.15 | 79.09 | -0.42 [-1.17, +0.32] |
| Toys / roberta-clip | coordinates_image_0.3 | tuned_retrieval | 73.56 | 79.30 | -0.21 [-0.45, +0.03] |
| Toys / roberta-clip | coordinates_image_0.3 | adaptive_probabilities | 74.28 | 79.58 | +0.07 [-0.45, +0.59] |
| Toys / roberta-clip | coordinates_image_0.3 | adaptive_evidence | 73.95 | 79.20 | -0.30 [-1.02, +0.41] |
| Toys / roberta-clip | coordinates_image_0.3 | adaptive_selected | 73.95 | 79.20 | -0.30 [-1.02, +0.41] |
| Toys / roberta-clip | coordinates_image_0.3 | adaptive_unshrunk | 73.64 | 78.85 | -0.66 [-1.30, -0.01] |
| Toys / roberta-clip | different_class_text_0.3 | static_masked | 46.85 | 51.04 | +0.00 [+0.00, +0.00] |
| Toys / roberta-clip | different_class_text_0.3 | static_tuned | 44.77 | 48.75 | -2.30 [-8.91, +4.31] |
| Toys / roberta-clip | different_class_text_0.3 | tuned_retrieval | 47.97 | 52.40 | +1.36 [+0.67, +2.05] |
| Toys / roberta-clip | different_class_text_0.3 | adaptive_probabilities | 46.27 | 50.15 | -0.89 [-3.87, +2.09] |
| Toys / roberta-clip | different_class_text_0.3 | adaptive_evidence | 43.44 | 47.34 | -3.70 [-4.82, -2.59] |
| Toys / roberta-clip | different_class_text_0.3 | adaptive_selected | 43.44 | 47.34 | -3.70 [-4.82, -2.59] |
| Toys / roberta-clip | different_class_text_0.3 | adaptive_unshrunk | 44.15 | 47.95 | -3.09 [-6.37, +0.18] |
| Toys / roberta-clip | different_class_image_0.3 | static_masked | 44.05 | 48.49 | +0.00 [+0.00, +0.00] |
| Toys / roberta-clip | different_class_image_0.3 | static_tuned | 40.90 | 44.90 | -3.59 [-13.90, +6.73] |
| Toys / roberta-clip | different_class_image_0.3 | tuned_retrieval | 45.33 | 50.08 | +1.59 [+1.20, +1.99] |
| Toys / roberta-clip | different_class_image_0.3 | adaptive_probabilities | 42.74 | 47.32 | -1.17 [-5.69, +3.35] |
| Toys / roberta-clip | different_class_image_0.3 | adaptive_evidence | 40.34 | 44.48 | -4.01 [-7.62, -0.40] |
| Toys / roberta-clip | different_class_image_0.3 | adaptive_selected | 40.34 | 44.48 | -4.01 [-7.62, -0.40] |
| Toys / roberta-clip | different_class_image_0.3 | adaptive_unshrunk | 40.46 | 44.74 | -3.75 [-9.05, +1.54] |

## Branch weights on clean or affected nodes

| Setting | Condition | Gate | Anchor | Local | Clean | Retrieval |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| Grocery / llama11b | clean | adaptive_probabilities | 0.046 | 0.143 | 0.180 | 0.631 |
| Grocery / llama11b | clean | adaptive_evidence | 0.080 | 0.233 | 0.176 | 0.511 |
| Grocery / llama11b | clean | adaptive_selected | 0.069 | 0.222 | 0.177 | 0.531 |
| Grocery / llama11b | drop_text_0.3 | adaptive_probabilities | 0.071 | 0.197 | 0.107 | 0.625 |
| Grocery / llama11b | drop_text_0.3 | adaptive_evidence | 0.005 | 0.303 | 0.103 | 0.590 |
| Grocery / llama11b | drop_text_0.3 | adaptive_selected | 0.007 | 0.305 | 0.094 | 0.594 |
| Grocery / llama11b | drop_image_0.3 | adaptive_probabilities | 0.042 | 0.163 | 0.142 | 0.653 |
| Grocery / llama11b | drop_image_0.3 | adaptive_evidence | 0.002 | 0.375 | 0.045 | 0.579 |
| Grocery / llama11b | drop_image_0.3 | adaptive_selected | 0.005 | 0.382 | 0.058 | 0.554 |
| Grocery / llama11b | coordinates_text_0.3 | adaptive_probabilities | 0.049 | 0.157 | 0.160 | 0.633 |
| Grocery / llama11b | coordinates_text_0.3 | adaptive_evidence | 0.044 | 0.242 | 0.165 | 0.550 |
| Grocery / llama11b | coordinates_text_0.3 | adaptive_selected | 0.033 | 0.232 | 0.164 | 0.571 |
| Grocery / llama11b | coordinates_image_0.3 | adaptive_probabilities | 0.046 | 0.146 | 0.174 | 0.634 |
| Grocery / llama11b | coordinates_image_0.3 | adaptive_evidence | 0.053 | 0.273 | 0.157 | 0.516 |
| Grocery / llama11b | coordinates_image_0.3 | adaptive_selected | 0.042 | 0.263 | 0.158 | 0.536 |
| Grocery / llama11b | different_class_text_0.3 | adaptive_probabilities | 0.073 | 0.140 | 0.198 | 0.589 |
| Grocery / llama11b | different_class_text_0.3 | adaptive_evidence | 0.212 | 0.215 | 0.143 | 0.430 |
| Grocery / llama11b | different_class_text_0.3 | adaptive_selected | 0.204 | 0.206 | 0.149 | 0.441 |
| Grocery / llama11b | different_class_image_0.3 | adaptive_probabilities | 0.083 | 0.124 | 0.242 | 0.552 |
| Grocery / llama11b | different_class_image_0.3 | adaptive_evidence | 0.275 | 0.131 | 0.207 | 0.387 |
| Grocery / llama11b | different_class_image_0.3 | adaptive_selected | 0.268 | 0.118 | 0.213 | 0.400 |
| Grocery / qwen | clean | adaptive_probabilities | 0.034 | 0.298 | 0.280 | 0.388 |
| Grocery / qwen | clean | adaptive_evidence | 0.025 | 0.323 | 0.263 | 0.389 |
| Grocery / qwen | clean | adaptive_selected | 0.075 | 0.178 | 0.269 | 0.478 |
| Grocery / qwen | drop_text_0.3 | adaptive_probabilities | 0.049 | 0.353 | 0.247 | 0.352 |
| Grocery / qwen | drop_text_0.3 | adaptive_evidence | 0.023 | 0.290 | 0.286 | 0.400 |
| Grocery / qwen | drop_text_0.3 | adaptive_selected | 0.085 | 0.227 | 0.247 | 0.441 |
| Grocery / qwen | drop_image_0.3 | adaptive_probabilities | 0.040 | 0.307 | 0.276 | 0.378 |
| Grocery / qwen | drop_image_0.3 | adaptive_evidence | 0.011 | 0.312 | 0.183 | 0.494 |
| Grocery / qwen | drop_image_0.3 | adaptive_selected | 0.078 | 0.190 | 0.265 | 0.467 |
| Grocery / qwen | coordinates_text_0.3 | adaptive_probabilities | 0.036 | 0.308 | 0.277 | 0.379 |
| Grocery / qwen | coordinates_text_0.3 | adaptive_evidence | 0.025 | 0.322 | 0.278 | 0.375 |
| Grocery / qwen | coordinates_text_0.3 | adaptive_selected | 0.076 | 0.187 | 0.268 | 0.469 |
| Grocery / qwen | coordinates_image_0.3 | adaptive_probabilities | 0.035 | 0.300 | 0.280 | 0.386 |
| Grocery / qwen | coordinates_image_0.3 | adaptive_evidence | 0.029 | 0.327 | 0.243 | 0.401 |
| Grocery / qwen | coordinates_image_0.3 | adaptive_selected | 0.074 | 0.181 | 0.269 | 0.475 |
| Grocery / qwen | different_class_text_0.3 | adaptive_probabilities | 0.047 | 0.321 | 0.262 | 0.370 |
| Grocery / qwen | different_class_text_0.3 | adaptive_evidence | 0.032 | 0.343 | 0.247 | 0.378 |
| Grocery / qwen | different_class_text_0.3 | adaptive_selected | 0.083 | 0.203 | 0.257 | 0.457 |
| Grocery / qwen | different_class_image_0.3 | adaptive_probabilities | 0.043 | 0.310 | 0.270 | 0.378 |
| Grocery / qwen | different_class_image_0.3 | adaptive_evidence | 0.026 | 0.321 | 0.278 | 0.374 |
| Grocery / qwen | different_class_image_0.3 | adaptive_selected | 0.080 | 0.192 | 0.263 | 0.465 |
| Grocery / roberta-clip | clean | adaptive_probabilities | 0.134 | 0.259 | 0.291 | 0.315 |
| Grocery / roberta-clip | clean | adaptive_evidence | 0.136 | 0.317 | 0.271 | 0.276 |
| Grocery / roberta-clip | clean | adaptive_selected | 0.124 | 0.258 | 0.237 | 0.382 |
| Grocery / roberta-clip | drop_text_0.3 | adaptive_probabilities | 0.075 | 0.330 | 0.199 | 0.397 |
| Grocery / roberta-clip | drop_text_0.3 | adaptive_evidence | 0.140 | 0.193 | 0.239 | 0.429 |
| Grocery / roberta-clip | drop_text_0.3 | adaptive_selected | 0.057 | 0.292 | 0.206 | 0.445 |
| Grocery / roberta-clip | drop_image_0.3 | adaptive_probabilities | 0.089 | 0.322 | 0.227 | 0.362 |
| Grocery / roberta-clip | drop_image_0.3 | adaptive_evidence | 0.158 | 0.241 | 0.214 | 0.387 |
| Grocery / roberta-clip | drop_image_0.3 | adaptive_selected | 0.075 | 0.298 | 0.220 | 0.407 |
| Grocery / roberta-clip | coordinates_text_0.3 | adaptive_probabilities | 0.130 | 0.277 | 0.279 | 0.314 |
| Grocery / roberta-clip | coordinates_text_0.3 | adaptive_evidence | 0.146 | 0.300 | 0.281 | 0.273 |
| Grocery / roberta-clip | coordinates_text_0.3 | adaptive_selected | 0.118 | 0.272 | 0.230 | 0.380 |
| Grocery / roberta-clip | coordinates_image_0.3 | adaptive_probabilities | 0.132 | 0.270 | 0.287 | 0.311 |
| Grocery / roberta-clip | coordinates_image_0.3 | adaptive_evidence | 0.143 | 0.315 | 0.278 | 0.263 |
| Grocery / roberta-clip | coordinates_image_0.3 | adaptive_selected | 0.121 | 0.267 | 0.237 | 0.376 |
| Grocery / roberta-clip | different_class_text_0.3 | adaptive_probabilities | 0.105 | 0.306 | 0.252 | 0.338 |
| Grocery / roberta-clip | different_class_text_0.3 | adaptive_evidence | 0.087 | 0.428 | 0.187 | 0.299 |
| Grocery / roberta-clip | different_class_text_0.3 | adaptive_selected | 0.101 | 0.308 | 0.183 | 0.407 |
| Grocery / roberta-clip | different_class_image_0.3 | adaptive_probabilities | 0.100 | 0.298 | 0.250 | 0.352 |
| Grocery / roberta-clip | different_class_image_0.3 | adaptive_evidence | 0.086 | 0.415 | 0.196 | 0.303 |
| Grocery / roberta-clip | different_class_image_0.3 | adaptive_selected | 0.094 | 0.314 | 0.179 | 0.413 |
| Movies / llama11b | clean | adaptive_probabilities | 0.127 | 0.235 | 0.344 | 0.294 |
| Movies / llama11b | clean | adaptive_evidence | 0.114 | 0.209 | 0.345 | 0.331 |
| Movies / llama11b | clean | adaptive_selected | 0.156 | 0.187 | 0.306 | 0.351 |
| Movies / llama11b | drop_text_0.3 | adaptive_probabilities | 0.152 | 0.242 | 0.294 | 0.311 |
| Movies / llama11b | drop_text_0.3 | adaptive_evidence | 0.096 | 0.237 | 0.294 | 0.373 |
| Movies / llama11b | drop_text_0.3 | adaptive_selected | 0.169 | 0.146 | 0.286 | 0.400 |
| Movies / llama11b | drop_image_0.3 | adaptive_probabilities | 0.151 | 0.247 | 0.305 | 0.297 |
| Movies / llama11b | drop_image_0.3 | adaptive_evidence | 0.180 | 0.214 | 0.323 | 0.284 |
| Movies / llama11b | drop_image_0.3 | adaptive_selected | 0.194 | 0.169 | 0.306 | 0.331 |
| Movies / llama11b | coordinates_text_0.3 | adaptive_probabilities | 0.133 | 0.240 | 0.328 | 0.299 |
| Movies / llama11b | coordinates_text_0.3 | adaptive_evidence | 0.118 | 0.217 | 0.330 | 0.334 |
| Movies / llama11b | coordinates_text_0.3 | adaptive_selected | 0.163 | 0.183 | 0.299 | 0.355 |
| Movies / llama11b | coordinates_image_0.3 | adaptive_probabilities | 0.131 | 0.237 | 0.333 | 0.299 |
| Movies / llama11b | coordinates_image_0.3 | adaptive_evidence | 0.123 | 0.230 | 0.332 | 0.314 |
| Movies / llama11b | coordinates_image_0.3 | adaptive_selected | 0.159 | 0.194 | 0.292 | 0.356 |
| Movies / llama11b | different_class_text_0.3 | adaptive_probabilities | 0.121 | 0.228 | 0.328 | 0.323 |
| Movies / llama11b | different_class_text_0.3 | adaptive_evidence | 0.089 | 0.174 | 0.353 | 0.383 |
| Movies / llama11b | different_class_text_0.3 | adaptive_selected | 0.142 | 0.177 | 0.282 | 0.399 |
| Movies / llama11b | different_class_image_0.3 | adaptive_probabilities | 0.124 | 0.228 | 0.324 | 0.324 |
| Movies / llama11b | different_class_image_0.3 | adaptive_evidence | 0.068 | 0.173 | 0.319 | 0.440 |
| Movies / llama11b | different_class_image_0.3 | adaptive_selected | 0.149 | 0.179 | 0.288 | 0.384 |
| Movies / qwen | clean | adaptive_probabilities | 0.037 | 0.329 | 0.331 | 0.303 |
| Movies / qwen | clean | adaptive_evidence | 0.082 | 0.226 | 0.266 | 0.426 |
| Movies / qwen | clean | adaptive_selected | 0.021 | 0.344 | 0.266 | 0.369 |
| Movies / qwen | drop_text_0.3 | adaptive_probabilities | 0.051 | 0.327 | 0.291 | 0.331 |
| Movies / qwen | drop_text_0.3 | adaptive_evidence | 0.116 | 0.268 | 0.233 | 0.382 |
| Movies / qwen | drop_text_0.3 | adaptive_selected | 0.026 | 0.368 | 0.239 | 0.367 |
| Movies / qwen | drop_image_0.3 | adaptive_probabilities | 0.056 | 0.339 | 0.279 | 0.327 |
| Movies / qwen | drop_image_0.3 | adaptive_evidence | 0.083 | 0.179 | 0.250 | 0.487 |
| Movies / qwen | drop_image_0.3 | adaptive_selected | 0.034 | 0.331 | 0.220 | 0.415 |
| Movies / qwen | coordinates_text_0.3 | adaptive_probabilities | 0.039 | 0.334 | 0.321 | 0.305 |
| Movies / qwen | coordinates_text_0.3 | adaptive_evidence | 0.086 | 0.226 | 0.275 | 0.413 |
| Movies / qwen | coordinates_text_0.3 | adaptive_selected | 0.024 | 0.344 | 0.267 | 0.365 |
| Movies / qwen | coordinates_image_0.3 | adaptive_probabilities | 0.041 | 0.345 | 0.316 | 0.298 |
| Movies / qwen | coordinates_image_0.3 | adaptive_evidence | 0.084 | 0.222 | 0.260 | 0.434 |
| Movies / qwen | coordinates_image_0.3 | adaptive_selected | 0.028 | 0.355 | 0.252 | 0.365 |
| Movies / qwen | different_class_text_0.3 | adaptive_probabilities | 0.037 | 0.308 | 0.301 | 0.354 |
| Movies / qwen | different_class_text_0.3 | adaptive_evidence | 0.073 | 0.228 | 0.207 | 0.493 |
| Movies / qwen | different_class_text_0.3 | adaptive_selected | 0.020 | 0.332 | 0.233 | 0.416 |
| Movies / qwen | different_class_image_0.3 | adaptive_probabilities | 0.040 | 0.305 | 0.297 | 0.358 |
| Movies / qwen | different_class_image_0.3 | adaptive_evidence | 0.078 | 0.257 | 0.240 | 0.426 |
| Movies / qwen | different_class_image_0.3 | adaptive_selected | 0.017 | 0.337 | 0.256 | 0.390 |
| Movies / roberta-clip | clean | adaptive_probabilities | 0.118 | 0.117 | 0.306 | 0.459 |
| Movies / roberta-clip | clean | adaptive_evidence | 0.156 | 0.149 | 0.324 | 0.371 |
| Movies / roberta-clip | clean | adaptive_selected | 0.166 | 0.142 | 0.349 | 0.344 |
| Movies / roberta-clip | drop_text_0.3 | adaptive_probabilities | 0.104 | 0.128 | 0.245 | 0.523 |
| Movies / roberta-clip | drop_text_0.3 | adaptive_evidence | 0.095 | 0.040 | 0.150 | 0.714 |
| Movies / roberta-clip | drop_text_0.3 | adaptive_selected | 0.078 | 0.068 | 0.215 | 0.639 |
| Movies / roberta-clip | drop_image_0.3 | adaptive_probabilities | 0.103 | 0.155 | 0.211 | 0.530 |
| Movies / roberta-clip | drop_image_0.3 | adaptive_evidence | 0.073 | 0.033 | 0.333 | 0.561 |
| Movies / roberta-clip | drop_image_0.3 | adaptive_selected | 0.083 | 0.099 | 0.252 | 0.566 |
| Movies / roberta-clip | coordinates_text_0.3 | adaptive_probabilities | 0.120 | 0.122 | 0.296 | 0.462 |
| Movies / roberta-clip | coordinates_text_0.3 | adaptive_evidence | 0.145 | 0.144 | 0.311 | 0.401 |
| Movies / roberta-clip | coordinates_text_0.3 | adaptive_selected | 0.150 | 0.131 | 0.347 | 0.373 |
| Movies / roberta-clip | coordinates_image_0.3 | adaptive_probabilities | 0.121 | 0.123 | 0.293 | 0.463 |
| Movies / roberta-clip | coordinates_image_0.3 | adaptive_evidence | 0.141 | 0.144 | 0.340 | 0.374 |
| Movies / roberta-clip | coordinates_image_0.3 | adaptive_selected | 0.154 | 0.145 | 0.350 | 0.351 |
| Movies / roberta-clip | different_class_text_0.3 | adaptive_probabilities | 0.110 | 0.108 | 0.282 | 0.499 |
| Movies / roberta-clip | different_class_text_0.3 | adaptive_evidence | 0.201 | 0.164 | 0.303 | 0.332 |
| Movies / roberta-clip | different_class_text_0.3 | adaptive_selected | 0.208 | 0.164 | 0.302 | 0.325 |
| Movies / roberta-clip | different_class_image_0.3 | adaptive_probabilities | 0.101 | 0.098 | 0.251 | 0.550 |
| Movies / roberta-clip | different_class_image_0.3 | adaptive_evidence | 0.167 | 0.142 | 0.161 | 0.529 |
| Movies / roberta-clip | different_class_image_0.3 | adaptive_selected | 0.176 | 0.107 | 0.226 | 0.491 |
| Reddit-M / llama11b | clean | adaptive_probabilities | 0.158 | 0.267 | 0.290 | 0.285 |
| Reddit-M / llama11b | clean | adaptive_evidence | 0.152 | 0.329 | 0.275 | 0.244 |
| Reddit-M / llama11b | clean | adaptive_selected | 0.129 | 0.297 | 0.268 | 0.306 |
| Reddit-M / llama11b | drop_text_0.3 | adaptive_probabilities | 0.145 | 0.249 | 0.261 | 0.344 |
| Reddit-M / llama11b | drop_text_0.3 | adaptive_evidence | 0.109 | 0.558 | 0.198 | 0.135 |
| Reddit-M / llama11b | drop_text_0.3 | adaptive_selected | 0.095 | 0.433 | 0.203 | 0.269 |
| Reddit-M / llama11b | drop_image_0.3 | adaptive_probabilities | 0.130 | 0.285 | 0.283 | 0.302 |
| Reddit-M / llama11b | drop_image_0.3 | adaptive_evidence | 0.133 | 0.407 | 0.250 | 0.209 |
| Reddit-M / llama11b | drop_image_0.3 | adaptive_selected | 0.096 | 0.343 | 0.289 | 0.272 |
| Reddit-M / llama11b | coordinates_text_0.3 | adaptive_probabilities | 0.157 | 0.269 | 0.289 | 0.285 |
| Reddit-M / llama11b | coordinates_text_0.3 | adaptive_evidence | 0.155 | 0.346 | 0.282 | 0.217 |
| Reddit-M / llama11b | coordinates_text_0.3 | adaptive_selected | 0.132 | 0.306 | 0.270 | 0.292 |
| Reddit-M / llama11b | coordinates_image_0.3 | adaptive_probabilities | 0.153 | 0.271 | 0.287 | 0.289 |
| Reddit-M / llama11b | coordinates_image_0.3 | adaptive_evidence | 0.165 | 0.313 | 0.264 | 0.258 |
| Reddit-M / llama11b | coordinates_image_0.3 | adaptive_selected | 0.141 | 0.279 | 0.265 | 0.315 |
| Reddit-M / llama11b | different_class_text_0.3 | adaptive_probabilities | 0.150 | 0.271 | 0.295 | 0.285 |
| Reddit-M / llama11b | different_class_text_0.3 | adaptive_evidence | 0.143 | 0.332 | 0.234 | 0.291 |
| Reddit-M / llama11b | different_class_text_0.3 | adaptive_selected | 0.118 | 0.299 | 0.245 | 0.339 |
| Reddit-M / llama11b | different_class_image_0.3 | adaptive_probabilities | 0.140 | 0.268 | 0.279 | 0.314 |
| Reddit-M / llama11b | different_class_image_0.3 | adaptive_evidence | 0.097 | 0.408 | 0.172 | 0.323 |
| Reddit-M / llama11b | different_class_image_0.3 | adaptive_selected | 0.086 | 0.368 | 0.203 | 0.343 |
| Reddit-M / qwen | clean | adaptive_probabilities | 0.158 | 0.286 | 0.407 | 0.149 |
| Reddit-M / qwen | clean | adaptive_evidence | 0.214 | 0.318 | 0.307 | 0.161 |
| Reddit-M / qwen | clean | adaptive_selected | 0.145 | 0.376 | 0.328 | 0.151 |
| Reddit-M / qwen | drop_text_0.3 | adaptive_probabilities | 0.140 | 0.289 | 0.402 | 0.169 |
| Reddit-M / qwen | drop_text_0.3 | adaptive_evidence | 0.105 | 0.502 | 0.316 | 0.078 |
| Reddit-M / qwen | drop_text_0.3 | adaptive_selected | 0.105 | 0.441 | 0.353 | 0.102 |
| Reddit-M / qwen | drop_image_0.3 | adaptive_probabilities | 0.089 | 0.381 | 0.386 | 0.144 |
| Reddit-M / qwen | drop_image_0.3 | adaptive_evidence | 0.137 | 0.407 | 0.374 | 0.082 |
| Reddit-M / qwen | drop_image_0.3 | adaptive_selected | 0.093 | 0.422 | 0.390 | 0.095 |
| Reddit-M / qwen | coordinates_text_0.3 | adaptive_probabilities | 0.154 | 0.287 | 0.406 | 0.153 |
| Reddit-M / qwen | coordinates_text_0.3 | adaptive_evidence | 0.199 | 0.338 | 0.302 | 0.161 |
| Reddit-M / qwen | coordinates_text_0.3 | adaptive_selected | 0.138 | 0.390 | 0.324 | 0.148 |
| Reddit-M / qwen | coordinates_image_0.3 | adaptive_probabilities | 0.144 | 0.304 | 0.399 | 0.152 |
| Reddit-M / qwen | coordinates_image_0.3 | adaptive_evidence | 0.230 | 0.300 | 0.323 | 0.147 |
| Reddit-M / qwen | coordinates_image_0.3 | adaptive_selected | 0.147 | 0.377 | 0.333 | 0.144 |
| Reddit-M / qwen | different_class_text_0.3 | adaptive_probabilities | 0.150 | 0.319 | 0.389 | 0.142 |
| Reddit-M / qwen | different_class_text_0.3 | adaptive_evidence | 0.230 | 0.272 | 0.333 | 0.165 |
| Reddit-M / qwen | different_class_text_0.3 | adaptive_selected | 0.149 | 0.365 | 0.335 | 0.152 |
| Reddit-M / qwen | different_class_image_0.3 | adaptive_probabilities | 0.109 | 0.369 | 0.370 | 0.152 |
| Reddit-M / qwen | different_class_image_0.3 | adaptive_evidence | 0.106 | 0.429 | 0.256 | 0.209 |
| Reddit-M / qwen | different_class_image_0.3 | adaptive_selected | 0.105 | 0.448 | 0.285 | 0.163 |
| Reddit-M / roberta-clip | clean | adaptive_probabilities | 0.165 | 0.304 | 0.307 | 0.224 |
| Reddit-M / roberta-clip | clean | adaptive_evidence | 0.236 | 0.308 | 0.237 | 0.219 |
| Reddit-M / roberta-clip | clean | adaptive_selected | 0.167 | 0.301 | 0.311 | 0.221 |
| Reddit-M / roberta-clip | drop_text_0.3 | adaptive_probabilities | 0.169 | 0.291 | 0.283 | 0.257 |
| Reddit-M / roberta-clip | drop_text_0.3 | adaptive_evidence | 0.255 | 0.349 | 0.193 | 0.204 |
| Reddit-M / roberta-clip | drop_text_0.3 | adaptive_selected | 0.190 | 0.320 | 0.258 | 0.232 |
| Reddit-M / roberta-clip | drop_image_0.3 | adaptive_probabilities | 0.096 | 0.367 | 0.283 | 0.254 |
| Reddit-M / roberta-clip | drop_image_0.3 | adaptive_evidence | 0.235 | 0.318 | 0.240 | 0.207 |
| Reddit-M / roberta-clip | drop_image_0.3 | adaptive_selected | 0.131 | 0.350 | 0.286 | 0.234 |
| Reddit-M / roberta-clip | coordinates_text_0.3 | adaptive_probabilities | 0.164 | 0.306 | 0.306 | 0.224 |
| Reddit-M / roberta-clip | coordinates_text_0.3 | adaptive_evidence | 0.234 | 0.315 | 0.233 | 0.218 |
| Reddit-M / roberta-clip | coordinates_text_0.3 | adaptive_selected | 0.166 | 0.305 | 0.307 | 0.221 |
| Reddit-M / roberta-clip | coordinates_image_0.3 | adaptive_probabilities | 0.155 | 0.314 | 0.304 | 0.228 |
| Reddit-M / roberta-clip | coordinates_image_0.3 | adaptive_evidence | 0.229 | 0.303 | 0.245 | 0.224 |
| Reddit-M / roberta-clip | coordinates_image_0.3 | adaptive_selected | 0.160 | 0.307 | 0.309 | 0.224 |
| Reddit-M / roberta-clip | different_class_text_0.3 | adaptive_probabilities | 0.143 | 0.307 | 0.309 | 0.241 |
| Reddit-M / roberta-clip | different_class_text_0.3 | adaptive_evidence | 0.232 | 0.285 | 0.252 | 0.231 |
| Reddit-M / roberta-clip | different_class_text_0.3 | adaptive_selected | 0.153 | 0.300 | 0.310 | 0.236 |
| Reddit-M / roberta-clip | different_class_image_0.3 | adaptive_probabilities | 0.136 | 0.317 | 0.292 | 0.256 |
| Reddit-M / roberta-clip | different_class_image_0.3 | adaptive_evidence | 0.194 | 0.317 | 0.241 | 0.248 |
| Reddit-M / roberta-clip | different_class_image_0.3 | adaptive_selected | 0.143 | 0.328 | 0.280 | 0.249 |
| Toys / llama11b | clean | adaptive_probabilities | 0.103 | 0.238 | 0.236 | 0.423 |
| Toys / llama11b | clean | adaptive_evidence | 0.079 | 0.254 | 0.220 | 0.448 |
| Toys / llama11b | clean | adaptive_selected | 0.100 | 0.252 | 0.223 | 0.425 |
| Toys / llama11b | drop_text_0.3 | adaptive_probabilities | 0.108 | 0.168 | 0.207 | 0.518 |
| Toys / llama11b | drop_text_0.3 | adaptive_evidence | 0.070 | 0.152 | 0.159 | 0.619 |
| Toys / llama11b | drop_text_0.3 | adaptive_selected | 0.110 | 0.170 | 0.162 | 0.558 |
| Toys / llama11b | drop_image_0.3 | adaptive_probabilities | 0.099 | 0.210 | 0.223 | 0.468 |
| Toys / llama11b | drop_image_0.3 | adaptive_evidence | 0.049 | 0.194 | 0.160 | 0.596 |
| Toys / llama11b | drop_image_0.3 | adaptive_selected | 0.082 | 0.181 | 0.174 | 0.563 |
| Toys / llama11b | coordinates_text_0.3 | adaptive_probabilities | 0.103 | 0.220 | 0.229 | 0.447 |
| Toys / llama11b | coordinates_text_0.3 | adaptive_evidence | 0.095 | 0.217 | 0.235 | 0.452 |
| Toys / llama11b | coordinates_text_0.3 | adaptive_selected | 0.112 | 0.229 | 0.228 | 0.431 |
| Toys / llama11b | coordinates_image_0.3 | adaptive_probabilities | 0.102 | 0.233 | 0.233 | 0.432 |
| Toys / llama11b | coordinates_image_0.3 | adaptive_evidence | 0.087 | 0.244 | 0.234 | 0.436 |
| Toys / llama11b | coordinates_image_0.3 | adaptive_selected | 0.104 | 0.242 | 0.237 | 0.417 |
| Toys / llama11b | different_class_text_0.3 | adaptive_probabilities | 0.103 | 0.208 | 0.183 | 0.506 |
| Toys / llama11b | different_class_text_0.3 | adaptive_evidence | 0.046 | 0.263 | 0.141 | 0.549 |
| Toys / llama11b | different_class_text_0.3 | adaptive_selected | 0.097 | 0.255 | 0.129 | 0.520 |
| Toys / llama11b | different_class_image_0.3 | adaptive_probabilities | 0.105 | 0.212 | 0.184 | 0.499 |
| Toys / llama11b | different_class_image_0.3 | adaptive_evidence | 0.076 | 0.295 | 0.178 | 0.451 |
| Toys / llama11b | different_class_image_0.3 | adaptive_selected | 0.122 | 0.276 | 0.139 | 0.462 |
| Toys / qwen | clean | adaptive_probabilities | 0.112 | 0.241 | 0.259 | 0.388 |
| Toys / qwen | clean | adaptive_evidence | 0.123 | 0.223 | 0.275 | 0.379 |
| Toys / qwen | clean | adaptive_selected | 0.106 | 0.243 | 0.266 | 0.385 |
| Toys / qwen | drop_text_0.3 | adaptive_probabilities | 0.113 | 0.281 | 0.131 | 0.475 |
| Toys / qwen | drop_text_0.3 | adaptive_evidence | 0.103 | 0.226 | 0.155 | 0.516 |
| Toys / qwen | drop_text_0.3 | adaptive_selected | 0.078 | 0.275 | 0.135 | 0.512 |
| Toys / qwen | drop_image_0.3 | adaptive_probabilities | 0.101 | 0.241 | 0.174 | 0.484 |
| Toys / qwen | drop_image_0.3 | adaptive_evidence | 0.104 | 0.256 | 0.147 | 0.492 |
| Toys / qwen | drop_image_0.3 | adaptive_selected | 0.072 | 0.262 | 0.162 | 0.503 |
| Toys / qwen | coordinates_text_0.3 | adaptive_probabilities | 0.114 | 0.251 | 0.223 | 0.411 |
| Toys / qwen | coordinates_text_0.3 | adaptive_evidence | 0.132 | 0.253 | 0.257 | 0.358 |
| Toys / qwen | coordinates_text_0.3 | adaptive_selected | 0.103 | 0.259 | 0.228 | 0.409 |
| Toys / qwen | coordinates_image_0.3 | adaptive_probabilities | 0.112 | 0.244 | 0.253 | 0.391 |
| Toys / qwen | coordinates_image_0.3 | adaptive_evidence | 0.108 | 0.250 | 0.275 | 0.367 |
| Toys / qwen | coordinates_image_0.3 | adaptive_selected | 0.101 | 0.254 | 0.254 | 0.392 |
| Toys / qwen | different_class_text_0.3 | adaptive_probabilities | 0.133 | 0.197 | 0.205 | 0.465 |
| Toys / qwen | different_class_text_0.3 | adaptive_evidence | 0.101 | 0.199 | 0.207 | 0.492 |
| Toys / qwen | different_class_text_0.3 | adaptive_selected | 0.112 | 0.198 | 0.216 | 0.475 |
| Toys / qwen | different_class_image_0.3 | adaptive_probabilities | 0.142 | 0.192 | 0.228 | 0.439 |
| Toys / qwen | different_class_image_0.3 | adaptive_evidence | 0.150 | 0.199 | 0.271 | 0.380 |
| Toys / qwen | different_class_image_0.3 | adaptive_selected | 0.132 | 0.187 | 0.252 | 0.429 |
| Toys / roberta-clip | clean | adaptive_probabilities | 0.125 | 0.199 | 0.276 | 0.400 |
| Toys / roberta-clip | clean | adaptive_evidence | 0.119 | 0.254 | 0.315 | 0.311 |
| Toys / roberta-clip | clean | adaptive_selected | 0.119 | 0.254 | 0.315 | 0.311 |
| Toys / roberta-clip | drop_text_0.3 | adaptive_probabilities | 0.098 | 0.193 | 0.229 | 0.480 |
| Toys / roberta-clip | drop_text_0.3 | adaptive_evidence | 0.066 | 0.325 | 0.196 | 0.413 |
| Toys / roberta-clip | drop_text_0.3 | adaptive_selected | 0.066 | 0.325 | 0.196 | 0.413 |
| Toys / roberta-clip | drop_image_0.3 | adaptive_probabilities | 0.107 | 0.195 | 0.236 | 0.462 |
| Toys / roberta-clip | drop_image_0.3 | adaptive_evidence | 0.092 | 0.343 | 0.136 | 0.428 |
| Toys / roberta-clip | drop_image_0.3 | adaptive_selected | 0.092 | 0.343 | 0.136 | 0.428 |
| Toys / roberta-clip | coordinates_text_0.3 | adaptive_probabilities | 0.126 | 0.199 | 0.270 | 0.406 |
| Toys / roberta-clip | coordinates_text_0.3 | adaptive_evidence | 0.120 | 0.269 | 0.310 | 0.300 |
| Toys / roberta-clip | coordinates_text_0.3 | adaptive_selected | 0.120 | 0.269 | 0.310 | 0.300 |
| Toys / roberta-clip | coordinates_image_0.3 | adaptive_probabilities | 0.125 | 0.199 | 0.270 | 0.405 |
| Toys / roberta-clip | coordinates_image_0.3 | adaptive_evidence | 0.125 | 0.250 | 0.319 | 0.306 |
| Toys / roberta-clip | coordinates_image_0.3 | adaptive_selected | 0.125 | 0.250 | 0.319 | 0.306 |
| Toys / roberta-clip | different_class_text_0.3 | adaptive_probabilities | 0.107 | 0.191 | 0.258 | 0.444 |
| Toys / roberta-clip | different_class_text_0.3 | adaptive_evidence | 0.097 | 0.168 | 0.260 | 0.475 |
| Toys / roberta-clip | different_class_text_0.3 | adaptive_selected | 0.097 | 0.168 | 0.260 | 0.475 |
| Toys / roberta-clip | different_class_image_0.3 | adaptive_probabilities | 0.105 | 0.191 | 0.258 | 0.446 |
| Toys / roberta-clip | different_class_image_0.3 | adaptive_evidence | 0.080 | 0.201 | 0.257 | 0.461 |
| Toys / roberta-clip | different_class_image_0.3 | adaptive_selected | 0.080 | 0.201 | 0.257 | 0.461 |

## Evidence hypotheses on clean test rows

| Setting | Signal | Gate | Hypothesized branch | Low mean weight | High mean weight | Low Δ Acc. pp | High Δ Acc. pp |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| Grocery / llama11b | graph_support | adaptive_probabilities | A | 0.053 | 0.040 | +0.27 | +0.02 |
| Grocery / llama11b | graph_support | adaptive_evidence | A | 0.079 | 0.082 | +0.00 | -0.08 |
| Grocery / llama11b | local_margin_advantage | adaptive_probabilities | L | 0.130 | 0.156 | +0.02 | +0.27 |
| Grocery / llama11b | local_margin_advantage | adaptive_evidence | L | 0.204 | 0.262 | -0.03 | -0.05 |
| Grocery / llama11b | cross_modal_neighbor_disagreement | adaptive_probabilities | C | 0.185 | 0.169 | +0.18 | +0.07 |
| Grocery / llama11b | cross_modal_neighbor_disagreement | adaptive_evidence | C | 0.165 | 0.196 | +0.24 | -0.57 |
| Grocery / llama11b | retrieval_similarity | adaptive_probabilities | R | 0.616 | 0.648 | +0.27 | +0.00 |
| Grocery / llama11b | retrieval_similarity | adaptive_evidence | R | 0.512 | 0.510 | +0.06 | -0.16 |
| Grocery / qwen | graph_support | adaptive_probabilities | A | 0.035 | 0.034 | -0.08 | +0.02 |
| Grocery / qwen | graph_support | adaptive_evidence | A | 0.025 | 0.025 | -0.05 | +0.12 |
| Grocery / qwen | local_margin_advantage | adaptive_probabilities | L | 0.291 | 0.305 | -0.05 | -0.01 |
| Grocery / qwen | local_margin_advantage | adaptive_evidence | L | 0.316 | 0.331 | +0.08 | -0.02 |
| Grocery / qwen | cross_modal_neighbor_disagreement | adaptive_probabilities | C | 0.286 | 0.271 | +0.06 | -0.16 |
| Grocery / qwen | cross_modal_neighbor_disagreement | adaptive_evidence | C | 0.262 | 0.265 | +0.04 | +0.02 |
| Grocery / qwen | retrieval_similarity | adaptive_probabilities | R | 0.382 | 0.395 | -0.03 | -0.03 |
| Grocery / qwen | retrieval_similarity | adaptive_evidence | R | 0.388 | 0.390 | +0.03 | +0.03 |
| Grocery / roberta-clip | graph_support | adaptive_probabilities | A | 0.135 | 0.133 | -0.17 | -0.61 |
| Grocery / roberta-clip | graph_support | adaptive_evidence | A | 0.138 | 0.133 | -0.36 | -0.63 |
| Grocery / roberta-clip | local_margin_advantage | adaptive_probabilities | L | 0.255 | 0.262 | -0.47 | -0.28 |
| Grocery / roberta-clip | local_margin_advantage | adaptive_evidence | L | 0.295 | 0.339 | -0.50 | -0.46 |
| Grocery / roberta-clip | cross_modal_neighbor_disagreement | adaptive_probabilities | C | 0.277 | 0.305 | -0.14 | -0.60 |
| Grocery / roberta-clip | cross_modal_neighbor_disagreement | adaptive_evidence | C | 0.251 | 0.290 | -0.22 | -0.73 |
| Grocery / roberta-clip | retrieval_similarity | adaptive_probabilities | R | 0.270 | 0.358 | -0.39 | -0.36 |
| Grocery / roberta-clip | retrieval_similarity | adaptive_evidence | R | 0.223 | 0.327 | -0.53 | -0.44 |
| Movies / llama11b | graph_support | adaptive_probabilities | A | 0.131 | 0.123 | -0.79 | -0.22 |
| Movies / llama11b | graph_support | adaptive_evidence | A | 0.089 | 0.138 | -0.35 | -0.17 |
| Movies / llama11b | local_margin_advantage | adaptive_probabilities | L | 0.236 | 0.233 | -0.76 | -0.25 |
| Movies / llama11b | local_margin_advantage | adaptive_evidence | L | 0.198 | 0.221 | -0.24 | -0.28 |
| Movies / llama11b | cross_modal_neighbor_disagreement | adaptive_probabilities | C | 0.365 | 0.330 | -0.36 | -0.60 |
| Movies / llama11b | cross_modal_neighbor_disagreement | adaptive_evidence | C | 0.392 | 0.313 | -0.04 | -0.41 |
| Movies / llama11b | retrieval_similarity | adaptive_probabilities | R | 0.304 | 0.285 | -0.25 | -0.76 |
| Movies / llama11b | retrieval_similarity | adaptive_evidence | R | 0.325 | 0.337 | -0.33 | -0.19 |
| Movies / qwen | graph_support | adaptive_probabilities | A | 0.036 | 0.038 | +0.18 | -0.03 |
| Movies / qwen | graph_support | adaptive_evidence | A | 0.084 | 0.081 | -0.32 | -0.02 |
| Movies / qwen | local_margin_advantage | adaptive_probabilities | L | 0.337 | 0.321 | +0.20 | -0.05 |
| Movies / qwen | local_margin_advantage | adaptive_evidence | L | 0.230 | 0.222 | -0.08 | -0.26 |
| Movies / qwen | cross_modal_neighbor_disagreement | adaptive_probabilities | C | 0.360 | 0.312 | -0.13 | +0.20 |
| Movies / qwen | cross_modal_neighbor_disagreement | adaptive_evidence | C | 0.283 | 0.254 | -0.20 | -0.14 |
| Movies / qwen | retrieval_similarity | adaptive_probabilities | R | 0.305 | 0.301 | +0.48 | -0.33 |
| Movies / qwen | retrieval_similarity | adaptive_evidence | R | 0.423 | 0.429 | -0.05 | -0.27 |
| Movies / roberta-clip | graph_support | adaptive_probabilities | A | 0.125 | 0.112 | -0.05 | +0.48 |
| Movies / roberta-clip | graph_support | adaptive_evidence | A | 0.172 | 0.140 | -0.05 | +0.33 |
| Movies / roberta-clip | local_margin_advantage | adaptive_probabilities | L | 0.124 | 0.110 | +0.16 | +0.28 |
| Movies / roberta-clip | local_margin_advantage | adaptive_evidence | L | 0.166 | 0.132 | +0.11 | +0.17 |
| Movies / roberta-clip | cross_modal_neighbor_disagreement | adaptive_probabilities | C | 0.349 | 0.283 | +0.54 | +0.05 |
| Movies / roberta-clip | cross_modal_neighbor_disagreement | adaptive_evidence | C | 0.342 | 0.315 | +0.54 | -0.07 |
| Movies / roberta-clip | retrieval_similarity | adaptive_probabilities | R | 0.464 | 0.455 | +0.05 | +0.38 |
| Movies / roberta-clip | retrieval_similarity | adaptive_evidence | R | 0.384 | 0.359 | +0.09 | +0.19 |
| Reddit-M / llama11b | graph_support | adaptive_probabilities | A | 0.153 | 0.163 | -0.05 | -0.04 |
| Reddit-M / llama11b | graph_support | adaptive_evidence | A | 0.149 | 0.156 | -0.09 | -0.01 |
| Reddit-M / llama11b | local_margin_advantage | adaptive_probabilities | L | 0.252 | 0.281 | -0.07 | -0.02 |
| Reddit-M / llama11b | local_margin_advantage | adaptive_evidence | L | 0.292 | 0.364 | -0.08 | -0.01 |
| Reddit-M / llama11b | cross_modal_neighbor_disagreement | adaptive_probabilities | C | 0.264 | 0.303 | -0.06 | -0.04 |
| Reddit-M / llama11b | cross_modal_neighbor_disagreement | adaptive_evidence | C | 0.234 | 0.295 | -0.08 | -0.03 |
| Reddit-M / llama11b | retrieval_similarity | adaptive_probabilities | R | 0.281 | 0.289 | -0.06 | -0.03 |
| Reddit-M / llama11b | retrieval_similarity | adaptive_evidence | R | 0.230 | 0.258 | -0.05 | -0.04 |
| Reddit-M / qwen | graph_support | adaptive_probabilities | A | 0.148 | 0.168 | +0.06 | -0.02 |
| Reddit-M / qwen | graph_support | adaptive_evidence | A | 0.219 | 0.209 | -0.06 | +0.01 |
| Reddit-M / qwen | local_margin_advantage | adaptive_probabilities | L | 0.247 | 0.324 | +0.04 | +0.00 |
| Reddit-M / qwen | local_margin_advantage | adaptive_evidence | L | 0.279 | 0.356 | +0.02 | -0.07 |
| Reddit-M / qwen | cross_modal_neighbor_disagreement | adaptive_probabilities | C | 0.421 | 0.402 | -0.00 | +0.03 |
| Reddit-M / qwen | cross_modal_neighbor_disagreement | adaptive_evidence | C | 0.305 | 0.308 | -0.00 | -0.04 |
| Reddit-M / qwen | retrieval_similarity | adaptive_probabilities | R | 0.141 | 0.157 | +0.08 | -0.04 |
| Reddit-M / qwen | retrieval_similarity | adaptive_evidence | R | 0.144 | 0.179 | +0.01 | -0.06 |
| Reddit-M / roberta-clip | graph_support | adaptive_probabilities | A | 0.156 | 0.175 | -0.10 | +0.27 |
| Reddit-M / roberta-clip | graph_support | adaptive_evidence | A | 0.233 | 0.240 | -0.12 | +0.32 |
| Reddit-M / roberta-clip | local_margin_advantage | adaptive_probabilities | L | 0.289 | 0.318 | +0.09 | +0.07 |
| Reddit-M / roberta-clip | local_margin_advantage | adaptive_evidence | L | 0.305 | 0.312 | +0.10 | +0.10 |
| Reddit-M / roberta-clip | cross_modal_neighbor_disagreement | adaptive_probabilities | C | 0.289 | 0.313 | +0.23 | +0.03 |
| Reddit-M / roberta-clip | cross_modal_neighbor_disagreement | adaptive_evidence | C | 0.223 | 0.241 | +0.27 | +0.04 |
| Reddit-M / roberta-clip | retrieval_similarity | adaptive_probabilities | R | 0.223 | 0.226 | -0.00 | +0.16 |
| Reddit-M / roberta-clip | retrieval_similarity | adaptive_evidence | R | 0.218 | 0.220 | +0.01 | +0.19 |
| Toys / llama11b | graph_support | adaptive_probabilities | A | 0.103 | 0.103 | +0.33 | +0.01 |
| Toys / llama11b | graph_support | adaptive_evidence | A | 0.082 | 0.076 | +0.38 | -0.16 |
| Toys / llama11b | local_margin_advantage | adaptive_probabilities | L | 0.226 | 0.251 | +0.05 | +0.31 |
| Toys / llama11b | local_margin_advantage | adaptive_evidence | L | 0.242 | 0.266 | -0.07 | +0.30 |
| Toys / llama11b | cross_modal_neighbor_disagreement | adaptive_probabilities | C | 0.248 | 0.215 | +0.16 | +0.19 |
| Toys / llama11b | cross_modal_neighbor_disagreement | adaptive_evidence | C | 0.227 | 0.208 | +0.15 | +0.02 |
| Toys / llama11b | retrieval_similarity | adaptive_probabilities | R | 0.445 | 0.402 | +0.32 | +0.01 |
| Toys / llama11b | retrieval_similarity | adaptive_evidence | R | 0.438 | 0.457 | +0.17 | +0.03 |
| Toys / qwen | graph_support | adaptive_probabilities | A | 0.118 | 0.107 | -0.20 | -0.33 |
| Toys / qwen | graph_support | adaptive_evidence | A | 0.115 | 0.131 | -0.16 | -0.16 |
| Toys / qwen | local_margin_advantage | adaptive_probabilities | L | 0.231 | 0.251 | -0.15 | -0.38 |
| Toys / qwen | local_margin_advantage | adaptive_evidence | L | 0.193 | 0.253 | +0.01 | -0.33 |
| Toys / qwen | cross_modal_neighbor_disagreement | adaptive_probabilities | C | 0.264 | 0.250 | -0.20 | -0.38 |
| Toys / qwen | cross_modal_neighbor_disagreement | adaptive_evidence | C | 0.289 | 0.252 | -0.07 | -0.32 |
| Toys / qwen | retrieval_similarity | adaptive_probabilities | R | 0.362 | 0.414 | -0.45 | -0.07 |
| Toys / qwen | retrieval_similarity | adaptive_evidence | R | 0.342 | 0.417 | -0.22 | -0.10 |
| Toys / roberta-clip | graph_support | adaptive_probabilities | A | 0.127 | 0.123 | +0.07 | -0.30 |
| Toys / roberta-clip | graph_support | adaptive_evidence | A | 0.112 | 0.126 | +0.15 | -0.42 |
| Toys / roberta-clip | local_margin_advantage | adaptive_probabilities | L | 0.193 | 0.205 | -0.12 | -0.12 |
| Toys / roberta-clip | local_margin_advantage | adaptive_evidence | L | 0.235 | 0.275 | -0.30 | +0.01 |
| Toys / roberta-clip | cross_modal_neighbor_disagreement | adaptive_probabilities | C | 0.263 | 0.287 | -0.09 | -0.15 |
| Toys / roberta-clip | cross_modal_neighbor_disagreement | adaptive_evidence | C | 0.254 | 0.372 | +0.18 | -0.45 |
| Toys / roberta-clip | retrieval_similarity | adaptive_probabilities | R | 0.390 | 0.411 | -0.07 | -0.17 |
| Toys / roberta-clip | retrieval_similarity | adaptive_evidence | R | 0.260 | 0.364 | -0.15 | -0.14 |

Accuracy deltas use static masked. Continuous signals use calibration medians. Binary disagreement uses 0.5.

## Timing

| Setting | Expert fit s | Gate calibration and selection s | Anchor forward s | Branch predictions and features s |
| --- | ---: | ---: | ---: | ---: |
| Grocery / llama11b | 116.651 | 4.280 | 0.044 | 0.050 |
| Grocery / qwen | 171.429 | 4.243 | 0.051 | 0.266 |
| Grocery / roberta-clip | 135.906 | 4.297 | 0.051 | 0.064 |
| Movies / llama11b | 133.645 | 4.247 | 0.053 | 0.060 |
| Movies / qwen | 73.399 | 4.201 | 0.053 | 0.058 |
| Movies / roberta-clip | 133.702 | 4.210 | 0.058 | 0.178 |
| Reddit-M / llama11b | 755.028 | 13.184 | 0.372 | 2.462 |
| Reddit-M / qwen | 765.635 | 13.243 | 0.402 | 0.282 |
| Reddit-M / roberta-clip | 760.435 | 13.456 | 0.420 | 0.391 |
| Toys / llama11b | 119.117 | 4.475 | 0.029 | 0.057 |
| Toys / qwen | 149.473 | 4.487 | 0.061 | 0.040 |
| Toys / roberta-clip | 148.592 | 4.473 | 0.057 | 0.036 |

Branch timing includes the tuned Retrieval comparator. Per-seed JSON includes fusion timing, NLL and ECE.

