# MAGB SIGN filter comparison

Released Llama 3.2 11B Vision text/image embeddings, directed MAGB split, and final seeds 42–44.
Only the four six-member experimental arms receive validation-only hyperparameter search.

## Movies

| Method | Accuracy (%) | Macro-F1 (%) | Paired ΔF1 vs. SIGN ×6 (pp) |
| --- | ---: | ---: | --- |
| sign_six | 60.16 ± 0.12 | 54.67 ± 0.60 | — |
| sign_plus_same | 60.15 ± 0.18 | 54.93 ± 0.65 | 42: +0.91, 43: +0.33, 44: -0.45 |
| sign_plus_random | 59.96 ± 0.41 | 54.47 ± 0.81 | 42: +0.63, 43: -0.27, 44: -0.96 |
| sign_plus_diverse | 60.57 ± 0.25 | 55.68 ± 0.26 | 42: +1.10, 43: +1.35, 44: +0.60 |
| mlp | 58.23 ± 0.26 | 50.46 ± 0.37 | — |
| gcn | 53.41 ± 1.19 | 47.67 ± 0.99 | — |
| graphsage | 57.67 ± 0.51 | 50.48 ± 0.56 | — |
| sign_early | 59.12 ± 0.36 | 53.67 ± 0.47 | — |
| sign_ensemble | 59.80 ± 0.21 | 54.27 ± 0.51 | — |
| acm_early | 56.44 ± 0.22 | 47.63 ± 0.85 | — |
| gpr_ppr | 55.65 ± 0.91 | 50.29 ± 0.64 | — |
| recog_res_sage_reimpl | 57.61 ± 0.36 | 52.67 ± 0.69 | — |

## Toys

| Method | Accuracy (%) | Macro-F1 (%) | Paired ΔF1 vs. SIGN ×6 (pp) |
| --- | ---: | ---: | --- |
| sign_six | 82.14 ± 0.10 | 80.79 ± 0.14 | — |
| sign_plus_same | 82.07 ± 0.13 | 80.57 ± 0.15 | 42: -0.13, 43: -0.45, 44: -0.08 |
| sign_plus_random | 82.07 ± 0.16 | 80.59 ± 0.30 | 42: -0.58, 43: -0.27, 44: +0.26 |
| sign_plus_diverse | 82.21 ± 0.13 | 80.78 ± 0.22 | 42: -0.13, 43: +0.16, 44: -0.04 |
| mlp | 80.87 ± 0.35 | 79.52 ± 0.37 | — |
| gcn | 80.01 ± 0.18 | 77.94 ± 0.29 | — |
| graphsage | 80.89 ± 0.32 | 79.29 ± 0.60 | — |
| sign_early | 81.33 ± 0.21 | 79.87 ± 0.25 | — |
| sign_ensemble | 81.87 ± 0.24 | 80.56 ± 0.31 | — |
| acm_early | 81.24 ± 0.18 | 79.57 ± 0.14 | — |
| gpr_ppr | 80.38 ± 0.23 | 78.51 ± 0.18 | — |
| recog_res_sage_reimpl | 81.24 ± 0.72 | 79.92 ± 0.63 | — |

## Grocery

| Method | Accuracy (%) | Macro-F1 (%) | Paired ΔF1 vs. SIGN ×6 (pp) |
| --- | ---: | ---: | --- |
| sign_six | 86.35 ± 0.10 | 80.20 ± 0.15 | — |
| sign_plus_same | 86.09 ± 0.19 | 79.84 ± 0.43 | 42: +0.04, 43: -0.66, 44: -0.45 |
| sign_plus_random | 86.14 ± 0.12 | 80.00 ± 0.18 | 42: -0.36, 43: -0.07, 44: -0.16 |
| sign_plus_diverse | 86.41 ± 0.11 | 80.22 ± 0.15 | 42: -0.03, 43: +0.07, 44: +0.02 |
| mlp | 85.81 ± 0.15 | 79.10 ± 0.49 | — |
| gcn | 82.45 ± 0.25 | 73.97 ± 0.40 | — |
| graphsage | 84.90 ± 0.22 | 77.67 ± 1.32 | — |
| sign_early | 85.84 ± 0.26 | 79.53 ± 0.08 | — |
| sign_ensemble | 86.12 ± 0.18 | 80.06 ± 0.31 | — |
| acm_early | 84.90 ± 0.42 | 77.81 ± 0.42 | — |
| gpr_ppr | 83.16 ± 0.06 | 74.62 ± 0.98 | — |
| recog_res_sage_reimpl | 85.93 ± 0.07 | 79.08 ± 0.41 | — |
