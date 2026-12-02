# MAGB SIGN filter comparison

Released RoBERTa/CLIP embeddings, directed MAGB split, and final seeds 42–44.
Only the four six-member experimental arms receive validation-only hyperparameter search.

## Movies

| Method | Accuracy (%) | Macro-F1 (%) | Paired ΔF1 vs. SIGN ×6 (pp) |
| --- | ---: | ---: | --- |
| sign_six | 56.14 ± 0.10 | 50.38 ± 0.45 | — |
| sign_plus_same | 56.53 ± 0.34 | 50.86 ± 0.38 | 42: +1.02, 43: -0.23, 44: +0.67 |
| sign_plus_random | 56.35 ± 0.25 | 50.68 ± 0.23 | 42: +0.62, 43: +0.23, 44: +0.07 |
| sign_plus_diverse | 56.53 ± 0.21 | 50.61 ± 0.09 | 42: +0.75, 43: -0.01, 44: -0.05 |
| mlp | 51.33 ± 0.05 | 40.40 ± 0.63 | — |
| gcn | 52.09 ± 0.40 | 45.43 ± 0.84 | — |
| graphsage | 53.74 ± 0.18 | 44.42 ± 0.91 | — |
| sign_early | 55.07 ± 0.10 | 48.81 ± 0.28 | — |
| sign_ensemble | 55.37 ± 0.33 | 49.00 ± 0.57 | — |
| acm_early | 52.68 ± 0.81 | 42.62 ± 0.61 | — |
| gpr_ppr | 53.19 ± 0.48 | 47.10 ± 0.76 | — |
| recog_res_sage_reimpl | 52.58 ± 0.48 | 45.29 ± 1.07 | — |

## Toys

| Method | Accuracy (%) | Macro-F1 (%) | Paired ΔF1 vs. SIGN ×6 (pp) |
| --- | ---: | ---: | --- |
| sign_six | 79.60 ± 0.15 | 77.93 ± 0.16 | — |
| sign_plus_same | 79.61 ± 0.14 | 77.72 ± 0.26 | 42: +0.07, 43: -0.23, 44: -0.47 |
| sign_plus_random | 79.35 ± 0.08 | 77.32 ± 0.25 | 42: -0.51, 43: -0.26, 44: -1.06 |
| sign_plus_diverse | 79.34 ± 0.06 | 77.33 ± 0.12 | 42: -0.49, 43: -0.48, 44: -0.84 |
| mlp | 76.36 ± 0.16 | 73.87 ± 0.47 | — |
| gcn | 77.90 ± 0.47 | 75.25 ± 0.50 | — |
| graphsage | 77.39 ± 0.25 | 74.51 ± 0.31 | — |
| sign_early | 78.88 ± 0.25 | 76.75 ± 0.07 | — |
| sign_ensemble | 79.29 ± 0.21 | 77.13 ± 0.20 | — |
| acm_early | 78.22 ± 0.30 | 75.73 ± 0.24 | — |
| gpr_ppr | 78.53 ± 0.06 | 76.18 ± 0.15 | — |
| recog_res_sage_reimpl | 78.62 ± 0.44 | 75.96 ± 0.17 | — |

## Grocery

| Method | Accuracy (%) | Macro-F1 (%) | Paired ΔF1 vs. SIGN ×6 (pp) |
| --- | ---: | ---: | --- |
| sign_six | 82.88 ± 0.15 | 75.44 ± 0.42 | — |
| sign_plus_same | 82.98 ± 0.10 | 75.33 ± 0.32 | 42: +0.01, 43: -0.86, 44: +0.54 |
| sign_plus_random | 83.11 ± 0.18 | 76.00 ± 0.15 | 42: +0.50, 43: +0.33, 44: +0.86 |
| sign_plus_diverse | 83.05 ± 0.18 | 75.71 ± 0.36 | 42: +0.25, 43: -0.49, 44: +1.04 |
| mlp | 80.06 ± 0.28 | 71.54 ± 0.80 | — |
| gcn | 79.86 ± 0.33 | 70.82 ± 0.48 | — |
| graphsage | 80.91 ± 0.26 | 70.94 ± 1.75 | — |
| sign_early | 82.38 ± 0.33 | 74.80 ± 0.99 | — |
| sign_ensemble | 82.62 ± 0.11 | 75.12 ± 0.81 | — |
| acm_early | 81.28 ± 0.40 | 72.35 ± 0.63 | — |
| gpr_ppr | 80.66 ± 0.22 | 71.82 ± 0.77 | — |
| recog_res_sage_reimpl | 81.96 ± 0.39 | 74.44 ± 0.83 | — |
