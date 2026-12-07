# Shared paper suite results

Deltas are paired over modeling seeds. Llama 11B is a supplemental 256-dimensional encoder. Historical raw-width Llama baselines use a different input protocol.

## Validation winners and disjoint-test replication

| Setting | Protocol | Selected on split 42 | Split 42 Macro-F1 | P10 Macro-F1 |
| --- | --- | --- | ---: | ---: |
| Movies / roberta-clip | matched | LCR | 49.43 | 51.27 |
| Movies / roberta-clip | tuned | R | 49.94 | 51.85 |
| Movies / roberta-clip | latency_matched | R | 49.94 | 51.85 |
| Toys / roberta-clip | matched | LCR | 75.11 | 77.66 |
| Toys / roberta-clip | tuned | LCR | 75.27 | 77.64 |
| Toys / roberta-clip | latency_matched | R | 75.20 | 77.59 |
| Grocery / roberta-clip | matched | LR | 74.53 | 74.15 |
| Grocery / roberta-clip | tuned | LR | 74.17 | 74.04 |
| Grocery / roberta-clip | latency_matched | R | 73.62 | 73.27 |
| Reddit-M / roberta-clip | matched | LCR | 82.52 | 81.93 |
| Reddit-M / roberta-clip | tuned | LCR | 82.59 | 82.19 |
| Reddit-M / roberta-clip | latency_matched | LC | 82.29 | 81.98 |
| Movies / qwen | matched | LR | 50.99 | 54.10 |
| Movies / qwen | tuned | LCR | 50.89 | 54.14 |
| Movies / qwen | latency_matched | R | 51.01 | 54.00 |
| Toys / qwen | matched | CR | 80.06 | 80.49 |
| Toys / qwen | tuned | LCR | 80.08 | 80.52 |
| Toys / qwen | latency_matched | R | 80.10 | 80.39 |
| Grocery / qwen | matched | LCR | 76.66 | 78.39 |
| Grocery / qwen | tuned | LR | 78.21 | 77.47 |
| Grocery / qwen | latency_matched | LC | 77.76 | 78.15 |
| Reddit-M / qwen | matched | LCR | 82.48 | 82.27 |
| Reddit-M / qwen | tuned | LCR | 82.52 | 82.39 |
| Reddit-M / qwen | latency_matched | LC | 82.58 | 82.33 |
| Movies / llama11b | matched | LR | 53.31 | 55.86 |
| Movies / llama11b | tuned | LR | 53.30 | 55.96 |
| Movies / llama11b | latency_matched | LR | 53.38 | 55.84 |
| Toys / llama11b | matched | LR | 80.31 | 79.80 |
| Toys / llama11b | tuned | LR | 80.07 | 80.06 |
| Toys / llama11b | latency_matched | R | 79.98 | 80.40 |
| Grocery / llama11b | matched | LR | 78.93 | 79.18 |
| Grocery / llama11b | tuned | LCR | 78.94 | 79.23 |
| Grocery / llama11b | latency_matched | R | 78.38 | 79.29 |
| Reddit-M / llama11b | matched | LCR | 83.32 | 82.79 |
| Reddit-M / llama11b | tuned | LCR | 83.31 | 82.72 |
| Reddit-M / llama11b | latency_matched | LCR | 83.31 | 82.72 |

## Eight-arm comparison

| Setting | Split | Protocol | Arm | Macro-F1 % | Acc. % | ΔF1 vs A (pp) | ΔAcc. vs A (pp) | Corrected | Harmed |
| --- | --- | --- | --- | ---: | ---: | --- | --- | ---: | ---: |
| Movies / roberta-clip | split-42 | matched | A | 48.23 | 55.18 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Movies / roberta-clip | split-42 | matched | L | 48.47 | 55.20 | +0.23 [-0.09, +0.56] | +0.02 [-0.23, +0.28] | 21.0 | 20.2 |
| Movies / roberta-clip | split-42 | matched | C | 48.36 | 55.17 | +0.13 [-0.09, +0.35] | -0.01 [-0.20, +0.19] | 12.4 | 12.6 |
| Movies / roberta-clip | split-42 | matched | R | 49.31 | 55.84 | +1.08 [+0.77, +1.39] | +0.66 [+0.62, +0.70] | 49.0 | 27.0 |
| Movies / roberta-clip | split-42 | matched | LC | 48.59 | 55.21 | +0.36 [+0.07, +0.65] | +0.04 [-0.24, +0.31] | 28.6 | 27.4 |
| Movies / roberta-clip | split-42 | matched | LR | 49.36 | 55.83 | +1.13 [+0.76, +1.50] | +0.65 [+0.54, +0.77] | 58.0 | 36.2 |
| Movies / roberta-clip | split-42 | matched | CR | 49.38 | 55.89 | +1.15 [+0.61, +1.69] | +0.71 [+0.49, +0.94] | 54.2 | 30.4 |
| Movies / roberta-clip | split-42 | matched | LCR | 49.43 | 55.74 | +1.20 [+0.87, +1.53] | +0.56 [+0.36, +0.76] | 62.2 | 43.6 |
| Movies / roberta-clip | split-42 | tuned | A | 48.23 | 55.18 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Movies / roberta-clip | split-42 | tuned | L | 48.30 | 55.28 | +0.07 [-0.17, +0.30] | +0.10 [-0.04, +0.25] | 23.2 | 19.8 |
| Movies / roberta-clip | split-42 | tuned | C | 48.41 | 55.35 | +0.18 [-0.03, +0.39] | +0.17 [+0.05, +0.28] | 23.0 | 17.4 |
| Movies / roberta-clip | split-42 | tuned | R | 49.94 | 56.31 | +1.71 [+1.31, +2.10] | +1.13 [+0.89, +1.37] | 88.2 | 50.6 |
| Movies / roberta-clip | split-42 | tuned | LC | 48.67 | 55.00 | +0.44 [+0.23, +0.65] | -0.18 [-0.58, +0.22] | 75.8 | 81.8 |
| Movies / roberta-clip | split-42 | tuned | LR | 49.94 | 56.31 | +1.71 [+1.31, +2.10] | +1.13 [+0.89, +1.37] | 88.2 | 50.6 |
| Movies / roberta-clip | split-42 | tuned | CR | 49.94 | 56.31 | +1.71 [+1.31, +2.10] | +1.13 [+0.89, +1.37] | 88.2 | 50.6 |
| Movies / roberta-clip | split-42 | tuned | LCR | 49.94 | 56.31 | +1.71 [+1.31, +2.10] | +1.13 [+0.89, +1.37] | 88.2 | 50.6 |
| Movies / roberta-clip | split-42 | latency_matched | A | 48.23 | 55.18 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Movies / roberta-clip | split-42 | latency_matched | L | 48.30 | 55.28 | +0.07 [-0.17, +0.30] | +0.10 [-0.04, +0.25] | 23.2 | 19.8 |
| Movies / roberta-clip | split-42 | latency_matched | C | 48.41 | 55.35 | +0.18 [-0.03, +0.39] | +0.17 [+0.05, +0.28] | 23.0 | 17.4 |
| Movies / roberta-clip | split-42 | latency_matched | R | 49.94 | 56.31 | +1.71 [+1.31, +2.10] | +1.13 [+0.89, +1.37] | 88.2 | 50.6 |
| Movies / roberta-clip | split-42 | latency_matched | LC | 48.67 | 55.00 | +0.44 [+0.23, +0.65] | -0.18 [-0.58, +0.22] | 75.8 | 81.8 |
| Movies / roberta-clip | split-42 | latency_matched | LR | 49.94 | 56.31 | +1.71 [+1.31, +2.10] | +1.13 [+0.89, +1.37] | 88.2 | 50.6 |
| Movies / roberta-clip | split-42 | latency_matched | CR | 49.94 | 56.31 | +1.71 [+1.31, +2.10] | +1.13 [+0.89, +1.37] | 88.2 | 50.6 |
| Movies / roberta-clip | split-42 | latency_matched | LCR | 49.94 | 56.31 | +1.71 [+1.31, +2.10] | +1.13 [+0.89, +1.37] | 88.2 | 50.6 |
| Movies / roberta-clip | split-991 | matched | A | 50.48 | 55.47 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Movies / roberta-clip | split-991 | matched | L | 50.47 | 55.42 | -0.00 [-0.31, +0.30] | -0.05 [-0.23, +0.13] | 8.8 | 10.4 |
| Movies / roberta-clip | split-991 | matched | C | 50.66 | 55.47 | +0.19 [-0.09, +0.46] | +0.01 [-0.18, +0.19] | 11.2 | 11.0 |
| Movies / roberta-clip | split-991 | matched | R | 51.18 | 55.87 | +0.70 [+0.21, +1.19] | +0.40 [+0.09, +0.71] | 39.8 | 26.4 |
| Movies / roberta-clip | split-991 | matched | LC | 50.64 | 55.41 | +0.17 [-0.10, +0.44] | -0.06 [-0.17, +0.05] | 16.2 | 18.2 |
| Movies / roberta-clip | split-991 | matched | LR | 51.20 | 55.76 | +0.73 [+0.23, +1.22] | +0.29 [+0.05, +0.54] | 41.0 | 31.2 |
| Movies / roberta-clip | split-991 | matched | CR | 51.34 | 55.76 | +0.86 [+0.32, +1.41] | +0.29 [-0.02, +0.61] | 41.4 | 31.6 |
| Movies / roberta-clip | split-991 | matched | LCR | 51.27 | 55.74 | +0.80 [-0.02, +1.61] | +0.28 [+0.01, +0.54] | 44.6 | 35.4 |
| Movies / roberta-clip | split-991 | tuned | A | 50.48 | 55.47 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Movies / roberta-clip | split-991 | tuned | L | 50.46 | 55.41 | -0.02 [-0.32, +0.27] | -0.05 [-0.33, +0.22] | 20.4 | 22.2 |
| Movies / roberta-clip | split-991 | tuned | C | 50.30 | 55.35 | -0.17 [-0.79, +0.44] | -0.11 [-0.39, +0.16] | 24.2 | 28.0 |
| Movies / roberta-clip | split-991 | tuned | R | 51.85 | 56.04 | +1.38 [+0.65, +2.10] | +0.57 [+0.17, +0.97] | 69.8 | 50.8 |
| Movies / roberta-clip | split-991 | tuned | LC | 50.54 | 55.18 | +0.06 [-0.53, +0.65] | -0.28 [-0.42, -0.15] | 46.0 | 55.4 |
| Movies / roberta-clip | split-991 | tuned | LR | 51.85 | 56.04 | +1.38 [+0.65, +2.10] | +0.57 [+0.17, +0.97] | 69.8 | 50.8 |
| Movies / roberta-clip | split-991 | tuned | CR | 51.85 | 56.04 | +1.38 [+0.65, +2.10] | +0.57 [+0.17, +0.97] | 69.8 | 50.8 |
| Movies / roberta-clip | split-991 | tuned | LCR | 51.85 | 56.04 | +1.38 [+0.65, +2.10] | +0.57 [+0.17, +0.97] | 69.8 | 50.8 |
| Movies / roberta-clip | split-991 | latency_matched | A | 50.48 | 55.47 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Movies / roberta-clip | split-991 | latency_matched | L | 50.46 | 55.41 | -0.02 [-0.32, +0.27] | -0.05 [-0.33, +0.22] | 20.4 | 22.2 |
| Movies / roberta-clip | split-991 | latency_matched | C | 50.30 | 55.35 | -0.17 [-0.79, +0.44] | -0.11 [-0.39, +0.16] | 24.2 | 28.0 |
| Movies / roberta-clip | split-991 | latency_matched | R | 51.85 | 56.04 | +1.38 [+0.65, +2.10] | +0.57 [+0.17, +0.97] | 69.8 | 50.8 |
| Movies / roberta-clip | split-991 | latency_matched | LC | 50.54 | 55.18 | +0.06 [-0.53, +0.65] | -0.28 [-0.42, -0.15] | 46.0 | 55.4 |
| Movies / roberta-clip | split-991 | latency_matched | LR | 51.85 | 56.04 | +1.38 [+0.65, +2.10] | +0.57 [+0.17, +0.97] | 69.8 | 50.8 |
| Movies / roberta-clip | split-991 | latency_matched | CR | 51.85 | 56.04 | +1.38 [+0.65, +2.10] | +0.57 [+0.17, +0.97] | 69.8 | 50.8 |
| Movies / roberta-clip | split-991 | latency_matched | LCR | 51.85 | 56.04 | +1.38 [+0.65, +2.10] | +0.57 [+0.17, +0.97] | 69.8 | 50.8 |
| Toys / roberta-clip | split-42 | matched | A | 74.17 | 77.14 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Toys / roberta-clip | split-42 | matched | L | 74.06 | 77.08 | -0.12 [-0.49, +0.26] | -0.06 [-0.38, +0.25] | 41.6 | 44.2 |
| Toys / roberta-clip | split-42 | matched | C | 74.35 | 77.16 | +0.17 [-0.08, +0.43] | +0.02 [-0.11, +0.16] | 14.8 | 13.8 |
| Toys / roberta-clip | split-42 | matched | R | 75.20 | 77.88 | +1.03 [+0.69, +1.36] | +0.74 [+0.53, +0.95] | 111.2 | 80.6 |
| Toys / roberta-clip | split-42 | matched | LC | 74.07 | 77.07 | -0.11 [-0.67, +0.45] | -0.07 [-0.51, +0.37] | 42.6 | 45.4 |
| Toys / roberta-clip | split-42 | matched | LR | 75.13 | 77.94 | +0.95 [+0.55, +1.36] | +0.80 [+0.42, +1.17] | 135.6 | 102.6 |
| Toys / roberta-clip | split-42 | matched | CR | 75.28 | 77.94 | +1.11 [+0.58, +1.64] | +0.80 [+0.47, +1.13] | 114.4 | 81.2 |
| Toys / roberta-clip | split-42 | matched | LCR | 75.11 | 77.89 | +0.94 [+0.63, +1.24] | +0.75 [+0.53, +0.97] | 139.2 | 108.0 |
| Toys / roberta-clip | split-42 | tuned | A | 74.17 | 77.14 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Toys / roberta-clip | split-42 | tuned | L | 74.36 | 77.20 | +0.19 [+0.04, +0.34] | +0.06 [-0.17, +0.30] | 29.8 | 27.2 |
| Toys / roberta-clip | split-42 | tuned | C | 74.28 | 77.14 | +0.10 [-0.23, +0.43] | +0.00 [-0.28, +0.28] | 15.0 | 15.0 |
| Toys / roberta-clip | split-42 | tuned | R | 75.20 | 78.05 | +1.02 [+0.67, +1.37] | +0.91 [+0.67, +1.15] | 125.2 | 87.6 |
| Toys / roberta-clip | split-42 | tuned | LC | 74.40 | 77.19 | +0.23 [-0.07, +0.52] | +0.05 [-0.29, +0.39] | 36.8 | 34.8 |
| Toys / roberta-clip | split-42 | tuned | LR | 75.26 | 78.03 | +1.09 [+0.89, +1.29] | +0.89 [+0.67, +1.12] | 127.0 | 90.0 |
| Toys / roberta-clip | split-42 | tuned | CR | 75.23 | 77.88 | +1.06 [+0.52, +1.59] | +0.74 [+0.44, +1.05] | 114.0 | 83.2 |
| Toys / roberta-clip | split-42 | tuned | LCR | 75.27 | 78.01 | +1.10 [+0.84, +1.36] | +0.87 [+0.65, +1.09] | 127.2 | 91.2 |
| Toys / roberta-clip | split-42 | latency_matched | A | 74.17 | 77.14 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Toys / roberta-clip | split-42 | latency_matched | L | 74.18 | 77.11 | +0.00 [-0.32, +0.32] | -0.03 [-0.25, +0.19] | 30.0 | 31.4 |
| Toys / roberta-clip | split-42 | latency_matched | C | 74.28 | 77.14 | +0.10 [-0.23, +0.43] | +0.00 [-0.28, +0.28] | 15.0 | 15.0 |
| Toys / roberta-clip | split-42 | latency_matched | R | 75.20 | 78.05 | +1.02 [+0.67, +1.37] | +0.91 [+0.67, +1.15] | 125.2 | 87.6 |
| Toys / roberta-clip | split-42 | latency_matched | LC | 74.15 | 77.14 | -0.03 [-0.41, +0.36] | +0.00 [-0.36, +0.37] | 43.0 | 42.8 |
| Toys / roberta-clip | split-42 | latency_matched | LR | 75.20 | 78.05 | +1.02 [+0.67, +1.37] | +0.91 [+0.67, +1.15] | 125.2 | 87.6 |
| Toys / roberta-clip | split-42 | latency_matched | CR | 75.20 | 78.05 | +1.02 [+0.67, +1.37] | +0.91 [+0.67, +1.15] | 125.2 | 87.6 |
| Toys / roberta-clip | split-42 | latency_matched | LCR | 75.20 | 78.05 | +1.02 [+0.67, +1.37] | +0.91 [+0.67, +1.15] | 125.2 | 87.6 |
| Toys / roberta-clip | split-991 | matched | A | 75.80 | 78.17 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Toys / roberta-clip | split-991 | matched | L | 75.94 | 78.44 | +0.14 [-0.35, +0.64] | +0.27 [-0.10, +0.64] | 47.6 | 36.4 |
| Toys / roberta-clip | split-991 | matched | C | 76.10 | 78.35 | +0.30 [-0.36, +0.96] | +0.18 [-0.27, +0.63] | 34.2 | 26.8 |
| Toys / roberta-clip | split-991 | matched | R | 77.51 | 79.89 | +1.71 [+1.54, +1.88] | +1.72 [+1.61, +1.82] | 121.4 | 50.4 |
| Toys / roberta-clip | split-991 | matched | LC | 76.26 | 78.64 | +0.46 [+0.02, +0.90] | +0.47 [+0.11, +0.83] | 62.4 | 43.0 |
| Toys / roberta-clip | split-991 | matched | LR | 77.61 | 80.00 | +1.82 [+1.35, +2.28] | +1.83 [+1.50, +2.17] | 149.8 | 74.0 |
| Toys / roberta-clip | split-991 | matched | CR | 77.62 | 79.96 | +1.82 [+1.38, +2.27] | +1.79 [+1.54, +2.03] | 133.2 | 59.2 |
| Toys / roberta-clip | split-991 | matched | LCR | 77.66 | 79.95 | +1.86 [+1.49, +2.23] | +1.77 [+1.42, +2.12] | 153.0 | 79.6 |
| Toys / roberta-clip | split-991 | tuned | A | 75.80 | 78.17 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Toys / roberta-clip | split-991 | tuned | L | 76.22 | 78.54 | +0.43 [+0.13, +0.73] | +0.36 [+0.17, +0.56] | 34.4 | 19.4 |
| Toys / roberta-clip | split-991 | tuned | C | 76.12 | 78.31 | +0.33 [-0.26, +0.91] | +0.14 [-0.23, +0.51] | 35.0 | 29.2 |
| Toys / roberta-clip | split-991 | tuned | R | 77.59 | 80.04 | +1.79 [+1.60, +1.98] | +1.87 [+1.76, +1.98] | 135.2 | 57.8 |
| Toys / roberta-clip | split-991 | tuned | LC | 76.49 | 78.68 | +0.70 [+0.17, +1.23] | +0.51 [+0.13, +0.88] | 56.6 | 35.6 |
| Toys / roberta-clip | split-991 | tuned | LR | 77.69 | 80.04 | +1.89 [+1.66, +2.12] | +1.87 [+1.64, +2.10] | 137.4 | 60.0 |
| Toys / roberta-clip | split-991 | tuned | CR | 77.46 | 79.86 | +1.66 [+1.46, +1.87] | +1.69 [+1.52, +1.87] | 124.4 | 54.4 |
| Toys / roberta-clip | split-991 | tuned | LCR | 77.64 | 79.98 | +1.85 [+1.63, +2.07] | +1.80 [+1.58, +2.02] | 143.4 | 68.8 |
| Toys / roberta-clip | split-991 | latency_matched | A | 75.80 | 78.17 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Toys / roberta-clip | split-991 | latency_matched | L | 76.03 | 78.38 | +0.23 [-0.07, +0.53] | +0.21 [-0.16, +0.57] | 31.4 | 22.8 |
| Toys / roberta-clip | split-991 | latency_matched | C | 76.12 | 78.31 | +0.33 [-0.26, +0.91] | +0.14 [-0.23, +0.51] | 35.0 | 29.2 |
| Toys / roberta-clip | split-991 | latency_matched | R | 77.59 | 80.04 | +1.79 [+1.60, +1.98] | +1.87 [+1.76, +1.98] | 135.2 | 57.8 |
| Toys / roberta-clip | split-991 | latency_matched | LC | 76.13 | 78.55 | +0.34 [-0.05, +0.72] | +0.38 [+0.01, +0.74] | 52.6 | 37.0 |
| Toys / roberta-clip | split-991 | latency_matched | LR | 77.59 | 80.04 | +1.79 [+1.60, +1.98] | +1.87 [+1.76, +1.98] | 135.2 | 57.8 |
| Toys / roberta-clip | split-991 | latency_matched | CR | 77.59 | 80.04 | +1.79 [+1.60, +1.98] | +1.87 [+1.76, +1.98] | 135.2 | 57.8 |
| Toys / roberta-clip | split-991 | latency_matched | LCR | 77.59 | 80.04 | +1.79 [+1.60, +1.98] | +1.87 [+1.76, +1.98] | 135.2 | 57.8 |
| Grocery / roberta-clip | split-42 | matched | A | 71.55 | 80.15 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Grocery / roberta-clip | split-42 | matched | L | 72.28 | 80.56 | +0.73 [-0.09, +1.56] | +0.40 [+0.03, +0.78] | 29.2 | 15.4 |
| Grocery / roberta-clip | split-42 | matched | C | 71.55 | 80.19 | -0.00 [-0.27, +0.27] | +0.04 [-0.07, +0.14] | 12.2 | 11.0 |
| Grocery / roberta-clip | split-42 | matched | R | 74.34 | 81.74 | +2.79 [+2.34, +3.25] | +1.59 [+1.30, +1.87] | 82.0 | 27.8 |
| Grocery / roberta-clip | split-42 | matched | LC | 72.26 | 80.52 | +0.71 [-0.06, +1.49] | +0.36 [-0.02, +0.75] | 33.4 | 21.0 |
| Grocery / roberta-clip | split-42 | matched | LR | 74.53 | 81.96 | +2.98 [+2.42, +3.54] | +1.81 [+1.60, +2.02] | 99.8 | 38.0 |
| Grocery / roberta-clip | split-42 | matched | CR | 74.29 | 81.72 | +2.74 [+2.14, +3.34] | +1.56 [+1.17, +1.95] | 85.8 | 32.4 |
| Grocery / roberta-clip | split-42 | matched | LCR | 74.46 | 81.89 | +2.91 [+2.36, +3.46] | +1.73 [+1.51, +1.96] | 102.8 | 43.6 |
| Grocery / roberta-clip | split-42 | tuned | A | 71.55 | 80.15 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Grocery / roberta-clip | split-42 | tuned | L | 71.44 | 79.91 | -0.11 [-0.65, +0.42] | -0.25 [-0.33, -0.16] | 47.4 | 55.8 |
| Grocery / roberta-clip | split-42 | tuned | C | 71.23 | 79.80 | -0.31 [-1.09, +0.47] | -0.35 [-1.00, +0.30] | 43.6 | 55.6 |
| Grocery / roberta-clip | split-42 | tuned | R | 73.62 | 81.08 | +2.07 [+1.58, +2.56] | +0.93 [+0.69, +1.17] | 125.4 | 93.6 |
| Grocery / roberta-clip | split-42 | tuned | LC | 71.28 | 79.83 | -0.27 [-0.97, +0.43] | -0.32 [-0.51, -0.13] | 49.8 | 60.8 |
| Grocery / roberta-clip | split-42 | tuned | LR | 74.17 | 81.74 | +2.63 [+2.00, +3.25] | +1.59 [+1.28, +1.91] | 144.4 | 90.0 |
| Grocery / roberta-clip | split-42 | tuned | CR | 73.97 | 81.47 | +2.43 [+2.06, +2.79] | +1.32 [+0.92, +1.71] | 93.6 | 48.6 |
| Grocery / roberta-clip | split-42 | tuned | LCR | 74.17 | 81.74 | +2.63 [+2.00, +3.25] | +1.59 [+1.28, +1.91] | 144.4 | 90.0 |
| Grocery / roberta-clip | split-42 | latency_matched | A | 71.55 | 80.15 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Grocery / roberta-clip | split-42 | latency_matched | L | 71.44 | 79.91 | -0.11 [-0.65, +0.42] | -0.25 [-0.33, -0.16] | 47.4 | 55.8 |
| Grocery / roberta-clip | split-42 | latency_matched | C | 71.23 | 79.80 | -0.31 [-1.09, +0.47] | -0.35 [-1.00, +0.30] | 43.6 | 55.6 |
| Grocery / roberta-clip | split-42 | latency_matched | R | 73.62 | 81.08 | +2.07 [+1.58, +2.56] | +0.93 [+0.69, +1.17] | 125.4 | 93.6 |
| Grocery / roberta-clip | split-42 | latency_matched | LC | 71.28 | 79.83 | -0.27 [-0.97, +0.43] | -0.32 [-0.51, -0.13] | 49.8 | 60.8 |
| Grocery / roberta-clip | split-42 | latency_matched | LR | 73.62 | 81.08 | +2.07 [+1.58, +2.56] | +0.93 [+0.69, +1.17] | 125.4 | 93.6 |
| Grocery / roberta-clip | split-42 | latency_matched | CR | 73.62 | 81.08 | +2.07 [+1.58, +2.56] | +0.93 [+0.69, +1.17] | 125.4 | 93.6 |
| Grocery / roberta-clip | split-42 | latency_matched | LCR | 73.62 | 81.08 | +2.07 [+1.58, +2.56] | +0.93 [+0.69, +1.17] | 125.4 | 93.6 |
| Grocery / roberta-clip | split-991 | matched | A | 72.46 | 79.87 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Grocery / roberta-clip | split-991 | matched | L | 72.84 | 80.06 | +0.38 [+0.02, +0.73] | +0.20 [-0.08, +0.48] | 24.0 | 17.2 |
| Grocery / roberta-clip | split-991 | matched | C | 72.42 | 79.79 | -0.05 [-0.51, +0.42] | -0.08 [-0.35, +0.20] | 11.2 | 13.8 |
| Grocery / roberta-clip | split-991 | matched | R | 73.77 | 81.28 | +1.30 [+0.96, +1.64] | +1.42 [+1.31, +1.52] | 76.6 | 28.2 |
| Grocery / roberta-clip | split-991 | matched | LC | 72.99 | 80.12 | +0.52 [-0.08, +1.13] | +0.26 [-0.06, +0.58] | 30.2 | 21.4 |
| Grocery / roberta-clip | split-991 | matched | LR | 74.15 | 81.52 | +1.68 [+0.96, +2.41] | +1.66 [+1.27, +2.05] | 92.8 | 36.2 |
| Grocery / roberta-clip | split-991 | matched | CR | 73.97 | 81.42 | +1.50 [+1.09, +1.92] | +1.55 [+1.45, +1.65] | 83.4 | 30.4 |
| Grocery / roberta-clip | split-991 | matched | LCR | 74.24 | 81.67 | +1.78 [+0.96, +2.60] | +1.81 [+1.40, +2.22] | 98.6 | 36.8 |
| Grocery / roberta-clip | split-991 | tuned | A | 72.46 | 79.87 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Grocery / roberta-clip | split-991 | tuned | L | 72.28 | 79.60 | -0.18 [-0.61, +0.25] | -0.26 [-0.46, -0.07] | 17.0 | 26.0 |
| Grocery / roberta-clip | split-991 | tuned | C | 72.20 | 79.21 | -0.26 [-1.56, +1.04] | -0.66 [-1.65, +0.34] | 44.8 | 67.2 |
| Grocery / roberta-clip | split-991 | tuned | R | 73.27 | 81.08 | +0.81 [+0.53, +1.09] | +1.22 [+1.09, +1.35] | 124.0 | 82.4 |
| Grocery / roberta-clip | split-991 | tuned | LC | 72.53 | 79.63 | +0.06 [-0.36, +0.49] | -0.24 [-0.42, -0.06] | 21.0 | 29.2 |
| Grocery / roberta-clip | split-991 | tuned | LR | 74.04 | 81.76 | +1.57 [+1.00, +2.14] | +1.90 [+1.75, +2.05] | 138.0 | 73.2 |
| Grocery / roberta-clip | split-991 | tuned | CR | 73.94 | 81.56 | +1.47 [+1.39, +1.55] | +1.70 [+1.44, +1.95] | 94.8 | 36.8 |
| Grocery / roberta-clip | split-991 | tuned | LCR | 74.04 | 81.76 | +1.57 [+1.00, +2.14] | +1.90 [+1.75, +2.05] | 138.0 | 73.2 |
| Grocery / roberta-clip | split-991 | latency_matched | A | 72.46 | 79.87 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Grocery / roberta-clip | split-991 | latency_matched | L | 72.28 | 79.60 | -0.18 [-0.61, +0.25] | -0.26 [-0.46, -0.07] | 17.0 | 26.0 |
| Grocery / roberta-clip | split-991 | latency_matched | C | 72.20 | 79.21 | -0.26 [-1.56, +1.04] | -0.66 [-1.65, +0.34] | 44.8 | 67.2 |
| Grocery / roberta-clip | split-991 | latency_matched | R | 73.27 | 81.08 | +0.81 [+0.53, +1.09] | +1.22 [+1.09, +1.35] | 124.0 | 82.4 |
| Grocery / roberta-clip | split-991 | latency_matched | LC | 72.53 | 79.63 | +0.06 [-0.36, +0.49] | -0.24 [-0.42, -0.06] | 21.0 | 29.2 |
| Grocery / roberta-clip | split-991 | latency_matched | LR | 73.27 | 81.08 | +0.81 [+0.53, +1.09] | +1.22 [+1.09, +1.35] | 124.0 | 82.4 |
| Grocery / roberta-clip | split-991 | latency_matched | CR | 73.27 | 81.08 | +0.81 [+0.53, +1.09] | +1.22 [+1.09, +1.35] | 124.0 | 82.4 |
| Grocery / roberta-clip | split-991 | latency_matched | LCR | 73.27 | 81.08 | +0.81 [+0.53, +1.09] | +1.22 [+1.09, +1.35] | 124.0 | 82.4 |
| Reddit-M / roberta-clip | split-42 | matched | A | 82.15 | 85.39 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Reddit-M / roberta-clip | split-42 | matched | L | 82.36 | 85.52 | +0.20 [+0.15, +0.26] | +0.14 [+0.08, +0.20] | 89.4 | 62.2 |
| Reddit-M / roberta-clip | split-42 | matched | C | 82.13 | 85.37 | -0.02 [-0.08, +0.04] | -0.02 [-0.09, +0.05] | 45.2 | 49.6 |
| Reddit-M / roberta-clip | split-42 | matched | R | 82.27 | 85.62 | +0.12 [+0.06, +0.18] | +0.24 [+0.18, +0.29] | 331.6 | 284.6 |
| Reddit-M / roberta-clip | split-42 | matched | LC | 82.36 | 85.52 | +0.21 [+0.10, +0.31] | +0.14 [+0.07, +0.20] | 119.0 | 92.0 |
| Reddit-M / roberta-clip | split-42 | matched | LR | 82.50 | 85.74 | +0.35 [+0.25, +0.44] | +0.35 [+0.30, +0.40] | 376.6 | 306.6 |
| Reddit-M / roberta-clip | split-42 | matched | CR | 82.32 | 85.63 | +0.16 [+0.06, +0.27] | +0.24 [+0.17, +0.32] | 337.4 | 289.0 |
| Reddit-M / roberta-clip | split-42 | matched | LCR | 82.52 | 85.75 | +0.37 [+0.29, +0.45] | +0.37 [+0.31, +0.42] | 383.0 | 309.8 |
| Reddit-M / roberta-clip | split-42 | tuned | A | 82.15 | 85.39 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Reddit-M / roberta-clip | split-42 | tuned | L | 82.18 | 85.44 | +0.03 [-0.02, +0.08] | +0.06 [+0.01, +0.10] | 168.4 | 157.4 |
| Reddit-M / roberta-clip | split-42 | tuned | C | 82.09 | 85.28 | -0.06 [-0.23, +0.10] | -0.10 [-0.25, +0.04] | 133.4 | 153.8 |
| Reddit-M / roberta-clip | split-42 | tuned | R | 82.24 | 85.61 | +0.09 [+0.04, +0.13] | +0.22 [+0.17, +0.28] | 295.2 | 250.4 |
| Reddit-M / roberta-clip | split-42 | tuned | LC | 82.29 | 85.42 | +0.14 [-0.02, +0.30] | +0.04 [-0.09, +0.16] | 184.2 | 177.0 |
| Reddit-M / roberta-clip | split-42 | tuned | LR | 82.42 | 85.71 | +0.27 [+0.20, +0.35] | +0.32 [+0.26, +0.39] | 245.6 | 181.2 |
| Reddit-M / roberta-clip | split-42 | tuned | CR | 82.13 | 85.30 | -0.02 [-0.18, +0.15] | -0.08 [-0.22, +0.06] | 135.8 | 152.2 |
| Reddit-M / roberta-clip | split-42 | tuned | LCR | 82.59 | 85.74 | +0.43 [+0.29, +0.58] | +0.35 [+0.28, +0.42] | 250.0 | 180.0 |
| Reddit-M / roberta-clip | split-42 | latency_matched | A | 82.15 | 85.39 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Reddit-M / roberta-clip | split-42 | latency_matched | L | 82.18 | 85.44 | +0.03 [-0.02, +0.08] | +0.06 [+0.01, +0.10] | 168.4 | 157.4 |
| Reddit-M / roberta-clip | split-42 | latency_matched | C | 82.09 | 85.28 | -0.06 [-0.23, +0.10] | -0.10 [-0.25, +0.04] | 133.4 | 153.8 |
| Reddit-M / roberta-clip | split-42 | latency_matched | R | 82.24 | 85.61 | +0.09 [+0.04, +0.13] | +0.22 [+0.17, +0.28] | 295.2 | 250.4 |
| Reddit-M / roberta-clip | split-42 | latency_matched | LC | 82.29 | 85.42 | +0.14 [-0.02, +0.30] | +0.04 [-0.09, +0.16] | 184.2 | 177.0 |
| Reddit-M / roberta-clip | split-42 | latency_matched | LR | 82.24 | 85.61 | +0.09 [+0.04, +0.13] | +0.22 [+0.17, +0.28] | 295.2 | 250.4 |
| Reddit-M / roberta-clip | split-42 | latency_matched | CR | 82.09 | 85.28 | -0.06 [-0.23, +0.10] | -0.10 [-0.25, +0.04] | 133.4 | 153.8 |
| Reddit-M / roberta-clip | split-42 | latency_matched | LCR | 82.29 | 85.42 | +0.14 [-0.02, +0.30] | +0.04 [-0.09, +0.16] | 184.2 | 177.0 |
| Reddit-M / roberta-clip | split-991 | matched | A | 81.78 | 84.74 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Reddit-M / roberta-clip | split-991 | matched | L | 81.95 | 84.86 | +0.17 [+0.13, +0.22] | +0.12 [+0.10, +0.14] | 59.2 | 35.0 |
| Reddit-M / roberta-clip | split-991 | matched | C | 81.91 | 84.85 | +0.13 [-0.02, +0.28] | +0.11 [-0.01, +0.23] | 97.0 | 75.8 |
| Reddit-M / roberta-clip | split-991 | matched | R | 81.56 | 84.66 | -0.22 [-0.32, -0.11] | -0.08 [-0.14, -0.01] | 325.8 | 340.8 |
| Reddit-M / roberta-clip | split-991 | matched | LC | 82.07 | 84.94 | +0.29 [+0.20, +0.38] | +0.20 [+0.12, +0.28] | 134.0 | 94.6 |
| Reddit-M / roberta-clip | split-991 | matched | LR | 81.78 | 84.81 | -0.00 [-0.05, +0.04] | +0.07 [+0.00, +0.13] | 357.8 | 344.2 |
| Reddit-M / roberta-clip | split-991 | matched | CR | 81.70 | 84.75 | -0.08 [-0.37, +0.22] | +0.01 [-0.21, +0.23] | 353.6 | 352.2 |
| Reddit-M / roberta-clip | split-991 | matched | LCR | 81.93 | 84.90 | +0.15 [-0.13, +0.42] | +0.16 [-0.05, +0.37] | 385.2 | 353.4 |
| Reddit-M / roberta-clip | split-991 | tuned | A | 81.78 | 84.74 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Reddit-M / roberta-clip | split-991 | tuned | L | 81.77 | 84.79 | -0.01 [-0.07, +0.06] | +0.05 [-0.01, +0.11] | 163.6 | 154.2 |
| Reddit-M / roberta-clip | split-991 | tuned | C | 81.85 | 84.73 | +0.07 [-0.11, +0.26] | -0.01 [-0.12, +0.11] | 245.8 | 247.2 |
| Reddit-M / roberta-clip | split-991 | tuned | R | 81.59 | 84.70 | -0.19 [-0.36, -0.02] | -0.04 [-0.16, +0.09] | 283.8 | 291.2 |
| Reddit-M / roberta-clip | split-991 | tuned | LC | 81.98 | 84.82 | +0.20 [+0.06, +0.34] | +0.08 [-0.03, +0.19] | 264.8 | 248.4 |
| Reddit-M / roberta-clip | split-991 | tuned | LR | 81.90 | 84.93 | +0.12 [+0.01, +0.23] | +0.19 [+0.14, +0.25] | 231.8 | 193.0 |
| Reddit-M / roberta-clip | split-991 | tuned | CR | 81.86 | 84.74 | +0.08 [-0.11, +0.27] | +0.00 [-0.13, +0.13] | 248.4 | 248.2 |
| Reddit-M / roberta-clip | split-991 | tuned | LCR | 82.19 | 85.08 | +0.41 [+0.23, +0.59] | +0.34 [+0.20, +0.49] | 293.4 | 225.4 |
| Reddit-M / roberta-clip | split-991 | latency_matched | A | 81.78 | 84.74 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Reddit-M / roberta-clip | split-991 | latency_matched | L | 81.77 | 84.79 | -0.01 [-0.07, +0.06] | +0.05 [-0.01, +0.11] | 163.6 | 154.2 |
| Reddit-M / roberta-clip | split-991 | latency_matched | C | 81.85 | 84.73 | +0.07 [-0.11, +0.26] | -0.01 [-0.12, +0.11] | 245.8 | 247.2 |
| Reddit-M / roberta-clip | split-991 | latency_matched | R | 81.59 | 84.70 | -0.19 [-0.36, -0.02] | -0.04 [-0.16, +0.09] | 283.8 | 291.2 |
| Reddit-M / roberta-clip | split-991 | latency_matched | LC | 81.98 | 84.82 | +0.20 [+0.06, +0.34] | +0.08 [-0.03, +0.19] | 264.8 | 248.4 |
| Reddit-M / roberta-clip | split-991 | latency_matched | LR | 81.59 | 84.70 | -0.19 [-0.36, -0.02] | -0.04 [-0.16, +0.09] | 283.8 | 291.2 |
| Reddit-M / roberta-clip | split-991 | latency_matched | CR | 81.85 | 84.73 | +0.07 [-0.11, +0.26] | -0.01 [-0.12, +0.11] | 245.8 | 247.2 |
| Reddit-M / roberta-clip | split-991 | latency_matched | LCR | 81.98 | 84.82 | +0.20 [+0.06, +0.34] | +0.08 [-0.03, +0.19] | 264.8 | 248.4 |
| Movies / qwen | split-42 | matched | A | 50.17 | 57.47 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Movies / qwen | split-42 | matched | L | 50.40 | 57.63 | +0.23 [-0.04, +0.51] | +0.16 [+0.02, +0.29] | 33.4 | 28.2 |
| Movies / qwen | split-42 | matched | C | 50.11 | 57.46 | -0.05 [-0.48, +0.37] | -0.01 [-0.24, +0.22] | 8.2 | 8.6 |
| Movies / qwen | split-42 | matched | R | 51.01 | 58.19 | +0.84 [+0.17, +1.51] | +0.73 [+0.44, +1.01] | 134.6 | 110.4 |
| Movies / qwen | split-42 | matched | LC | 50.31 | 57.58 | +0.14 [-0.17, +0.46] | +0.11 [+0.03, +0.19] | 37.2 | 33.6 |
| Movies / qwen | split-42 | matched | LR | 50.99 | 58.56 | +0.82 [+0.17, +1.47] | +1.09 [+0.61, +1.57] | 153.0 | 116.6 |
| Movies / qwen | split-42 | matched | CR | 50.91 | 58.19 | +0.75 [+0.25, +1.25] | +0.72 [+0.46, +0.98] | 138.4 | 114.4 |
| Movies / qwen | split-42 | matched | LCR | 50.77 | 58.49 | +0.61 [+0.02, +1.20] | +1.03 [+0.79, +1.26] | 155.4 | 121.2 |
| Movies / qwen | split-42 | tuned | A | 50.17 | 57.47 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Movies / qwen | split-42 | tuned | L | 50.53 | 57.80 | +0.37 [+0.09, +0.64] | +0.33 [+0.12, +0.54] | 75.4 | 64.4 |
| Movies / qwen | split-42 | tuned | C | 50.65 | 57.37 | +0.48 [-0.09, +1.05] | -0.10 [-0.38, +0.17] | 49.2 | 52.6 |
| Movies / qwen | split-42 | tuned | R | 51.01 | 58.19 | +0.84 [+0.17, +1.51] | +0.73 [+0.44, +1.01] | 134.6 | 110.4 |
| Movies / qwen | split-42 | tuned | LC | 49.94 | 57.31 | -0.22 [-0.88, +0.43] | -0.16 [-0.45, +0.13] | 33.6 | 38.8 |
| Movies / qwen | split-42 | tuned | LR | 51.03 | 58.60 | +0.86 [+0.21, +1.51] | +1.13 [+0.69, +1.57] | 156.0 | 118.2 |
| Movies / qwen | split-42 | tuned | CR | 50.81 | 58.28 | +0.64 [-0.06, +1.35] | +0.82 [+0.33, +1.30] | 142.8 | 115.6 |
| Movies / qwen | split-42 | tuned | LCR | 50.89 | 58.47 | +0.73 [-0.02, +1.47] | +1.00 [+0.62, +1.38] | 182.2 | 148.8 |
| Movies / qwen | split-42 | latency_matched | A | 50.17 | 57.47 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Movies / qwen | split-42 | latency_matched | L | 50.53 | 57.80 | +0.37 [+0.09, +0.64] | +0.33 [+0.12, +0.54] | 75.4 | 64.4 |
| Movies / qwen | split-42 | latency_matched | C | 50.65 | 57.37 | +0.48 [-0.09, +1.05] | -0.10 [-0.38, +0.17] | 49.2 | 52.6 |
| Movies / qwen | split-42 | latency_matched | R | 51.01 | 58.19 | +0.84 [+0.17, +1.51] | +0.73 [+0.44, +1.01] | 134.6 | 110.4 |
| Movies / qwen | split-42 | latency_matched | LC | 50.53 | 57.80 | +0.37 [+0.09, +0.64] | +0.33 [+0.12, +0.54] | 75.4 | 64.4 |
| Movies / qwen | split-42 | latency_matched | LR | 51.01 | 58.19 | +0.84 [+0.17, +1.51] | +0.73 [+0.44, +1.01] | 134.6 | 110.4 |
| Movies / qwen | split-42 | latency_matched | CR | 51.01 | 58.19 | +0.84 [+0.17, +1.51] | +0.73 [+0.44, +1.01] | 134.6 | 110.4 |
| Movies / qwen | split-42 | latency_matched | LCR | 51.01 | 58.19 | +0.84 [+0.17, +1.51] | +0.73 [+0.44, +1.01] | 134.6 | 110.4 |
| Movies / qwen | split-991 | matched | A | 52.16 | 58.05 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Movies / qwen | split-991 | matched | L | 52.42 | 58.46 | +0.26 [-0.07, +0.59] | +0.41 [+0.28, +0.54] | 36.4 | 22.8 |
| Movies / qwen | split-991 | matched | C | 52.08 | 58.10 | -0.08 [-0.33, +0.17] | +0.05 [-0.12, +0.21] | 10.8 | 9.2 |
| Movies / qwen | split-991 | matched | R | 54.00 | 59.23 | +1.84 [+1.43, +2.24] | +1.18 [+0.76, +1.60] | 137.8 | 98.4 |
| Movies / qwen | split-991 | matched | LC | 51.99 | 58.33 | -0.16 [-0.35, +0.03] | +0.28 [+0.10, +0.47] | 38.8 | 29.4 |
| Movies / qwen | split-991 | matched | LR | 54.10 | 59.57 | +1.94 [+1.15, +2.73] | +1.52 [+0.95, +2.08] | 157.0 | 106.4 |
| Movies / qwen | split-991 | matched | CR | 53.98 | 59.23 | +1.83 [+1.29, +2.37] | +1.18 [+0.72, +1.63] | 138.4 | 99.2 |
| Movies / qwen | split-991 | matched | LCR | 53.76 | 59.39 | +1.60 [+0.88, +2.33] | +1.34 [+0.93, +1.76] | 157.6 | 112.8 |
| Movies / qwen | split-991 | tuned | A | 52.16 | 58.05 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Movies / qwen | split-991 | tuned | L | 52.19 | 58.43 | +0.03 [-0.85, +0.92] | +0.38 [+0.09, +0.68] | 71.6 | 58.8 |
| Movies / qwen | split-991 | tuned | C | 53.01 | 58.00 | +0.85 [+0.47, +1.23] | -0.05 [-0.28, +0.18] | 51.0 | 52.6 |
| Movies / qwen | split-991 | tuned | R | 54.00 | 59.23 | +1.84 [+1.43, +2.24] | +1.18 [+0.76, +1.60] | 137.8 | 98.4 |
| Movies / qwen | split-991 | tuned | LC | 52.99 | 58.20 | +0.84 [+0.40, +1.27] | +0.15 [-0.07, +0.37] | 48.2 | 43.2 |
| Movies / qwen | split-991 | tuned | LR | 53.98 | 59.54 | +1.82 [+1.32, +2.32] | +1.49 [+1.04, +1.94] | 159.6 | 110.0 |
| Movies / qwen | split-991 | tuned | CR | 53.60 | 59.12 | +1.45 [+1.11, +1.78] | +1.07 [+0.70, +1.44] | 140.8 | 105.2 |
| Movies / qwen | split-991 | tuned | LCR | 54.14 | 59.57 | +1.99 [+0.96, +3.01] | +1.52 [+0.96, +2.09] | 175.8 | 125.0 |
| Movies / qwen | split-991 | latency_matched | A | 52.16 | 58.05 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Movies / qwen | split-991 | latency_matched | L | 52.19 | 58.43 | +0.03 [-0.85, +0.92] | +0.38 [+0.09, +0.68] | 71.6 | 58.8 |
| Movies / qwen | split-991 | latency_matched | C | 53.01 | 58.00 | +0.85 [+0.47, +1.23] | -0.05 [-0.28, +0.18] | 51.0 | 52.6 |
| Movies / qwen | split-991 | latency_matched | R | 54.00 | 59.23 | +1.84 [+1.43, +2.24] | +1.18 [+0.76, +1.60] | 137.8 | 98.4 |
| Movies / qwen | split-991 | latency_matched | LC | 52.19 | 58.43 | +0.03 [-0.85, +0.92] | +0.38 [+0.09, +0.68] | 71.6 | 58.8 |
| Movies / qwen | split-991 | latency_matched | LR | 54.00 | 59.23 | +1.84 [+1.43, +2.24] | +1.18 [+0.76, +1.60] | 137.8 | 98.4 |
| Movies / qwen | split-991 | latency_matched | CR | 54.00 | 59.23 | +1.84 [+1.43, +2.24] | +1.18 [+0.76, +1.60] | 137.8 | 98.4 |
| Movies / qwen | split-991 | latency_matched | LCR | 54.00 | 59.23 | +1.84 [+1.43, +2.24] | +1.18 [+0.76, +1.60] | 137.8 | 98.4 |
| Toys / qwen | split-42 | matched | A | 78.90 | 81.26 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Toys / qwen | split-42 | matched | L | 78.99 | 81.33 | +0.10 [-0.18, +0.37] | +0.08 [-0.15, +0.31] | 23.6 | 20.4 |
| Toys / qwen | split-42 | matched | C | 78.97 | 81.21 | +0.07 [-0.13, +0.28] | -0.04 [-0.10, +0.01] | 17.4 | 19.2 |
| Toys / qwen | split-42 | matched | R | 80.10 | 82.19 | +1.21 [+1.10, +1.31] | +0.94 [+0.81, +1.07] | 96.8 | 58.0 |
| Toys / qwen | split-42 | matched | LC | 79.06 | 81.31 | +0.16 [+0.04, +0.28] | +0.06 [-0.03, +0.14] | 30.8 | 28.4 |
| Toys / qwen | split-42 | matched | LR | 79.90 | 82.05 | +1.01 [+0.68, +1.34] | +0.79 [+0.57, +1.01] | 103.0 | 70.2 |
| Toys / qwen | split-42 | matched | CR | 80.06 | 82.12 | +1.17 [+1.01, +1.32] | +0.86 [+0.73, +1.00] | 98.2 | 62.4 |
| Toys / qwen | split-42 | matched | LCR | 79.94 | 82.06 | +1.04 [+0.68, +1.40] | +0.80 [+0.58, +1.02] | 104.2 | 71.0 |
| Toys / qwen | split-42 | tuned | A | 78.90 | 81.26 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Toys / qwen | split-42 | tuned | L | 78.99 | 81.18 | +0.10 [-0.39, +0.58] | -0.07 [-0.44, +0.29] | 50.6 | 53.6 |
| Toys / qwen | split-42 | tuned | C | 78.97 | 81.21 | +0.07 [-0.13, +0.28] | -0.04 [-0.10, +0.01] | 17.4 | 19.2 |
| Toys / qwen | split-42 | tuned | R | 80.10 | 82.19 | +1.21 [+1.10, +1.31] | +0.94 [+0.81, +1.07] | 96.8 | 58.0 |
| Toys / qwen | split-42 | tuned | LC | 79.00 | 81.20 | +0.11 [-0.49, +0.70] | -0.06 [-0.51, +0.39] | 51.6 | 54.0 |
| Toys / qwen | split-42 | tuned | LR | 79.77 | 81.92 | +0.88 [+0.41, +1.34] | +0.67 [+0.33, +1.00] | 84.6 | 57.0 |
| Toys / qwen | split-42 | tuned | CR | 79.84 | 82.00 | +0.94 [+0.58, +1.31] | +0.74 [+0.47, +1.01] | 79.0 | 48.4 |
| Toys / qwen | split-42 | tuned | LCR | 80.08 | 82.16 | +1.18 [+0.80, +1.56] | +0.90 [+0.63, +1.18] | 102.4 | 65.0 |
| Toys / qwen | split-42 | latency_matched | A | 78.90 | 81.26 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Toys / qwen | split-42 | latency_matched | L | 78.99 | 81.18 | +0.10 [-0.39, +0.58] | -0.07 [-0.44, +0.29] | 50.6 | 53.6 |
| Toys / qwen | split-42 | latency_matched | C | 78.97 | 81.21 | +0.07 [-0.13, +0.28] | -0.04 [-0.10, +0.01] | 17.4 | 19.2 |
| Toys / qwen | split-42 | latency_matched | R | 80.10 | 82.19 | +1.21 [+1.10, +1.31] | +0.94 [+0.81, +1.07] | 96.8 | 58.0 |
| Toys / qwen | split-42 | latency_matched | LC | 79.11 | 81.07 | +0.21 [-0.08, +0.50] | -0.19 [-0.37, -0.01] | 82.2 | 90.0 |
| Toys / qwen | split-42 | latency_matched | LR | 80.10 | 82.19 | +1.21 [+1.10, +1.31] | +0.94 [+0.81, +1.07] | 96.8 | 58.0 |
| Toys / qwen | split-42 | latency_matched | CR | 80.10 | 82.19 | +1.21 [+1.10, +1.31] | +0.94 [+0.81, +1.07] | 96.8 | 58.0 |
| Toys / qwen | split-42 | latency_matched | LCR | 80.10 | 82.19 | +1.21 [+1.10, +1.31] | +0.94 [+0.81, +1.07] | 96.8 | 58.0 |
| Toys / qwen | split-991 | matched | A | 78.92 | 81.25 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Toys / qwen | split-991 | matched | L | 79.17 | 81.44 | +0.26 [-0.23, +0.74] | +0.18 [-0.22, +0.59] | 22.8 | 15.2 |
| Toys / qwen | split-991 | matched | C | 79.10 | 81.33 | +0.18 [-0.12, +0.48] | +0.08 [-0.15, +0.30] | 18.8 | 15.6 |
| Toys / qwen | split-991 | matched | R | 80.39 | 82.48 | +1.47 [+1.12, +1.81] | +1.23 [+1.01, +1.45] | 98.8 | 48.0 |
| Toys / qwen | split-991 | matched | LC | 79.20 | 81.40 | +0.28 [-0.08, +0.64] | +0.14 [-0.09, +0.38] | 25.6 | 19.6 |
| Toys / qwen | split-991 | matched | LR | 80.41 | 82.48 | +1.49 [+1.08, +1.91] | +1.23 [+0.97, +1.48] | 109.0 | 58.2 |
| Toys / qwen | split-991 | matched | CR | 80.49 | 82.46 | +1.57 [+1.13, +2.02] | +1.21 [+0.90, +1.52] | 102.0 | 52.0 |
| Toys / qwen | split-991 | matched | LCR | 80.42 | 82.44 | +1.50 [+1.08, +1.93] | +1.19 [+0.90, +1.48] | 110.6 | 61.4 |
| Toys / qwen | split-991 | tuned | A | 78.92 | 81.25 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Toys / qwen | split-991 | tuned | L | 78.93 | 81.10 | +0.02 [-0.19, +0.22] | -0.15 [-0.31, +0.00] | 50.2 | 56.6 |
| Toys / qwen | split-991 | tuned | C | 79.10 | 81.33 | +0.18 [-0.12, +0.48] | +0.08 [-0.15, +0.30] | 18.8 | 15.6 |
| Toys / qwen | split-991 | tuned | R | 80.39 | 82.48 | +1.47 [+1.12, +1.81] | +1.23 [+1.01, +1.45] | 98.8 | 48.0 |
| Toys / qwen | split-991 | tuned | LC | 78.88 | 81.06 | -0.04 [-0.23, +0.15] | -0.19 [-0.38, +0.00] | 49.2 | 57.0 |
| Toys / qwen | split-991 | tuned | LR | 80.17 | 82.29 | +1.25 [+0.95, +1.56] | +1.04 [+0.84, +1.24] | 87.0 | 44.0 |
| Toys / qwen | split-991 | tuned | CR | 80.00 | 82.14 | +1.09 [+0.64, +1.53] | +0.89 [+0.64, +1.14] | 75.6 | 38.8 |
| Toys / qwen | split-991 | tuned | LCR | 80.52 | 82.50 | +1.61 [+1.27, +1.94] | +1.25 [+1.05, +1.45] | 107.4 | 55.6 |
| Toys / qwen | split-991 | latency_matched | A | 78.92 | 81.25 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Toys / qwen | split-991 | latency_matched | L | 78.93 | 81.10 | +0.02 [-0.19, +0.22] | -0.15 [-0.31, +0.00] | 50.2 | 56.6 |
| Toys / qwen | split-991 | latency_matched | C | 79.10 | 81.33 | +0.18 [-0.12, +0.48] | +0.08 [-0.15, +0.30] | 18.8 | 15.6 |
| Toys / qwen | split-991 | latency_matched | R | 80.39 | 82.48 | +1.47 [+1.12, +1.81] | +1.23 [+1.01, +1.45] | 98.8 | 48.0 |
| Toys / qwen | split-991 | latency_matched | LC | 79.16 | 81.45 | +0.25 [-0.11, +0.60] | +0.20 [-0.05, +0.46] | 83.6 | 75.2 |
| Toys / qwen | split-991 | latency_matched | LR | 80.39 | 82.48 | +1.47 [+1.12, +1.81] | +1.23 [+1.01, +1.45] | 98.8 | 48.0 |
| Toys / qwen | split-991 | latency_matched | CR | 80.39 | 82.48 | +1.47 [+1.12, +1.81] | +1.23 [+1.01, +1.45] | 98.8 | 48.0 |
| Toys / qwen | split-991 | latency_matched | LCR | 80.39 | 82.48 | +1.47 [+1.12, +1.81] | +1.23 [+1.01, +1.45] | 98.8 | 48.0 |
| Grocery / qwen | split-42 | matched | A | 75.94 | 84.05 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Grocery / qwen | split-42 | matched | L | 76.64 | 84.39 | +0.70 [+0.16, +1.24] | +0.35 [+0.18, +0.51] | 24.2 | 12.4 |
| Grocery / qwen | split-42 | matched | C | 75.87 | 84.07 | -0.07 [-0.46, +0.32] | +0.02 [-0.07, +0.12] | 4.6 | 3.8 |
| Grocery / qwen | split-42 | matched | R | 76.32 | 84.08 | +0.38 [+0.06, +0.70] | +0.04 [-0.00, +0.07] | 9.2 | 8.0 |
| Grocery / qwen | split-42 | matched | LC | 76.74 | 84.44 | +0.79 [+0.17, +1.42] | +0.40 [+0.19, +0.60] | 27.0 | 13.4 |
| Grocery / qwen | split-42 | matched | LR | 76.71 | 84.30 | +0.77 [+0.43, +1.10] | +0.26 [+0.11, +0.40] | 27.4 | 18.6 |
| Grocery / qwen | split-42 | matched | CR | 76.27 | 84.04 | +0.33 [-0.11, +0.76] | -0.01 [-0.02, +0.01] | 10.2 | 10.4 |
| Grocery / qwen | split-42 | matched | LCR | 76.66 | 84.33 | +0.71 [+0.31, +1.11] | +0.29 [+0.16, +0.41] | 28.0 | 18.2 |
| Grocery / qwen | split-42 | tuned | A | 75.94 | 84.05 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Grocery / qwen | split-42 | tuned | L | 77.69 | 84.82 | +1.75 [+1.29, +2.21] | +0.78 [+0.53, +1.03] | 75.2 | 48.6 |
| Grocery / qwen | split-42 | tuned | C | 76.15 | 84.14 | +0.21 [-0.24, +0.66] | +0.09 [-0.04, +0.23] | 12.8 | 9.6 |
| Grocery / qwen | split-42 | tuned | R | 77.82 | 85.05 | +1.87 [+1.29, +2.46] | +1.00 [+0.71, +1.30] | 53.6 | 19.4 |
| Grocery / qwen | split-42 | tuned | LC | 77.76 | 84.84 | +1.82 [+1.34, +2.29] | +0.79 [+0.60, +0.98] | 76.6 | 49.6 |
| Grocery / qwen | split-42 | tuned | LR | 78.21 | 85.26 | +2.27 [+1.66, +2.87] | +1.21 [+1.07, +1.35] | 114.2 | 72.8 |
| Grocery / qwen | split-42 | tuned | CR | 77.82 | 85.05 | +1.87 [+1.29, +2.46] | +1.00 [+0.71, +1.30] | 53.6 | 19.4 |
| Grocery / qwen | split-42 | tuned | LCR | 78.21 | 85.26 | +2.27 [+1.66, +2.87] | +1.21 [+1.07, +1.35] | 114.2 | 72.8 |
| Grocery / qwen | split-42 | latency_matched | A | 75.94 | 84.05 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Grocery / qwen | split-42 | latency_matched | L | 77.69 | 84.82 | +1.75 [+1.29, +2.21] | +0.78 [+0.53, +1.03] | 75.2 | 48.6 |
| Grocery / qwen | split-42 | latency_matched | C | 76.15 | 84.14 | +0.21 [-0.24, +0.66] | +0.09 [-0.04, +0.23] | 12.8 | 9.6 |
| Grocery / qwen | split-42 | latency_matched | R | 77.82 | 85.05 | +1.87 [+1.29, +2.46] | +1.00 [+0.71, +1.30] | 53.6 | 19.4 |
| Grocery / qwen | split-42 | latency_matched | LC | 77.76 | 84.84 | +1.82 [+1.34, +2.29] | +0.79 [+0.60, +0.98] | 76.6 | 49.6 |
| Grocery / qwen | split-42 | latency_matched | LR | 77.69 | 84.82 | +1.75 [+1.29, +2.21] | +0.78 [+0.53, +1.03] | 75.2 | 48.6 |
| Grocery / qwen | split-42 | latency_matched | CR | 77.82 | 85.05 | +1.87 [+1.29, +2.46] | +1.00 [+0.71, +1.30] | 53.6 | 19.4 |
| Grocery / qwen | split-42 | latency_matched | LCR | 77.76 | 84.84 | +1.82 [+1.34, +2.29] | +0.79 [+0.60, +0.98] | 76.6 | 49.6 |
| Grocery / qwen | split-991 | matched | A | 77.50 | 84.17 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Grocery / qwen | split-991 | matched | L | 78.08 | 84.39 | +0.58 [-0.16, +1.32] | +0.22 [-0.03, +0.46] | 26.0 | 18.6 |
| Grocery / qwen | split-991 | matched | C | 77.25 | 84.11 | -0.25 [-0.76, +0.26] | -0.06 [-0.23, +0.10] | 5.0 | 7.2 |
| Grocery / qwen | split-991 | matched | R | 78.01 | 84.25 | +0.51 [+0.20, +0.83] | +0.08 [-0.02, +0.17] | 17.8 | 15.2 |
| Grocery / qwen | split-991 | matched | LC | 78.09 | 84.37 | +0.59 [-0.12, +1.30] | +0.19 [-0.10, +0.48] | 28.0 | 21.4 |
| Grocery / qwen | split-991 | matched | LR | 78.28 | 84.36 | +0.78 [+0.12, +1.43] | +0.18 [-0.05, +0.41] | 34.6 | 28.4 |
| Grocery / qwen | split-991 | matched | CR | 77.94 | 84.20 | +0.44 [-0.10, +0.98] | +0.03 [-0.09, +0.15] | 17.6 | 16.6 |
| Grocery / qwen | split-991 | matched | LCR | 78.39 | 84.37 | +0.89 [+0.21, +1.57] | +0.19 [-0.08, +0.47] | 36.4 | 29.8 |
| Grocery / qwen | split-991 | tuned | A | 77.50 | 84.17 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Grocery / qwen | split-991 | tuned | L | 77.87 | 84.26 | +0.36 [-0.73, +1.46] | +0.09 [-0.55, +0.73] | 54.4 | 51.4 |
| Grocery / qwen | split-991 | tuned | C | 77.68 | 84.22 | +0.17 [-0.16, +0.51] | +0.05 [-0.05, +0.14] | 5.6 | 4.0 |
| Grocery / qwen | split-991 | tuned | R | 78.26 | 84.74 | +0.76 [+0.16, +1.35] | +0.56 [+0.41, +0.72] | 49.4 | 30.2 |
| Grocery / qwen | split-991 | tuned | LC | 78.15 | 84.40 | +0.64 [-0.32, +1.61] | +0.22 [-0.38, +0.83] | 59.0 | 51.4 |
| Grocery / qwen | split-991 | tuned | LR | 77.47 | 84.74 | -0.03 [-1.02, +0.95] | +0.57 [+0.05, +1.09] | 103.2 | 83.8 |
| Grocery / qwen | split-991 | tuned | CR | 78.26 | 84.74 | +0.76 [+0.16, +1.35] | +0.56 [+0.41, +0.72] | 49.4 | 30.2 |
| Grocery / qwen | split-991 | tuned | LCR | 77.47 | 84.74 | -0.03 [-1.02, +0.95] | +0.57 [+0.05, +1.09] | 103.2 | 83.8 |
| Grocery / qwen | split-991 | latency_matched | A | 77.50 | 84.17 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Grocery / qwen | split-991 | latency_matched | L | 77.87 | 84.26 | +0.36 [-0.73, +1.46] | +0.09 [-0.55, +0.73] | 54.4 | 51.4 |
| Grocery / qwen | split-991 | latency_matched | C | 77.68 | 84.22 | +0.17 [-0.16, +0.51] | +0.05 [-0.05, +0.14] | 5.6 | 4.0 |
| Grocery / qwen | split-991 | latency_matched | R | 78.26 | 84.74 | +0.76 [+0.16, +1.35] | +0.56 [+0.41, +0.72] | 49.4 | 30.2 |
| Grocery / qwen | split-991 | latency_matched | LC | 78.15 | 84.40 | +0.64 [-0.32, +1.61] | +0.22 [-0.38, +0.83] | 59.0 | 51.4 |
| Grocery / qwen | split-991 | latency_matched | LR | 77.87 | 84.26 | +0.36 [-0.73, +1.46] | +0.09 [-0.55, +0.73] | 54.4 | 51.4 |
| Grocery / qwen | split-991 | latency_matched | CR | 78.26 | 84.74 | +0.76 [+0.16, +1.35] | +0.56 [+0.41, +0.72] | 49.4 | 30.2 |
| Grocery / qwen | split-991 | latency_matched | LCR | 78.15 | 84.40 | +0.64 [-0.32, +1.61] | +0.22 [-0.38, +0.83] | 59.0 | 51.4 |
| Reddit-M / qwen | split-42 | matched | A | 81.75 | 85.27 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Reddit-M / qwen | split-42 | matched | L | 82.11 | 85.61 | +0.36 [+0.25, +0.48] | +0.34 [+0.24, +0.44] | 143.8 | 75.8 |
| Reddit-M / qwen | split-42 | matched | C | 81.99 | 85.46 | +0.24 [+0.15, +0.32] | +0.19 [+0.13, +0.26] | 105.6 | 66.8 |
| Reddit-M / qwen | split-42 | matched | R | 81.83 | 85.45 | +0.08 [-0.00, +0.17] | +0.18 [+0.10, +0.25] | 137.2 | 101.6 |
| Reddit-M / qwen | split-42 | matched | LC | 82.32 | 85.74 | +0.57 [+0.47, +0.67] | +0.48 [+0.42, +0.53] | 211.0 | 115.8 |
| Reddit-M / qwen | split-42 | matched | LR | 82.24 | 85.77 | +0.49 [+0.32, +0.66] | +0.50 [+0.37, +0.63] | 253.8 | 154.2 |
| Reddit-M / qwen | split-42 | matched | CR | 82.06 | 85.63 | +0.31 [+0.17, +0.45] | +0.36 [+0.25, +0.47] | 195.2 | 123.2 |
| Reddit-M / qwen | split-42 | matched | LCR | 82.48 | 85.95 | +0.73 [+0.60, +0.87] | +0.68 [+0.61, +0.75] | 301.4 | 166.0 |
| Reddit-M / qwen | split-42 | tuned | A | 81.75 | 85.27 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Reddit-M / qwen | split-42 | tuned | L | 82.32 | 85.72 | +0.57 [+0.43, +0.71] | +0.46 [+0.36, +0.56] | 246.0 | 155.0 |
| Reddit-M / qwen | split-42 | tuned | C | 82.11 | 85.52 | +0.36 [+0.23, +0.48] | +0.25 [+0.17, +0.33] | 192.4 | 142.0 |
| Reddit-M / qwen | split-42 | tuned | R | 81.83 | 85.45 | +0.08 [-0.00, +0.17] | +0.18 [+0.10, +0.25] | 137.2 | 101.6 |
| Reddit-M / qwen | split-42 | tuned | LC | 82.58 | 85.90 | +0.83 [+0.67, +0.99] | +0.64 [+0.56, +0.72] | 352.2 | 225.0 |
| Reddit-M / qwen | split-42 | tuned | LR | 82.36 | 85.84 | +0.61 [+0.46, +0.76] | +0.57 [+0.47, +0.68] | 348.6 | 234.8 |
| Reddit-M / qwen | split-42 | tuned | CR | 82.19 | 85.69 | +0.44 [+0.23, +0.65] | +0.43 [+0.31, +0.55] | 270.8 | 185.8 |
| Reddit-M / qwen | split-42 | tuned | LCR | 82.52 | 85.98 | +0.77 [+0.48, +1.06] | +0.71 [+0.49, +0.93] | 313.0 | 171.8 |
| Reddit-M / qwen | split-42 | latency_matched | A | 81.75 | 85.27 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Reddit-M / qwen | split-42 | latency_matched | L | 82.32 | 85.72 | +0.57 [+0.43, +0.71] | +0.46 [+0.36, +0.56] | 246.0 | 155.0 |
| Reddit-M / qwen | split-42 | latency_matched | C | 82.11 | 85.52 | +0.36 [+0.23, +0.48] | +0.25 [+0.17, +0.33] | 192.4 | 142.0 |
| Reddit-M / qwen | split-42 | latency_matched | R | 81.83 | 85.45 | +0.08 [-0.00, +0.17] | +0.18 [+0.10, +0.25] | 137.2 | 101.6 |
| Reddit-M / qwen | split-42 | latency_matched | LC | 82.58 | 85.90 | +0.83 [+0.67, +0.99] | +0.64 [+0.56, +0.72] | 352.2 | 225.0 |
| Reddit-M / qwen | split-42 | latency_matched | LR | 82.32 | 85.72 | +0.57 [+0.43, +0.71] | +0.46 [+0.36, +0.56] | 246.0 | 155.0 |
| Reddit-M / qwen | split-42 | latency_matched | CR | 82.11 | 85.52 | +0.36 [+0.23, +0.48] | +0.25 [+0.17, +0.33] | 192.4 | 142.0 |
| Reddit-M / qwen | split-42 | latency_matched | LCR | 82.58 | 85.90 | +0.83 [+0.67, +0.99] | +0.64 [+0.56, +0.72] | 352.2 | 225.0 |
| Reddit-M / qwen | split-991 | matched | A | 81.61 | 84.92 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Reddit-M / qwen | split-991 | matched | L | 81.93 | 85.16 | +0.32 [+0.25, +0.40] | +0.24 [+0.19, +0.29] | 116.2 | 67.8 |
| Reddit-M / qwen | split-991 | matched | C | 81.85 | 85.08 | +0.23 [+0.06, +0.41] | +0.16 [+0.04, +0.28] | 93.4 | 62.0 |
| Reddit-M / qwen | split-991 | matched | R | 81.60 | 85.06 | -0.01 [-0.08, +0.06] | +0.14 [+0.08, +0.21] | 124.4 | 96.2 |
| Reddit-M / qwen | split-991 | matched | LC | 82.14 | 85.31 | +0.52 [+0.42, +0.62] | +0.40 [+0.32, +0.47] | 180.4 | 101.4 |
| Reddit-M / qwen | split-991 | matched | LR | 81.99 | 85.34 | +0.38 [+0.28, +0.47] | +0.43 [+0.33, +0.52] | 221.0 | 136.0 |
| Reddit-M / qwen | split-991 | matched | CR | 81.91 | 85.27 | +0.30 [+0.14, +0.46] | +0.35 [+0.25, +0.46] | 182.6 | 112.2 |
| Reddit-M / qwen | split-991 | matched | LCR | 82.27 | 85.54 | +0.66 [+0.56, +0.76] | +0.63 [+0.56, +0.69] | 269.4 | 144.8 |
| Reddit-M / qwen | split-991 | tuned | A | 81.61 | 84.92 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Reddit-M / qwen | split-991 | tuned | L | 82.01 | 85.20 | +0.40 [+0.35, +0.45] | +0.28 [+0.20, +0.36] | 202.6 | 146.4 |
| Reddit-M / qwen | split-991 | tuned | C | 82.00 | 85.20 | +0.38 [+0.21, +0.56] | +0.29 [+0.21, +0.36] | 183.0 | 125.8 |
| Reddit-M / qwen | split-991 | tuned | R | 81.60 | 85.06 | -0.01 [-0.08, +0.06] | +0.14 [+0.08, +0.21] | 124.4 | 96.2 |
| Reddit-M / qwen | split-991 | tuned | LC | 82.33 | 85.46 | +0.72 [+0.58, +0.85] | +0.54 [+0.41, +0.66] | 315.6 | 208.4 |
| Reddit-M / qwen | split-991 | tuned | LR | 82.04 | 85.33 | +0.43 [+0.32, +0.53] | +0.42 [+0.37, +0.46] | 302.0 | 219.2 |
| Reddit-M / qwen | split-991 | tuned | CR | 82.07 | 85.39 | +0.45 [+0.24, +0.67] | +0.48 [+0.35, +0.60] | 259.8 | 165.0 |
| Reddit-M / qwen | split-991 | tuned | LCR | 82.39 | 85.66 | +0.78 [+0.60, +0.95] | +0.74 [+0.60, +0.88] | 308.8 | 160.6 |
| Reddit-M / qwen | split-991 | latency_matched | A | 81.61 | 84.92 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Reddit-M / qwen | split-991 | latency_matched | L | 82.01 | 85.20 | +0.40 [+0.35, +0.45] | +0.28 [+0.20, +0.36] | 202.6 | 146.4 |
| Reddit-M / qwen | split-991 | latency_matched | C | 82.00 | 85.20 | +0.38 [+0.21, +0.56] | +0.29 [+0.21, +0.36] | 183.0 | 125.8 |
| Reddit-M / qwen | split-991 | latency_matched | R | 81.60 | 85.06 | -0.01 [-0.08, +0.06] | +0.14 [+0.08, +0.21] | 124.4 | 96.2 |
| Reddit-M / qwen | split-991 | latency_matched | LC | 82.33 | 85.46 | +0.72 [+0.58, +0.85] | +0.54 [+0.41, +0.66] | 315.6 | 208.4 |
| Reddit-M / qwen | split-991 | latency_matched | LR | 82.01 | 85.20 | +0.40 [+0.35, +0.45] | +0.28 [+0.20, +0.36] | 202.6 | 146.4 |
| Reddit-M / qwen | split-991 | latency_matched | CR | 82.00 | 85.20 | +0.38 [+0.21, +0.56] | +0.29 [+0.21, +0.36] | 183.0 | 125.8 |
| Reddit-M / qwen | split-991 | latency_matched | LCR | 82.33 | 85.46 | +0.72 [+0.58, +0.85] | +0.54 [+0.41, +0.66] | 315.6 | 208.4 |
| Movies / llama11b | split-42 | matched | A | 52.86 | 58.77 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Movies / llama11b | split-42 | matched | L | 52.77 | 58.74 | -0.08 [-0.62, +0.45] | -0.03 [-0.16, +0.10] | 11.2 | 12.2 |
| Movies / llama11b | split-42 | matched | C | 52.80 | 58.63 | -0.05 [-0.63, +0.52] | -0.14 [-0.53, +0.26] | 30.0 | 34.6 |
| Movies / llama11b | split-42 | matched | R | 53.57 | 59.05 | +0.71 [+0.36, +1.07] | +0.28 [+0.07, +0.48] | 81.2 | 72.0 |
| Movies / llama11b | split-42 | matched | LC | 52.70 | 58.55 | -0.15 [-0.83, +0.53] | -0.22 [-0.62, +0.17] | 32.8 | 40.2 |
| Movies / llama11b | split-42 | matched | LR | 53.31 | 59.06 | +0.46 [-0.35, +1.26] | +0.29 [+0.03, +0.55] | 85.0 | 75.4 |
| Movies / llama11b | split-42 | matched | CR | 53.57 | 58.90 | +0.72 [+0.13, +1.30] | +0.13 [-0.19, +0.44] | 86.4 | 82.2 |
| Movies / llama11b | split-42 | matched | LCR | 53.38 | 58.88 | +0.52 [-0.09, +1.13] | +0.11 [-0.23, +0.45] | 89.2 | 85.4 |
| Movies / llama11b | split-42 | tuned | A | 52.86 | 58.77 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Movies / llama11b | split-42 | tuned | L | 52.84 | 58.80 | -0.01 [-0.24, +0.21] | +0.03 [-0.14, +0.20] | 21.2 | 20.2 |
| Movies / llama11b | split-42 | tuned | C | 52.65 | 58.10 | -0.20 [-0.86, +0.46] | -0.67 [-1.00, -0.34] | 72.4 | 94.8 |
| Movies / llama11b | split-42 | tuned | R | 52.65 | 58.43 | -0.20 [-0.99, +0.59] | -0.34 [-0.60, -0.08] | 134.0 | 145.2 |
| Movies / llama11b | split-42 | tuned | LC | 52.80 | 58.64 | -0.05 [-0.64, +0.53] | -0.13 [-0.30, +0.04] | 37.4 | 41.6 |
| Movies / llama11b | split-42 | tuned | LR | 53.30 | 58.79 | +0.44 [-0.61, +1.49] | +0.02 [-0.39, +0.43] | 120.2 | 119.6 |
| Movies / llama11b | split-42 | tuned | CR | 52.51 | 58.33 | -0.34 [-1.07, +0.38] | -0.44 [-0.77, -0.12] | 137.8 | 152.6 |
| Movies / llama11b | split-42 | tuned | LCR | 53.30 | 58.79 | +0.44 [-0.61, +1.49] | +0.02 [-0.39, +0.43] | 120.2 | 119.6 |
| Movies / llama11b | split-42 | latency_matched | A | 52.86 | 58.77 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Movies / llama11b | split-42 | latency_matched | L | 52.84 | 58.80 | -0.01 [-0.24, +0.21] | +0.03 [-0.14, +0.20] | 21.2 | 20.2 |
| Movies / llama11b | split-42 | latency_matched | C | 52.65 | 58.10 | -0.20 [-0.86, +0.46] | -0.67 [-1.00, -0.34] | 72.4 | 94.8 |
| Movies / llama11b | split-42 | latency_matched | R | 52.65 | 58.43 | -0.20 [-0.99, +0.59] | -0.34 [-0.60, -0.08] | 134.0 | 145.2 |
| Movies / llama11b | split-42 | latency_matched | LC | 52.80 | 58.64 | -0.05 [-0.64, +0.53] | -0.13 [-0.30, +0.04] | 37.4 | 41.6 |
| Movies / llama11b | split-42 | latency_matched | LR | 53.38 | 59.11 | +0.52 [-0.17, +1.22] | +0.34 [+0.20, +0.48] | 67.8 | 56.4 |
| Movies / llama11b | split-42 | latency_matched | CR | 52.65 | 58.43 | -0.20 [-0.99, +0.59] | -0.34 [-0.60, -0.08] | 134.0 | 145.2 |
| Movies / llama11b | split-42 | latency_matched | LCR | 53.38 | 59.11 | +0.52 [-0.17, +1.22] | +0.34 [+0.20, +0.48] | 67.8 | 56.4 |
| Movies / llama11b | split-991 | matched | A | 54.94 | 59.39 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Movies / llama11b | split-991 | matched | L | 55.03 | 59.64 | +0.09 [-0.25, +0.43] | +0.25 [+0.06, +0.44] | 42.0 | 33.6 |
| Movies / llama11b | split-991 | matched | C | 55.02 | 59.40 | +0.09 [-0.14, +0.31] | +0.01 [-0.19, +0.21] | 31.4 | 31.0 |
| Movies / llama11b | split-991 | matched | R | 55.99 | 60.16 | +1.05 [+0.80, +1.29] | +0.77 [+0.48, +1.05] | 81.4 | 55.8 |
| Movies / llama11b | split-991 | matched | LC | 55.21 | 59.56 | +0.27 [-0.19, +0.73] | +0.17 [-0.05, +0.38] | 58.8 | 53.2 |
| Movies / llama11b | split-991 | matched | LR | 55.86 | 60.22 | +0.92 [+0.46, +1.38] | +0.83 [+0.64, +1.01] | 98.0 | 70.4 |
| Movies / llama11b | split-991 | matched | CR | 55.83 | 60.05 | +0.90 [+0.25, +1.54] | +0.67 [+0.25, +1.08] | 92.2 | 70.0 |
| Movies / llama11b | split-991 | matched | LCR | 55.83 | 60.14 | +0.89 [+0.43, +1.35] | +0.76 [+0.38, +1.13] | 107.0 | 81.8 |
| Movies / llama11b | split-991 | tuned | A | 54.94 | 59.39 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Movies / llama11b | split-991 | tuned | L | 54.94 | 59.29 | -0.00 [-0.14, +0.14] | -0.10 [-0.17, -0.03] | 12.6 | 16.0 |
| Movies / llama11b | split-991 | tuned | C | 54.69 | 59.00 | -0.25 [-1.01, +0.51] | -0.38 [-1.01, +0.24] | 64.0 | 76.8 |
| Movies / llama11b | split-991 | tuned | R | 54.52 | 59.21 | -0.42 [-0.66, -0.18] | -0.18 [-0.32, -0.04] | 123.4 | 129.4 |
| Movies / llama11b | split-991 | tuned | LC | 55.16 | 59.45 | +0.22 [-0.17, +0.61] | +0.07 [-0.08, +0.22] | 45.6 | 43.4 |
| Movies / llama11b | split-991 | tuned | LR | 55.96 | 60.17 | +1.02 [+0.16, +1.87] | +0.78 [+0.49, +1.07] | 135.0 | 109.0 |
| Movies / llama11b | split-991 | tuned | CR | 54.61 | 59.32 | -0.32 [-0.58, -0.07] | -0.07 [-0.15, +0.01] | 128.0 | 130.4 |
| Movies / llama11b | split-991 | tuned | LCR | 55.96 | 60.17 | +1.02 [+0.16, +1.87] | +0.78 [+0.49, +1.07] | 135.0 | 109.0 |
| Movies / llama11b | split-991 | latency_matched | A | 54.94 | 59.39 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Movies / llama11b | split-991 | latency_matched | L | 54.94 | 59.29 | -0.00 [-0.14, +0.14] | -0.10 [-0.17, -0.03] | 12.6 | 16.0 |
| Movies / llama11b | split-991 | latency_matched | C | 54.69 | 59.00 | -0.25 [-1.01, +0.51] | -0.38 [-1.01, +0.24] | 64.0 | 76.8 |
| Movies / llama11b | split-991 | latency_matched | R | 54.52 | 59.21 | -0.42 [-0.66, -0.18] | -0.18 [-0.32, -0.04] | 123.4 | 129.4 |
| Movies / llama11b | split-991 | latency_matched | LC | 55.16 | 59.45 | +0.22 [-0.17, +0.61] | +0.07 [-0.08, +0.22] | 45.6 | 43.4 |
| Movies / llama11b | split-991 | latency_matched | LR | 55.84 | 60.27 | +0.90 [+0.63, +1.16] | +0.88 [+0.51, +1.25] | 69.2 | 39.8 |
| Movies / llama11b | split-991 | latency_matched | CR | 54.52 | 59.21 | -0.42 [-0.66, -0.18] | -0.18 [-0.32, -0.04] | 123.4 | 129.4 |
| Movies / llama11b | split-991 | latency_matched | LCR | 55.84 | 60.27 | +0.90 [+0.63, +1.16] | +0.88 [+0.51, +1.25] | 69.2 | 39.8 |
| Toys / llama11b | split-42 | matched | A | 79.31 | 81.47 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Toys / llama11b | split-42 | matched | L | 79.43 | 81.58 | +0.12 [+0.00, +0.25] | +0.11 [-0.04, +0.26] | 26.0 | 21.4 |
| Toys / llama11b | split-42 | matched | C | 79.23 | 81.44 | -0.07 [-0.22, +0.07] | -0.04 [-0.15, +0.07] | 3.2 | 4.8 |
| Toys / llama11b | split-42 | matched | R | 80.25 | 82.15 | +0.94 [+0.72, +1.16] | +0.67 [+0.55, +0.79] | 72.4 | 44.6 |
| Toys / llama11b | split-42 | matched | LC | 79.38 | 81.54 | +0.07 [-0.10, +0.24] | +0.07 [-0.05, +0.19] | 25.0 | 22.2 |
| Toys / llama11b | split-42 | matched | LR | 80.31 | 82.24 | +1.01 [+0.71, +1.31] | +0.77 [+0.50, +1.04] | 82.6 | 50.8 |
| Toys / llama11b | split-42 | matched | CR | 80.19 | 82.12 | +0.89 [+0.64, +1.13] | +0.65 [+0.50, +0.79] | 73.0 | 46.2 |
| Toys / llama11b | split-42 | matched | LCR | 80.26 | 82.20 | +0.96 [+0.67, +1.25] | +0.73 [+0.47, +0.99] | 83.4 | 53.2 |
| Toys / llama11b | split-42 | tuned | A | 79.31 | 81.47 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Toys / llama11b | split-42 | tuned | L | 79.43 | 81.58 | +0.12 [+0.00, +0.25] | +0.11 [-0.04, +0.26] | 26.0 | 21.4 |
| Toys / llama11b | split-42 | tuned | C | 79.56 | 81.44 | +0.25 [+0.06, +0.44] | -0.04 [-0.18, +0.10] | 33.0 | 34.6 |
| Toys / llama11b | split-42 | tuned | R | 79.98 | 82.11 | +0.67 [+0.29, +1.06] | +0.64 [+0.33, +0.95] | 121.8 | 95.4 |
| Toys / llama11b | split-42 | tuned | LC | 79.52 | 81.61 | +0.21 [+0.07, +0.36] | +0.14 [+0.04, +0.24] | 30.6 | 24.8 |
| Toys / llama11b | split-42 | tuned | LR | 80.07 | 82.06 | +0.77 [+0.47, +1.07] | +0.58 [+0.35, +0.82] | 103.6 | 79.4 |
| Toys / llama11b | split-42 | tuned | CR | 80.13 | 82.05 | +0.83 [+0.54, +1.12] | +0.58 [+0.30, +0.85] | 105.8 | 82.0 |
| Toys / llama11b | split-42 | tuned | LCR | 80.07 | 82.06 | +0.77 [+0.47, +1.07] | +0.58 [+0.35, +0.82] | 103.6 | 79.4 |
| Toys / llama11b | split-42 | latency_matched | A | 79.31 | 81.47 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Toys / llama11b | split-42 | latency_matched | L | 79.43 | 81.58 | +0.12 [+0.00, +0.25] | +0.11 [-0.04, +0.26] | 26.0 | 21.4 |
| Toys / llama11b | split-42 | latency_matched | C | 79.56 | 81.44 | +0.25 [+0.06, +0.44] | -0.04 [-0.18, +0.10] | 33.0 | 34.6 |
| Toys / llama11b | split-42 | latency_matched | R | 79.98 | 82.11 | +0.67 [+0.29, +1.06] | +0.64 [+0.33, +0.95] | 121.8 | 95.4 |
| Toys / llama11b | split-42 | latency_matched | LC | 79.49 | 81.63 | +0.19 [+0.04, +0.33] | +0.16 [+0.11, +0.20] | 31.2 | 24.6 |
| Toys / llama11b | split-42 | latency_matched | LR | 79.98 | 82.11 | +0.67 [+0.29, +1.06] | +0.64 [+0.33, +0.95] | 121.8 | 95.4 |
| Toys / llama11b | split-42 | latency_matched | CR | 79.98 | 82.11 | +0.67 [+0.29, +1.06] | +0.64 [+0.33, +0.95] | 121.8 | 95.4 |
| Toys / llama11b | split-42 | latency_matched | LCR | 79.98 | 82.11 | +0.67 [+0.29, +1.06] | +0.64 [+0.33, +0.95] | 121.8 | 95.4 |
| Toys / llama11b | split-991 | matched | A | 78.25 | 80.97 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Toys / llama11b | split-991 | matched | L | 78.39 | 81.06 | +0.14 [-0.09, +0.37] | +0.09 [-0.11, +0.28] | 23.6 | 20.0 |
| Toys / llama11b | split-991 | matched | C | 78.19 | 80.93 | -0.06 [-0.19, +0.06] | -0.04 [-0.15, +0.06] | 3.0 | 4.8 |
| Toys / llama11b | split-991 | matched | R | 79.63 | 82.38 | +1.38 [+1.15, +1.61] | +1.41 [+1.21, +1.60] | 89.0 | 30.8 |
| Toys / llama11b | split-991 | matched | LC | 78.40 | 81.08 | +0.15 [-0.09, +0.39] | +0.11 [-0.06, +0.28] | 24.4 | 19.8 |
| Toys / llama11b | split-991 | matched | LR | 79.80 | 82.44 | +1.55 [+1.38, +1.72] | +1.46 [+1.22, +1.71] | 95.8 | 35.2 |
| Toys / llama11b | split-991 | matched | CR | 79.63 | 82.39 | +1.38 [+1.17, +1.59] | +1.42 [+1.23, +1.60] | 90.6 | 32.0 |
| Toys / llama11b | split-991 | matched | LCR | 79.90 | 82.49 | +1.65 [+1.48, +1.81] | +1.52 [+1.30, +1.75] | 97.6 | 34.6 |
| Toys / llama11b | split-991 | tuned | A | 78.25 | 80.97 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Toys / llama11b | split-991 | tuned | L | 78.39 | 81.06 | +0.14 [-0.09, +0.37] | +0.09 [-0.11, +0.28] | 23.6 | 20.0 |
| Toys / llama11b | split-991 | tuned | C | 78.59 | 80.85 | +0.34 [+0.06, +0.62] | -0.12 [-0.38, +0.14] | 40.2 | 45.2 |
| Toys / llama11b | split-991 | tuned | R | 80.40 | 82.84 | +2.15 [+1.86, +2.43] | +1.87 [+1.68, +2.05] | 159.2 | 82.0 |
| Toys / llama11b | split-991 | tuned | LC | 78.55 | 81.06 | +0.30 [+0.08, +0.52] | +0.09 [-0.11, +0.28] | 32.4 | 28.8 |
| Toys / llama11b | split-991 | tuned | LR | 80.06 | 82.75 | +1.81 [+1.58, +2.04] | +1.78 [+1.63, +1.93] | 138.2 | 64.6 |
| Toys / llama11b | split-991 | tuned | CR | 80.10 | 82.80 | +1.85 [+1.65, +2.05] | +1.83 [+1.73, +1.93] | 139.4 | 63.6 |
| Toys / llama11b | split-991 | tuned | LCR | 80.06 | 82.75 | +1.81 [+1.58, +2.04] | +1.78 [+1.63, +1.93] | 138.2 | 64.6 |
| Toys / llama11b | split-991 | latency_matched | A | 78.25 | 80.97 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Toys / llama11b | split-991 | latency_matched | L | 78.39 | 81.06 | +0.14 [-0.09, +0.37] | +0.09 [-0.11, +0.28] | 23.6 | 20.0 |
| Toys / llama11b | split-991 | latency_matched | C | 78.59 | 80.85 | +0.34 [+0.06, +0.62] | -0.12 [-0.38, +0.14] | 40.2 | 45.2 |
| Toys / llama11b | split-991 | latency_matched | R | 80.40 | 82.84 | +2.15 [+1.86, +2.43] | +1.87 [+1.68, +2.05] | 159.2 | 82.0 |
| Toys / llama11b | split-991 | latency_matched | LC | 78.38 | 81.03 | +0.13 [-0.10, +0.36] | +0.06 [-0.15, +0.27] | 27.0 | 24.4 |
| Toys / llama11b | split-991 | latency_matched | LR | 80.40 | 82.84 | +2.15 [+1.86, +2.43] | +1.87 [+1.68, +2.05] | 159.2 | 82.0 |
| Toys / llama11b | split-991 | latency_matched | CR | 80.40 | 82.84 | +2.15 [+1.86, +2.43] | +1.87 [+1.68, +2.05] | 159.2 | 82.0 |
| Toys / llama11b | split-991 | latency_matched | LCR | 80.40 | 82.84 | +2.15 [+1.86, +2.43] | +1.87 [+1.68, +2.05] | 159.2 | 82.0 |
| Grocery / llama11b | split-42 | matched | A | 76.73 | 84.71 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Grocery / llama11b | split-42 | matched | L | 77.02 | 84.88 | +0.29 [-0.07, +0.64] | +0.16 [+0.07, +0.26] | 23.6 | 18.0 |
| Grocery / llama11b | split-42 | matched | C | 76.64 | 84.70 | -0.10 [-0.42, +0.23] | -0.02 [-0.24, +0.21] | 10.4 | 11.0 |
| Grocery / llama11b | split-42 | matched | R | 78.11 | 85.26 | +1.37 [+0.75, +2.00] | +0.55 [+0.32, +0.78] | 43.4 | 24.6 |
| Grocery / llama11b | split-42 | matched | LC | 77.07 | 84.99 | +0.33 [-0.15, +0.81] | +0.28 [+0.07, +0.48] | 33.8 | 24.4 |
| Grocery / llama11b | split-42 | matched | LR | 78.93 | 85.59 | +2.20 [+1.81, +2.59] | +0.88 [+0.70, +1.06] | 61.8 | 31.8 |
| Grocery / llama11b | split-42 | matched | CR | 77.77 | 85.25 | +1.03 [+0.43, +1.64] | +0.53 [+0.45, +0.61] | 46.0 | 27.8 |
| Grocery / llama11b | split-42 | matched | LCR | 79.04 | 85.80 | +2.30 [+1.87, +2.73] | +1.08 [+0.91, +1.26] | 72.0 | 35.0 |
| Grocery / llama11b | split-42 | tuned | A | 76.73 | 84.71 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Grocery / llama11b | split-42 | tuned | L | 78.28 | 85.37 | +1.55 [+1.15, +1.95] | +0.66 [+0.56, +0.77] | 61.6 | 39.0 |
| Grocery / llama11b | split-42 | tuned | C | 76.39 | 84.37 | -0.35 [-0.78, +0.09] | -0.34 [-0.49, -0.19] | 36.2 | 47.8 |
| Grocery / llama11b | split-42 | tuned | R | 78.38 | 85.36 | +1.64 [+1.38, +1.91] | +0.65 [+0.48, +0.82] | 74.0 | 51.8 |
| Grocery / llama11b | split-42 | tuned | LC | 78.21 | 85.33 | +1.48 [+1.14, +1.82] | +0.62 [+0.50, +0.74] | 61.2 | 40.0 |
| Grocery / llama11b | split-42 | tuned | LR | 79.02 | 85.74 | +2.29 [+2.10, +2.48] | +1.03 [+0.96, +1.10] | 72.2 | 37.0 |
| Grocery / llama11b | split-42 | tuned | CR | 77.50 | 85.04 | +0.77 [+0.49, +1.04] | +0.33 [+0.22, +0.43] | 79.2 | 68.0 |
| Grocery / llama11b | split-42 | tuned | LCR | 78.94 | 85.74 | +2.21 [+1.82, +2.59] | +1.02 [+0.78, +1.27] | 68.0 | 33.0 |
| Grocery / llama11b | split-42 | latency_matched | A | 76.73 | 84.71 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Grocery / llama11b | split-42 | latency_matched | L | 78.28 | 85.37 | +1.55 [+1.15, +1.95] | +0.66 [+0.56, +0.77] | 61.6 | 39.0 |
| Grocery / llama11b | split-42 | latency_matched | C | 76.39 | 84.37 | -0.35 [-0.78, +0.09] | -0.34 [-0.49, -0.19] | 36.2 | 47.8 |
| Grocery / llama11b | split-42 | latency_matched | R | 78.38 | 85.36 | +1.64 [+1.38, +1.91] | +0.65 [+0.48, +0.82] | 74.0 | 51.8 |
| Grocery / llama11b | split-42 | latency_matched | LC | 78.28 | 85.37 | +1.55 [+1.15, +1.95] | +0.66 [+0.56, +0.77] | 61.6 | 39.0 |
| Grocery / llama11b | split-42 | latency_matched | LR | 78.38 | 85.36 | +1.64 [+1.38, +1.91] | +0.65 [+0.48, +0.82] | 74.0 | 51.8 |
| Grocery / llama11b | split-42 | latency_matched | CR | 78.38 | 85.36 | +1.64 [+1.38, +1.91] | +0.65 [+0.48, +0.82] | 74.0 | 51.8 |
| Grocery / llama11b | split-42 | latency_matched | LCR | 78.38 | 85.36 | +1.64 [+1.38, +1.91] | +0.65 [+0.48, +0.82] | 74.0 | 51.8 |
| Grocery / llama11b | split-991 | matched | A | 77.93 | 84.37 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Grocery / llama11b | split-991 | matched | L | 78.22 | 84.65 | +0.28 [-0.22, +0.79] | +0.28 [+0.07, +0.49] | 25.2 | 15.6 |
| Grocery / llama11b | split-991 | matched | C | 77.98 | 84.36 | +0.05 [-0.18, +0.29] | -0.01 [-0.13, +0.10] | 12.4 | 12.8 |
| Grocery / llama11b | split-991 | matched | R | 79.08 | 85.33 | +1.15 [+0.77, +1.53] | +0.96 [+0.87, +1.05] | 57.2 | 24.4 |
| Grocery / llama11b | split-991 | matched | LC | 78.26 | 84.56 | +0.32 [-0.25, +0.90] | +0.19 [-0.08, +0.46] | 30.4 | 23.8 |
| Grocery / llama11b | split-991 | matched | LR | 79.18 | 85.43 | +1.24 [+0.67, +1.82] | +1.06 [+0.90, +1.22] | 67.4 | 31.2 |
| Grocery / llama11b | split-991 | matched | CR | 79.37 | 85.38 | +1.44 [+0.95, +1.93] | +1.01 [+0.87, +1.16] | 64.6 | 30.0 |
| Grocery / llama11b | split-991 | matched | LCR | 79.43 | 85.52 | +1.50 [+0.82, +2.17] | +1.15 [+0.92, +1.38] | 72.6 | 33.2 |
| Grocery / llama11b | split-991 | tuned | A | 77.93 | 84.37 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Grocery / llama11b | split-991 | tuned | L | 78.80 | 84.75 | +0.87 [-0.05, +1.79] | +0.38 [-0.08, +0.84] | 58.0 | 45.0 |
| Grocery / llama11b | split-991 | tuned | C | 78.17 | 84.30 | +0.23 [-0.40, +0.87] | -0.07 [-0.39, +0.25] | 43.0 | 45.4 |
| Grocery / llama11b | split-991 | tuned | R | 79.29 | 85.92 | +1.36 [+0.81, +1.91] | +1.55 [+1.38, +1.72] | 91.2 | 38.2 |
| Grocery / llama11b | split-991 | tuned | LC | 78.68 | 84.70 | +0.75 [-0.15, +1.65] | +0.33 [-0.16, +0.83] | 57.8 | 46.4 |
| Grocery / llama11b | split-991 | tuned | LR | 79.29 | 85.57 | +1.36 [+0.92, +1.80] | +1.21 [+1.02, +1.40] | 74.4 | 33.2 |
| Grocery / llama11b | split-991 | tuned | CR | 78.93 | 85.22 | +0.99 [+0.35, +1.64] | +0.85 [+0.57, +1.14] | 95.0 | 65.8 |
| Grocery / llama11b | split-991 | tuned | LCR | 79.23 | 85.40 | +1.29 [+0.70, +1.89] | +1.04 [+0.81, +1.26] | 69.6 | 34.2 |
| Grocery / llama11b | split-991 | latency_matched | A | 77.93 | 84.37 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Grocery / llama11b | split-991 | latency_matched | L | 78.80 | 84.75 | +0.87 [-0.05, +1.79] | +0.38 [-0.08, +0.84] | 58.0 | 45.0 |
| Grocery / llama11b | split-991 | latency_matched | C | 78.17 | 84.30 | +0.23 [-0.40, +0.87] | -0.07 [-0.39, +0.25] | 43.0 | 45.4 |
| Grocery / llama11b | split-991 | latency_matched | R | 79.29 | 85.92 | +1.36 [+0.81, +1.91] | +1.55 [+1.38, +1.72] | 91.2 | 38.2 |
| Grocery / llama11b | split-991 | latency_matched | LC | 78.80 | 84.75 | +0.87 [-0.05, +1.79] | +0.38 [-0.08, +0.84] | 58.0 | 45.0 |
| Grocery / llama11b | split-991 | latency_matched | LR | 79.29 | 85.92 | +1.36 [+0.81, +1.91] | +1.55 [+1.38, +1.72] | 91.2 | 38.2 |
| Grocery / llama11b | split-991 | latency_matched | CR | 79.29 | 85.92 | +1.36 [+0.81, +1.91] | +1.55 [+1.38, +1.72] | 91.2 | 38.2 |
| Grocery / llama11b | split-991 | latency_matched | LCR | 79.29 | 85.92 | +1.36 [+0.81, +1.91] | +1.55 [+1.38, +1.72] | 91.2 | 38.2 |
| Reddit-M / llama11b | split-42 | matched | A | 83.11 | 86.30 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Reddit-M / llama11b | split-42 | matched | L | 83.17 | 86.34 | +0.05 [+0.01, +0.09] | +0.04 [+0.01, +0.08] | 21.4 | 13.0 |
| Reddit-M / llama11b | split-42 | matched | C | 83.21 | 86.35 | +0.10 [+0.02, +0.18] | +0.05 [+0.01, +0.09] | 47.4 | 37.6 |
| Reddit-M / llama11b | split-42 | matched | R | 83.22 | 86.41 | +0.10 [+0.02, +0.18] | +0.10 [+0.04, +0.17] | 84.8 | 64.2 |
| Reddit-M / llama11b | split-42 | matched | LC | 83.26 | 86.39 | +0.15 [+0.04, +0.25] | +0.09 [+0.02, +0.16] | 65.6 | 47.6 |
| Reddit-M / llama11b | split-42 | matched | LR | 83.27 | 86.46 | +0.15 [+0.01, +0.30] | +0.15 [+0.04, +0.27] | 104.0 | 73.2 |
| Reddit-M / llama11b | split-42 | matched | CR | 83.27 | 86.43 | +0.15 [+0.08, +0.23] | +0.12 [+0.07, +0.18] | 105.8 | 81.2 |
| Reddit-M / llama11b | split-42 | matched | LCR | 83.32 | 86.47 | +0.20 [+0.06, +0.35] | +0.17 [+0.05, +0.28] | 123.2 | 90.0 |
| Reddit-M / llama11b | split-42 | tuned | A | 83.11 | 86.30 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Reddit-M / llama11b | split-42 | tuned | L | 83.18 | 86.33 | +0.06 [+0.03, +0.10] | +0.03 [-0.00, +0.07] | 59.8 | 53.4 |
| Reddit-M / llama11b | split-42 | tuned | C | 83.29 | 86.40 | +0.18 [+0.08, +0.28] | +0.09 [+0.03, +0.16] | 133.6 | 115.0 |
| Reddit-M / llama11b | split-42 | tuned | R | 83.33 | 86.48 | +0.21 [+0.09, +0.33] | +0.17 [+0.09, +0.25] | 113.0 | 78.4 |
| Reddit-M / llama11b | split-42 | tuned | LC | 83.37 | 86.45 | +0.26 [+0.14, +0.38] | +0.15 [+0.07, +0.23] | 160.6 | 130.4 |
| Reddit-M / llama11b | split-42 | tuned | LR | 83.29 | 86.49 | +0.18 [+0.02, +0.34] | +0.18 [+0.05, +0.31] | 149.6 | 113.2 |
| Reddit-M / llama11b | split-42 | tuned | CR | 83.30 | 86.48 | +0.18 [+0.05, +0.31] | +0.18 [+0.08, +0.28] | 164.2 | 128.6 |
| Reddit-M / llama11b | split-42 | tuned | LCR | 83.31 | 86.48 | +0.19 [+0.05, +0.34] | +0.17 [+0.09, +0.26] | 139.4 | 104.6 |
| Reddit-M / llama11b | split-42 | latency_matched | A | 83.11 | 86.30 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Reddit-M / llama11b | split-42 | latency_matched | L | 83.18 | 86.33 | +0.06 [+0.03, +0.10] | +0.03 [-0.00, +0.07] | 59.8 | 53.4 |
| Reddit-M / llama11b | split-42 | latency_matched | C | 83.29 | 86.40 | +0.18 [+0.08, +0.28] | +0.09 [+0.03, +0.16] | 133.6 | 115.0 |
| Reddit-M / llama11b | split-42 | latency_matched | R | 83.33 | 86.48 | +0.21 [+0.09, +0.33] | +0.17 [+0.09, +0.25] | 113.0 | 78.4 |
| Reddit-M / llama11b | split-42 | latency_matched | LC | 83.37 | 86.45 | +0.26 [+0.14, +0.38] | +0.15 [+0.07, +0.23] | 160.6 | 130.4 |
| Reddit-M / llama11b | split-42 | latency_matched | LR | 83.29 | 86.49 | +0.18 [+0.02, +0.34] | +0.18 [+0.05, +0.31] | 149.6 | 113.2 |
| Reddit-M / llama11b | split-42 | latency_matched | CR | 83.30 | 86.48 | +0.18 [+0.05, +0.31] | +0.18 [+0.08, +0.28] | 164.2 | 128.6 |
| Reddit-M / llama11b | split-42 | latency_matched | LCR | 83.31 | 86.48 | +0.19 [+0.05, +0.34] | +0.17 [+0.09, +0.26] | 139.4 | 104.6 |
| Reddit-M / llama11b | split-991 | matched | A | 82.50 | 85.54 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Reddit-M / llama11b | split-991 | matched | L | 82.59 | 85.60 | +0.08 [+0.03, +0.14] | +0.06 [+0.02, +0.09] | 28.2 | 16.8 |
| Reddit-M / llama11b | split-991 | matched | C | 82.54 | 85.56 | +0.04 [-0.07, +0.14] | +0.02 [-0.06, +0.10] | 41.6 | 37.6 |
| Reddit-M / llama11b | split-991 | matched | R | 82.61 | 85.66 | +0.10 [-0.05, +0.25] | +0.12 [+0.02, +0.22] | 93.2 | 68.8 |
| Reddit-M / llama11b | split-991 | matched | LC | 82.62 | 85.62 | +0.12 [-0.04, +0.27] | +0.08 [-0.03, +0.19] | 65.4 | 49.4 |
| Reddit-M / llama11b | split-991 | matched | LR | 82.75 | 85.76 | +0.25 [+0.09, +0.40] | +0.22 [+0.13, +0.32] | 123.8 | 79.6 |
| Reddit-M / llama11b | split-991 | matched | CR | 82.65 | 85.68 | +0.15 [-0.02, +0.32] | +0.14 [+0.03, +0.25] | 107.8 | 79.6 |
| Reddit-M / llama11b | split-991 | matched | LCR | 82.79 | 85.78 | +0.28 [+0.10, +0.46] | +0.24 [+0.13, +0.35] | 136.4 | 89.2 |
| Reddit-M / llama11b | split-991 | tuned | A | 82.50 | 85.54 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Reddit-M / llama11b | split-991 | tuned | L | 82.59 | 85.59 | +0.09 [+0.05, +0.14] | +0.05 [+0.01, +0.09] | 74.8 | 64.6 |
| Reddit-M / llama11b | split-991 | tuned | C | 82.72 | 85.72 | +0.21 [+0.06, +0.37] | +0.18 [+0.07, +0.29] | 176.8 | 140.6 |
| Reddit-M / llama11b | split-991 | tuned | R | 82.62 | 85.65 | +0.12 [-0.03, +0.27] | +0.11 [+0.02, +0.19] | 113.8 | 92.8 |
| Reddit-M / llama11b | split-991 | tuned | LC | 82.81 | 85.79 | +0.31 [+0.21, +0.41] | +0.25 [+0.17, +0.33] | 211.2 | 161.4 |
| Reddit-M / llama11b | split-991 | tuned | LR | 82.82 | 85.84 | +0.31 [+0.18, +0.44] | +0.30 [+0.22, +0.38] | 182.2 | 122.6 |
| Reddit-M / llama11b | split-991 | tuned | CR | 82.81 | 85.85 | +0.31 [+0.24, +0.37] | +0.31 [+0.20, +0.41] | 194.4 | 133.2 |
| Reddit-M / llama11b | split-991 | tuned | LCR | 82.72 | 85.75 | +0.21 [+0.07, +0.36] | +0.21 [+0.10, +0.32] | 141.0 | 99.2 |
| Reddit-M / llama11b | split-991 | latency_matched | A | 82.50 | 85.54 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 0.0 | 0.0 |
| Reddit-M / llama11b | split-991 | latency_matched | L | 82.59 | 85.59 | +0.09 [+0.05, +0.14] | +0.05 [+0.01, +0.09] | 74.8 | 64.6 |
| Reddit-M / llama11b | split-991 | latency_matched | C | 82.72 | 85.72 | +0.21 [+0.06, +0.37] | +0.18 [+0.07, +0.29] | 176.8 | 140.6 |
| Reddit-M / llama11b | split-991 | latency_matched | R | 82.62 | 85.65 | +0.12 [-0.03, +0.27] | +0.11 [+0.02, +0.19] | 113.8 | 92.8 |
| Reddit-M / llama11b | split-991 | latency_matched | LC | 82.81 | 85.79 | +0.31 [+0.21, +0.41] | +0.25 [+0.17, +0.33] | 211.2 | 161.4 |
| Reddit-M / llama11b | split-991 | latency_matched | LR | 82.82 | 85.84 | +0.31 [+0.18, +0.44] | +0.30 [+0.22, +0.38] | 182.2 | 122.6 |
| Reddit-M / llama11b | split-991 | latency_matched | CR | 82.81 | 85.85 | +0.31 [+0.24, +0.37] | +0.31 [+0.20, +0.41] | 194.4 | 133.2 |
| Reddit-M / llama11b | split-991 | latency_matched | LCR | 82.72 | 85.75 | +0.21 [+0.07, +0.36] | +0.21 [+0.10, +0.32] | 141.0 | 99.2 |

## Equal-weight averages across available settings

| Group | Split | Settings | Protocol | Arm | Macro-F1 % | Acc. % | ΔF1 vs A (pp) |
| --- | --- | ---: | --- | --- | ---: | ---: | --- |
| Primary encoders | split-42 | 8 | matched | A | 70.36 | 75.74 | +0.00 [+0.00, +0.00] |
| Primary encoders | split-42 | 8 | matched | L | 70.66 | 75.91 | +0.31 [+0.19, +0.42] |
| Primary encoders | split-42 | 8 | matched | C | 70.42 | 75.76 | +0.06 [-0.10, +0.22] |
| Primary encoders | split-42 | 8 | matched | R | 71.30 | 76.37 | +0.94 [+0.82, +1.06] |
| Primary encoders | split-42 | 8 | matched | LC | 70.71 | 75.93 | +0.35 [+0.25, +0.46] |
| Primary encoders | split-42 | 8 | matched | LR | 71.42 | 76.52 | +1.06 [+0.92, +1.21] |
| Primary encoders | split-42 | 8 | matched | CR | 71.32 | 76.39 | +0.97 [+0.76, +1.17] |
| Primary encoders | split-42 | 8 | matched | LCR | 71.42 | 76.51 | +1.06 [+0.88, +1.25] |
| Primary encoders | split-42 | 8 | tuned | A | 70.36 | 75.74 | +0.00 [+0.00, +0.00] |
| Primary encoders | split-42 | 8 | tuned | L | 70.73 | 75.92 | +0.37 [+0.26, +0.48] |
| Primary encoders | split-42 | 8 | tuned | C | 70.49 | 75.73 | +0.13 [-0.07, +0.33] |
| Primary encoders | split-42 | 8 | tuned | R | 71.47 | 76.49 | +1.11 [+0.99, +1.24] |
| Primary encoders | split-42 | 8 | tuned | LC | 70.74 | 75.84 | +0.38 [+0.19, +0.57] |
| Primary encoders | split-42 | 8 | tuned | LR | 71.65 | 76.68 | +1.29 [+1.14, +1.43] |
| Primary encoders | split-42 | 8 | tuned | CR | 71.49 | 76.50 | +1.13 [+0.95, +1.32] |
| Primary encoders | split-42 | 8 | tuned | LCR | 71.71 | 76.71 | +1.35 [+1.22, +1.48] |
| Primary encoders | split-42 | 8 | latency_matched | A | 70.36 | 75.74 | +0.00 [+0.00, +0.00] |
| Primary encoders | split-42 | 8 | latency_matched | L | 70.70 | 75.91 | +0.35 [+0.21, +0.48] |
| Primary encoders | split-42 | 8 | latency_matched | C | 70.49 | 75.73 | +0.13 [-0.07, +0.33] |
| Primary encoders | split-42 | 8 | latency_matched | R | 71.47 | 76.49 | +1.11 [+0.99, +1.24] |
| Primary encoders | split-42 | 8 | latency_matched | LC | 70.80 | 75.88 | +0.44 [+0.33, +0.54] |
| Primary encoders | split-42 | 8 | latency_matched | LR | 71.51 | 76.50 | +1.16 [+1.09, +1.23] |
| Primary encoders | split-42 | 8 | latency_matched | CR | 71.48 | 76.46 | +1.13 [+0.98, +1.27] |
| Primary encoders | split-42 | 8 | latency_matched | LCR | 71.56 | 76.50 | +1.20 [+1.13, +1.28] |
| Primary encoders | split-991 | 8 | matched | A | 71.34 | 75.83 | +0.00 [+0.00, +0.00] |
| Primary encoders | split-991 | 8 | matched | L | 71.60 | 76.03 | +0.26 [+0.10, +0.42] |
| Primary encoders | split-991 | 8 | matched | C | 71.42 | 75.88 | +0.08 [-0.05, +0.22] |
| Primary encoders | split-991 | 8 | matched | R | 72.25 | 76.59 | +0.91 [+0.78, +1.05] |
| Primary encoders | split-991 | 8 | matched | LC | 71.67 | 76.06 | +0.33 [+0.14, +0.52] |
| Primary encoders | split-991 | 8 | matched | LR | 72.44 | 76.73 | +1.10 [+0.89, +1.31] |
| Primary encoders | split-991 | 8 | matched | CR | 72.37 | 76.63 | +1.03 [+0.88, +1.18] |
| Primary encoders | split-991 | 8 | matched | LCR | 72.49 | 76.75 | +1.15 [+0.85, +1.46] |
| Primary encoders | split-991 | 8 | tuned | A | 71.34 | 75.83 | +0.00 [+0.00, +0.00] |
| Primary encoders | split-991 | 8 | tuned | L | 71.47 | 75.92 | +0.13 [-0.06, +0.31] |
| Primary encoders | split-991 | 8 | tuned | C | 71.53 | 75.80 | +0.19 [-0.05, +0.43] |
| Primary encoders | split-991 | 8 | tuned | R | 72.32 | 76.67 | +0.98 [+0.80, +1.16] |
| Primary encoders | split-991 | 8 | tuned | LC | 71.73 | 75.93 | +0.40 [+0.24, +0.55] |
| Primary encoders | split-991 | 8 | tuned | LR | 72.39 | 76.83 | +1.05 [+0.86, +1.25] |
| Primary encoders | split-991 | 8 | tuned | CR | 72.38 | 76.70 | +1.04 [+0.93, +1.15] |
| Primary encoders | split-991 | 8 | tuned | LCR | 72.53 | 76.92 | +1.19 [+0.90, +1.49] |
| Primary encoders | split-991 | 8 | latency_matched | A | 71.34 | 75.83 | +0.00 [+0.00, +0.00] |
| Primary encoders | split-991 | 8 | latency_matched | L | 71.44 | 75.90 | +0.10 [-0.14, +0.34] |
| Primary encoders | split-991 | 8 | latency_matched | C | 71.53 | 75.80 | +0.19 [-0.05, +0.43] |
| Primary encoders | split-991 | 8 | latency_matched | R | 72.32 | 76.67 | +0.98 [+0.80, +1.16] |
| Primary encoders | split-991 | 8 | latency_matched | LC | 71.63 | 75.99 | +0.29 [+0.10, +0.48] |
| Primary encoders | split-991 | 8 | latency_matched | LR | 72.32 | 76.63 | +0.98 [+0.78, +1.18] |
| Primary encoders | split-991 | 8 | latency_matched | CR | 72.40 | 76.69 | +1.06 [+0.90, +1.22] |
| Primary encoders | split-991 | 8 | latency_matched | LCR | 72.44 | 76.69 | +1.11 [+0.90, +1.31] |
| Llama 11B | split-42 | 4 | matched | A | 73.00 | 77.81 | +0.00 [+0.00, +0.00] |
| Llama 11B | split-42 | 4 | matched | L | 73.10 | 77.89 | +0.10 [-0.11, +0.30] |
| Llama 11B | split-42 | 4 | matched | C | 72.97 | 77.78 | -0.03 [-0.20, +0.14] |
| Llama 11B | split-42 | 4 | matched | R | 73.78 | 78.22 | +0.78 [+0.67, +0.89] |
| Llama 11B | split-42 | 4 | matched | LC | 73.10 | 77.87 | +0.10 [-0.14, +0.34] |
| Llama 11B | split-42 | 4 | matched | LR | 73.96 | 78.34 | +0.95 [+0.68, +1.23] |
| Llama 11B | split-42 | 4 | matched | CR | 73.70 | 78.17 | +0.70 [+0.52, +0.87] |
| Llama 11B | split-42 | 4 | matched | LCR | 74.00 | 78.34 | +1.00 [+0.79, +1.20] |
| Llama 11B | split-42 | 4 | tuned | A | 73.00 | 77.81 | +0.00 [+0.00, +0.00] |
| Llama 11B | split-42 | 4 | tuned | L | 73.43 | 78.02 | +0.43 [+0.26, +0.61] |
| Llama 11B | split-42 | 4 | tuned | C | 72.97 | 77.58 | -0.03 [-0.29, +0.23] |
| Llama 11B | split-42 | 4 | tuned | R | 73.59 | 78.10 | +0.58 [+0.33, +0.84] |
| Llama 11B | split-42 | 4 | tuned | LC | 73.48 | 78.01 | +0.47 [+0.25, +0.70] |
| Llama 11B | split-42 | 4 | tuned | LR | 73.92 | 78.27 | +0.92 [+0.58, +1.26] |
| Llama 11B | split-42 | 4 | tuned | CR | 73.36 | 77.97 | +0.36 [+0.14, +0.58] |
| Llama 11B | split-42 | 4 | tuned | LCR | 73.90 | 78.27 | +0.90 [+0.52, +1.28] |
| Llama 11B | split-42 | 4 | latency_matched | A | 73.00 | 77.81 | +0.00 [+0.00, +0.00] |
| Llama 11B | split-42 | 4 | latency_matched | L | 73.43 | 78.02 | +0.43 [+0.26, +0.61] |
| Llama 11B | split-42 | 4 | latency_matched | C | 72.97 | 77.58 | -0.03 [-0.29, +0.23] |
| Llama 11B | split-42 | 4 | latency_matched | R | 73.59 | 78.10 | +0.58 [+0.33, +0.84] |
| Llama 11B | split-42 | 4 | latency_matched | LC | 73.49 | 78.03 | +0.49 [+0.24, +0.73] |
| Llama 11B | split-42 | 4 | latency_matched | LR | 73.76 | 78.27 | +0.76 [+0.51, +1.00] |
| Llama 11B | split-42 | 4 | latency_matched | CR | 73.58 | 78.10 | +0.57 [+0.32, +0.83] |
| Llama 11B | split-42 | 4 | latency_matched | LCR | 73.76 | 78.27 | +0.76 [+0.52, +1.00] |
| Llama 11B | split-991 | 4 | matched | A | 73.41 | 77.57 | +0.00 [+0.00, +0.00] |
| Llama 11B | split-991 | 4 | matched | L | 73.56 | 77.74 | +0.15 [-0.01, +0.31] |
| Llama 11B | split-991 | 4 | matched | C | 73.43 | 77.56 | +0.03 [-0.06, +0.12] |
| Llama 11B | split-991 | 4 | matched | R | 74.33 | 78.38 | +0.92 [+0.75, +1.10] |
| Llama 11B | split-991 | 4 | matched | LC | 73.62 | 77.71 | +0.21 [-0.03, +0.45] |
| Llama 11B | split-991 | 4 | matched | LR | 74.40 | 78.46 | +0.99 [+0.77, +1.21] |
| Llama 11B | split-991 | 4 | matched | CR | 74.37 | 78.38 | +0.97 [+0.79, +1.14] |
| Llama 11B | split-991 | 4 | matched | LCR | 74.48 | 78.48 | +1.08 [+0.91, +1.25] |
| Llama 11B | split-991 | 4 | tuned | A | 73.41 | 77.57 | +0.00 [+0.00, +0.00] |
| Llama 11B | split-991 | 4 | tuned | L | 73.68 | 77.67 | +0.28 [+0.03, +0.52] |
| Llama 11B | split-991 | 4 | tuned | C | 73.54 | 77.47 | +0.14 [-0.06, +0.33] |
| Llama 11B | split-991 | 4 | tuned | R | 74.21 | 78.40 | +0.80 [+0.59, +1.01] |
| Llama 11B | split-991 | 4 | tuned | LC | 73.80 | 77.75 | +0.40 [+0.14, +0.65] |
| Llama 11B | split-991 | 4 | tuned | LR | 74.53 | 78.58 | +1.13 [+0.85, +1.40] |
| Llama 11B | split-991 | 4 | tuned | CR | 74.11 | 78.30 | +0.71 [+0.46, +0.95] |
| Llama 11B | split-991 | 4 | tuned | LCR | 74.49 | 78.52 | +1.08 [+0.77, +1.40] |
| Llama 11B | split-991 | 4 | latency_matched | A | 73.41 | 77.57 | +0.00 [+0.00, +0.00] |
| Llama 11B | split-991 | 4 | latency_matched | L | 73.68 | 77.67 | +0.28 [+0.03, +0.52] |
| Llama 11B | split-991 | 4 | latency_matched | C | 73.54 | 77.47 | +0.14 [-0.06, +0.33] |
| Llama 11B | split-991 | 4 | latency_matched | R | 74.21 | 78.40 | +0.80 [+0.59, +1.01] |
| Llama 11B | split-991 | 4 | latency_matched | LC | 73.79 | 77.76 | +0.38 [+0.08, +0.69] |
| Llama 11B | split-991 | 4 | latency_matched | LR | 74.59 | 78.72 | +1.18 [+0.97, +1.39] |
| Llama 11B | split-991 | 4 | latency_matched | CR | 74.25 | 78.45 | +0.85 [+0.64, +1.05] |
| Llama 11B | split-991 | 4 | latency_matched | LCR | 74.56 | 78.69 | +1.15 [+0.97, +1.34] |

## Allowed versus deployed components

| Setting | Protocol | Allowed | Active | λL | λC | λR | Validation F1 % | Estimated add-on s |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| Movies / roberta-clip | matched | A | A | 0.00 | 0.00 | 0.00 | 51.47 | 0.0000 |
| Movies / roberta-clip | tuned | A | A | 0.00 | 0.00 | 0.00 | 51.47 | 0.0000 |
| Movies / roberta-clip | latency_matched | A | A | 0.00 | 0.00 | 0.00 | 51.47 | 0.0000 |
| Movies / roberta-clip | matched | L | L | 0.25 | 0.00 | 0.00 | 51.18 | 0.0087 |
| Movies / roberta-clip | tuned | L | L | 0.25 | 0.00 | 0.00 | 51.80 | 0.0023 |
| Movies / roberta-clip | latency_matched | L | L | 0.25 | 0.00 | 0.00 | 51.80 | 0.0023 |
| Movies / roberta-clip | matched | C | C | 0.00 | 0.25 | 0.00 | 51.45 | 0.0029 |
| Movies / roberta-clip | tuned | C | C | 0.00 | 0.50 | 0.00 | 52.05 | 0.0396 |
| Movies / roberta-clip | latency_matched | C | C | 0.00 | 0.50 | 0.00 | 52.05 | 0.0396 |
| Movies / roberta-clip | matched | R | R | 0.00 | 0.00 | 0.50 | 52.45 | 0.1485 |
| Movies / roberta-clip | tuned | R | R | 0.00 | 0.00 | 1.00 | 53.77 | 0.1485 |
| Movies / roberta-clip | latency_matched | R | R | 0.00 | 0.00 | 1.00 | 53.77 | 0.1485 |
| Movies / roberta-clip | matched | LC | LC | 0.25 | 0.25 | 0.00 | 51.46 | 0.0116 |
| Movies / roberta-clip | tuned | LC | LC | 0.75 | 0.25 | 0.00 | 52.33 | 0.0125 |
| Movies / roberta-clip | latency_matched | LC | LC | 0.75 | 0.25 | 0.00 | 52.33 | 0.0125 |
| Movies / roberta-clip | matched | LR | LR | 0.25 | 0.00 | 0.50 | 53.23 | 0.1572 |
| Movies / roberta-clip | tuned | LR | R | 0.00 | 0.00 | 1.00 | 53.77 | 0.1485 |
| Movies / roberta-clip | latency_matched | LR | R | 0.00 | 0.00 | 1.00 | 53.77 | 0.1485 |
| Movies / roberta-clip | matched | CR | CR | 0.00 | 0.25 | 0.50 | 53.10 | 0.1514 |
| Movies / roberta-clip | tuned | CR | R | 0.00 | 0.00 | 1.00 | 53.77 | 0.1485 |
| Movies / roberta-clip | latency_matched | CR | R | 0.00 | 0.00 | 1.00 | 53.77 | 0.1485 |
| Movies / roberta-clip | matched | LCR | LCR | 0.25 | 0.25 | 0.50 | 53.39 | 0.1601 |
| Movies / roberta-clip | tuned | LCR | R | 0.00 | 0.00 | 1.00 | 53.77 | 0.1485 |
| Movies / roberta-clip | latency_matched | LCR | R | 0.00 | 0.00 | 1.00 | 53.77 | 0.1485 |
| Toys / roberta-clip | matched | A | A | 0.00 | 0.00 | 0.00 | 74.63 | 0.0000 |
| Toys / roberta-clip | tuned | A | A | 0.00 | 0.00 | 0.00 | 74.63 | 0.0000 |
| Toys / roberta-clip | latency_matched | A | A | 0.00 | 0.00 | 0.00 | 74.63 | 0.0000 |
| Toys / roberta-clip | matched | L | L | 0.25 | 0.00 | 0.00 | 75.09 | 0.0045 |
| Toys / roberta-clip | tuned | L | L | 0.25 | 0.00 | 0.00 | 75.46 | 0.0158 |
| Toys / roberta-clip | latency_matched | L | L | 0.25 | 0.00 | 0.00 | 75.29 | 0.0087 |
| Toys / roberta-clip | matched | C | C | 0.00 | 0.25 | 0.00 | 74.89 | 0.0064 |
| Toys / roberta-clip | tuned | C | C | 0.00 | 0.25 | 0.00 | 75.08 | 0.0088 |
| Toys / roberta-clip | latency_matched | C | C | 0.00 | 0.25 | 0.00 | 75.08 | 0.0088 |
| Toys / roberta-clip | matched | R | R | 0.00 | 0.00 | 0.50 | 76.77 | 0.0147 |
| Toys / roberta-clip | tuned | R | R | 0.00 | 0.00 | 1.00 | 76.77 | 0.0145 |
| Toys / roberta-clip | latency_matched | R | R | 0.00 | 0.00 | 1.00 | 76.77 | 0.0145 |
| Toys / roberta-clip | matched | LC | LC | 0.25 | 0.25 | 0.00 | 75.30 | 0.0110 |
| Toys / roberta-clip | tuned | LC | LC | 0.25 | 0.25 | 0.00 | 75.78 | 0.0224 |
| Toys / roberta-clip | latency_matched | LC | LC | 0.25 | 0.15 | 0.00 | 75.40 | 0.0133 |
| Toys / roberta-clip | matched | LR | LR | 0.25 | 0.00 | 0.50 | 76.92 | 0.0192 |
| Toys / roberta-clip | tuned | LR | LR | 0.15 | 0.00 | 0.50 | 76.94 | 0.0192 |
| Toys / roberta-clip | latency_matched | LR | R | 0.00 | 0.00 | 1.00 | 76.77 | 0.0145 |
| Toys / roberta-clip | matched | CR | CR | 0.00 | 0.25 | 0.50 | 76.76 | 0.0212 |
| Toys / roberta-clip | tuned | CR | CR | 0.00 | 0.50 | 0.50 | 76.91 | 0.0522 |
| Toys / roberta-clip | latency_matched | CR | R | 0.00 | 0.00 | 1.00 | 76.77 | 0.0145 |
| Toys / roberta-clip | matched | LCR | LCR | 0.25 | 0.25 | 0.50 | 76.94 | 0.0257 |
| Toys / roberta-clip | tuned | LCR | LCR | 0.15 | 0.25 | 0.50 | 77.18 | 0.0257 |
| Toys / roberta-clip | latency_matched | LCR | R | 0.00 | 0.00 | 1.00 | 76.77 | 0.0145 |
| Grocery / roberta-clip | matched | A | A | 0.00 | 0.00 | 0.00 | 71.72 | 0.0000 |
| Grocery / roberta-clip | tuned | A | A | 0.00 | 0.00 | 0.00 | 71.72 | 0.0000 |
| Grocery / roberta-clip | latency_matched | A | A | 0.00 | 0.00 | 0.00 | 71.72 | 0.0000 |
| Grocery / roberta-clip | matched | L | L | 0.25 | 0.00 | 0.00 | 72.23 | 0.0085 |
| Grocery / roberta-clip | tuned | L | L | 0.50 | 0.00 | 0.00 | 72.64 | 0.0084 |
| Grocery / roberta-clip | latency_matched | L | L | 0.50 | 0.00 | 0.00 | 72.64 | 0.0084 |
| Grocery / roberta-clip | matched | C | C | 0.00 | 0.25 | 0.00 | 71.86 | 0.0084 |
| Grocery / roberta-clip | tuned | C | C | 0.00 | 1.00 | 0.00 | 72.20 | 0.0084 |
| Grocery / roberta-clip | latency_matched | C | C | 0.00 | 1.00 | 0.00 | 72.20 | 0.0084 |
| Grocery / roberta-clip | matched | R | R | 0.00 | 0.00 | 0.50 | 73.52 | 0.0129 |
| Grocery / roberta-clip | tuned | R | R | 0.00 | 0.00 | 1.00 | 73.68 | 0.0184 |
| Grocery / roberta-clip | latency_matched | R | R | 0.00 | 0.00 | 1.00 | 73.68 | 0.0184 |
| Grocery / roberta-clip | matched | LC | LC | 0.25 | 0.25 | 0.00 | 72.27 | 0.0169 |
| Grocery / roberta-clip | tuned | LC | LC | 0.50 | 0.15 | 0.00 | 72.81 | 0.0168 |
| Grocery / roberta-clip | latency_matched | LC | LC | 0.50 | 0.15 | 0.00 | 72.81 | 0.0168 |
| Grocery / roberta-clip | matched | LR | LR | 0.25 | 0.00 | 0.50 | 74.39 | 0.0214 |
| Grocery / roberta-clip | tuned | LR | LR | 0.25 | 0.00 | 0.75 | 74.49 | 0.0213 |
| Grocery / roberta-clip | latency_matched | LR | R | 0.00 | 0.00 | 1.00 | 73.68 | 0.0184 |
| Grocery / roberta-clip | matched | CR | CR | 0.00 | 0.25 | 0.50 | 73.46 | 0.0213 |
| Grocery / roberta-clip | tuned | CR | CR | 0.00 | 0.15 | 0.75 | 73.70 | 0.0268 |
| Grocery / roberta-clip | latency_matched | CR | R | 0.00 | 0.00 | 1.00 | 73.68 | 0.0184 |
| Grocery / roberta-clip | matched | LCR | LCR | 0.25 | 0.25 | 0.50 | 74.17 | 0.0298 |
| Grocery / roberta-clip | tuned | LCR | LR | 0.25 | 0.00 | 0.75 | 74.49 | 0.0213 |
| Grocery / roberta-clip | latency_matched | LCR | R | 0.00 | 0.00 | 1.00 | 73.68 | 0.0184 |
| Reddit-M / roberta-clip | matched | A | A | 0.00 | 0.00 | 0.00 | 81.59 | 0.0000 |
| Reddit-M / roberta-clip | tuned | A | A | 0.00 | 0.00 | 0.00 | 81.59 | 0.0000 |
| Reddit-M / roberta-clip | latency_matched | A | A | 0.00 | 0.00 | 0.00 | 81.59 | 0.0000 |
| Reddit-M / roberta-clip | matched | L | L | 0.25 | 0.00 | 0.00 | 81.75 | 0.0355 |
| Reddit-M / roberta-clip | tuned | L | L | 0.25 | 0.00 | 0.00 | 81.78 | 0.0135 |
| Reddit-M / roberta-clip | latency_matched | L | L | 0.25 | 0.00 | 0.00 | 81.78 | 0.0135 |
| Reddit-M / roberta-clip | matched | C | C | 0.00 | 0.25 | 0.00 | 81.90 | 0.0268 |
| Reddit-M / roberta-clip | tuned | C | C | 0.00 | 0.75 | 0.00 | 82.04 | 0.0268 |
| Reddit-M / roberta-clip | latency_matched | C | C | 0.00 | 0.75 | 0.00 | 82.04 | 0.0268 |
| Reddit-M / roberta-clip | matched | R | R | 0.00 | 0.00 | 0.50 | 81.88 | 0.1055 |
| Reddit-M / roberta-clip | tuned | R | R | 0.00 | 0.00 | 1.00 | 81.90 | 0.1103 |
| Reddit-M / roberta-clip | latency_matched | R | R | 0.00 | 0.00 | 1.00 | 81.90 | 0.1103 |
| Reddit-M / roberta-clip | matched | LC | LC | 0.25 | 0.25 | 0.00 | 82.03 | 0.0622 |
| Reddit-M / roberta-clip | tuned | LC | LC | 0.25 | 0.75 | 0.00 | 82.13 | 0.0622 |
| Reddit-M / roberta-clip | latency_matched | LC | LC | 0.25 | 0.75 | 0.00 | 82.13 | 0.0622 |
| Reddit-M / roberta-clip | matched | LR | LR | 0.25 | 0.00 | 0.50 | 81.93 | 0.1410 |
| Reddit-M / roberta-clip | tuned | LR | LR | 0.15 | 0.00 | 0.75 | 81.96 | 0.1457 |
| Reddit-M / roberta-clip | latency_matched | LR | R | 0.00 | 0.00 | 1.00 | 81.90 | 0.1103 |
| Reddit-M / roberta-clip | matched | CR | CR | 0.00 | 0.25 | 0.50 | 82.00 | 0.1323 |
| Reddit-M / roberta-clip | tuned | CR | CR | 0.00 | 0.75 | 0.15 | 82.10 | 1.6329 |
| Reddit-M / roberta-clip | latency_matched | CR | C | 0.00 | 0.75 | 0.00 | 82.04 | 0.0268 |
| Reddit-M / roberta-clip | matched | LCR | LCR | 0.25 | 0.25 | 0.50 | 82.08 | 0.1677 |
| Reddit-M / roberta-clip | tuned | LCR | LCR | 0.25 | 0.50 | 0.25 | 82.17 | 0.1677 |
| Reddit-M / roberta-clip | latency_matched | LCR | LC | 0.25 | 0.75 | 0.00 | 82.13 | 0.0622 |
| Movies / qwen | matched | A | A | 0.00 | 0.00 | 0.00 | 50.41 | 0.0000 |
| Movies / qwen | tuned | A | A | 0.00 | 0.00 | 0.00 | 50.41 | 0.0000 |
| Movies / qwen | latency_matched | A | A | 0.00 | 0.00 | 0.00 | 50.41 | 0.0000 |
| Movies / qwen | matched | L | L | 0.25 | 0.00 | 0.00 | 51.17 | 0.0034 |
| Movies / qwen | tuned | L | L | 0.50 | 0.00 | 0.00 | 51.57 | 0.0034 |
| Movies / qwen | latency_matched | L | L | 0.50 | 0.00 | 0.00 | 51.57 | 0.0034 |
| Movies / qwen | matched | C | C | 0.00 | 0.25 | 0.00 | 50.42 | 0.0355 |
| Movies / qwen | tuned | C | C | 0.00 | 0.50 | 0.00 | 50.98 | 0.0057 |
| Movies / qwen | latency_matched | C | C | 0.00 | 0.50 | 0.00 | 50.98 | 0.0057 |
| Movies / qwen | matched | R | R | 0.00 | 0.00 | 0.50 | 54.15 | 0.0140 |
| Movies / qwen | tuned | R | R | 0.00 | 0.00 | 0.50 | 54.15 | 0.0140 |
| Movies / qwen | latency_matched | R | R | 0.00 | 0.00 | 0.50 | 54.15 | 0.0140 |
| Movies / qwen | matched | LC | LC | 0.25 | 0.25 | 0.00 | 50.75 | 0.0390 |
| Movies / qwen | tuned | LC | LC | 0.25 | 0.15 | 0.00 | 51.61 | 0.0149 |
| Movies / qwen | latency_matched | LC | L | 0.50 | 0.00 | 0.00 | 51.57 | 0.0034 |
| Movies / qwen | matched | LR | LR | 0.25 | 0.00 | 0.50 | 54.83 | 0.0174 |
| Movies / qwen | tuned | LR | LR | 0.15 | 0.00 | 0.50 | 54.85 | 0.0170 |
| Movies / qwen | latency_matched | LR | R | 0.00 | 0.00 | 0.50 | 54.15 | 0.0140 |
| Movies / qwen | matched | CR | CR | 0.00 | 0.25 | 0.50 | 54.06 | 0.0495 |
| Movies / qwen | tuned | CR | CR | 0.00 | 0.50 | 0.50 | 54.25 | 0.0495 |
| Movies / qwen | latency_matched | CR | R | 0.00 | 0.00 | 0.50 | 54.15 | 0.0140 |
| Movies / qwen | matched | LCR | LCR | 0.25 | 0.25 | 0.50 | 54.67 | 0.0529 |
| Movies / qwen | tuned | LCR | LCR | 0.25 | 0.15 | 0.50 | 55.13 | 0.0229 |
| Movies / qwen | latency_matched | LCR | R | 0.00 | 0.00 | 0.50 | 54.15 | 0.0140 |
| Toys / qwen | matched | A | A | 0.00 | 0.00 | 0.00 | 78.32 | 0.0000 |
| Toys / qwen | tuned | A | A | 0.00 | 0.00 | 0.00 | 78.32 | 0.0000 |
| Toys / qwen | latency_matched | A | A | 0.00 | 0.00 | 0.00 | 78.32 | 0.0000 |
| Toys / qwen | matched | L | L | 0.25 | 0.00 | 0.00 | 78.74 | 0.0033 |
| Toys / qwen | tuned | L | L | 0.50 | 0.00 | 0.00 | 79.18 | 0.0096 |
| Toys / qwen | latency_matched | L | L | 0.50 | 0.00 | 0.00 | 79.18 | 0.0096 |
| Toys / qwen | matched | C | C | 0.00 | 0.25 | 0.00 | 78.71 | 0.0082 |
| Toys / qwen | tuned | C | C | 0.00 | 0.25 | 0.00 | 78.71 | 0.0082 |
| Toys / qwen | latency_matched | C | C | 0.00 | 0.25 | 0.00 | 78.71 | 0.0082 |
| Toys / qwen | matched | R | R | 0.00 | 0.00 | 0.50 | 80.11 | 0.0138 |
| Toys / qwen | tuned | R | R | 0.00 | 0.00 | 0.50 | 80.11 | 0.0138 |
| Toys / qwen | latency_matched | R | R | 0.00 | 0.00 | 0.50 | 80.11 | 0.0138 |
| Toys / qwen | matched | LC | LC | 0.25 | 0.25 | 0.00 | 78.93 | 0.0115 |
| Toys / qwen | tuned | LC | LC | 0.50 | 0.25 | 0.00 | 79.34 | 0.0478 |
| Toys / qwen | latency_matched | LC | LC | 0.50 | 0.50 | 0.00 | 79.31 | 0.0088 |
| Toys / qwen | matched | LR | LR | 0.25 | 0.00 | 0.50 | 80.18 | 0.0171 |
| Toys / qwen | tuned | LR | LR | 0.25 | 0.00 | 0.75 | 80.42 | 0.0173 |
| Toys / qwen | latency_matched | LR | R | 0.00 | 0.00 | 0.50 | 80.11 | 0.0138 |
| Toys / qwen | matched | CR | CR | 0.00 | 0.25 | 0.50 | 80.28 | 0.0221 |
| Toys / qwen | tuned | CR | CR | 0.00 | 0.25 | 0.75 | 80.31 | 0.0223 |
| Toys / qwen | latency_matched | CR | R | 0.00 | 0.00 | 0.50 | 80.11 | 0.0138 |
| Toys / qwen | matched | LCR | LCR | 0.25 | 0.25 | 0.50 | 80.26 | 0.0253 |
| Toys / qwen | tuned | LCR | LCR | 0.15 | 0.25 | 0.50 | 80.50 | 0.0253 |
| Toys / qwen | latency_matched | LCR | R | 0.00 | 0.00 | 0.50 | 80.11 | 0.0138 |
| Grocery / qwen | matched | A | A | 0.00 | 0.00 | 0.00 | 76.08 | 0.0000 |
| Grocery / qwen | tuned | A | A | 0.00 | 0.00 | 0.00 | 76.08 | 0.0000 |
| Grocery / qwen | latency_matched | A | A | 0.00 | 0.00 | 0.00 | 76.08 | 0.0000 |
| Grocery / qwen | matched | L | L | 0.25 | 0.00 | 0.00 | 76.61 | 0.0075 |
| Grocery / qwen | tuned | L | L | 0.50 | 0.00 | 0.00 | 78.32 | 0.0069 |
| Grocery / qwen | latency_matched | L | L | 0.50 | 0.00 | 0.00 | 78.32 | 0.0069 |
| Grocery / qwen | matched | C | C | 0.00 | 0.25 | 0.00 | 76.10 | 0.0337 |
| Grocery / qwen | tuned | C | C | 0.00 | 0.50 | 0.00 | 76.44 | 0.0025 |
| Grocery / qwen | latency_matched | C | C | 0.00 | 0.50 | 0.00 | 76.44 | 0.0025 |
| Grocery / qwen | matched | R | R | 0.00 | 0.00 | 0.50 | 77.29 | 0.1452 |
| Grocery / qwen | tuned | R | R | 0.00 | 0.00 | 1.00 | 77.96 | 0.0171 |
| Grocery / qwen | latency_matched | R | R | 0.00 | 0.00 | 1.00 | 77.96 | 0.0171 |
| Grocery / qwen | matched | LC | LC | 0.25 | 0.25 | 0.00 | 76.52 | 0.0412 |
| Grocery / qwen | tuned | LC | LC | 0.50 | 0.15 | 0.00 | 78.40 | 0.0096 |
| Grocery / qwen | latency_matched | LC | LC | 0.50 | 0.15 | 0.00 | 78.40 | 0.0096 |
| Grocery / qwen | matched | LR | LR | 0.25 | 0.00 | 0.50 | 77.91 | 0.1526 |
| Grocery / qwen | tuned | LR | LR | 0.25 | 0.00 | 0.75 | 79.54 | 0.0190 |
| Grocery / qwen | latency_matched | LR | L | 0.50 | 0.00 | 0.00 | 78.32 | 0.0069 |
| Grocery / qwen | matched | CR | CR | 0.00 | 0.25 | 0.50 | 77.44 | 0.1789 |
| Grocery / qwen | tuned | CR | R | 0.00 | 0.00 | 1.00 | 77.96 | 0.0171 |
| Grocery / qwen | latency_matched | CR | R | 0.00 | 0.00 | 1.00 | 77.96 | 0.0171 |
| Grocery / qwen | matched | LCR | LCR | 0.25 | 0.25 | 0.50 | 78.05 | 0.1864 |
| Grocery / qwen | tuned | LCR | LR | 0.25 | 0.00 | 0.75 | 79.54 | 0.0190 |
| Grocery / qwen | latency_matched | LCR | LC | 0.50 | 0.15 | 0.00 | 78.40 | 0.0096 |
| Reddit-M / qwen | matched | A | A | 0.00 | 0.00 | 0.00 | 81.88 | 0.0000 |
| Reddit-M / qwen | tuned | A | A | 0.00 | 0.00 | 0.00 | 81.88 | 0.0000 |
| Reddit-M / qwen | latency_matched | A | A | 0.00 | 0.00 | 0.00 | 81.88 | 0.0000 |
| Reddit-M / qwen | matched | L | L | 0.25 | 0.00 | 0.00 | 82.22 | 0.0339 |
| Reddit-M / qwen | tuned | L | L | 0.50 | 0.00 | 0.00 | 82.36 | 0.0339 |
| Reddit-M / qwen | latency_matched | L | L | 0.50 | 0.00 | 0.00 | 82.36 | 0.0339 |
| Reddit-M / qwen | matched | C | C | 0.00 | 0.25 | 0.00 | 82.17 | 0.0445 |
| Reddit-M / qwen | tuned | C | C | 0.00 | 0.50 | 0.00 | 82.23 | 0.0264 |
| Reddit-M / qwen | latency_matched | C | C | 0.00 | 0.50 | 0.00 | 82.23 | 0.0264 |
| Reddit-M / qwen | matched | R | R | 0.00 | 0.00 | 0.50 | 82.08 | 0.1099 |
| Reddit-M / qwen | tuned | R | R | 0.00 | 0.00 | 0.50 | 82.08 | 0.1099 |
| Reddit-M / qwen | latency_matched | R | R | 0.00 | 0.00 | 0.50 | 82.08 | 0.1099 |
| Reddit-M / qwen | matched | LC | LC | 0.25 | 0.25 | 0.00 | 82.49 | 0.0783 |
| Reddit-M / qwen | tuned | LC | LC | 0.50 | 0.50 | 0.00 | 82.69 | 0.0783 |
| Reddit-M / qwen | latency_matched | LC | LC | 0.50 | 0.50 | 0.00 | 82.69 | 0.0783 |
| Reddit-M / qwen | matched | LR | LR | 0.25 | 0.00 | 0.50 | 82.46 | 0.1437 |
| Reddit-M / qwen | tuned | LR | LR | 0.50 | 0.00 | 0.50 | 82.58 | 0.1437 |
| Reddit-M / qwen | latency_matched | LR | L | 0.50 | 0.00 | 0.00 | 82.36 | 0.0339 |
| Reddit-M / qwen | matched | CR | CR | 0.00 | 0.25 | 0.50 | 82.34 | 0.1544 |
| Reddit-M / qwen | tuned | CR | CR | 0.00 | 0.50 | 0.50 | 82.38 | 0.1363 |
| Reddit-M / qwen | latency_matched | CR | C | 0.00 | 0.50 | 0.00 | 82.23 | 0.0264 |
| Reddit-M / qwen | matched | LCR | LCR | 0.25 | 0.25 | 0.50 | 82.62 | 0.1882 |
| Reddit-M / qwen | tuned | LCR | LCR | 0.25 | 0.25 | 0.50 | 82.72 | 0.1699 |
| Reddit-M / qwen | latency_matched | LCR | LC | 0.50 | 0.50 | 0.00 | 82.69 | 0.0783 |
| Movies / llama11b | matched | A | A | 0.00 | 0.00 | 0.00 | 55.34 | 0.0000 |
| Movies / llama11b | tuned | A | A | 0.00 | 0.00 | 0.00 | 55.34 | 0.0000 |
| Movies / llama11b | latency_matched | A | A | 0.00 | 0.00 | 0.00 | 55.34 | 0.0000 |
| Movies / llama11b | matched | L | L | 0.25 | 0.00 | 0.00 | 55.86 | 0.0083 |
| Movies / llama11b | tuned | L | L | 0.25 | 0.00 | 0.00 | 55.91 | 0.0077 |
| Movies / llama11b | latency_matched | L | L | 0.25 | 0.00 | 0.00 | 55.91 | 0.0077 |
| Movies / llama11b | matched | C | C | 0.00 | 0.25 | 0.00 | 55.89 | 0.0084 |
| Movies / llama11b | tuned | C | C | 0.00 | 0.50 | 0.00 | 56.23 | 0.0058 |
| Movies / llama11b | latency_matched | C | C | 0.00 | 0.50 | 0.00 | 56.23 | 0.0058 |
| Movies / llama11b | matched | R | R | 0.00 | 0.00 | 0.50 | 56.71 | 0.0195 |
| Movies / llama11b | tuned | R | R | 0.00 | 0.00 | 0.75 | 56.90 | 0.0225 |
| Movies / llama11b | latency_matched | R | R | 0.00 | 0.00 | 0.75 | 56.90 | 0.0225 |
| Movies / llama11b | matched | LC | LC | 0.25 | 0.25 | 0.00 | 56.29 | 0.0166 |
| Movies / llama11b | tuned | LC | LC | 0.15 | 0.25 | 0.00 | 56.51 | 0.0141 |
| Movies / llama11b | latency_matched | LC | LC | 0.15 | 0.25 | 0.00 | 56.51 | 0.0141 |
| Movies / llama11b | matched | LR | LR | 0.25 | 0.00 | 0.50 | 56.90 | 0.0278 |
| Movies / llama11b | tuned | LR | LR | 0.25 | 0.00 | 0.75 | 57.54 | 0.0278 |
| Movies / llama11b | latency_matched | LR | LR | 0.15 | 0.00 | 0.50 | 56.96 | 0.0197 |
| Movies / llama11b | matched | CR | CR | 0.00 | 0.25 | 0.50 | 56.72 | 0.0279 |
| Movies / llama11b | tuned | CR | CR | 0.00 | 0.25 | 0.75 | 57.30 | 0.0251 |
| Movies / llama11b | latency_matched | CR | R | 0.00 | 0.00 | 0.75 | 56.90 | 0.0225 |
| Movies / llama11b | matched | LCR | LCR | 0.25 | 0.25 | 0.50 | 56.89 | 0.0362 |
| Movies / llama11b | tuned | LCR | LR | 0.25 | 0.00 | 0.75 | 57.54 | 0.0278 |
| Movies / llama11b | latency_matched | LCR | LR | 0.15 | 0.00 | 0.50 | 56.96 | 0.0197 |
| Toys / llama11b | matched | A | A | 0.00 | 0.00 | 0.00 | 79.01 | 0.0000 |
| Toys / llama11b | tuned | A | A | 0.00 | 0.00 | 0.00 | 79.01 | 0.0000 |
| Toys / llama11b | latency_matched | A | A | 0.00 | 0.00 | 0.00 | 79.01 | 0.0000 |
| Toys / llama11b | matched | L | L | 0.25 | 0.00 | 0.00 | 79.77 | 0.0156 |
| Toys / llama11b | tuned | L | L | 0.25 | 0.00 | 0.00 | 79.77 | 0.0156 |
| Toys / llama11b | latency_matched | L | L | 0.25 | 0.00 | 0.00 | 79.77 | 0.0156 |
| Toys / llama11b | matched | C | C | 0.00 | 0.25 | 0.00 | 78.99 | 0.0140 |
| Toys / llama11b | tuned | C | C | 0.00 | 0.50 | 0.00 | 79.39 | 0.0085 |
| Toys / llama11b | latency_matched | C | C | 0.00 | 0.50 | 0.00 | 79.39 | 0.0085 |
| Toys / llama11b | matched | R | R | 0.00 | 0.00 | 0.50 | 79.85 | 0.0270 |
| Toys / llama11b | tuned | R | R | 0.00 | 0.00 | 1.00 | 80.18 | 0.0227 |
| Toys / llama11b | latency_matched | R | R | 0.00 | 0.00 | 1.00 | 80.18 | 0.0227 |
| Toys / llama11b | matched | LC | LC | 0.25 | 0.25 | 0.00 | 79.66 | 0.0297 |
| Toys / llama11b | tuned | LC | LC | 0.25 | 0.15 | 0.00 | 79.82 | 0.0241 |
| Toys / llama11b | latency_matched | LC | LC | 0.25 | 0.15 | 0.00 | 79.78 | 0.0225 |
| Toys / llama11b | matched | LR | LR | 0.25 | 0.00 | 0.50 | 80.31 | 0.0426 |
| Toys / llama11b | tuned | LR | LR | 0.15 | 0.00 | 0.75 | 80.50 | 0.0426 |
| Toys / llama11b | latency_matched | LR | R | 0.00 | 0.00 | 1.00 | 80.18 | 0.0227 |
| Toys / llama11b | matched | CR | CR | 0.00 | 0.25 | 0.50 | 79.96 | 0.0410 |
| Toys / llama11b | tuned | CR | CR | 0.00 | 0.25 | 0.75 | 80.43 | 0.0338 |
| Toys / llama11b | latency_matched | CR | R | 0.00 | 0.00 | 1.00 | 80.18 | 0.0227 |
| Toys / llama11b | matched | LCR | LCR | 0.25 | 0.25 | 0.50 | 80.24 | 0.0567 |
| Toys / llama11b | tuned | LCR | LR | 0.15 | 0.00 | 0.75 | 80.50 | 0.0426 |
| Toys / llama11b | latency_matched | LCR | R | 0.00 | 0.00 | 1.00 | 80.18 | 0.0227 |
| Grocery / llama11b | matched | A | A | 0.00 | 0.00 | 0.00 | 77.27 | 0.0000 |
| Grocery / llama11b | tuned | A | A | 0.00 | 0.00 | 0.00 | 77.27 | 0.0000 |
| Grocery / llama11b | latency_matched | A | A | 0.00 | 0.00 | 0.00 | 77.27 | 0.0000 |
| Grocery / llama11b | matched | L | L | 0.25 | 0.00 | 0.00 | 78.43 | 0.0075 |
| Grocery / llama11b | tuned | L | L | 0.75 | 0.00 | 0.00 | 79.47 | 0.0075 |
| Grocery / llama11b | latency_matched | L | L | 0.75 | 0.00 | 0.00 | 79.47 | 0.0075 |
| Grocery / llama11b | matched | C | C | 0.00 | 0.25 | 0.00 | 77.39 | 0.0076 |
| Grocery / llama11b | tuned | C | C | 0.00 | 1.00 | 0.00 | 77.89 | 0.0059 |
| Grocery / llama11b | latency_matched | C | C | 0.00 | 1.00 | 0.00 | 77.89 | 0.0059 |
| Grocery / llama11b | matched | R | R | 0.00 | 0.00 | 0.50 | 79.09 | 0.0171 |
| Grocery / llama11b | tuned | R | R | 0.00 | 0.00 | 1.00 | 79.77 | 0.0124 |
| Grocery / llama11b | latency_matched | R | R | 0.00 | 0.00 | 1.00 | 79.77 | 0.0124 |
| Grocery / llama11b | matched | LC | LC | 0.25 | 0.25 | 0.00 | 78.63 | 0.0151 |
| Grocery / llama11b | tuned | LC | LC | 0.75 | 0.15 | 0.00 | 79.50 | 0.0344 |
| Grocery / llama11b | latency_matched | LC | L | 0.75 | 0.00 | 0.00 | 79.47 | 0.0075 |
| Grocery / llama11b | matched | LR | LR | 0.25 | 0.00 | 0.50 | 80.33 | 0.0246 |
| Grocery / llama11b | tuned | LR | LR | 0.25 | 0.00 | 0.75 | 80.68 | 0.0199 |
| Grocery / llama11b | latency_matched | LR | R | 0.00 | 0.00 | 1.00 | 79.77 | 0.0124 |
| Grocery / llama11b | matched | CR | CR | 0.00 | 0.25 | 0.50 | 79.52 | 0.0247 |
| Grocery / llama11b | tuned | CR | CR | 0.00 | 0.15 | 0.75 | 79.80 | 0.0231 |
| Grocery / llama11b | latency_matched | CR | R | 0.00 | 0.00 | 1.00 | 79.77 | 0.0124 |
| Grocery / llama11b | matched | LCR | LCR | 0.25 | 0.25 | 0.50 | 80.29 | 0.0322 |
| Grocery / llama11b | tuned | LCR | LCR | 0.25 | 0.25 | 0.50 | 80.74 | 0.0276 |
| Grocery / llama11b | latency_matched | LCR | R | 0.00 | 0.00 | 1.00 | 79.77 | 0.0124 |
| Reddit-M / llama11b | matched | A | A | 0.00 | 0.00 | 0.00 | 82.52 | 0.0000 |
| Reddit-M / llama11b | tuned | A | A | 0.00 | 0.00 | 0.00 | 82.52 | 0.0000 |
| Reddit-M / llama11b | latency_matched | A | A | 0.00 | 0.00 | 0.00 | 82.52 | 0.0000 |
| Reddit-M / llama11b | matched | L | L | 0.25 | 0.00 | 0.00 | 82.70 | 0.0382 |
| Reddit-M / llama11b | tuned | L | L | 1.00 | 0.00 | 0.00 | 82.72 | 0.0382 |
| Reddit-M / llama11b | latency_matched | L | L | 1.00 | 0.00 | 0.00 | 82.72 | 0.0382 |
| Reddit-M / llama11b | matched | C | C | 0.00 | 0.25 | 0.00 | 82.65 | 0.0099 |
| Reddit-M / llama11b | tuned | C | C | 0.00 | 0.50 | 0.00 | 82.81 | 0.0453 |
| Reddit-M / llama11b | latency_matched | C | C | 0.00 | 0.50 | 0.00 | 82.81 | 0.0453 |
| Reddit-M / llama11b | matched | R | R | 0.00 | 0.00 | 0.50 | 82.73 | 0.2578 |
| Reddit-M / llama11b | tuned | R | R | 0.00 | 0.00 | 1.00 | 82.83 | 1.6049 |
| Reddit-M / llama11b | latency_matched | R | R | 0.00 | 0.00 | 1.00 | 82.83 | 1.6049 |
| Reddit-M / llama11b | matched | LC | LC | 0.25 | 0.25 | 0.00 | 82.78 | 0.0481 |
| Reddit-M / llama11b | tuned | LC | LC | 0.50 | 0.50 | 0.00 | 82.97 | 0.0835 |
| Reddit-M / llama11b | latency_matched | LC | LC | 0.50 | 0.50 | 0.00 | 82.97 | 0.0835 |
| Reddit-M / llama11b | matched | LR | LR | 0.25 | 0.00 | 0.50 | 82.86 | 0.2960 |
| Reddit-M / llama11b | tuned | LR | LR | 0.25 | 0.00 | 0.75 | 82.91 | 0.2922 |
| Reddit-M / llama11b | latency_matched | LR | LR | 0.25 | 0.00 | 0.75 | 82.91 | 0.2922 |
| Reddit-M / llama11b | matched | CR | CR | 0.00 | 0.25 | 0.50 | 82.84 | 0.2676 |
| Reddit-M / llama11b | tuned | CR | CR | 0.00 | 0.25 | 0.75 | 82.94 | 0.3031 |
| Reddit-M / llama11b | latency_matched | CR | CR | 0.00 | 0.25 | 0.75 | 82.94 | 0.3031 |
| Reddit-M / llama11b | matched | LCR | LCR | 0.25 | 0.25 | 0.50 | 82.96 | 0.3059 |
| Reddit-M / llama11b | tuned | LCR | LCR | 0.25 | 0.50 | 0.25 | 83.00 | 0.3059 |
| Reddit-M / llama11b | latency_matched | LCR | LCR | 0.25 | 0.50 | 0.25 | 83.00 | 0.3059 |

## Selection budget

| Setting | Allowed | Fusion recipes scored | Within Retrieval latency target | Target s |
| --- | --- | ---: | ---: | ---: |
| Movies / roberta-clip | A | 1 | 1 | 0.1485 |
| Movies / roberta-clip | L | 31 | 31 | 0.1485 |
| Movies / roberta-clip | C | 31 | 31 | 0.1485 |
| Movies / roberta-clip | R | 181 | 176 | 0.1485 |
| Movies / roberta-clip | LC | 529 | 529 | 0.1485 |
| Movies / roberta-clip | LR | 529 | 373 | 0.1485 |
| Movies / roberta-clip | CR | 529 | 373 | 0.1485 |
| Movies / roberta-clip | LCR | 5815 | 4063 | 0.1485 |
| Toys / roberta-clip | A | 1 | 1 | 0.0145 |
| Toys / roberta-clip | L | 31 | 16 | 0.0145 |
| Toys / roberta-clip | C | 31 | 21 | 0.0145 |
| Toys / roberta-clip | R | 181 | 31 | 0.0145 |
| Toys / roberta-clip | LC | 529 | 140 | 0.0145 |
| Toys / roberta-clip | LR | 612 | 21 | 0.0145 |
| Toys / roberta-clip | CR | 612 | 26 | 0.0145 |
| Toys / roberta-clip | LCR | 6696 | 145 | 0.0145 |
| Grocery / roberta-clip | A | 1 | 1 | 0.0184 |
| Grocery / roberta-clip | L | 31 | 31 | 0.0184 |
| Grocery / roberta-clip | C | 31 | 21 | 0.0184 |
| Grocery / roberta-clip | R | 181 | 86 | 0.0184 |
| Grocery / roberta-clip | LC | 529 | 363 | 0.0184 |
| Grocery / roberta-clip | LR | 612 | 98 | 0.0184 |
| Grocery / roberta-clip | CR | 612 | 62 | 0.0184 |
| Grocery / roberta-clip | LCR | 6696 | 456 | 0.0184 |
| Reddit-M / roberta-clip | A | 1 | 1 | 0.1103 |
| Reddit-M / roberta-clip | L | 31 | 31 | 0.1103 |
| Reddit-M / roberta-clip | C | 31 | 21 | 0.1103 |
| Reddit-M / roberta-clip | R | 181 | 101 | 0.1103 |
| Reddit-M / roberta-clip | LC | 529 | 363 | 0.1103 |
| Reddit-M / roberta-clip | LR | 612 | 51 | 0.1103 |
| Reddit-M / roberta-clip | CR | 612 | 41 | 0.1103 |
| Reddit-M / roberta-clip | LCR | 6696 | 383 | 0.1103 |
| Movies / qwen | A | 1 | 1 | 0.0140 |
| Movies / qwen | L | 31 | 31 | 0.0140 |
| Movies / qwen | C | 31 | 21 | 0.0140 |
| Movies / qwen | R | 181 | 11 | 0.0140 |
| Movies / qwen | LC | 529 | 233 | 0.0140 |
| Movies / qwen | LR | 529 | 41 | 0.0140 |
| Movies / qwen | CR | 529 | 31 | 0.0140 |
| Movies / qwen | LCR | 5815 | 243 | 0.0140 |
| Toys / qwen | A | 1 | 1 | 0.0138 |
| Toys / qwen | L | 31 | 31 | 0.0138 |
| Toys / qwen | C | 31 | 21 | 0.0138 |
| Toys / qwen | R | 181 | 16 | 0.0138 |
| Toys / qwen | LC | 529 | 207 | 0.0138 |
| Toys / qwen | LR | 529 | 36 | 0.0138 |
| Toys / qwen | CR | 529 | 26 | 0.0138 |
| Toys / qwen | LCR | 5815 | 212 | 0.0138 |
| Grocery / qwen | A | 1 | 1 | 0.0171 |
| Grocery / qwen | L | 31 | 31 | 0.0171 |
| Grocery / qwen | C | 31 | 21 | 0.0171 |
| Grocery / qwen | R | 181 | 96 | 0.0171 |
| Grocery / qwen | LC | 529 | 363 | 0.0171 |
| Grocery / qwen | LR | 612 | 103 | 0.0171 |
| Grocery / qwen | CR | 612 | 119 | 0.0171 |
| Grocery / qwen | LCR | 6696 | 593 | 0.0171 |
| Reddit-M / qwen | A | 1 | 1 | 0.1099 |
| Reddit-M / qwen | L | 31 | 31 | 0.1099 |
| Reddit-M / qwen | C | 31 | 21 | 0.1099 |
| Reddit-M / qwen | R | 181 | 91 | 0.1099 |
| Reddit-M / qwen | LC | 529 | 363 | 0.1099 |
| Reddit-M / qwen | LR | 529 | 46 | 0.1099 |
| Reddit-M / qwen | CR | 529 | 36 | 0.1099 |
| Reddit-M / qwen | LCR | 5815 | 378 | 0.1099 |
| Movies / llama11b | A | 1 | 1 | 0.0225 |
| Movies / llama11b | L | 31 | 31 | 0.0225 |
| Movies / llama11b | C | 31 | 21 | 0.0225 |
| Movies / llama11b | R | 181 | 71 | 0.0225 |
| Movies / llama11b | LC | 529 | 363 | 0.0225 |
| Movies / llama11b | LR | 529 | 98 | 0.0225 |
| Movies / llama11b | CR | 529 | 62 | 0.0225 |
| Movies / llama11b | LCR | 5815 | 476 | 0.0225 |
| Toys / llama11b | A | 1 | 1 | 0.0227 |
| Toys / llama11b | L | 31 | 31 | 0.0227 |
| Toys / llama11b | C | 31 | 31 | 0.0227 |
| Toys / llama11b | R | 181 | 46 | 0.0227 |
| Toys / llama11b | LC | 529 | 373 | 0.0227 |
| Toys / llama11b | LR | 529 | 41 | 0.0227 |
| Toys / llama11b | CR | 529 | 41 | 0.0227 |
| Toys / llama11b | LCR | 5815 | 383 | 0.0227 |
| Grocery / llama11b | A | 1 | 1 | 0.0124 |
| Grocery / llama11b | L | 31 | 31 | 0.0124 |
| Grocery / llama11b | C | 31 | 21 | 0.0124 |
| Grocery / llama11b | R | 181 | 51 | 0.0124 |
| Grocery / llama11b | LC | 529 | 194 | 0.0124 |
| Grocery / llama11b | LR | 529 | 41 | 0.0124 |
| Grocery / llama11b | CR | 529 | 31 | 0.0124 |
| Grocery / llama11b | LCR | 5815 | 204 | 0.0124 |
| Reddit-M / llama11b | A | 1 | 1 | 1.6049 |
| Reddit-M / llama11b | L | 31 | 31 | 1.6049 |
| Reddit-M / llama11b | C | 31 | 31 | 1.6049 |
| Reddit-M / llama11b | R | 181 | 141 | 1.6049 |
| Reddit-M / llama11b | LC | 529 | 529 | 1.6049 |
| Reddit-M / llama11b | LR | 529 | 368 | 1.6049 |
| Reddit-M / llama11b | CR | 529 | 368 | 1.6049 |
| Reddit-M / llama11b | LCR | 5815 | 4058 | 1.6049 |

## P01 ensemble controls

| Setting | Model | Members | Parameters | Macro-F1 % | Accuracy % | Forward s | Extra fit s |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Movies / roberta-clip | SIGN Single | 1 | 426420 | 47.12 | 54.19 | 0.003 | 0.00 |
| Movies / roberta-clip | SIGN x3 | 3 | 1279260 | 48.42 | 55.03 | 0.010 | 0.00 |
| Movies / roberta-clip | SIGN x6 | 6 | 2558520 | 48.68 | 55.05 | 0.017 | 6.20 |
| Movies / roberta-clip | Diverse Power x3 | 3 | 1114770 | 48.23 | 54.52 | 0.022 | 17.13 |
| Movies / roberta-clip | Diverse Mixed x3 | 3 | 1114770 | 45.92 | 53.40 | 0.022 | 0.00 |
| Movies / roberta-clip | SIGN x3 + Diverse Power x3 | 6 | 2394030 | 48.85 | 55.20 | 0.032 | 17.13 |
| Movies / roberta-clip | SIGN x3 + Diverse Mixed x3 | 6 | 2394030 | 48.23 | 55.18 | 0.032 | 0.00 |
| Toys / roberta-clip | SIGN Single | 1 | 424818 | 73.81 | 76.83 | 0.004 | 0.00 |
| Toys / roberta-clip | SIGN x3 | 3 | 1274454 | 74.19 | 77.13 | 0.015 | 0.00 |
| Toys / roberta-clip | SIGN x6 | 6 | 2548908 | 74.70 | 77.39 | 0.025 | 7.99 |
| Toys / roberta-clip | Diverse Power x3 | 3 | 1105164 | 73.68 | 76.47 | 0.024 | 19.56 |
| Toys / roberta-clip | Diverse Mixed x3 | 3 | 1105164 | 73.07 | 76.16 | 0.024 | 0.00 |
| Toys / roberta-clip | SIGN x3 + Diverse Power x3 | 6 | 2379618 | 74.44 | 77.20 | 0.039 | 19.56 |
| Toys / roberta-clip | SIGN x3 + Diverse Mixed x3 | 6 | 2379618 | 74.17 | 77.14 | 0.039 | 0.00 |
| Grocery / roberta-clip | SIGN Single | 1 | 426420 | 71.03 | 79.70 | 0.004 | 0.00 |
| Grocery / roberta-clip | SIGN x3 | 3 | 1279260 | 71.25 | 79.98 | 0.011 | 0.00 |
| Grocery / roberta-clip | SIGN x6 | 6 | 2558520 | 71.41 | 80.16 | 0.020 | 6.82 |
| Grocery / roberta-clip | Diverse Power x3 | 3 | 1114770 | 71.29 | 79.72 | 0.021 | 17.75 |
| Grocery / roberta-clip | Diverse Mixed x3 | 3 | 1114770 | 70.36 | 79.14 | 0.022 | 0.00 |
| Grocery / roberta-clip | SIGN x3 + Diverse Power x3 | 6 | 2394030 | 71.66 | 80.30 | 0.033 | 17.75 |
| Grocery / roberta-clip | SIGN x3 + Diverse Mixed x3 | 6 | 2394030 | 71.55 | 80.15 | 0.033 | 0.00 |
| Reddit-M / roberta-clip | SIGN Single | 1 | 450450 | 81.84 | 85.01 | 0.016 | 0.00 |
| Reddit-M / roberta-clip | SIGN x3 | 3 | 1351350 | 82.06 | 85.24 | 0.050 | 0.00 |
| Reddit-M / roberta-clip | SIGN x6 | 6 | 2702700 | 82.06 | 85.26 | 0.099 | 35.65 |
| Reddit-M / roberta-clip | Diverse Power x3 | 3 | 1258860 | 81.88 | 85.12 | 0.143 | 94.47 |
| Reddit-M / roberta-clip | Diverse Mixed x3 | 3 | 1258860 | 81.71 | 85.01 | 0.143 | 0.00 |
| Reddit-M / roberta-clip | SIGN x3 + Diverse Power x3 | 6 | 2610210 | 82.10 | 85.32 | 0.193 | 94.47 |
| Reddit-M / roberta-clip | SIGN x3 + Diverse Mixed x3 | 6 | 2610210 | 82.15 | 85.39 | 0.193 | 0.00 |
| Movies / qwen | SIGN Single | 1 | 426420 | 49.45 | 56.85 | 0.003 | 0.00 |
| Movies / qwen | SIGN x3 | 3 | 1279260 | 50.05 | 57.25 | 0.009 | 0.00 |
| Movies / qwen | SIGN x6 | 6 | 2558520 | 50.18 | 57.42 | 0.017 | 6.35 |
| Movies / qwen | Diverse Power x3 | 3 | 1114770 | 50.33 | 57.03 | 0.021 | 16.22 |
| Movies / qwen | Diverse Mixed x3 | 3 | 1114770 | 49.03 | 56.83 | 0.021 | 0.00 |
| Movies / qwen | SIGN x3 + Diverse Power x3 | 6 | 2394030 | 50.85 | 57.33 | 0.030 | 16.22 |
| Movies / qwen | SIGN x3 + Diverse Mixed x3 | 6 | 2394030 | 50.17 | 57.47 | 0.030 | 0.00 |
| Toys / qwen | SIGN Single | 1 | 424818 | 78.43 | 80.84 | 0.004 | 0.00 |
| Toys / qwen | SIGN x3 | 3 | 1274454 | 78.54 | 80.95 | 0.011 | 0.00 |
| Toys / qwen | SIGN x6 | 6 | 2548908 | 78.63 | 81.01 | 0.021 | 7.91 |
| Toys / qwen | Diverse Power x3 | 3 | 1105164 | 78.80 | 81.01 | 0.024 | 19.09 |
| Toys / qwen | Diverse Mixed x3 | 3 | 1105164 | 78.70 | 80.98 | 0.023 | 0.00 |
| Toys / qwen | SIGN x3 + Diverse Power x3 | 6 | 2379618 | 78.86 | 81.13 | 0.035 | 19.09 |
| Toys / qwen | SIGN x3 + Diverse Mixed x3 | 6 | 2379618 | 78.90 | 81.26 | 0.035 | 0.00 |
| Grocery / qwen | SIGN Single | 1 | 426420 | 75.22 | 83.37 | 0.003 | 0.00 |
| Grocery / qwen | SIGN x3 | 3 | 1279260 | 75.35 | 83.75 | 0.010 | 0.00 |
| Grocery / qwen | SIGN x6 | 6 | 2558520 | 75.36 | 83.84 | 0.019 | 6.71 |
| Grocery / qwen | Diverse Power x3 | 3 | 1114770 | 74.59 | 83.68 | 0.021 | 16.33 |
| Grocery / qwen | Diverse Mixed x3 | 3 | 1114770 | 75.19 | 83.72 | 0.021 | 0.00 |
| Grocery / qwen | SIGN x3 + Diverse Power x3 | 6 | 2394030 | 75.53 | 84.07 | 0.031 | 16.33 |
| Grocery / qwen | SIGN x3 + Diverse Mixed x3 | 6 | 2394030 | 75.94 | 84.05 | 0.031 | 0.00 |
| Reddit-M / qwen | SIGN Single | 1 | 450450 | 81.26 | 84.81 | 0.016 | 0.00 |
| Reddit-M / qwen | SIGN x3 | 3 | 1351350 | 81.47 | 84.98 | 0.050 | 0.00 |
| Reddit-M / qwen | SIGN x6 | 6 | 2702700 | 81.56 | 85.06 | 0.104 | 35.08 |
| Reddit-M / qwen | Diverse Power x3 | 3 | 1258860 | 81.54 | 85.10 | 0.143 | 94.27 |
| Reddit-M / qwen | Diverse Mixed x3 | 3 | 1258860 | 81.27 | 84.92 | 0.143 | 0.00 |
| Reddit-M / qwen | SIGN x3 + Diverse Power x3 | 6 | 2610210 | 81.78 | 85.27 | 0.193 | 94.27 |
| Reddit-M / qwen | SIGN x3 + Diverse Mixed x3 | 6 | 2610210 | 81.75 | 85.27 | 0.193 | 0.00 |
| Movies / llama11b | SIGN Single | 1 | 426420 | 51.75 | 57.37 | 0.003 | 0.00 |
| Movies / llama11b | SIGN x3 | 3 | 1279260 | 52.64 | 57.67 | 0.009 | 0.00 |
| Movies / llama11b | SIGN x6 | 6 | 2558520 | 52.61 | 57.70 | 0.018 | 6.06 |
| Movies / llama11b | Diverse Power x3 | 3 | 1114770 | 52.30 | 58.43 | 0.021 | 16.16 |
| Movies / llama11b | Diverse Mixed x3 | 3 | 1114770 | 52.19 | 58.30 | 0.021 | 0.00 |
| Movies / llama11b | SIGN x3 + Diverse Power x3 | 6 | 2394030 | 53.03 | 58.76 | 0.030 | 16.16 |
| Movies / llama11b | SIGN x3 + Diverse Mixed x3 | 6 | 2394030 | 52.86 | 58.77 | 0.030 | 0.00 |
| Toys / llama11b | SIGN Single | 1 | 152946 | 78.94 | 81.16 | 0.003 | 0.00 |
| Toys / llama11b | SIGN x3 | 3 | 458838 | 79.42 | 81.51 | 0.009 | 0.00 |
| Toys / llama11b | SIGN x6 | 6 | 917676 | 79.44 | 81.53 | 0.018 | 5.89 |
| Toys / llama11b | Diverse Power x3 | 3 | 346284 | 79.11 | 81.28 | 0.007 | 8.50 |
| Toys / llama11b | Diverse Mixed x3 | 3 | 346284 | 78.82 | 81.09 | 0.007 | 0.00 |
| Toys / llama11b | SIGN x3 + Diverse Power x3 | 6 | 805122 | 79.43 | 81.58 | 0.017 | 8.50 |
| Toys / llama11b | SIGN x3 + Diverse Mixed x3 | 6 | 805122 | 79.31 | 81.47 | 0.017 | 0.00 |
| Grocery / llama11b | SIGN Single | 1 | 341140 | 75.69 | 83.99 | 0.003 | 0.00 |
| Grocery / llama11b | SIGN x3 | 3 | 1023420 | 75.95 | 84.22 | 0.010 | 0.00 |
| Grocery / llama11b | SIGN x6 | 6 | 2046840 | 75.82 | 84.20 | 0.019 | 6.69 |
| Grocery / llama11b | Diverse Power x3 | 3 | 768978 | 76.17 | 84.52 | 0.016 | 13.21 |
| Grocery / llama11b | Diverse Mixed x3 | 3 | 768978 | 76.49 | 84.73 | 0.016 | 0.00 |
| Grocery / llama11b | SIGN x3 + Diverse Power x3 | 6 | 1792398 | 76.33 | 84.61 | 0.026 | 13.21 |
| Grocery / llama11b | SIGN x3 + Diverse Mixed x3 | 6 | 1792398 | 76.73 | 84.71 | 0.026 | 0.00 |
| Reddit-M / llama11b | SIGN Single | 1 | 450450 | 82.81 | 86.03 | 0.022 | 0.00 |
| Reddit-M / llama11b | SIGN x3 | 3 | 1351350 | 83.10 | 86.26 | 0.065 | 0.00 |
| Reddit-M / llama11b | SIGN x6 | 6 | 2702700 | 83.13 | 86.30 | 0.105 | 34.23 |
| Reddit-M / llama11b | Diverse Power x3 | 3 | 1258860 | 82.94 | 86.10 | 0.146 | 95.78 |
| Reddit-M / llama11b | Diverse Mixed x3 | 3 | 1258860 | 82.72 | 85.95 | 0.145 | 0.00 |
| Reddit-M / llama11b | SIGN x3 + Diverse Power x3 | 6 | 2610210 | 83.22 | 86.36 | 0.210 | 95.78 |
| Reddit-M / llama11b | SIGN x3 + Diverse Mixed x3 | 6 | 2610210 | 83.11 | 86.30 | 0.209 | 0.00 |

| Setting | Mixed x3 − Power x3 ΔF1 pp | SIGN x3 + Mixed − SIGN x3 + Power ΔF1 pp | Matching mixed − power ΔAcc. pp |
| --- | --- | --- | --- |
| Movies / roberta-clip | -2.31 [-3.11, -1.51] | -0.62 [-0.76, -0.48] | -0.02 [-0.23, +0.19] |
| Toys / roberta-clip | -0.60 [-0.79, -0.42] | -0.27 [-0.60, +0.06] | -0.06 [-0.32, +0.20] |
| Grocery / roberta-clip | -0.93 [-1.26, -0.60] | -0.12 [-0.50, +0.27] | -0.15 [-0.37, +0.08] |
| Reddit-M / roberta-clip | -0.17 [-0.28, -0.06] | +0.05 [-0.14, +0.24] | +0.07 [-0.05, +0.19] |
| Movies / qwen | -1.30 [-2.24, -0.35] | -0.69 [-0.94, -0.43] | +0.14 [-0.02, +0.31] |
| Toys / qwen | -0.10 [-0.42, +0.21] | +0.04 [-0.19, +0.27] | +0.13 [-0.05, +0.31] |
| Grocery / qwen | +0.61 [+0.10, +1.12] | +0.41 [+0.05, +0.77] | -0.02 [-0.20, +0.15] |
| Reddit-M / qwen | -0.27 [-0.32, -0.21] | -0.03 [-0.10, +0.05] | -0.01 [-0.08, +0.07] |
| Movies / llama11b | -0.11 [-0.92, +0.71] | -0.18 [-0.73, +0.38] | +0.01 [-0.22, +0.25] |
| Toys / llama11b | -0.29 [-0.74, +0.16] | -0.13 [-0.28, +0.02] | -0.10 [-0.22, +0.02] |
| Grocery / llama11b | +0.33 [-0.11, +0.76] | +0.40 [-0.04, +0.85] | +0.11 [-0.12, +0.33] |
| Reddit-M / llama11b | -0.22 [-0.44, -0.00] | -0.11 [-0.22, +0.00] | -0.06 [-0.17, +0.05] |

## Validation search cost

| Setting | Validation search seconds |
| --- | ---: |
| Movies / roberta-clip | 1097.54 |
| Toys / roberta-clip | 1294.55 |
| Grocery / roberta-clip | 1021.66 |
| Reddit-M / roberta-clip | 5683.32 |
| Movies / qwen | 1000.10 |
| Toys / qwen | 1194.88 |
| Grocery / qwen | 1008.14 |
| Reddit-M / qwen | 5663.21 |
| Movies / llama11b | 995.07 |
| Toys / llama11b | 921.17 |
| Grocery / llama11b | 940.38 |
| Reddit-M / llama11b | 3495.39 |

## Original Paper 1 replication

| Setting | Anchor F1 % | Original Clean + Retrieval F1 % | Accuracy % | ΔF1 vs anchor | ΔF1 vs fixed Retrieval | ΔF1 vs same blend without Clean |
| --- | ---: | ---: | ---: | --- | --- | --- |
| Movies / roberta-clip | 50.48 | 51.27 | 55.80 | +0.79 [+0.18, +1.40] | +0.84 [+0.48, +1.21] | -0.07 [-0.24, +0.10] |
| Toys / roberta-clip | 75.80 | 77.40 | 79.67 | +1.60 [+1.41, +1.80] | -0.19 [-0.57, +0.20] | +0.12 [-0.18, +0.41] |
| Grocery / roberta-clip | 72.46 | 74.05 | 81.56 | +1.58 [+1.23, +1.94] | -0.01 [-0.43, +0.41] | +0.17 [-0.12, +0.47] |
| Reddit-M / roberta-clip | 81.78 | 82.03 | 84.88 | +0.25 [+0.09, +0.41] | +0.19 [+0.12, +0.26] | +0.14 [+0.01, +0.26] |
| Movies / qwen | 52.16 | 53.40 | 58.60 | +1.25 [+0.73, +1.76] | +0.22 [-0.75, +1.19] | -0.10 [-0.32, +0.12] |
| Toys / qwen | 78.92 | 79.46 | 81.72 | +0.54 [+0.15, +0.93] | -0.44 [-0.61, -0.27] | +0.02 [-0.10, +0.14] |
| Grocery / qwen | 77.50 | 77.98 | 84.81 | +0.48 [-0.13, +1.09] | +0.58 [+0.00, +1.16] | +0.71 [-0.06, +1.48] |
| Reddit-M / qwen | 81.61 | 82.02 | 85.24 | +0.41 [+0.24, +0.58] | +0.47 [+0.33, +0.61] | +0.41 [+0.25, +0.57] |

## Per-setting diagnostics

- [Movies / roberta-clip · split-42](Movies/roberta-clip/split-42/DETAIL.md)
- [Movies / roberta-clip · split-991](Movies/roberta-clip/split-991/DETAIL.md)
- [Toys / roberta-clip · split-42](Toys/roberta-clip/split-42/DETAIL.md)
- [Toys / roberta-clip · split-991](Toys/roberta-clip/split-991/DETAIL.md)
- [Grocery / roberta-clip · split-42](Grocery/roberta-clip/split-42/DETAIL.md)
- [Grocery / roberta-clip · split-991](Grocery/roberta-clip/split-991/DETAIL.md)
- [Reddit-M / roberta-clip · split-42](Reddit-M/roberta-clip/split-42/DETAIL.md)
- [Reddit-M / roberta-clip · split-991](Reddit-M/roberta-clip/split-991/DETAIL.md)
- [Movies / qwen · split-42](Movies/qwen/split-42/DETAIL.md)
- [Movies / qwen · split-991](Movies/qwen/split-991/DETAIL.md)
- [Toys / qwen · split-42](Toys/qwen/split-42/DETAIL.md)
- [Toys / qwen · split-991](Toys/qwen/split-991/DETAIL.md)
- [Grocery / qwen · split-42](Grocery/qwen/split-42/DETAIL.md)
- [Grocery / qwen · split-991](Grocery/qwen/split-991/DETAIL.md)
- [Reddit-M / qwen · split-42](Reddit-M/qwen/split-42/DETAIL.md)
- [Reddit-M / qwen · split-991](Reddit-M/qwen/split-991/DETAIL.md)
- [Movies / llama11b · split-42](Movies/llama11b/split-42/DETAIL.md)
- [Movies / llama11b · split-991](Movies/llama11b/split-991/DETAIL.md)
- [Toys / llama11b · split-42](Toys/llama11b/split-42/DETAIL.md)
- [Toys / llama11b · split-991](Toys/llama11b/split-991/DETAIL.md)
- [Grocery / llama11b · split-42](Grocery/llama11b/split-42/DETAIL.md)
- [Grocery / llama11b · split-991](Grocery/llama11b/split-991/DETAIL.md)
- [Reddit-M / llama11b · split-42](Reddit-M/llama11b/split-42/DETAIL.md)
- [Reddit-M / llama11b · split-991](Reddit-M/llama11b/split-991/DETAIL.md)
