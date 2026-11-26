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
