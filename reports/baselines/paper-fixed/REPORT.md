# Paper baseline comparison

The RoBERTa + CLIP and Qwen2-VL comparison covers 400 completed baseline trials across four MAGB datasets and two encoders. The proposed row uses the validation-selected independent Clean + Retrieval blend on the SIGN + Diverse anchor (`local_tuned_blend` from E01) in every setting. The anchor row shows the contribution of the add-ons relative to the tuned backbone.

The proposed method exceeds the highest-test-Macro-F1 fixed baseline in **8/8** settings, with an equal-weight mean difference of **+2.81 percentage points**. The mean Macro-F1 difference against the SIGN + Diverse anchor is **+0.99 points**.

## Comparison with the strongest fixed baseline by test Macro-F1

The strongest baseline is the descriptive maximum among the ten fixed methods in each setting. Both deltas use that same comparator. Each delta is the mean of per-seed proposed-minus-comparator differences in percentage points.

| Dataset | Encoder | Strongest fixed baseline | Baseline Macro-F1 (%) | Proposed Macro-F1 (%) | Δ Macro-F1 (pp) | Δ Accuracy (pp) | Δ Macro-F1 vs. anchor (pp) |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| Movies | RoBERTa + CLIP | SIGN Early | 45.86 | 49.56 | +3.70 | +1.82 | +1.33 |
| Movies | Qwen2-VL | SIGN Early | 46.17 | 51.25 | +5.08 | +2.27 | +1.14 |
| Toys | RoBERTa + CLIP | SIGN Early | 73.29 | 75.10 | +1.80 | +1.35 | +0.81 |
| Toys | Qwen2-VL | SIGN Early | 77.94 | 79.30 | +1.36 | +0.85 | +0.36 |
| Grocery | RoBERTa + CLIP | SIGN Early | 69.83 | 74.05 | +4.22 | +2.07 | +2.38 |
| Grocery | Qwen2-VL | SIGN Early | 75.42 | 77.43 | +2.00 | +1.32 | +1.43 |
| Reddit-M | RoBERTa + CLIP | ACM-GCN | 80.59 | 82.25 | +1.66 | +1.19 | +0.11 |
| Reddit-M | Qwen2-VL | ACM-GCN | 79.46 | 82.09 | +2.63 | +1.83 | +0.33 |

## Protocol

The baseline and SIGN evaluation manifests match on graph and embedding fingerprints, projection width 256 per modality, split seed 42, and model seeds 42?46. Both use the shared loader and directed MAGB graph with a 60/20/20 split. Each baseline uses one predeclared configuration and 120 epochs with validation Macro-F1 checkpoint selection. The proposed run uses validation tuning and an ensemble anchor, so training and model-selection budgets differ. Reported standard deviations are across model seeds on the shared split.

## Full results

Metric cells show mean ± sample standard deviation over five seeds. Positive deltas favor the proposed method.

### Movies / RoBERTa + CLIP

| Method | Test Accuracy (%) | Test Macro-F1 (%) | Δ Accuracy (pp) | Δ Macro-F1 (pp) |
| --- | ---: | ---: | ---: | ---: |
| MLP | 50.10 ± 0.11 | 33.84 ± 0.71 | +6.04 | +15.72 |
| GCN | 50.50 ± 0.19 | 39.13 ± 1.08 | +5.64 | +10.44 |
| GraphSAGE-Mean | 53.12 ± 0.27 | 41.89 ± 0.57 | +3.03 | +7.68 |
| GAT | 50.94 ± 0.37 | 41.31 ± 0.51 | +5.21 | +8.25 |
| SGC | 45.88 ± 0.76 | 39.73 ± 0.59 | +10.26 | +9.84 |
| SIGN Early | 54.32 ± 0.42 | 45.86 ± 0.46 | +1.82 | +3.70 |
| SIGN Late | 51.84 ± 0.56 | 38.79 ± 1.02 | +4.30 | +10.78 |
| ACM-GCN | 52.77 ± 0.38 | 41.55 ± 0.57 | +3.38 | +8.01 |
| GPR-GNN | 50.67 ± 0.24 | 42.10 ± 0.77 | +5.48 | +7.47 |
| BernNet | 50.82 ± 0.36 | 35.69 ± 0.70 | +5.32 | +13.87 |
| SIGN + Diverse (anchor) | 55.17 ± 0.06 | 48.23 ± 0.24 | +0.97 | +1.33 |
| SIGN + Diverse + Clean + Retrieval | 56.14 ± 0.20 | 49.56 ± 0.44 | ± | ± |

[Baseline trials](Movies/roberta-clip/split-42/results.json) · [SIGN evaluation E01](../sign-evaluation/Movies/roberta-clip/split-42/experiment-01.json) · [SIGN protocol](../sign-evaluation/Movies/roberta-clip/split-42/protocol.json)

### Movies / Qwen2-VL

| Method | Test Accuracy (%) | Test Macro-F1 (%) | Δ Accuracy (pp) | Δ Macro-F1 (pp) |
| --- | ---: | ---: | ---: | ---: |
| MLP | 52.46 ± 0.34 | 34.56 ± 0.63 | +5.61 | +16.69 |
| GCN | 51.74 ± 0.31 | 40.59 ± 1.03 | +6.33 | +10.67 |
| GraphSAGE-Mean | 54.18 ± 0.36 | 42.84 ± 1.07 | +3.89 | +8.41 |
| GAT | 51.32 ± 0.46 | 40.91 ± 1.73 | +6.75 | +10.34 |
| SGC | 46.09 ± 0.49 | 40.22 ± 0.49 | +11.98 | +11.04 |
| SIGN Early | 55.80 ± 0.55 | 46.17 ± 0.75 | +2.27 | +5.08 |
| SIGN Late | 53.05 ± 0.35 | 41.08 ± 0.35 | +5.02 | +10.18 |
| ACM-GCN | 55.17 ± 0.41 | 45.73 ± 0.75 | +2.90 | +5.52 |
| GPR-GNN | 51.62 ± 0.39 | 42.01 ± 0.65 | +6.45 | +9.25 |
| BernNet | 52.84 ± 0.39 | 37.44 ± 0.83 | +5.23 | +13.81 |
| SIGN + Diverse (anchor) | 57.49 ± 0.32 | 50.11 ± 0.36 | +0.58 | +1.14 |
| SIGN + Diverse + Clean + Retrieval | 58.07 ± 0.23 | 51.25 ± 0.39 | ± | ± |

[Baseline trials](Movies/qwen/split-42/results.json) · [SIGN evaluation E01](../sign-evaluation/Movies/qwen/split-42/experiment-01.json) · [SIGN protocol](../sign-evaluation/Movies/qwen/split-42/protocol.json)

### Toys / RoBERTa + CLIP

| Method | Test Accuracy (%) | Test Macro-F1 (%) | Δ Accuracy (pp) | Δ Macro-F1 (pp) |
| --- | ---: | ---: | ---: | ---: |
| MLP | 71.95 ± 0.21 | 68.07 ± 0.46 | +5.93 | +7.03 |
| GCN | 75.33 ± 0.27 | 71.31 ± 0.40 | +2.55 | +3.78 |
| GraphSAGE-Mean | 75.12 ± 0.26 | 71.81 ± 0.37 | +2.76 | +3.28 |
| GAT | 75.09 ± 0.54 | 71.24 ± 0.82 | +2.79 | +3.85 |
| SGC | 73.02 ± 0.27 | 69.78 ± 0.31 | +4.86 | +5.32 |
| SIGN Early | 76.53 ± 0.18 | 73.29 ± 0.30 | +1.35 | +1.80 |
| SIGN Late | 75.11 ± 0.40 | 71.17 ± 0.59 | +2.76 | +3.92 |
| ACM-GCN | 76.39 ± 0.21 | 73.11 ± 0.39 | +1.49 | +1.99 |
| GPR-GNN | 76.03 ± 0.07 | 72.57 ± 0.24 | +1.85 | +2.52 |
| BernNet | 74.37 ± 0.55 | 70.58 ± 0.70 | +3.51 | +4.52 |
| SIGN + Diverse (anchor) | 77.22 ± 0.20 | 74.29 ± 0.34 | +0.66 | +0.81 |
| SIGN + Diverse + Clean + Retrieval | 77.88 ± 0.22 | 75.10 ± 0.21 | ± | ± |

[Baseline trials](Toys/roberta-clip/split-42/results.json) · [SIGN evaluation E01](../sign-evaluation/Toys/roberta-clip/split-42/experiment-01.json) · [SIGN protocol](../sign-evaluation/Toys/roberta-clip/split-42/protocol.json)

### Toys / Qwen2-VL

| Method | Test Accuracy (%) | Test Macro-F1 (%) | Δ Accuracy (pp) | Δ Macro-F1 (pp) |
| --- | ---: | ---: | ---: | ---: |
| MLP | 77.64 ± 0.10 | 74.56 ± 0.22 | +3.97 | +4.74 |
| GCN | 78.72 ± 0.27 | 75.11 ± 0.48 | +2.88 | +4.19 |
| GraphSAGE-Mean | 79.19 ± 0.24 | 76.35 ± 0.26 | +2.42 | +2.94 |
| GAT | 78.72 ± 0.34 | 74.94 ± 0.61 | +2.89 | +4.36 |
| SGC | 77.38 ± 0.20 | 74.42 ± 0.25 | +4.23 | +4.88 |
| SIGN Early | 80.76 ± 0.09 | 77.94 ± 0.15 | +0.85 | +1.36 |
| SIGN Late | 79.12 ± 0.29 | 75.10 ± 0.96 | +2.49 | +4.20 |
| ACM-GCN | 80.33 ± 0.23 | 77.63 ± 0.17 | +1.28 | +1.67 |
| GPR-GNN | 79.12 ± 0.30 | 75.75 ± 0.41 | +2.49 | +3.55 |
| BernNet | 79.25 ± 0.22 | 75.98 ± 0.30 | +2.36 | +3.32 |
| SIGN + Diverse (anchor) | 81.28 ± 0.16 | 78.94 ± 0.21 | +0.33 | +0.36 |
| SIGN + Diverse + Clean + Retrieval | 81.61 ± 0.15 | 79.30 ± 0.17 | ± | ± |

[Baseline trials](Toys/qwen/split-42/results.json) · [SIGN evaluation E01](../sign-evaluation/Toys/qwen/split-42/experiment-01.json) · [SIGN protocol](../sign-evaluation/Toys/qwen/split-42/protocol.json)

### Grocery / RoBERTa + CLIP

| Method | Test Accuracy (%) | Test Macro-F1 (%) | Δ Accuracy (pp) | Δ Macro-F1 (pp) |
| --- | ---: | ---: | ---: | ---: |
| MLP | 75.09 ± 0.29 | 62.46 ± 0.51 | +6.36 | +11.59 |
| GCN | 77.43 ± 0.21 | 65.75 ± 0.79 | +4.02 | +8.30 |
| GraphSAGE-Mean | 78.04 ± 0.33 | 66.56 ± 1.44 | +3.41 | +7.48 |
| GAT | 76.97 ± 0.27 | 65.49 ± 0.83 | +4.47 | +8.55 |
| SGC | 74.51 ± 0.49 | 65.31 ± 0.52 | +6.94 | +8.73 |
| SIGN Early | 79.37 ± 0.33 | 69.83 ± 0.81 | +2.07 | +4.22 |
| SIGN Late | 77.54 ± 0.23 | 65.65 ± 0.59 | +3.91 | +8.40 |
| ACM-GCN | 79.20 ± 0.40 | 68.87 ± 0.16 | +2.25 | +5.17 |
| GPR-GNN | 77.72 ± 0.24 | 67.83 ± 0.68 | +3.73 | +6.22 |
| BernNet | 77.36 ± 0.29 | 64.55 ± 0.37 | +4.09 | +9.50 |
| SIGN + Diverse (anchor) | 80.22 ± 0.14 | 71.67 ± 0.30 | +1.23 | +2.38 |
| SIGN + Diverse + Clean + Retrieval | 81.45 ± 0.24 | 74.05 ± 0.39 | ± | ± |

[Baseline trials](Grocery/roberta-clip/split-42/results.json) · [SIGN evaluation E01](../sign-evaluation/Grocery/roberta-clip/split-42/experiment-01.json) · [SIGN protocol](../sign-evaluation/Grocery/roberta-clip/split-42/protocol.json)

### Grocery / Qwen2-VL

| Method | Test Accuracy (%) | Test Macro-F1 (%) | Δ Accuracy (pp) | Δ Macro-F1 (pp) |
| --- | ---: | ---: | ---: | ---: |
| MLP | 82.04 ± 0.17 | 70.57 ± 0.66 | +2.89 | +6.86 |
| GCN | 80.76 ± 0.17 | 69.15 ± 0.73 | +4.17 | +8.27 |
| GraphSAGE-Mean | 82.24 ± 0.19 | 71.46 ± 0.62 | +2.69 | +5.96 |
| GAT | 80.82 ± 0.25 | 69.83 ± 1.35 | +4.11 | +7.59 |
| SGC | 78.75 ± 0.08 | 69.56 ± 0.32 | +6.18 | +7.87 |
| SIGN Early | 83.61 ± 0.22 | 75.42 ± 0.68 | +1.32 | +2.00 |
| SIGN Late | 82.59 ± 0.12 | 72.23 ± 0.87 | +2.34 | +5.20 |
| ACM-GCN | 83.19 ± 0.18 | 74.77 ± 0.60 | +1.74 | +2.66 |
| GPR-GNN | 80.60 ± 0.23 | 70.83 ± 0.87 | +4.33 | +6.60 |
| BernNet | 82.78 ± 0.22 | 72.51 ± 0.99 | +2.15 | +4.91 |
| SIGN + Diverse (anchor) | 84.09 ± 0.14 | 75.99 ± 0.36 | +0.84 | +1.43 |
| SIGN + Diverse + Clean + Retrieval | 84.93 ± 0.20 | 77.43 ± 0.41 | ± | ± |

[Baseline trials](Grocery/qwen/split-42/results.json) · [SIGN evaluation E01](../sign-evaluation/Grocery/qwen/split-42/experiment-01.json) · [SIGN protocol](../sign-evaluation/Grocery/qwen/split-42/protocol.json)

### Reddit-M / RoBERTa + CLIP

| Method | Test Accuracy (%) | Test Macro-F1 (%) | Δ Accuracy (pp) | Δ Macro-F1 (pp) |
| --- | ---: | ---: | ---: | ---: |
| MLP | 79.57 ± 0.07 | 74.96 ± 0.11 | +5.81 | +7.29 |
| GCN | 74.19 ± 0.05 | 68.94 ± 0.08 | +11.19 | +13.31 |
| GraphSAGE-Mean | 82.78 ± 0.14 | 79.06 ± 0.27 | +2.59 | +3.19 |
| GAT | 74.48 ± 0.15 | 69.33 ± 0.28 | +10.89 | +12.92 |
| SGC | 74.93 ± 0.10 | 70.68 ± 0.09 | +10.45 | +11.57 |
| SIGN Early | 84.17 ± 0.12 | 80.46 ± 0.18 | +1.20 | +1.78 |
| SIGN Late | 82.41 ± 0.19 | 78.27 ± 0.32 | +2.97 | +3.98 |
| ACM-GCN | 84.18 ± 0.11 | 80.59 ± 0.18 | +1.19 | +1.66 |
| GPR-GNN | 78.52 ± 0.12 | 73.89 ± 0.14 | +6.86 | +8.36 |
| BernNet | 81.71 ± 0.06 | 77.31 ± 0.12 | +3.67 | +4.94 |
| SIGN + Diverse (anchor) | 85.37 ± 0.02 | 82.14 ± 0.05 | +0.00 | +0.11 |
| SIGN + Diverse + Clean + Retrieval | 85.38 ± 0.09 | 82.25 ± 0.11 | ± | ± |

[Baseline trials](Reddit-M/roberta-clip/split-42/results.json) · [SIGN evaluation E01](../sign-evaluation/Reddit-M/roberta-clip/split-42/experiment-01.json) · [SIGN protocol](../sign-evaluation/Reddit-M/roberta-clip/split-42/protocol.json)

### Reddit-M / Qwen2-VL

| Method | Test Accuracy (%) | Test Macro-F1 (%) | Δ Accuracy (pp) | Δ Macro-F1 (pp) |
| --- | ---: | ---: | ---: | ---: |
| MLP | 78.17 ± 0.03 | 72.23 ± 0.14 | +7.34 | +9.86 |
| GCN | 73.04 ± 0.08 | 66.88 ± 0.20 | +12.47 | +15.20 |
| GraphSAGE-Mean | 81.98 ± 0.08 | 77.62 ± 0.09 | +3.53 | +4.46 |
| GAT | 73.57 ± 0.11 | 67.54 ± 0.19 | +11.94 | +14.55 |
| SGC | 74.28 ± 0.05 | 69.56 ± 0.08 | +11.22 | +12.53 |
| SIGN Early | 83.21 ± 0.06 | 78.83 ± 0.12 | +2.30 | +3.26 |
| SIGN Late | 81.42 ± 0.06 | 76.24 ± 0.15 | +4.09 | +5.85 |
| ACM-GCN | 83.68 ± 0.17 | 79.46 ± 0.25 | +1.83 | +2.63 |
| GPR-GNN | 77.55 ± 0.12 | 72.30 ± 0.20 | +7.96 | +9.79 |
| BernNet | 80.24 ± 0.17 | 74.52 ± 0.23 | +5.27 | +7.56 |
| SIGN + Diverse (anchor) | 85.28 ± 0.06 | 81.76 ± 0.10 | +0.23 | +0.33 |
| SIGN + Diverse + Clean + Retrieval | 85.51 ± 0.11 | 82.09 ± 0.13 | ± | ± |

[Baseline trials](Reddit-M/qwen/split-42/results.json) · [SIGN evaluation E01](../sign-evaluation/Reddit-M/qwen/split-42/experiment-01.json) · [SIGN protocol](../sign-evaluation/Reddit-M/qwen/split-42/protocol.json)

## Llama 3.2 11B Vision

This section adds 150 fixed-baseline trials. The baselines use the Llama 11B text and image embeddings at their original 4,096 dimensions per modality, with train-only standardization. The feature fingerprints and all three split hashes exactly match the SIGN Extensions discovery run. The same ten fixed configurations run for 120 epochs each on seeds 42–46. The proposed row uses its validation-fitted `independent_clean_retrieval` blend. The matched Llama 11B inputs and proposed-method results cover Movies, Toys and Grocery.

| Dataset | Strongest fixed baseline by Macro-F1 | Baseline Macro-F1 (%) | Proposed Macro-F1 (%) | Delta Macro-F1 (pp) | Delta Accuracy (pp) |
| --- | --- | ---: | ---: | ---: | ---: |
| Movies | SIGN Early | 53.91 | 54.87 | +0.96 | -0.05 |
| Toys | SIGN Late | 80.20 | 81.11 | +0.91 | +0.52 |
| Grocery | SIGN Early | 79.56 | 80.18 | +0.62 | +0.78 |

### Movies / Llama 3.2 11B Vision

| Method | Test Accuracy (%) | Test Macro-F1 (%) | Delta Macro-F1 (pp) |
| --- | ---: | ---: | ---: |
| MLP | 57.83 ± 0.47 | 50.65 ± 0.23 | +4.22 |
| GCN | 52.62 ± 0.88 | 47.40 ± 1.15 | +7.47 |
| GraphSAGE-Mean | 57.78 ± 0.29 | 50.52 ± 0.44 | +4.35 |
| GAT | 55.21 ± 0.20 | 49.50 ± 0.29 | +5.37 |
| SGC | 52.52 ± 0.23 | 46.69 ± 0.18 | +8.18 |
| SIGN Early | 59.66 ± 0.29 | 53.91 ± 0.39 | +0.96 |
| SIGN Late | 58.78 ± 0.42 | 51.04 ± 0.91 | +3.83 |
| ACM-GCN | 56.32 ± 0.48 | 47.57 ± 0.53 | +7.30 |
| GPR-GNN | 53.88 ± 0.49 | 49.32 ± 0.40 | +5.55 |
| BernNet | 58.06 ± 0.41 | 51.31 ± 1.11 | +3.56 |
| SIGN + Diverse (anchor) | 60.26 ± 0.13 | 54.78 ± 0.29 | +0.09 |
| SIGN + Diverse + Clean + Retrieval | 59.61 ± 0.38 | 54.87 ± 0.11 | — |

[Baseline trials](Movies/llama11b/split-42/results.json) | [Proposed method trials](../sign-extensions-deep/Movies/split-42/results.json) | [Proposed protocol](../sign-extensions-deep/Movies/split-42/protocol.json)

### Toys / Llama 3.2 11B Vision

| Method | Test Accuracy (%) | Test Macro-F1 (%) | Delta Macro-F1 (pp) |
| --- | ---: | ---: | ---: |
| MLP | 80.78 ± 0.38 | 79.41 ± 0.47 | +1.70 |
| GCN | 80.06 ± 0.32 | 77.88 ± 0.25 | +3.23 |
| GraphSAGE-Mean | 80.83 ± 0.20 | 79.07 ± 0.26 | +2.04 |
| GAT | 80.74 ± 0.30 | 78.68 ± 0.38 | +2.43 |
| SGC | 78.54 ± 0.31 | 76.47 ± 0.39 | +4.64 |
| SIGN Early | 81.61 ± 0.39 | 80.18 ± 0.48 | +0.93 |
| SIGN Late | 82.10 ± 0.23 | 80.20 ± 0.41 | +0.91 |
| ACM-GCN | 81.23 ± 0.19 | 79.57 ± 0.25 | +1.54 |
| GPR-GNN | 79.96 ± 0.26 | 77.89 ± 0.43 | +3.21 |
| BernNet | 81.40 ± 0.25 | 80.00 ± 0.35 | +1.11 |
| SIGN + Diverse (anchor) | 82.37 ± 0.17 | 80.91 ± 0.17 | +0.20 |
| SIGN + Diverse + Clean + Retrieval | 82.62 ± 0.11 | 81.11 ± 0.07 | — |

[Baseline trials](Toys/llama11b/split-42/results.json) | [Proposed method trials](../sign-extensions-deep/Toys/split-42/results.json) | [Proposed protocol](../sign-extensions-deep/Toys/split-42/protocol.json)

### Grocery / Llama 3.2 11B Vision

| Method | Test Accuracy (%) | Test Macro-F1 (%) | Delta Macro-F1 (pp) |
| --- | ---: | ---: | ---: |
| MLP | 85.80 ± 0.18 | 78.95 ± 0.44 | +1.23 |
| GCN | 82.24 ± 0.36 | 73.62 ± 0.41 | +6.55 |
| GraphSAGE-Mean | 85.08 ± 0.22 | 78.33 ± 0.35 | +1.85 |
| GAT | 83.26 ± 0.32 | 75.15 ± 0.37 | +5.03 |
| SGC | 81.11 ± 0.16 | 72.37 ± 0.37 | +7.81 |
| SIGN Early | 85.80 ± 0.24 | 79.56 ± 0.06 | +0.62 |
| SIGN Late | 85.59 ± 0.25 | 78.23 ± 0.54 | +1.94 |
| ACM-GCN | 85.12 ± 0.25 | 78.25 ± 0.55 | +1.93 |
| GPR-GNN | 82.37 ± 0.25 | 73.80 ± 0.36 | +6.38 |
| BernNet | 85.87 ± 0.23 | 79.21 ± 0.37 | +0.97 |
| SIGN + Diverse (anchor) | 86.12 ± 0.28 | 79.80 ± 0.58 | +0.37 |
| SIGN + Diverse + Clean + Retrieval | 86.59 ± 0.19 | 80.18 ± 0.25 | — |

[Baseline trials](Grocery/llama11b/split-42/results.json) | [Proposed method trials](../sign-extensions-deep/Grocery/split-42/results.json) | [Proposed protocol](../sign-extensions-deep/Grocery/split-42/protocol.json)
