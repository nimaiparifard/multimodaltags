# DIVERGE-MF experiment tracker

Final test scores use configurations and checkpoints selected by validation Macro-F1.

| Dataset | Method | Screen | Shortlist | Final | Val Macro-F1 % | Test Accuracy % | Test Macro-F1 % | Delta vs Diverse (pp) | Parameters | Candidate |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Movies | channel_diverse | 12/12 | 6/6 | 3/3 | 55.10 +/- 0.44 | 57.97 +/- 0.75 | 52.54 +/- 1.32 | -1.47 | 2561748 | 0 |
| Movies | conditional_cross | 12/12 | 6/6 | 3/3 | 56.62 +/- 0.27 | 58.79 +/- 0.48 | 52.93 +/- 1.01 | -1.07 | 4891080 | 11 |
| Movies | conditional_joint | 12/12 | 6/6 | 3/3 | 56.83 +/- 0.08 | 58.26 +/- 0.71 | 52.62 +/- 0.53 | -1.38 | 4967880 | 11 |
| Movies | conditional_self | 12/12 | 6/6 | 3/3 | 57.23 +/- 0.89 | 58.53 +/- 0.22 | 52.95 +/- 1.05 | -1.05 | 4891080 | 11 |
| Movies | diverge_mf | 12/12 | 6/6 | 3/3 | 56.27 +/- 0.38 | 58.31 +/- 0.49 | 52.72 +/- 0.30 | -1.28 | 3777768 | 1 |
| Movies | diverse_cached | 12/12 | 6/6 | 3/3 | 54.50 +/- 0.58 | 56.96 +/- 0.23 | 51.12 +/- 0.27 | -2.88 | 2561586 | 3 |
| Movies | modality_hop | 12/12 | 6/6 | 3/3 | 56.08 +/- 1.13 | 57.74 +/- 0.70 | 51.34 +/- 1.17 | -2.66 | 4792050 | 2 |
| Movies | sign_adaptive | 12/12 | 6/6 | 3/3 | 54.18 +/- 0.86 | 58.50 +/- 0.16 | 52.08 +/- 1.06 | -1.93 | 2647836 | 10 |
| Movies | sign_ensemble | 12/12 | 6/6 | 3/3 | 56.54 +/- 0.45 | 60.14 +/- 0.28 | 55.01 +/- 0.34 | +1.01 | 7096092 | 7 |
| Movies | sign_learnable_diverse | 12/12 | 6/6 | 3/3 | 56.81 +/- 0.45 | 59.87 +/- 0.32 | 54.00 +/- 0.10 | +0.00 | 2561586 | 7 |

## Selected configurations

- **Movies / channel_diverse / 0** `{"dropout": 0.25, "groups": 4, "hidden": 96, "hops": 2, "lr": 0.001, "modal_init": true, "weight_decay": 0.01}`
- **Movies / conditional_cross / 11** `{"condition": "cross", "dropout": 0.25, "hidden": 160, "hops": 4, "lr": 0.0005, "offset_scale": 0.5, "weight_decay": 0.001}`
- **Movies / conditional_joint / 11** `{"condition": "joint", "dropout": 0.25, "hidden": 160, "hops": 4, "lr": 0.0005, "offset_scale": 0.5, "weight_decay": 0.001}`
- **Movies / conditional_self / 11** `{"condition": "self", "dropout": 0.25, "hidden": 160, "hops": 4, "lr": 0.0005, "offset_scale": 0.5, "weight_decay": 0.001}`
- **Movies / diverge_mf / 1** `{"aggregation": "concat", "condition": "self", "dropout": 0.1, "groups": 1, "hidden": 128, "hops": 4, "lr": 0.0005, "modal_init": false, "offset_scale": 0.5, "weight_decay": 0.001}`
- **Movies / diverse_cached / 3** `{"dropout": 0.25, "hidden": 96, "hops": 2, "lr": 0.0005, "weight_decay": 0.01}`
- **Movies / modality_hop / 2** `{"aggregation": "joint", "dropout": 0.1, "hidden": 160, "hops": 4, "lr": 0.001, "weight_decay": 0.001}`
- **Movies / sign_adaptive / 10** `{"dropout": 0.1, "hidden": 96, "hops": 3, "lr": 0.004, "temperature": 0.35, "weight_decay": 0.0001}`
- **Movies / sign_ensemble / 7** `{"dropout": 0.4, "hidden": 96, "hops": 2, "lr": 0.002, "weight_decay": 0.0001}`
- **Movies / sign_learnable_diverse / 7** `{"dropout": 0.4, "hidden": 96, "hops": 2, "lr": 0.002, "temperature": 0.7, "weight_decay": 0.0001}`

## Running or incomplete trials

