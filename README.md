# Multimodal DIVERGE

Classify text–image graph nodes using text, image and one-hop neighborhood experts. A conditional denoiser measures how much each source helps reconstruct the observed embedding. A router learns from those measurements on a separate portion of the training split. The motivation and experiment definitions are in [architecture.md](architecture.md).

## Run the Movies validation pilot

From PowerShell on Windows, in this directory:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python -m pip install --upgrade pip
.\.venv\Scripts\python -m pip install torch==2.7.1 --index-url https://download.pytorch.org/whl/cu128
.\.venv\Scripts\python -m pip install -r requirements.txt
.\scripts\run_pilot.bat
```

The CUDA wheel shown matches the RTX 5070 environment. For a CPU installation use the PyTorch CPU index in the third line. If your Python already has the dependencies, run the batch file directly. The launcher prefers the project virtual environment, then Python on PATH. Set `MDIV_PYTHON` to select a different interpreter.

The first run downloads the pinned Movies CSV and image archive (about 966 MB combined) and loads the pinned OpenAI CLIP ViT-B/32 checkpoint. It encodes titles/descriptions and images sequentially, reconstructs the undirected graph from the released `also_buy` and `also_view` node IDs, and creates a fixed stratified split. Only validation labels enter pilot evaluation. Downloaded files are checksum-verified and interrupted large downloads resume. Keep the archive to reuse the feature cache.

See [MAGB dataset](https://huggingface.co/datasets/Sherirto/MAGB/tree/73a2a07864bbbffe969fbe349e92e588c3e138da/Movies) and [MM-Graph dataset](https://huggingface.co/datasets/mm-graph-org/mm-graph/tree/c707a3203b77a153f11370a05d2a9be6571f7670/ele-fashion).

## Clean node classification pilot on Movies

This experiment compares five multimodal graph learning ideas on a stratified, induced subgraph of MAGB Movies with 8,335 nodes, 20,331 undirected edges and 20 classes. Every method uses the same fixed CLIP text and image embeddings and the same train/validation/test split (5,001 / 1,667 / 1,667 nodes). Checkpoints and GRASP stage counts were selected by validation Macro-F1. Scores are means over training seeds 42, 43 and 44, expressed as percentages.

| Method | Validation Macro-F1 | Test Macro-F1 | Test accuracy |
| --- | ---: | ---: | ---: |
| **Joint operator dictionary** | **40.72** | **38.62** | **52.33** |
| Graph-aware gradient optimization | 39.32 | 34.59 | 49.05 |
| Gradient optimization without the graph metric | 39.31 | 34.52 | 48.77 |
| Tensor Fusion | 38.94 | 36.10 | 47.63 |
| Graph Concat | 37.56 | 34.43 | 48.59 |
| OptiBottle-G | 36.70 | 32.30 | 46.59 |
| Graph-conditioned Multi-LoRA | 33.23 | 27.64 | 43.95 |
| GRASP (stagewise residual pursuit) | 32.62 | 27.83 | 46.17 |
| Node Concat | 31.50 | 27.74 | 46.35 |

The jointly trained dictionary led on all three reported metrics and beat Graph Concat on test Macro-F1 in every seed, with a mean gain of 4.19 percentage points. Tensor Fusion had the highest test Macro-F1 among the five proposed methods and beat Graph Concat on this metric in every seed, with mean test accuracy 0.96 points lower. Adding the graph metric to gradient optimization improved mean test Macro-F1 by 0.07 points over the matched control.

GRASP trailed joint training with the same operator dictionary. With a 30-epoch base model, GRASP raised mean validation Macro-F1 from 21.96% to 25.55%, while mean test Macro-F1 went from 21.93% to 21.62%. OptiBottle-G trailed Graph Concat. Multi-LoRA used low-rank adapters on frozen embeddings, with encoder fine-tuning and DIVERGE integration left for future evaluation.

The joint dictionary is the strongest candidate for follow-up. Ablate cross-modal interactions and one- and two-hop operators separately to measure what drives its gain. Tensor Fusion is the strongest follow-up among the five proposed methods by test Macro-F1. These results characterize one induced subgraph and one fixed data split. Benchmark comparisons are needed to assess competitiveness with published methods.

Run from the repository root with the Movies feature cache available. The [experiment runner](mdiv/idea_pilot.py) accepts `--cache` to specify the feature file.

```powershell
python -m mdiv.idea_pilot
python -m mdiv.idea_pilot --methods node_concat grasp --epochs 30 --output reports/idea_pilot/movies_short_base.json
```

The runs write per-seed metrics and GRASP stage histories to `reports/idea_pilot/movies.json` and `reports/idea_pilot/movies_short_base.json`. All 33 runs completed on an RTX 5070 (12 GB), with a maximum of 634 MiB of GPU memory reserved by PyTorch.

### Diverse Joint Dictionary

`python -m mdiv.diverse_dictionary` runs the full cached Movies graph at seeds 42–44. It compares mean GraphSAGE, the fixed Joint Dictionary, an independently trained three-member ensemble, and matched three-expert controls. The controls successively vary the initial coefficients of `I, P, P², I−P, P−P²`, permute the text–image filter pairs, and add a shared-error correlation penalty. The sparse arm learns five gates per expert and evaluates the three highest-ranked interactions per expert.

Export the released [Movies graph](https://huggingface.co/datasets/Sherirto/MAGB/tree/main/Movies) with DGL. The first command uses a separate Python 3.11 environment for the Windows DGL wheel. Run the cache conversion and training commands with the project's normal Python environment.

```bash
uv run --no-project --python 3.11 --with dgl==1.1.2 --with torch==2.5.1 --with "numpy<2" --with packaging --with pyyaml python -m mdiv.diverse_cache topology data/Movies/magb/MoviesGraph.pt data/Movies/magb/topology.npz
python -m mdiv.diverse_cache magb data/Movies/magb/topology.npz artifacts/features/Movies/58e0b1ac6556131089fe.pt artifacts/features/Movies/magb_clip.pt
python -m mdiv.diverse_dictionary --cache artifacts/features/Movies/magb_clip.pt --output reports/idea_pilot/diverse_magb_clip.json
```

Pass `--text path.npy` and `--image path.npy` to replace either CLIP stream with its released MAGB counterpart. The MAGB cache uses the directed graph and the fixed 60/20/20 permutation from [MAGB's split implementation](https://github.com/sktsherlock/MAGB/blob/master/GNN/GraphData.py). All variants standardize features on training rows and select checkpoints by validation Macro-F1.

For the text LoRA ablation, fit the three adapters on the chosen cache's training rows and pass their feature caches in Gaussian, PiSSA, EVA order. The `lora_gaussian` control gives the same Gaussian embeddings to all three experts.

```bash
python -m mdiv.diverse_cache lora artifacts/features/Movies/58e0b1ac6556131089fe.pt artifacts/features/Movies/lora_diverse --epochs 1 --batch-size 64
python -m mdiv.diverse_dictionary --methods lora_gaussian lora --lora-caches artifacts/features/Movies/lora_diverse/gaussian.pt artifacts/features/Movies/lora_diverse/pissa.pt artifacts/features/Movies/lora_diverse/eva.pt --output reports/idea_pilot/diverse_lora.json
```

The JSON reports include per-seed test metrics, parameter counts, expert disagreement, Brier scores, selected filter pairs, and input and split hashes.

The [independent baseline suite](baselines/README.md) runs classical, spectral,
and multimodal models on the same Movies split. It also exposes the undirected
graph and joint VLM representation controls as separate runs.

## Movies benchmark results

The [overnight results](reports/baselines/overnight/SUMMARY.md) update as the
extended SIGN, CAMPA, ReCoG, and transfer experiments finish.

### Full Movies baseline comparison

Each cell shows mean test **Accuracy / Macro-F1 (%)** across model seeds 42?44. The main comparison uses the released directed Movies graph, a fixed 60/20/20 split, 120 epochs and validation Macro-F1 for checkpoint selection. The 31 variants account for 372 trials. The controls below bring the fixed-protocol total to 486 trials. Row-level metrics, parameter counts and source hashes are in `reports/baselines/`. Adaptation details are in the [baseline guide](baselines/README.md).

| Method | CLIP | Llama 8B + CLIP | Qwen2-VL 7B | Llama Vision 11B |
| --- | --- | --- | --- | --- |
| MLP | 50.56 / 38.90 | 54.36 / 47.13 | 57.66 / 49.61 | 58.23 / 50.46 |
| GCN | 50.45 / 44.72 | 51.72 / 46.43 | 53.34 / 47.66 | 53.90 / 48.11 |
| GraphSAGE | 51.23 / 43.43 | 54.84 / 47.89 | 56.92 / 50.39 | 57.88 / 50.59 |
| GAT | 51.04 / 45.38 | 54.21 / 48.06 | 55.01 / 48.97 | 54.99 / 49.35 |
| SGC | 46.23 / 42.32 | 49.91 / 44.97 | 51.54 / 46.91 | 52.68 / 46.78 |
| SIGN-Early | 53.05 / 47.54 | 56.77 / 51.43 | 58.27 / 52.53 | 59.01 / 53.50 |
| SIGN-Late | 52.86 / 43.86 | 55.51 / 46.61 | 58.95 / 51.43 | 58.96 / 51.17 |
| SIGN-Ensemble | 53.60 / 47.93 | 57.05 / 51.55 | 59.00 / 52.60 | 59.78 / 54.39 |
| ACM-GNN Early | 51.15 / 42.14 | 54.52 / 47.76 | 56.54 / 48.46 | 56.43 / 47.66 |
| ACM-GNN Late | 51.22 / 40.15 | 53.49 / 41.39 | 57.06 / 46.90 | 56.49 / 45.00 |
| GPR-GNN PPR | 51.26 / 45.51 | 53.40 / 49.25 | 54.66 / 50.81 | 55.63 / 50.27 |
| GPR-GNN Random | 51.78 / 45.47 | 52.58 / 47.91 | 50.37 / 42.27 | 51.67 / 44.56 |
| GPR-GNN Ensemble (PPR) | 51.49 / 45.62 | 53.63 / 49.16 | 55.34 / 50.89 | 55.92 / 50.97 |
| GPR-GNN Ensemble (diverse) | 52.72 / 44.95 | 55.88 / 50.76 | 57.92 / 53.07 | 57.75 / 51.95 |
| BernNet | 51.37 / 41.26 | 55.20 / 48.69 | 57.55 / 50.33 | 58.20 / 51.03 |
| RevGAT (reimplementation) | 52.30 / 44.48 | 54.10 / 47.46 | 55.82 / 48.53 | 55.52 / 49.59 |
| TFE-GNN Early | 49.31 / 40.72 | 53.54 / 46.53 | 56.28 / 49.65 | 56.57 / 50.38 |
| TFE-GNN Late | 49.45 / 39.96 | 52.79 / 46.56 | 56.62 / 50.00 | 57.05 / 50.27 |
| SUPRA Base | 53.04 / 46.92 | 55.26 / 49.94 | 58.09 / 51.96 | 58.89 / 53.50 |
| SUPRA + Aux | 53.05 / 46.96 | 55.51 / 50.05 | 58.76 / 52.90 | 59.32 / 53.75 |
| CAMPA (reimplementation) | 50.35 / 42.52 | 52.53 / 45.14 | 55.76 / 49.09 | 55.57 / 49.81 |
| ReCoG-sim-SAGE (reimplementation) | 52.60 / 46.34 | 55.13 / 48.05 | 58.10 / 52.72 | 57.66 / 52.67 |
| ReCoG-res-SAGE (reimplementation) | 51.90 / 44.95 | 54.58 / 48.11 | 57.68 / 53.16 | 57.64 / 52.78 |
| MMGCN (adapted) | 33.87 / 17.22 | 34.07 / 19.16 | 34.73 / 17.48 | 37.24 / 21.22 |
| MGAT (adapted) | 37.86 / 14.29 | 41.06 / 15.58 | 44.74 / 18.47 | 46.74 / 18.60 |
| LGMRec (adapted) | 48.30 / 44.15 | 53.71 / 47.91 | 54.77 / 51.04 | 56.18 / 51.10 |
| DGF (supervised adaptation) | 47.86 / 40.93 | 52.86 / 46.03 | 55.63 / 50.91 | 56.39 / 51.13 |
| NSG-MoE (reimplementation) | 47.23 / 36.70 | 52.21 / 44.39 | 54.46 / 46.86 | 53.33 / 45.07 |
| Joint Dictionary | 52.12 / 42.05 | 55.53 / 48.80 | 59.11 / 52.17 | 59.49 / 52.56 |
| Joint Ensemble | 53.37 / 43.57 | 56.55 / 49.71 | 59.45 / 53.03 | 59.70 / 53.78 |
| Diverse Filters | 53.16 / 45.62 | 54.62 / 49.13 | 57.86 / 50.80 | 56.97 / 50.39 |

SIGN-Ensemble with Llama Vision reached **59.78 / 54.39** with 7.10M trainable parameters. Joint Ensemble reached **59.70 / 53.78** with 10.66M. On Qwen, the local ReCoG-res-SAGE reimplementation led Macro-F1 and Joint Ensemble led Accuracy. PLANET, GraphMNL, OptiMAG, NTSFormer and MIG-GT have no run in this comparison.

### Directed versus undirected graph

| Method | Qwen directed | Qwen undirected | Vision directed | Vision undirected |
| --- | --- | --- | --- | --- |
| GCN | 53.34 / 47.66 | 55.23 / 49.26 | 53.90 / 48.11 | 55.34 / 49.59 |
| GraphSAGE | 56.92 / 50.39 | 57.27 / 51.31 | 57.88 / 50.59 | 57.24 / 51.75 |
| SIGN-Early | 58.27 / 52.53 | 59.16 / 53.92 | 59.01 / 53.50 | 59.64 / 53.66 |
| SUPRA + Aux | 58.76 / 52.90 | 59.72 / 53.83 | 59.32 / 53.75 | 59.21 / 53.42 |
| CAMPA (reimplementation) | 55.76 / 49.09 | 56.71 / 50.92 | 55.57 / 49.81 | 56.15 / 50.53 |
| Joint Dictionary | 59.11 / 52.17 | 59.23 / 52.42 | 59.49 / 52.56 | 59.24 / 52.52 |
| Joint Ensemble | 59.45 / 53.03 | 59.59 / 52.18 | 59.70 / 53.78 | 59.38 / 53.18 |
| Diverse Filters | 57.86 / 50.80 | 57.63 / 50.83 | 56.97 / 50.39 | 56.75 / 50.28 |

### Separate versus joint VLM features

The joint columns use the released single-stream MMFeature arrays. All four columns use the directed graph and the same ordered train, validation and test rows.

| Method | Qwen separate | Qwen joint | Vision separate | Vision joint |
| --- | --- | --- | --- | --- |
| MLP | 57.66 / 49.61 | 57.50 / 49.75 | 58.23 / 50.46 | 56.57 / 49.82 |
| GCN | 53.34 / 47.66 | 53.86 / 48.47 | 53.90 / 48.11 | 53.19 / 47.40 |
| GraphSAGE | 56.92 / 50.39 | 56.87 / 49.94 | 57.88 / 50.59 | 56.04 / 50.33 |
| GAT | 55.01 / 48.97 | 54.14 / 48.81 | 54.99 / 49.35 | 54.59 / 49.29 |
| RevGAT (reimplementation) | 55.82 / 48.53 | 54.64 / 46.32 | 55.52 / 49.59 | 55.17 / 48.44 |
| SGC | 51.54 / 46.91 | 50.44 / 46.18 | 52.68 / 46.78 | 50.74 / 45.90 |
| SIGN-Early | 58.27 / 52.53 | 58.78 / 53.15 | 59.01 / 53.50 | 58.16 / 52.84 |

### Capacity-matched controls

MLP and SIGN-Early widths were chosen to approximate the total parameter count of Diverse Filters for each encoder. The largest relative gap was below 0.5%.

| Encoder | MLP | SIGN-Early | Diverse Filters | Parameters (MLP / SIGN / Diverse) |
| --- | --- | --- | --- | --- |
| CLIP | 51.27 / 43.58 | 53.03 / 47.31 | 53.16 / 45.62 | 338,600 / 338,600 / 338,562 |
| Llama 8B + CLIP | 54.87 / 48.21 | 55.79 / 50.06 | 54.62 / 49.13 | 1,370,204 / 1,374,833 / 1,370,754 |
| Qwen2-VL 7B | 58.04 / 50.34 | 59.06 / 53.13 | 57.86 / 50.80 | 2,106,397 / 2,113,586 / 2,108,034 |
| Llama Vision 11B | 58.39 / 51.28 | 59.35 / 53.39 | 56.97 / 50.39 | 2,406,429 / 2,414,642 / 2,402,946 |

### Diverse Dictionary and LoRA ablations

The local reconstructed CLIP graph and the released MAGB CLIP graph use different topologies and splits. Each column supports comparisons within its own protocol.

| Method | Local full CLIP graph | Released MAGB CLIP graph |
| --- | --- | --- |
| GraphSAGE | 54.29 / 49.07 | 51.21 / 43.45 |
| Joint Dictionary | 54.24 / 45.97 | 52.12 / 42.05 |
| Joint Ensemble | 55.12 / 47.38 | 53.37 / 43.57 |
| Same filter initialization | 50.79 / 41.95 | 51.01 / 42.14 |
| Diverse Filters | 54.19 / 47.03 | 53.16 / 45.62 |
| Cross-modal filter pairs | 52.75 / 44.51 | 51.95 / 43.83 |
| Cross-modal pairs + redundancy penalty | 52.81 / 44.68 | 51.77 / 43.83 |
| Sparse operator selection | 48.56 / 42.59 | 45.77 / 41.80 |
| Gaussian LoRA control | 52.12 / 42.71 | 51.13 / 41.30 |
| Gaussian / PiSSA / EVA LoRA | 51.72 / 41.91 | 51.65 / 41.76 |

The earlier encoder comparison additionally evaluated RoBERTa + CLIP and Llama 1B + CLIP under the released directed MAGB protocol.

| Encoder | GraphSAGE | Joint Dictionary | Joint Ensemble |
| --- | --- | --- | --- |
| CLIP | 51.21 / 43.45 | 52.12 / 42.05 | 53.37 / 43.57 |
| RoBERTa + CLIP | 51.81 / 42.74 | 52.48 / 42.45 | 53.29 / 43.32 |
| Llama 1B + CLIP | 54.47 / 46.29 | 55.28 / 46.65 | 56.20 / 47.71 |
| Llama 8B + CLIP | 54.90 / 47.32 | 55.53 / 48.80 | 56.55 / 49.71 |
| Qwen2-VL 7B | 57.04 / 50.52 | 59.11 / 52.17 | 59.45 / 53.03 |
| Llama Vision 11B | 57.80 / 50.47 | 59.49 / 52.56 | 59.70 / 53.78 |

### Tuned models and hybrids

The hybrid search screened eight configurations per architecture for 35 epochs on search seed 173. It retrained the default and the strongest shortlisted alternative for 120 epochs on search seeds 173 and 174. Mean validation Macro-F1 selected the final configuration. Final training seeds were 42–44 and all runs in this section used the same TF32 setting. Each cell reports mean test **Accuracy / Macro-F1 (%)**. A dash indicates a combination outside the executed matrix.

| Method | CLIP | Qwen2-VL 7B | Llama Vision 11B |
| --- | --- | --- | --- |
| SIGN-Ensemble | 55.25 / 50.65 | 59.28 / 53.08 | 60.35 / 54.58 |
| SIGN-Ensemble (default) | 53.63 / 47.84 | 59.28 / 53.08 | 59.59 / 54.17 |
| Joint Ensemble | 53.29 / 44.57 | 59.52 / 52.96 | 60.13 / 54.27 |
| Joint Ensemble (default) | 53.33 / 43.00 | 59.40 / 53.12 | 60.09 / 54.23 |
| Diverse Filters | 53.91 / 47.31 | 57.78 / 50.88 | 57.66 / 51.10 |
| Diverse Filters (default) | 53.13 / 45.47 | 57.78 / 50.88 | 56.96 / 50.48 |
| Diversity-regularized ensemble | 51.77 / 43.83 | 57.55 / 50.22 | 56.92 / 50.16 |
| Diversity-regularized ensemble (default) | 51.77 / 43.83 | 57.55 / 50.22 | 56.92 / 50.16 |
| SIGN + Joint Dictionary ensemble | 53.94 / 47.97 | 59.59 / 52.91 | 60.07 / 54.04 |
| SIGN + filter expert ensemble | 53.16 / 46.27 | 59.04 / 52.43 | 59.75 / 53.05 |
| ReCoG-res-SAGE (reimplementation) | — | 57.55 / 53.11 | — |
| SIGN-Ensemble + Diverse Filters (probability blend) | 55.59 / 50.52 | 59.75 / 53.46 | 60.73 / 54.87 |
| SIGN-Ensemble + Diversity-regularized ensemble (probability blend) | 55.25 / 50.65 | 59.57 / 53.05 | 60.26 / 54.35 |
| SIGN-Ensemble + Joint Ensemble (probability blend) | 55.25 / 50.65 | 59.91 / 53.13 | 60.57 / 54.68 |
| ReCoG-res-SAGE (reimplementation) + Diverse Filters (probability blend) | — | 58.98 / 54.27 | — |
| ReCoG-res-SAGE (reimplementation) + Diversity-regularized ensemble (probability blend) | — | 59.07 / 54.04 | — |
| ReCoG-res-SAGE (reimplementation) + Joint Ensemble (probability blend) | — | 60.27 / 54.26 | — |

The best scores below summarize the completed test results. Validation scores selected configurations and probability weights.

| Encoder | Best test Accuracy | Best test Macro-F1 |
| --- | --- | --- |
| CLIP | SIGN-Ensemble + Diverse Filters (probability blend) (55.59%) | SIGN-Ensemble (50.65%) |
| Qwen2-VL 7B | ReCoG-res-SAGE (reimplementation) + Joint Ensemble (probability blend) (60.27%) | ReCoG-res-SAGE (reimplementation) + Diverse Filters (probability blend) (54.27%) |
| Llama Vision 11B | SIGN-Ensemble + Diverse Filters (probability blend) (60.73%) | SIGN-Ensemble + Diverse Filters (probability blend) (54.87%) |

<details>
<summary>Selected hyperparameters and probability weights</summary>

| Encoder | Method | Hidden | Dropout | Learning rate | Weight decay | Individual loss | Redundancy | Search validation Macro-F1 (%) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CLIP | SIGN-Ensemble | 64 | 0.4 | 0.004 | 0.01 | — | — | 53.05 |
| CLIP | Joint Ensemble | 160 | 0.1 | 0.002 | 0.0001 | — | — | 48.84 |
| CLIP | Diverse Filters | 160 | 0.1 | 0.001 | 0.0001 | 0.25 | — | 48.52 |
| CLIP | Diversity-regularized ensemble | 96 | 0.25 | 0.001 | 0.01 | 0.5 | 0.1 | 46.25 |
| CLIP | SIGN + Joint Dictionary ensemble | 64 | 0.4 | 0.004 | 0.01 | — | — | 51.81 |
| CLIP | SIGN + filter expert ensemble | 96 | 0.1 | 0.002 | 0.01 | 0.5 | 0.1 | 51.01 |
| Qwen2-VL 7B | SIGN-Ensemble | 96 | 0.25 | 0.001 | 0.01 | — | — | 56.16 |
| Qwen2-VL 7B | Joint Ensemble | 128 | 0.25 | 0.0005 | 0.001 | — | — | 56.44 |
| Qwen2-VL 7B | Diverse Filters | 96 | 0.25 | 0.001 | 0.01 | 0.5 | — | 54.31 |
| Qwen2-VL 7B | Diversity-regularized ensemble | 96 | 0.25 | 0.001 | 0.01 | 0.5 | 0.1 | 54.36 |
| Qwen2-VL 7B | SIGN + Joint Dictionary ensemble | 96 | 0.25 | 0.001 | 0.01 | — | — | 56.95 |
| Qwen2-VL 7B | SIGN + filter expert ensemble | 96 | 0.25 | 0.001 | 0.01 | 0.5 | 0.1 | 56.66 |
| Qwen2-VL 7B | ReCoG-res-SAGE (reimplementation) | 96 | 0.25 | 0.001 | 0.01 | — | — | 55.28 |
| Llama Vision 11B | SIGN-Ensemble | 64 | 0.4 | 0.004 | 0.01 | — | — | 56.58 |
| Llama Vision 11B | Joint Ensemble | 128 | 0.25 | 0.0005 | 0.001 | — | — | 56.48 |
| Llama Vision 11B | Diverse Filters | 160 | 0.1 | 0.001 | 0.0001 | 0.25 | — | 54.37 |
| Llama Vision 11B | Diversity-regularized ensemble | 96 | 0.25 | 0.001 | 0.01 | 0.5 | 0.1 | 53.59 |
| Llama Vision 11B | SIGN + Joint Dictionary ensemble | 96 | 0.25 | 0.001 | 0.01 | — | — | 56.42 |
| Llama Vision 11B | SIGN + filter expert ensemble | 96 | 0.25 | 0.001 | 0.01 | 0.5 | 0.1 | 56.05 |

Probability blend weights are given as **baseline / specialist**. A pair with 100% baseline weight uses that baseline's predictions. The two jointly trained SIGN hybrids learn a logit-mixing weight within each member.

| Blend | CLIP | Qwen2-VL 7B | Llama Vision 11B |
| --- | --- | --- | --- |
| SIGN-Ensemble + Diverse Filters (probability blend) | 80% / 20% | 60% / 40% | 70% / 30% |
| SIGN-Ensemble + Diversity-regularized ensemble (probability blend) | 100% / 0% | 60% / 40% | 80% / 20% |
| SIGN-Ensemble + Joint Ensemble (probability blend) | 100% / 0% | 20% / 80% | 60% / 40% |
| ReCoG-res-SAGE (reimplementation) + Diverse Filters (probability blend) | — | 50% / 50% | — |
| ReCoG-res-SAGE (reimplementation) + Diversity-regularized ensemble (probability blend) | — | 50% / 50% | — |
| ReCoG-res-SAGE (reimplementation) + Joint Ensemble (probability blend) | — | 20% / 80% | — |

</details>

The [hybrid guide](baselines/README.md#hybrid-and-hyperparameter-search) gives the reproduction command. The JSON reports under `reports/baselines/hybrids/` contain the validation search trace, final seeds, parameter counts and optimizer steps.

### Earlier clean-pilot runs

| Method | Half graph, 120 epochs | Half graph, 30 epochs | Local full graph, seeds 45?47 |
| --- | --- | --- | --- |
| node concat | 46.35 / 27.74 | 47.21 / 21.93 | ? |
| graph concat | 48.59 / 34.43 | ? | ? |
| Joint Dictionary | 52.33 / 38.62 | ? | 54.75 / 47.90 |
| grasp | 46.17 / 27.83 | 44.09 / 21.62 | ? |
| optibottle | 46.59 / 32.30 | ? | ? |
| gradient plain | 48.77 / 34.52 | ? | ? |
| gradient graph | 49.05 / 34.59 | ? | ? |
| multi lora | 43.95 / 27.64 | ? | ? |
| tensor fusion | 47.63 / 36.10 | ? | ? |

The separate half-graph Joint Dictionary search used final seeds 45?47.

| Joint Dictionary configuration | Width | Learning rate | Dropout | Accuracy / Macro-F1 (%) |
| --- | --- | --- | --- | --- |
| baseline | 96 | 0.001 | 0.25 | 51.45 / 37.46 |
| tuned | 160 | 0.002 | 0.5 | 52.25 / 40.00 |

## Run stages and experiments

### Tune hyperparameters on validation

Run `scripts\run_tuning.bat` or `python -m mdiv.run tune --config configs/tune.yaml`.
The default successive-halving search compares eight combinations of hidden size, learning rate and router training dropout on Movies. It ranks candidates by the paired router's validation Macro-F1 averaged equally over 30% text swaps and 30% image swaps, and over all configured seeds. The same seed gives candidates the same split and corruption. Eight candidates run at 3 epochs, four at 7 and two at 15. Each round refits from scratch so its epoch budget has the same meaning as the normal staged training pipeline.

The printed output directory contains `trials.csv`, `selection.json` and a standalone `best.yaml`. Completed candidate/budget/seed scores resume automatically. Pass the printed YAML path to `scripts\run_config.bat` to train the selected model and generate its full validation report. Pilot and paper presets retain their own explicit settings. To evaluate on test, freeze the selected hyperparameters before running a test configuration. Search scores come from the validation data used to select the winner.

Each search targets one dataset and one arm. The default searches the frozen encoders, so its results do not tune LoRA initialization or rank. The listed control methods share the pipeline hyperparameters selected for the paired router. A comparison of independently optimized methods needs separate selection objectives and equal search budgets for each method.

### Run a fixed configuration

```powershell
python -m mdiv.run prepare --config configs/pilot.yaml
python -m mdiv.run fit --config configs/pilot.yaml
python -m mdiv.run evaluate --config configs/pilot.yaml
python -m mdiv.run report --config configs/pilot.yaml
```

The batch files execute those four stages and propagate failures. Repeating them reuses matching checkpoints and complete scenarios. A different config, input, code version or compute device gets a separate run. A partial evaluation can be resumed. Config paths are relative to the project working directory when invoking Python directly.

After choosing settings on validation, freeze your paper YAML and run `scripts\run_paper.bat`. This launches four datasets, five training seeds, the missing/swap/hard-swap scenarios, and the degree-preserving neighborhood control on the two primary swap scenarios. It is a substantial GPU and disk workload. Narrow `datasets`, `seeds`, or `arms` in a separate YAML for smaller experiments. Paper mode evaluates the test split. Ele-fashion uses the official split and the released concatenated CLIP features, with the text half first. The native graph loader uses PyTorch sparse matrices.

The LoRA arms use the pinned DistilRoBERTa checkpoint. `same_init` fits three Gaussian adapters with distinct seeds. `diverse_init` uses Gaussian, PiSSA and EVA at the same seed and rank. Members train sequentially on base-train texts, store the per-node embeddings and logits under `artifacts/adapters`, and average class probabilities within the text expert. A swapped text takes its donor's adapter output. Diffusion and geometric controls always use the common frozen CLIP space. Ele-fashion runs the frozen arm with its released feature files.

## Data contract

For custom precomputed features, create `data/<dataset>/graph.npz` and use the folder name in `datasets`. The archive accepts the following arrays.

| Key | Contents |
| --- | --- |
| `ids` | Unique original IDs in feature row order, plain integers or NumPy Unicode strings |
| `text`, `image` | Finite float matrices of shape `[N, D]` from the same aligned encoder pair. An all-zero row marks a missing observation. |
| `y` | Integer class IDs, one per row. Negative values mark unlabeled nodes. |
| `edges` | Integer `[2, E]` edge list using feature row indices. The loader symmetrizes, deduplicates and drops self-loops. |
| `texts` | Optional array of raw Unicode texts in row order, needed for LoRA |

Supply `split.json` alongside the archive to preserve an official split. Its `train`, `val`, and `test` lists contain row indices. Otherwise the loader builds a stratified 60/20/20 split. It reserves a stratified fifth of training nodes for learning router weights, so each split must have adequate class counts. The resulting stable node IDs are exported under `artifacts/protocol`. Inputs to each experiment use the same transductive graph and the scenario's observed neighbors.

## Results

| File | What to inspect |
| --- | --- |
| `reports/pilot/main.csv` | One row per method and seed. Primary Macro-F1 averages both 30% swap directions. Direction-specific columns include contested-node counts, routing accuracy and estimated inference time. |
| `reports/pilot/ablations.csv` | Every method and scenario, changed-subset results, low-degree and low-agreement groups, swap AUROC and timings. Empty values indicate undefined metrics. |
| `reports/pilot/paired_ci.csv` | Paired improvements in primary Macro-F1 against the five main controls. Confidence intervals require multiple paired seeds. |
| `runs/<dataset>/<split>/<seed>/<arm>/<run-id>/<scenario>/` | Scenario manifest, method configs, metrics, per-node Parquet predictions, and example disagreements for the primary paired method. |

In predictions, the first three expert columns are text, image and neighborhood. View ablations add the fourth, time-zero diffusion expert. The four gain columns are graph benefit for text, opposite-modality benefit for text, graph benefit for image, and opposite-modality benefit for image. Separate flags identify available comparisons. Each graph or opposite-modality gain uses exactly the same noisy target under both conditions. Changes and donor IDs are evaluation metadata.

Routing accuracy uses the subset with two present modalities and exactly one correct unimodal expert. Ties receive half credit. `swap_auc` uses the negative router weight of the intervened modality among nodes with both modalities. Timing columns distinguish whole-graph shared stages (seconds) and per-1,000-node prediction costs (milliseconds). The latter is a sum of timed stages consumed by each method, after loading encoder features. GPU memory measures the shared evaluation pass.

**GraphMNL comparison.** The optional adapter imports an independently run reference model. Set `graphmnl_dir` to a directory containing `<dataset>/<split>/<seed>/<scenario>.npz` for every scenario, with `logits` for the evaluation rows, `ids` in evaluation order, original `classes` in output order and the scalar `protocol_id` from that scenario's manifest. Use the exported splits, matching input corruptions and the same supervision budget for the external run. Only supplied compatible predictions produce GraphMNL rows. [GraphMNL paper](https://arxiv.org/abs/2606.12863)

Run the protocol tests and an offline end-to-end CPU experiment with `python -m pip install pytest` followed by `python -m pytest -q`.
