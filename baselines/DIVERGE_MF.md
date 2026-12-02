# DIVERGE-MF on MAGB

From the repository root, start with the matched controls and the highest-priority ablations.

```bat
scripts\run_diverge_sweep.bat --datasets Movies --methods sign_ensemble sign_learnable_diverse sign_adaptive diverse_cached modality_hop channel_diverse conditional_self conditional_cross conditional_joint diverge_mf --output reports/baselines/diverge-mf-movies
```

Running the BAT with no arguments schedules all arms on Movies, Toys and Grocery using Llama 3.2 11B Vision embeddings. Use `--encoder roberta-clip` for the other embedding pair and give it a separate output directory. Set `MDIV_PYTHON` to override the Python executable. The default device is CUDA. Use `--device cpu` to run entirely on CPU. The cached arms store graph powers in host memory and transfer batches to the training device. Their device memory use can be reduced with `--batch-size`. The legacy controls use their original full-batch training.

## Arms

| Stage | Method | Change |
| --- | --- | --- |
| Controls | `sign_ensemble`, `sign_learnable_diverse`, `sign_adaptive`, `sign_variance` | Existing reference runs with fresh tuning on the same split |
| V0 | `diverse_cached` | Cached projection and concatenation with three independently trained basis families |
| V1 | `hop_attention` | Within-modality attention over filter responses |
| V2 | `modality_hop` | Joint attention over both modalities and filter responses with opposite-modality context |
| V3 | `channel_diverse` | Grouped polynomial coefficients with group-shifted bases and optional modality shifts |
| V4 | `conditional_self`, `conditional_cross`, `conditional_joint` | Node-wise bounded filter offsets from self, opposite or both modalities plus degree |
| V5 | `shared_private` | Separate shared projections, modality residuals and three filter streams |
| V6 | `covariance_bank` | A third filter stream built from multi-hop covariance of fixed paired sketches aligned on train nodes |
| V7 | `hop_transformer` | Per-node self-attention over filter tokens with modality and filter-position embeddings |
| V8 | `ensemble_fixed`, `ensemble_oof` | Validation-tuned constant blend or a router trained on three out-of-fold prediction sets of cached plain and diverse ensembles |
| V9 | `diverge_mf` | Prespecified family combining conditional filtering, channel grouping and aggregation. Validation selects variants within this family. |

The graph and feature propagation are transductive. Only training labels contribute to model fitting. OOF base training and checkpoint selection both exclude the held fold. The covariance stream uses fixed aligned sketches so its moments can be precomputed. SAGN-style attention and NAGphormer-style token mixing are adaptations for the filter-response bank. This sweep contains no standalone reproduction of those papers or FilterMoE.

## Tuning and outputs

Each arm screens 12 candidates for 35 epochs on seed 173. The top three are retrained for 80 epochs on seeds 173 and 174 and ranked by mean validation Macro-F1. The winning configuration is retrained for 150 epochs on seeds 42, 43 and 44 with per-member checkpoints selected on validation Macro-F1. Test metrics are computed for final trials. The standard graph split is 60/20/20 with RandomState(42). Candidate counts and epoch ceilings are configurable.

Core settings cover width, graph order, dropout, learning rate and weight decay. Method-specific grids also vary group count and initialization shifts, offset scale and conditioning, Transformer heads, covariance rank, blend weight or router settings as applicable. Arms have the same candidate and seed budgets. V8 OOF uses additional fold fits, and batch versus full-batch training entails different update counts. The database records actual optimizer steps, parameters and runtime for this comparison.

- `experiments.sqlite3` stores all grids, trial configs, stages, seeds, metrics, errors, retries and code/data fingerprints.
- `EXPERIMENT_TRACKER.md` reports progress, selected hyperparameters, final mean and seed standard deviation, and paired Macro-F1 deltas against tuned Diverse SIGN when both are complete.
- `predictions/` stores final per-node probabilities for paired analysis using the recorded split seeds and dataset fingerprints.

Repeat the exact command to resume. Completed trials are reused and interrupted trials restart from the beginning of that trial. Change `--output` when changing the protocol. To read progress during a run:

```bat
scripts\run_diverge_sweep.bat --output reports/baselines/diverge-mf-movies --status
```
