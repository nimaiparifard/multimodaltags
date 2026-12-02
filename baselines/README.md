# Movies baseline benchmark

Run from the repository root. The suite reads the feature caches built by
`mdiv.diverse_cache` and uses the same fixed MAGB split as the Diverse Dictionary
experiments. Text and image features are scaled using training rows. The primary
run uses 16,672 nodes, 109,195 directed edges, 120 full-batch training epochs,
hidden width 96, dropout 0.25, AdamW at 0.001 with weight decay 0.01,
no label smoothing, and model seeds 42–44. Each model starts from the same
released graph and applies its own normalization, self-loop or edge-refinement
rules. Checkpoints use validation Macro-F1 and ensembles average probabilities.

```powershell
$methods = (python -c "from baselines.run import CORE, EXTENDED, CONTROLS; print(' '.join(CORE + EXTENDED + CONTROLS))").Split()
python -m baselines.run --encoders clip llama8b qwen vision --methods $methods --output reports/baselines/matched
```

The runner writes one JSON report per feature configuration. The report contains
validation and test scores, their test means and standard deviations, trainable
parameters across ensemble members, actual optimizer steps, selected epochs,
CUDA memory, wall time, and hashes of code, features and split. CUDA time
includes preprocessing performed within each trial. Cached preprocessing is
reused across seeds of the same method. Use `--resume` after an interrupted run
with the same protocol and files.

## Representation and topology controls

Place the released [joint VLM matrices](https://huggingface.co/datasets/Sherirto/MAGB/tree/73a2a07864bbbffe969fbe349e92e588c3e138da/Movies/MMFeature) in
`data/Movies/magb/`. The `qwen` and `vision` configurations take the separate
text and image arrays. The `qwen_joint` and `vision_joint` configurations take
the single published joint array. Two-stream models require separate features.
On the Windows caches used here, split hashes in the joint reports encode
indices as int64 and the separate-feature reports encode them as int32.
The index values and their order were checked directly for equality.

```powershell
python -m baselines.run --encoders qwen_joint vision_joint --methods mlp gcn graphsage gat revgat_reimpl sgc sign_early --output reports/baselines/joint_features
python -m baselines.run --encoders qwen vision --methods gcn graphsage sign_early supra_aux campa_reimpl joint seed_ensemble diverse_filters --undirected --output reports/baselines/undirected
```

`--undirected` adds reverse edges and deduplicates them before per-model
preprocessing. Optimizer settings, epoch budget, hops, and seeds are configurable.
The fixed-protocol results use a common set of hyperparameters without a
per-model search.

The capacity controls in `reports/baselines/capacity_matched/` set MLP and
SIGN-Early's hidden widths separately for each representation. Given input
width `d`, classes `c`, target parameters `p` from the Diverse Filters
report, and `K=2` for SIGN, the widths are
`round((p-c)/(d+c+1))` for MLP and
`round((p-c)/((K+1)*(d+c+1)))` for SIGN. Use the resulting number as
`--hidden` in a separate invocation for each encoder and method.

## Architecture references

| Methods | Implementation used |
|---|---|
| MLP, GCN, GraphSAGE, GAT, SGC | Standard full-batch implementations. GraphSAGE uses the project implementation. |
| SIGN | Independent hop projections. Early concatenation, jointly supervised late probability fusion, and an independently trained three-member ensemble. [SIGN](https://arxiv.org/abs/2004.11198) |
| ACM-GNN | Identity, low-pass and high-pass transforms with learned channel mixing. Early fusion and jointly supervised late probability fusion. [ACM-GNN](https://github.com/SitaoLuan/ACM-GNN) |
| GPR-GNN | Learnable propagation coefficients. PPR and normalized random initialization, plus PPR-only and PPR/random/identity ensembles. [GPR-GNN](https://github.com/jianhao2016/GPRGNN) |
| BernNet | Nonnegative Bernstein coefficients on the normalized graph operator. [BernNet](https://arxiv.org/abs/2106.10994) |
| RevGAT | Reimplementation with two additive coupling blocks and PyTorch activation recomputation. [MAGB RevGAT](https://github.com/sktsherlock/MAGB/tree/dfc4b182a183a7fe25d40e995d09fb765ee8564d/GNN/Library/RevGAT) |
| TFE-GNN | Low/high polynomial sums and learned mixing after width projection. The late arm uses separate filter banks before feature concatenation. [TFE-GNN](https://proceedings.nips.cc/paper_files/paper/2024/hash/a9db2b121c3517fd559ecbe5038701ee-Abstract-Conference.html) |
| SUPRA Base / Aux | Paper-based shared GCN and modality-specific MLPs. The auxiliary variant uses weight 0.2 per modality. [SUPRA](https://arxiv.org/abs/2605.24684) |
| CAMPA | Paper-based CAP trajectories followed by attention across hops and consistency-aware pooling. CAP uses fixed coefficients 0.6/0.2/0.2 and zero-pads unequal widths. [CAMPA](https://arxiv.org/abs/2605.11468) |
| ReCoG-sim-SAGE / res-SAGE | Full-graph reimplementations. Candidate sets use the top ten neighbors from the mean frozen modality cosine; refinement selects three. The residual scorer uses 16-dimensional modal projections and updates observed weights. A shared weighted mean SAGE block couples the modalities. [ReCoG](https://arxiv.org/abs/2608.22786) |
| MMGCN / MGAT / LGMRec | Supervised adaptations of OpenMAG backbones with a node classification head. MMGCN and MGAT use modality and node-ID streams. LGMRec uses local graph aggregation and a hyperedge branch with deterministic evaluation. [OpenMAG source](https://github.com/YUKI-N810/OpenMAG/tree/825b81b39a7537df7647de3ceab1d8eca03f7df4/src/model) |
| DGF | Supervised adaptation of OpenMAG node- and feature-domain filters. This objective uses class cross-entropy in place of contrastive clustering. [OpenMAG DGF](https://github.com/YUKI-N810/OpenMAG/blob/825b81b39a7537df7647de3ceab1d8eca03f7df4/src/model/DGF.py) |
| NSG-MoE | Paper-based node-split reimplementation with two same-modality and two cross-modality experts, top-two noisy routing and a soft load penalty. [NSG-MoE](https://arxiv.org/abs/2602.00067) |
| Joint Dictionary, Joint Ensemble, Diverse Filters | Models imported from the existing project. |

The paper-based and adapted entries benchmark these implementations under this
project's protocol. PLANET requires a compatible pretraining and fine-tuning
pipeline. GraphMNL, OptiMAG, NTSFormer and MIG-GT also remain outside the
implemented matrix. [Official PLANET code](https://github.com/Sapnapnet/PLANET)

## Hybrid and hyperparameter search

```powershell
python -m baselines.hybrids.run --encoders clip vision qwen --candidates 8 --shortlist 2 --short-epochs 35 --tf32
```

The hybrid runner keeps the same directed Movies graph, feature caches, and
split. For each architecture it screens eight configurations by validation
Macro-F1 at 35 epochs on seed 173. It retrains the best nondefault configuration
and the default at 120 epochs on search seeds 173 and 174. The final model
configuration is chosen by mean validation Macro-F1 and evaluated with training
seeds 42–44. The search covers hidden width, dropout, learning rate, weight
decay, and applicable individual-expert and redundancy loss weights.

The runner tunes SIGN-Ensemble, the independent Joint Ensemble, Diverse Filters
and a jointly trained diversity-regularized ensemble, and reports paired
default-configuration runs. It also trains two hybrids that learn a scalar
weight between SIGN and either the Joint Dictionary or the filter expert within
each ensemble member. Separate probability ensembles mix the tuned SIGN with
each specialist. Qwen additionally tunes the local ReCoG-res-SAGE baseline and
mixes it with each specialist. A weight grid on the two search-seed validation
outputs selects probability mixtures before final-seed evaluation. A weight of
zero or one selects a single constituent at inference.

The JSON reports in `reports/baselines/hybrids/` contain search traces, selected
configurations, parameter and step counts, blend coefficients, and three-seed
test metrics. `--tf32` allows TF32 matmuls on CUDA. Paired comparisons in the
new run use the same precision and runner settings.

Use `--reuse-search <report-directory>` with a fresh `--output` to reuse
completed validation selections after checking the data, settings and candidate
grid. The runner refits the selected models to regenerate validation
probabilities and final-seed scores, and records the originating code hashes.

## Overnight Movies and transfer benchmark

```powershell
python -u -m baselines.nightly.run --paper-schedule --baseline-matrix
```

The queue writes [SUMMARY.md](../reports/baselines/overnight/SUMMARY.md) as
results arrive. The output directory also contains per-encoder JSON reports,
the transfer decision, and the final status in `queue.json`. Results resume at
the recorded search and final-seed boundaries with identical code, data and
training budgets. On Windows the worker requests a system idle-sleep inhibitor
for the lifetime of the run. The background launch log is
`reports/baselines/overnight/stdout.log`.

The primary comparison uses the directed Movies graph, the existing Qwen and
Llama Vision caches, and the existing split. Each method screens six settings
for 25 epochs on seed 173. Its top two settings run up to 65 epochs on seeds
173 and 174. Validation Macro-F1 selects the setting for 120-epoch training on
seeds 42–44. CAMPA uses minibatch updates and each report records optimizer
steps. The broader sweep covers the existing clean-node baselines and pilot
families. It reuses completed hybrid searches when their feature and split
hashes match. Corrupted/missing-modality experiments use the separate router
tuning protocol described in the root README.

The new SIGN models apply sparse propagation to learned modal projections.
Within each member, each filter has its own SIGN branch projection. The
ablation family compares fixed coefficients, common, random and diverse
initialization, response-Gram initialization, modality-weighted walks,
ordered cross-modal paths, their symmetric and order-sensitive components,
neighbor variance, node-dependent coefficients and bilinear fusion. The full
variant combines learnable multi-basis filters with paths, variance, adaptive
coefficients and a residual interaction term. The Correct and Smooth control
uses only training labels for propagation.

CAMPA uses four semantic propagation matrices, configurable propagation depth
and mixture coefficients, trajectory attention, consistency-aware hop fusion
and minibatch training. ReCoG refreshes the coarse candidates from learned
features, trains the residual scorer and SAGE-style cross-modal updates jointly,
and includes a similarity-refiner control. These are local adaptations.
The paper-style rows use explicit configuration anchors on the local split
because the exact published winning settings and sampling pipeline are not
available here. Paper blends require higher validation Accuracy than the
saved SIGN + Diverse Filters reference on the same encoder. [CAMPA](https://arxiv.org/html/2605.11468v1) · [ReCoG](https://arxiv.org/html/2608.22786v1)

The three distinct highest-ranked architectures by local search validation
Macro-F1 enter the ele-fashion stage if at least one finalist matches the
same-encoder SIGN control on Movies test Macro-F1. Eligible models are retuned
and retrained using the ele-fashion cache and split. A separately tuned
ele-fashion SIGN ensemble provides a reference.

## MAGB multi-dataset filter comparison

Run `python -u -m scripts.magb_filter_benchmark` from the repository root.
The benchmark reads RoBERTa text and CLIP ViT-L/14 image
embeddings and exported `topology.npz` files from `data/<dataset>/magb/`
for Movies, Toys and Grocery from [the MAGB release](https://huggingface.co/datasets/Sherirto/MAGB/tree/main).
Use `mdiv.diverse_cache topology` to export
each released DGL graph. The three datasets use the same directed-graph
60/20/20 split procedure and train-only feature scaling.

Run `python -u -m scripts.magb_filter_benchmark --encoder llama11b` to
repeat the protocol with the released Llama 3.2 Vision 11B text and image
embeddings. Use the 512-token text export for Movies and the 256-token
text exports for Toys and Grocery. Results go to
`reports/baselines/magb-transfer-llama11b/`.

Each experimental arm averages predictions from six members. Three
members are SIGN in every arm. The other three use SIGN or the same,
random, or diverse initialization of learnable polynomial filters.
The member count is matched. Total trainable parameters can vary across
architectures and selected widths.
Each arm screens the same six configurations for 25 epochs, evaluates
the top two at 65 epochs on validation seeds 173 and 174, and trains
the chosen configuration for 120 epochs on final seeds 42–44.
External baseline configurations are fixed. Every arm and baseline
selects checkpoints by validation Macro-F1.

The [summary](../reports/baselines/magb-transfer/SUMMARY.md) reports paired
Macro-F1 differences against the six-member SIGN control. The dataset JSON
files record search traces, model sizes, optimizer steps, and test-error
changes by class. The ReCoG entry uses the local residual-SAGE
reimplementation. A same-protocol TEAM run is pending.

## Resumable Llama 11B architecture sweep

From the repository root on Windows:

```powershell
.\scripts\run_llama11b_sweep.bat
.\scripts\run_llama11b_sweep.bat --status
```

The default sweep tunes all 26 methods independently on Movies, Toys and
Grocery. It covers the SIGN references, every SIGN variant in the nightly
runner, the four six-member controls, the joint and filter expert families,
and the SIGN + Diverse Filters probability blend. The blend weight is part
of each screened configuration. External baseline results are available in
the preceding fixed-protocol comparison.

Each dataset and method screens 12 configurations for 35 epochs on seed
173. The top three run for 80 epochs on seeds 173 and 174. The best
mean validation Macro-F1 selects the configuration for final training at
150 epochs on seeds 42–44. The default schedule records 1,638 trials.
Checkpoint selection uses validation Macro-F1 throughout.

`reports/baselines/llama11b-sweep/experiments.sqlite3` stores each trial's
status, attempts, configuration, score, duration and error. The adjacent
`EXPERIMENT_TRACKER.md` shows completed seeds and final means. Use the same
command and output directory after a stop. A completed trial is skipped.
A running, interrupted or failed trial starts again at epoch one. Dataset,
code and protocol fingerprints prevent incompatible runs from sharing
records. A writer lock prevents simultaneous training into the same tracker.

The sweep saves reusable SIGN and filter predictions as CPU tensors under
`predictions/<dataset>/<method>/`. The cache matches the model settings,
epoch budget and seed. Probability blending uses these saved predictions
on the CPU. If a blend is interrupted after one component finishes, its
saved component can be reused on resume. The hybrid runner recomputes
expert activations during backward and evaluates final predictions in
1,024-node chunks. New GPU trials record peak allocated and reserved
PyTorch memory in their SQLite metrics. The known tracker from before
this update resumes in place and retains its completed trials.

Use `--datasets` and `--methods` to select a subset in a separate
`--output` directory. Run `--help` for the budget flags. Sample:

```powershell
.\scripts\run_llama11b_sweep.bat --datasets Movies --methods sign_learnable_diverse diverse_filters --output reports/baselines/llama11b-movies
.\scripts\run_llama11b_sweep.bat --status --output reports/baselines/llama11b-movies
```

### Follow-up GNN backbone experiment

Start this experiment after the Llama 11B sweep finishes. Use Movies,
Toys, and Grocery with the same frozen Llama 11B text and image embeddings,
directed graph, split indices and train-only feature scaling. Concatenate
the two embedding streams for each standalone backbone. Compare GCN,
mean GraphSAGE, GAT, RevGAT, and SIGN under this protocol.

Use the MAGB RevGAT implementation for the main RevGAT result. Keep the
local `revgat_reimpl` under its own name if used as an implementation
control. Include a search candidate based on the MAGB RevGAT recipe,
including three attention heads, edge dropout 0.25, and label smoothing
0.1. Use the same search budget and selection metric across backbones.
[MAGB experiment settings](https://arxiv.org/html/2410.09132#A3.SS2) ·
[MAGB model code](https://github.com/sktsherlock/MAGB/tree/master/GNN/Library)

Screen 12 configurations per dataset and backbone for 35 epochs on seed
173. Run the top three for 80 epochs on seeds 173 and 174. Choose by mean
validation Macro-F1 and train for 150 epochs on seeds 42–44. Tune hidden
width, learning rate, dropout, weight decay and depth or hop count where
supported. For attention models, include head count and attention or edge
dropout in the same 12-candidate budget. Compare both validation-selected
standalone backbones and the current tuned SIGN control. Report test
Accuracy, Macro-F1, paired per-seed deltas, parameter counts, wall time,
and peak GPU memory. Record actual optimizer steps when training schedules
differ.

Then freeze one validation-selected Diverse Filters branch per dataset.
Compare each backbone alone, a two-member same-backbone ensemble using
independently trained copies, and the backbone blended with that fixed
filter branch. Apply the same blend-weight grid to the two-member arms on
search-seed validation predictions and freeze the selected weights before
final evaluation. Store branch probabilities on the CPU and reuse them
across blends. Key the resumable tracker by dataset, backbone,
configuration, stage, and seed, with a separate output directory for
this follow-up.

### اجرای مقایسه‌ی GNN backbone

```powershell
.\scripts\run_gnn_backbones.bat
```

The runner requires completed source finals for the requested methods and
datasets. By default it crosses the 26 sweep methods with GCN, GraphSAGE,
GAT, local RevGAT and SIGN-Early on all three datasets. It independently
tunes each backbone on validation and reads each source method's own
validation-selected configuration from SQLite. It compares prediction
blends for the full matrix and direct branch replacement for the
probability-based hybrids with a separate SIGN branch. Cross Paths and
Adaptive retain their propagation operators in the blend. The
same-backbone two-member ensemble is an additional reference. Ensemble
member counts can differ when a source method is already an ensemble.

This runner uses the repository's fixed-depth GCN, GraphSAGE, GAT and
`revgat_reimpl`. It tunes width, dropout, learning rate and weight decay,
plus SIGN hop count. The planned official MAGB RevGAT run and its
attention-specific search are separate. Outputs and reusable CPU
probabilities go to `reports/baselines/llama11b-gnn-backbones/`. Rerun the
same command to resume. Use `--datasets`, `--methods`, and `--backbones`
with a separate `--output` to run a subset.
