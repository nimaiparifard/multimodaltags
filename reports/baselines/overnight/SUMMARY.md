# Overnight benchmark results

Values are mean test Accuracy and Macro-F1 over seeds 42–44. Validation on search seeds 173 and 174 selects hyperparameters, blend weights, and transfer candidates. Published-style schedules use local splits and cached features.

## clip

| Method | Status | Accuracy (%) | Macro-F1 (%) |
| --- | --- | ---: | ---: |
| node_concat | Complete | 48.63 ± 0.43 | 38.99 ± 0.82 |
| graph_concat | Complete | 51.27 ± 0.20 | 43.89 ± 0.72 |
| grasp | Complete | 48.83 ± 0.12 | 37.03 ± 0.95 |
| optibottle | Complete | 48.18 ± 0.57 | 40.68 ± 0.63 |
| gradient_plain | Complete | 49.14 ± 1.17 | 41.19 ± 0.95 |
| gradient_graph | Complete | 49.70 ± 1.41 | 41.58 ± 0.49 |
| multi_lora | Complete | 45.67 ± 0.56 | 37.87 ± 0.78 |
| tensor_fusion | In progress | — | — |
| same_init | Complete | 51.38 ± 0.54 | 42.91 ± 0.76 |
| cross_modal | Complete | 52.41 ± 0.70 | 43.95 ± 0.99 |
| joint_diversity | Complete | 52.65 ± 0.45 | 44.33 ± 0.11 |
| sparse | Complete | 45.56 ± 0.18 | 42.14 ± 0.04 |
| lora_gaussian | Complete | 51.96 ± 0.56 | 42.46 ± 0.76 |
| lora | Complete | 52.21 ± 0.12 | 43.41 ± 0.67 |
| mlp | In progress | — | — |
| gcn | Complete | 50.19 ± 0.14 | 45.18 ± 0.30 |
| graphsage | Complete | 51.32 ± 0.24 | 43.87 ± 1.05 |
| gat | In progress | — | — |
| sgc | Complete | 46.26 ± 0.32 | 42.34 ± 0.41 |
| sign_early | Complete | 53.18 ± 0.15 | 47.74 ± 0.68 |
| sign_late | Complete | 53.37 ± 0.47 | 46.03 ± 1.08 |
| acm_early | Complete | 51.19 ± 0.31 | 41.78 ± 0.90 |
| acm_late | Complete | 50.46 ± 0.59 | 38.04 ± 2.37 |
| gpr_ppr | Complete | 50.73 ± 0.75 | 45.90 ± 1.74 |
| gpr_random | Complete | 51.04 ± 2.10 | 45.08 ± 2.17 |
| gpr_ensemble_same | Complete | 51.36 ± 0.21 | 46.73 ± 0.96 |
| gpr_ensemble_diverse | In progress | — | — |
| bernnet | Complete | 51.95 ± 0.85 | 43.65 ± 1.24 |
| revgat_reimpl | Complete | 51.32 ± 0.75 | 45.56 ± 0.46 |
| tfe_early | Complete | 49.52 ± 1.07 | 40.84 ± 1.16 |
| tfe_late | Complete | 49.68 ± 0.45 | 40.62 ± 1.06 |
| supra_base | Complete | 53.27 ± 0.55 | 47.04 ± 1.08 |
| supra_aux | Complete | 52.84 ± 0.25 | 46.71 ± 0.67 |
| campa_reimpl | Complete | 49.26 ± 1.11 | 43.40 ± 0.86 |
| recog_sim_sage_reimpl | Complete | 51.77 ± 1.14 | 44.90 ± 0.50 |
| recog_res_sage_reimpl | Complete | 51.10 ± 0.75 | 44.03 ± 0.45 |
| mmgcn_adapted | Complete | 32.06 ± 0.93 | 16.40 ± 5.07 |
| mgat_adapted | Complete | 37.96 ± 2.72 | 14.47 ± 0.39 |
| lgmrec_adapted | Complete | 48.44 ± 0.47 | 43.77 ± 0.97 |
| dgf_supervised | Complete | 48.08 ± 0.33 | 41.51 ± 0.32 |
| nsg_moe_reimpl | Complete | 48.31 ± 0.61 | 38.33 ± 0.33 |
| joint | Complete | 52.81 ± 0.15 | 43.47 ± 1.38 |
| tensor_fusion | Error, see JSON | — | — |
| mlp | Error, see JSON | — | — |
| gat | Error, see JSON | — | — |
| gpr_ensemble_diverse | Error, see JSON | — | — |

## ele-fashion

| Method | Status | Accuracy (%) | Macro-F1 (%) |
| --- | --- | ---: | ---: |
| sign_ensemble | Complete | 87.76 ± 0.04 | 76.74 ± 0.10 |
| sign_order_sensitive | Complete | 87.66 ± 0.06 | 76.39 ± 0.19 |
| sign_modal_graphs | Complete | 87.67 ± 0.08 | 76.19 ± 0.11 |
| sign_learnable_diverse | Complete | 87.71 ± 0.03 | 76.30 ± 0.07 |
| sign_ensemble__sign_order_sensitive | Complete | 87.88 ± 0.06 | 76.85 ± 0.14 |
| sign_ensemble__sign_modal_graphs | Complete | 87.75 ± 0.04 | 76.74 ± 0.11 |
| sign_ensemble__sign_learnable_diverse | Complete | 87.84 ± 0.07 | 76.76 ± 0.18 |

## llama8b

| Method | Status | Accuracy (%) | Macro-F1 (%) |
| --- | --- | ---: | ---: |
| mlp | Complete | 53.64 ± 0.37 | 46.60 ± 0.93 |
| gcn | Complete | 51.50 ± 0.66 | 45.79 ± 0.66 |
| graphsage | Complete | 54.77 ± 0.18 | 48.23 ± 0.56 |
| gat | Complete | 53.63 ± 0.34 | 48.24 ± 0.32 |
| sgc | Complete | 49.92 ± 0.31 | 44.97 ± 0.38 |
| sign_early | Complete | 56.32 ± 0.40 | 50.92 ± 0.27 |
| sign_late | Complete | 55.57 ± 0.40 | 48.30 ± 0.78 |
| acm_early | Complete | 55.24 ± 0.29 | 47.97 ± 0.41 |
| acm_late | Complete | 54.40 ± 0.59 | 44.68 ± 0.62 |
| gpr_ppr | Complete | 52.60 ± 0.28 | 48.03 ± 0.68 |
| gpr_random | Complete | 53.96 ± 0.74 | 48.99 ± 0.52 |
| gpr_ensemble_same | Complete | 53.62 ± 0.28 | 49.30 ± 0.32 |
| gpr_ensemble_diverse | Complete | 55.14 ± 0.56 | 50.16 ± 0.46 |
| bernnet | Complete | 54.68 ± 0.67 | 48.12 ± 0.41 |
| revgat_reimpl | Complete | 53.50 ± 0.46 | 48.06 ± 0.14 |
| tfe_early | Complete | 53.27 ± 0.74 | 45.41 ± 0.36 |
| tfe_late | Complete | 52.84 ± 0.48 | 45.87 ± 0.33 |
| supra_base | Complete | 55.06 ± 0.09 | 48.73 ± 0.93 |
| supra_aux | Complete | 55.66 ± 0.23 | 50.29 ± 0.42 |
| campa_reimpl | Complete | 53.22 ± 0.33 | 46.38 ± 0.43 |
| recog_sim_sage_reimpl | Complete | 54.48 ± 0.50 | 47.44 ± 0.39 |
| recog_res_sage_reimpl | Complete | 53.60 ± 0.57 | 47.58 ± 0.12 |
| mmgcn_adapted | Complete | 32.66 ± 0.76 | 15.80 ± 0.32 |
| mgat_adapted | Complete | 36.83 ± 0.32 | 14.78 ± 0.48 |
| lgmrec_adapted | Complete | 53.74 ± 0.18 | 48.04 ± 0.49 |
| dgf_supervised | Complete | 52.45 ± 0.66 | 46.47 ± 0.37 |
| nsg_moe_reimpl | Complete | 52.31 ± 1.45 | 44.71 ± 1.15 |
| joint | Complete | 56.31 ± 0.58 | 49.11 ± 0.41 |
| seed_ensemble | Complete | 56.39 ± 0.35 | 48.79 ± 0.39 |
| diverse_filters | Complete | 55.03 ± 0.08 | 49.15 ± 0.21 |
| diversity_ensemble | Complete | 54.87 ± 0.73 | 48.40 ± 1.59 |
| sign_joint_ensemble | Complete | 57.50 ± 0.30 | 51.54 ± 0.36 |
| sign_diverse_filters | Complete | 56.46 ± 0.21 | 50.81 ± 0.39 |

## qwen

| Method | Status | Accuracy (%) | Macro-F1 (%) |
| --- | --- | ---: | ---: |
| sign_ensemble | Complete | 59.11 ± 0.43 | 52.78 ± 0.19 |
| sign_full | Complete | 57.80 ± 0.33 | 51.64 ± 0.62 |
| campa_tuned | Complete | 11.00 ± 0.00 | 0.99 ± 0.00 |
| recog_res_tuned | Complete | 57.45 ± 0.11 | 50.65 ± 0.74 |
| recog_sim_tuned | Complete | 57.73 ± 0.24 | 51.46 ± 0.70 |
| sign_fixed_diverse | Complete | 58.92 ± 0.08 | 53.09 ± 0.30 |
| sign_learnable_same | Complete | 59.62 ± 0.35 | 54.11 ± 0.46 |
| sign_learnable_random | Complete | 59.65 ± 1.17 | 54.53 ± 1.31 |
| sign_learnable_diverse | Complete | 59.42 ± 0.50 | 53.96 ± 1.53 |
| sign_whitened | Complete | 58.69 ± 0.05 | 53.29 ± 0.15 |
| sign_modal_graphs | Complete | 59.35 ± 0.43 | 53.73 ± 1.04 |
| sign_cross_paths | Complete | 58.88 ± 0.23 | 53.73 ± 0.91 |
| sign_order_sensitive | Complete | 58.66 ± 0.40 | 53.21 ± 0.49 |
| sign_variance | Complete | 58.93 ± 0.15 | 53.09 ± 0.60 |
| sign_adaptive | Complete | 59.49 ± 0.44 | 53.57 ± 0.36 |
| sign_bilinear | Complete | 57.08 ± 0.30 | 49.58 ± 0.79 |
| sign_correct_smooth | Complete | 59.42 ± 0.44 | 53.46 ± 1.12 |
| mlp | Complete | 57.05 ± 0.09 | 48.63 ± 1.04 |
| gcn | Complete | 53.47 ± 0.54 | 47.58 ± 0.57 |
| graphsage | Complete | 57.11 ± 0.53 | 50.53 ± 0.66 |
| gat | Complete | 55.01 ± 0.31 | 48.86 ± 0.67 |
| sgc | Complete | 51.73 ± 0.38 | 47.49 ± 0.93 |
| sign_early | Complete | 58.46 ± 0.96 | 52.59 ± 1.20 |
| sign_late | Complete | 58.35 ± 0.55 | 51.60 ± 0.76 |
| acm_early | Complete | 57.41 ± 0.93 | 50.12 ± 1.39 |
| acm_late | Complete | 57.74 ± 0.66 | 49.33 ± 2.66 |
| gpr_ppr | Complete | 54.73 ± 0.27 | 50.86 ± 0.54 |
| gpr_random | Complete | 56.68 ± 1.05 | 51.98 ± 1.28 |
| gpr_ensemble_same | Complete | 55.28 ± 0.40 | 50.64 ± 0.10 |
| gpr_ensemble_diverse | Complete | 58.15 ± 0.91 | 53.01 ± 0.62 |
| bernnet | Complete | 57.73 ± 0.28 | 50.05 ± 0.34 |
| revgat_reimpl | Complete | 54.57 ± 0.21 | 48.46 ± 1.36 |
| tfe_early | Complete | 56.16 ± 0.41 | 49.15 ± 0.54 |
| tfe_late | Complete | 55.27 ± 0.43 | 49.29 ± 1.20 |
| supra_base | Complete | 58.17 ± 0.64 | 51.98 ± 0.91 |
| supra_aux | Complete | 58.44 ± 0.45 | 52.55 ± 1.03 |
| campa_reimpl | Complete | 55.47 ± 0.63 | 49.86 ± 1.64 |
| recog_sim_sage_reimpl | Complete | 57.41 ± 0.70 | 51.46 ± 0.41 |
| mmgcn_adapted | Complete | 35.50 ± 1.83 | 23.35 ± 0.88 |
| mgat_adapted | Complete | 42.16 ± 1.93 | 17.85 ± 0.77 |
| lgmrec_adapted | Complete | 54.76 ± 0.38 | 51.03 ± 0.22 |
| dgf_supervised | Complete | 56.25 ± 0.24 | 51.44 ± 0.54 |
| nsg_moe_reimpl | Complete | 55.08 ± 0.47 | 46.87 ± 0.54 |
| joint | Complete | 58.80 ± 0.34 | 51.89 ± 0.42 |
| sign_ensemble__sign_fixed_diverse | Complete | 59.95 ± 0.17 | 53.78 ± 0.14 |
| sign_ensemble__sign_learnable_same | Complete | 59.81 ± 0.19 | 54.22 ± 0.24 |
| sign_ensemble__sign_learnable_random | Complete | 59.65 ± 1.17 | 54.53 ± 1.31 |
| sign_ensemble__sign_learnable_diverse | Complete | 60.06 ± 0.30 | 54.22 ± 0.73 |
| sign_ensemble__sign_whitened | Complete | 59.72 ± 0.08 | 53.70 ± 0.23 |
| sign_ensemble__sign_modal_graphs | Complete | 59.49 ± 0.58 | 53.80 ± 0.89 |
| sign_ensemble__sign_cross_paths | Complete | 58.88 ± 0.23 | 53.73 ± 0.91 |
| sign_ensemble__sign_order_sensitive | Complete | 59.52 ± 0.00 | 53.88 ± 0.15 |
| sign_ensemble__sign_variance | Complete | 59.27 ± 0.30 | 53.37 ± 0.90 |
| sign_ensemble__sign_adaptive | Complete | 59.83 ± 0.43 | 54.25 ± 0.41 |
| sign_ensemble__sign_bilinear | Complete | 59.37 ± 0.14 | 52.86 ± 0.27 |
| sign_ensemble__sign_full | Complete | 59.24 ± 0.17 | 52.82 ± 0.46 |
| sign_ensemble__campa_tuned | validation Accuracy threshold not met | — | — |
| sign_full__campa_tuned | validation Accuracy threshold not met | — | — |
| sign_ensemble__recog_res_tuned | validation Accuracy threshold not met | — | — |
| sign_full__recog_res_tuned | validation Accuracy threshold not met | — | — |
| sign_ensemble__recog_sim_tuned | validation Accuracy threshold not met | — | — |
| sign_full__recog_sim_tuned | validation Accuracy threshold not met | — | — |
| campa_tuned (paper schedule) | Complete | 11.00 ± 0.00 | 0.99 ± 0.00 |
| recog_res_tuned (paper schedule) | Complete | 56.65 ± 0.81 | 51.38 ± 0.89 |

## vision

| Method | Status | Accuracy (%) | Macro-F1 (%) |
| --- | --- | ---: | ---: |
| sign_ensemble | Complete | 59.72 ± 0.33 | 54.44 ± 0.59 |
| sign_full | Complete | 59.16 ± 0.29 | 53.43 ± 0.48 |
| campa_tuned | Complete | 21.09 ± 17.47 | 4.82 ± 6.63 |
| recog_res_tuned | Complete | 58.81 ± 0.35 | 52.38 ± 1.22 |
| recog_sim_tuned | Complete | 57.74 ± 0.12 | 51.05 ± 0.33 |
| sign_fixed_diverse | Complete | 58.98 ± 0.19 | 52.72 ± 0.54 |
| sign_learnable_same | Complete | 59.75 ± 0.36 | 54.61 ± 0.72 |
| sign_learnable_random | Complete | 59.58 ± 0.49 | 54.53 ± 0.38 |
| sign_learnable_diverse | Complete | 59.38 ± 0.11 | 53.94 ± 0.47 |
| sign_whitened | Complete | 58.89 ± 0.54 | 53.42 ± 0.80 |
| sign_modal_graphs | Complete | 59.42 ± 0.39 | 54.04 ± 0.92 |
| sign_cross_paths | Complete | 59.92 ± 0.25 | 54.56 ± 0.23 |
| sign_order_sensitive | Complete | 60.03 ± 0.24 | 54.95 ± 0.14 |
| sign_variance | Complete | 59.41 ± 0.19 | 54.22 ± 0.54 |
| sign_adaptive | Complete | 59.49 ± 0.35 | 53.23 ± 0.33 |
| sign_bilinear | Complete | 57.20 ± 1.06 | 49.73 ± 1.72 |
| sign_correct_smooth | Complete | 59.79 ± 0.23 | 54.17 ± 0.33 |
| mlp | Complete | 57.70 ± 0.44 | 49.71 ± 0.55 |
| gcn | Complete | 54.18 ± 0.30 | 48.30 ± 0.15 |
| graphsage | Complete | 57.56 ± 0.17 | 51.02 ± 0.89 |
| gat | Complete | 55.42 ± 0.20 | 49.82 ± 0.51 |
| sgc | Complete | 52.68 ± 0.42 | 46.78 ± 0.31 |
| sign_early | Complete | 59.07 ± 0.35 | 53.54 ± 0.79 |
| sign_late | Complete | 58.38 ± 1.17 | 51.99 ± 1.48 |
| acm_early | Complete | 56.37 ± 0.12 | 47.66 ± 0.68 |
| acm_late | Complete | 57.21 ± 0.38 | 47.29 ± 2.09 |
| gpr_ppr | Complete | 55.65 ± 0.98 | 50.24 ± 0.58 |
| gpr_random | Complete | 54.87 ± 0.42 | 48.62 ± 1.87 |
| gpr_ensemble_same | Complete | 56.11 ± 0.75 | 51.09 ± 0.85 |
| gpr_ensemble_diverse | Complete | 58.03 ± 0.80 | 52.17 ± 0.83 |
| bernnet | Complete | 58.58 ± 0.07 | 51.58 ± 0.21 |
| revgat_reimpl | Complete | 54.16 ± 1.29 | 48.96 ± 0.79 |
| tfe_early | Complete | 54.87 ± 0.42 | 48.12 ± 0.37 |
| tfe_late | Complete | 56.00 ± 0.92 | 48.58 ± 0.96 |
| supra_base | Complete | 58.52 ± 0.26 | 52.49 ± 0.31 |
| supra_aux | Complete | 58.88 ± 0.44 | 52.97 ± 0.29 |
| campa_reimpl | Complete | 57.92 ± 0.14 | 50.58 ± 0.27 |
| recog_sim_sage_reimpl | Complete | 58.00 ± 0.55 | 53.36 ± 0.93 |
| recog_res_sage_reimpl | Complete | 56.87 ± 1.54 | 51.25 ± 0.65 |
| mmgcn_adapted | Complete | 36.54 ± 2.47 | 23.49 ± 2.74 |
| mgat_adapted | Complete | 43.61 ± 0.22 | 18.04 ± 0.09 |
| lgmrec_adapted | Complete | 56.18 ± 0.36 | 51.10 ± 0.63 |
| dgf_supervised | Complete | 56.80 ± 0.33 | 50.68 ± 1.05 |
| nsg_moe_reimpl | Complete | 54.29 ± 0.59 | 46.99 ± 1.28 |
| joint | Complete | 59.72 ± 0.15 | 52.68 ± 0.62 |
| sign_ensemble__sign_fixed_diverse | Complete | 60.25 ± 0.10 | 54.64 ± 0.27 |
| sign_ensemble__sign_learnable_same | Complete | 60.03 ± 0.08 | 55.00 ± 0.64 |
| sign_ensemble__sign_learnable_random | Complete | 59.58 ± 0.49 | 54.53 ± 0.38 |
| sign_ensemble__sign_learnable_diverse | Complete | 59.66 ± 0.15 | 54.20 ± 0.47 |
| sign_ensemble__sign_whitened | Complete | 59.37 ± 0.18 | 53.85 ± 0.64 |
| sign_ensemble__sign_modal_graphs | Complete | 59.68 ± 0.06 | 54.35 ± 0.30 |
| sign_ensemble__sign_cross_paths | Complete | 60.12 ± 0.08 | 54.62 ± 0.10 |
| sign_ensemble__sign_order_sensitive | Complete | 60.47 ± 0.12 | 55.03 ± 0.34 |
| sign_ensemble__sign_variance | Complete | 60.31 ± 0.11 | 55.19 ± 0.58 |
| sign_ensemble__sign_adaptive | Complete | 60.32 ± 0.46 | 54.44 ± 0.44 |
| sign_ensemble__sign_bilinear | Complete | 60.26 ± 0.51 | 54.56 ± 1.08 |
| sign_ensemble__sign_full | Complete | 59.73 ± 0.23 | 54.51 ± 0.55 |
| sign_ensemble__campa_tuned | validation Accuracy threshold not met | — | — |
| sign_full__campa_tuned | validation Accuracy threshold not met | — | — |
| sign_ensemble__recog_res_tuned | validation Accuracy threshold not met | — | — |
| sign_full__recog_res_tuned | validation Accuracy threshold not met | — | — |
| sign_ensemble__recog_sim_tuned | validation Accuracy threshold not met | — | — |
| sign_full__recog_sim_tuned | validation Accuracy threshold not met | — | — |
| campa_tuned (paper schedule) | Complete | 11.00 ± 0.00 | 0.99 ± 0.00 |
| recog_res_tuned (paper schedule) | Complete | 56.00 ± 0.08 | 50.47 ± 0.42 |
