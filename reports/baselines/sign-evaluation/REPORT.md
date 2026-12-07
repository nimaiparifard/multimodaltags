# Four-dataset SIGN evaluation

Macro-F1 and paired differences are in percentage points. Rows average the completed paired seeds.
All comparisons use identical node IDs per encoder. Stress test labels define different-class donors only.

## Movies / roberta-clip


### 1. Encoder and method comparison

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline | 48.23 | +0.00 | tail_f1=59.97; corrected=0.00; spoiled=0.00 |
| fixed | 49.04 | +0.80 | tail_f1=58.58; corrected=96.00; spoiled=59.20 |
| local_tuned_blend | 49.56 | +1.33 | tail_f1=60.52; corrected=67.20; spoiled=34.80 |
| rival | 49.82 | +1.59 | tail_f1=60.34; corrected=87.60; spoiled=49.60 |

### 2. Matched cleaning ablation

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline | 48.23 | +0.00 | tail_f1=59.97; corrected=0.00; spoiled=0.00 |
| clean_increment | 49.56 | +0.09 | tail_f1=60.52; corrected=8.00; spoiled=5.00 |
| local_tuned_blend | 49.56 | +1.33 | tail_f1=60.52; corrected=67.20; spoiled=34.80 |
| no_clean | 49.47 | +1.24 | tail_f1=60.45; corrected=65.00; spoiled=35.60 |

### 3. Class balancing and rival retrieval

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| global_prior_0.0 | 48.29 | +0.05 | tail_f1=58.10; corrected=94.80; spoiled=67.40 |
| global_prior_0.5 | 49.60 | +1.37 | tail_f1=59.07; corrected=95.00; spoiled=58.60 |
| rival | 49.82 | +1.59 | tail_f1=60.34; corrected=87.60; spoiled=49.60; candidate_coverage=85.74 |

### 4. Selective retrieval at equal coverage

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline_uncertainty_0.1 | 48.58 | +0.35 | tail_f1=59.23; corrected=55.40; spoiled=36.20; coverage=10.01 |
| baseline_uncertainty_0.25 | 48.98 | +0.75 | tail_f1=58.65; corrected=90.20; spoiled=56.00; coverage=25.01 |
| baseline_uncertainty_0.5 | 49.04 | +0.80 | tail_f1=58.58; corrected=96.00; spoiled=59.20; coverage=50.01 |
| baseline_uncertainty_0.75 | 49.04 | +0.80 | tail_f1=58.58; corrected=96.00; spoiled=59.20; coverage=74.99 |
| neighbor_quality_0.1 | 48.47 | +0.23 | tail_f1=59.90; corrected=9.80; spoiled=8.40; coverage=10.01 |
| neighbor_quality_0.25 | 48.67 | +0.44 | tail_f1=60.07; corrected=29.60; spoiled=16.40; coverage=25.01 |
| neighbor_quality_0.5 | 48.44 | +0.21 | tail_f1=58.54; corrected=51.80; spoiled=34.40; coverage=50.01 |
| neighbor_quality_0.75 | 48.69 | +0.45 | tail_f1=58.63; corrected=75.40; spoiled=46.80; coverage=74.99 |
| random_0.1 | 48.34 | +0.11 | tail_f1=60.10; corrected=9.20; spoiled=7.40; coverage=10.01 |
| random_0.25 | 48.38 | +0.15 | tail_f1=59.84; corrected=22.60; spoiled=16.80; coverage=25.01 |
| random_0.5 | 48.54 | +0.31 | tail_f1=58.96; corrected=46.20; spoiled=29.40; coverage=50.01 |
| random_0.75 | 48.63 | +0.40 | tail_f1=58.39; corrected=68.40; spoiled=43.80; coverage=74.99 |
| ungated | 49.04 | +0.80 | tail_f1=58.58; corrected=96.00; spoiled=59.20 |

### 5. Retrieval inside and outside two hops

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| far | 47.84 | -0.56 | tail_f1=59.95; corrected=79.80; spoiled=74.60 |
| far_low_degree | 39.34 | -0.38 | tail_f1=36.15; corrected=50.20; spoiled=38.20 |
| near | 50.42 | +2.02 | tail_f1=61.85; corrected=129.60; spoiled=97.20 |
| near_low_degree | 42.64 | +2.91 | tail_f1=38.49; corrected=74.80; spoiled=57.40 |

### 6. Local modality and interaction ablation

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| concat | 48.26 | +0.03 | tail_f1=59.91; corrected=38.40; spoiled=35.20 |
| concat_disagreement | 46.42 | +0.19 | tail_f1=57.77; corrected=26.40; spoiled=24.40 |
| concat_low_degree | 39.82 | +0.16 | tail_f1=36.29; corrected=24.60; spoiled=17.00 |
| image | 47.73 | -0.50 | tail_f1=59.41; corrected=31.60; spoiled=34.40 |
| image_disagreement | 45.69 | -0.54 | tail_f1=56.80; corrected=20.80; spoiled=24.40 |
| image_low_degree | 39.68 | +0.03 | tail_f1=37.06; corrected=20.00; spoiled=15.80 |
| interaction | 47.86 | -0.37 | tail_f1=58.99; corrected=43.80; spoiled=45.40 |
| interaction_disagreement | 45.75 | -0.48 | tail_f1=56.48; corrected=29.40; spoiled=32.80 |
| interaction_low_degree | 40.03 | +0.37 | tail_f1=37.91; corrected=24.80; spoiled=20.60 |
| text | 48.11 | -0.12 | tail_f1=59.38; corrected=29.60; spoiled=23.60 |
| text_disagreement | 46.10 | -0.13 | tail_f1=56.52; corrected=18.80; spoiled=15.80 |
| text_low_degree | 39.78 | +0.13 | tail_f1=36.00; corrected=18.60; spoiled=10.40 |

### 7. Joint versus independent retrieval

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| independent_matched | 48.15 | -0.08 | tail_f1=58.67; corrected=77.00; spoiled=74.80 |
| joint_fixed | 47.24 | -0.99 | tail_f1=55.89; corrected=134.80; spoiled=167.80 |
| joint_rank | 46.85 | -1.38 | tail_f1=56.22; corrected=142.40; spoiled=189.40 |
| local_only_matched | 46.99 | -1.24 | tail_f1=57.19; corrected=73.80; spoiled=113.40 |

### 8. Corruption severity

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| drop_image_0.1/baseline | 47.61 | +0.00 | tail_f1=59.37; corrected=0.00; spoiled=0.00; affected=47.60 |
| drop_image_0.1/clean_plus_fixed | 48.47 | +0.86 | tail_f1=59.00; corrected=77.60; spoiled=44.20; affected=50.60 |
| drop_image_0.1/fixed | 48.45 | +0.84 | tail_f1=57.94; corrected=109.60; spoiled=63.20; affected=51.20 |
| drop_image_0.1/repair_both | 46.49 | -1.11 | tail_f1=56.97; corrected=105.00; spoiled=152.20; affected=46.95 |
| drop_image_0.1/repair_memory | 46.43 | -1.18 | tail_f1=56.49; corrected=107.80; spoiled=155.80; affected=47.19 |
| drop_image_0.1/repair_random | 46.49 | -1.12 | tail_f1=56.75; corrected=105.20; spoiled=150.40; affected=47.31 |
| drop_image_0.3/baseline | 46.91 | +0.00 | tail_f1=60.14; corrected=0.00; spoiled=0.00; affected=50.38 |
| drop_image_0.3/clean_plus_fixed | 47.61 | +0.70 | tail_f1=59.60; corrected=87.00; spoiled=50.40; affected=52.02 |
| drop_image_0.3/fixed | 47.38 | +0.48 | tail_f1=58.61; corrected=121.40; spoiled=73.00; affected=52.24 |
| drop_image_0.3/repair_both | 45.59 | -1.32 | tail_f1=56.87; corrected=102.00; spoiled=151.60; affected=49.02 |
| drop_image_0.3/repair_memory | 45.52 | -1.39 | tail_f1=56.48; corrected=105.20; spoiled=155.80; affected=48.90 |
| drop_image_0.3/repair_random | 45.53 | -1.38 | tail_f1=56.92; corrected=101.00; spoiled=152.40; affected=48.94 |
| drop_image_0.5/baseline | 44.91 | +0.00 | tail_f1=57.20; corrected=0.00; spoiled=0.00; affected=48.76 |
| drop_image_0.5/clean_plus_fixed | 45.85 | +0.94 | tail_f1=56.74; corrected=99.00; spoiled=60.80; affected=50.13 |
| drop_image_0.5/fixed | 45.40 | +0.48 | tail_f1=54.88; corrected=136.60; spoiled=91.20; affected=50.36 |
| drop_image_0.5/repair_both | 43.70 | -1.21 | tail_f1=54.39; corrected=101.40; spoiled=146.60; affected=47.46 |
| drop_image_0.5/repair_memory | 43.69 | -1.22 | tail_f1=54.35; corrected=103.00; spoiled=150.40; affected=47.41 |
| drop_image_0.5/repair_random | 43.58 | -1.33 | tail_f1=54.36; corrected=99.60; spoiled=146.60; affected=47.34 |
| drop_text_0.1/baseline | 48.05 | +0.00 | tail_f1=60.37; corrected=0.00; spoiled=0.00; affected=52.22 |
| drop_text_0.1/clean_plus_fixed | 48.94 | +0.89 | tail_f1=60.30; corrected=74.60; spoiled=45.40; affected=54.91 |
| drop_text_0.1/fixed | 48.94 | +0.89 | tail_f1=59.16; corrected=103.40; spoiled=66.40; affected=55.99 |
| drop_text_0.1/repair_both | 47.23 | -0.82 | tail_f1=58.80; corrected=108.80; spoiled=152.00; affected=50.66 |
| drop_text_0.1/repair_memory | 47.21 | -0.84 | tail_f1=58.78; corrected=110.40; spoiled=155.40; affected=51.08 |
| drop_text_0.1/repair_random | 47.17 | -0.88 | tail_f1=58.34; corrected=109.40; spoiled=150.80; affected=50.72 |
| drop_text_0.3/baseline | 46.32 | +0.00 | tail_f1=58.40; corrected=0.00; spoiled=0.00; affected=48.40 |
| drop_text_0.3/clean_plus_fixed | 47.71 | +1.38 | tail_f1=58.23; corrected=86.60; spoiled=49.20; affected=50.42 |
| drop_text_0.3/fixed | 47.44 | +1.12 | tail_f1=56.07; corrected=124.60; spoiled=77.20; affected=51.34 |
| drop_text_0.3/repair_both | 45.48 | -0.84 | tail_f1=57.35; corrected=106.80; spoiled=160.20; affected=46.50 |
| drop_text_0.3/repair_memory | 45.34 | -0.98 | tail_f1=56.99; corrected=108.40; spoiled=164.00; affected=46.68 |
| drop_text_0.3/repair_random | 45.41 | -0.91 | tail_f1=56.98; corrected=106.40; spoiled=159.60; affected=46.50 |
| drop_text_0.5/baseline | 45.56 | +0.00 | tail_f1=58.82; corrected=0.00; spoiled=0.00; affected=50.37 |
| drop_text_0.5/clean_plus_fixed | 46.93 | +1.37 | tail_f1=58.33; corrected=94.80; spoiled=52.40; affected=52.04 |
| drop_text_0.5/fixed | 46.84 | +1.28 | tail_f1=56.66; corrected=137.20; spoiled=85.80; affected=52.54 |
| drop_text_0.5/repair_both | 44.77 | -0.79 | tail_f1=58.25; corrected=102.80; spoiled=160.00; affected=48.36 |
| drop_text_0.5/repair_memory | 44.67 | -0.89 | tail_f1=58.17; corrected=104.40; spoiled=163.20; affected=48.45 |
| drop_text_0.5/repair_random | 44.79 | -0.77 | tail_f1=58.16; corrected=103.20; spoiled=158.40; affected=48.45 |
| hard_swap_image_0.1/baseline | 46.41 | +0.00 | tail_f1=59.42; corrected=0.00; spoiled=0.00; affected=36.29 |
| hard_swap_image_0.1/clean_plus_fixed | 46.97 | +0.56 | tail_f1=58.87; corrected=66.00; spoiled=46.00; affected=34.85 |
| hard_swap_image_0.1/fixed | 46.72 | +0.31 | tail_f1=57.64; corrected=91.60; spoiled=67.20; affected=33.59 |
| hard_swap_image_0.1/repair_both | 45.32 | -1.09 | tail_f1=57.08; corrected=103.40; spoiled=151.20; affected=35.33 |
| hard_swap_image_0.1/repair_memory | 45.17 | -1.24 | tail_f1=56.67; corrected=103.60; spoiled=155.20; affected=34.67 |
| hard_swap_image_0.1/repair_random | 45.29 | -1.12 | tail_f1=56.94; corrected=102.20; spoiled=149.40; affected=35.15 |
| hard_swap_image_0.3/baseline | 42.05 | +0.00 | tail_f1=52.63; corrected=0.00; spoiled=0.00; affected=38.82 |
| hard_swap_image_0.3/clean_plus_fixed | 41.49 | -0.57 | tail_f1=50.66; corrected=58.80; spoiled=74.40; affected=35.06 |
| hard_swap_image_0.3/fixed | 40.74 | -1.32 | tail_f1=48.86; corrected=77.80; spoiled=107.00; affected=32.74 |
| hard_swap_image_0.3/repair_both | 41.18 | -0.87 | tail_f1=51.24; corrected=103.80; spoiled=163.80; affected=36.54 |
| hard_swap_image_0.3/repair_memory | 41.10 | -0.95 | tail_f1=51.25; corrected=103.40; spoiled=168.40; affected=36.16 |
| hard_swap_image_0.3/repair_random | 41.14 | -0.91 | tail_f1=51.10; corrected=103.80; spoiled=164.40; affected=36.56 |
| hard_swap_image_0.5/baseline | 37.91 | +0.00 | tail_f1=48.35; corrected=0.00; spoiled=0.00; affected=38.15 |
| hard_swap_image_0.5/clean_plus_fixed | 36.31 | -1.60 | tail_f1=45.04; corrected=44.40; spoiled=92.60; affected=34.28 |
| hard_swap_image_0.5/fixed | 35.35 | -2.56 | tail_f1=42.77; corrected=58.80; spoiled=134.40; affected=32.18 |
| hard_swap_image_0.5/repair_both | 37.44 | -0.47 | tail_f1=48.30; corrected=95.60; spoiled=166.20; affected=35.34 |
| hard_swap_image_0.5/repair_memory | 37.17 | -0.74 | tail_f1=47.94; corrected=94.20; spoiled=173.60; affected=34.93 |
| hard_swap_image_0.5/repair_random | 37.21 | -0.70 | tail_f1=47.79; corrected=95.40; spoiled=168.80; affected=35.23 |
| hard_swap_text_0.1/baseline | 47.27 | +0.00 | tail_f1=59.03; corrected=0.00; spoiled=0.00; affected=46.89 |
| hard_swap_text_0.1/clean_plus_fixed | 47.80 | +0.53 | tail_f1=58.36; corrected=66.00; spoiled=47.00; affected=46.05 |
| hard_swap_text_0.1/fixed | 47.52 | +0.25 | tail_f1=57.47; corrected=89.20; spoiled=70.20; affected=44.73 |
| hard_swap_text_0.1/repair_both | 46.28 | -0.99 | tail_f1=56.88; corrected=110.00; spoiled=155.60; affected=44.31 |
| hard_swap_text_0.1/repair_memory | 46.17 | -1.10 | tail_f1=56.62; corrected=111.00; spoiled=159.40; affected=44.31 |
| hard_swap_text_0.1/repair_random | 46.24 | -1.04 | tail_f1=56.46; corrected=110.80; spoiled=154.00; affected=44.43 |
| hard_swap_text_0.3/baseline | 44.06 | +0.00 | tail_f1=53.01; corrected=0.00; spoiled=0.00; affected=44.64 |
| hard_swap_text_0.3/clean_plus_fixed | 44.68 | +0.62 | tail_f1=54.16; corrected=62.00; spoiled=58.00; affected=43.16 |
| hard_swap_text_0.3/fixed | 43.73 | -0.33 | tail_f1=51.55; corrected=82.40; spoiled=89.80; affected=41.74 |
| hard_swap_text_0.3/repair_both | 43.71 | -0.34 | tail_f1=53.78; corrected=109.60; spoiled=158.60; affected=43.02 |
| hard_swap_text_0.3/repair_memory | 43.61 | -0.45 | tail_f1=53.80; corrected=112.00; spoiled=165.20; affected=42.96 |
| hard_swap_text_0.3/repair_random | 43.82 | -0.23 | tail_f1=53.93; corrected=111.40; spoiled=158.60; affected=42.98 |
| hard_swap_text_0.5/baseline | 41.90 | +0.00 | tail_f1=51.81; corrected=0.00; spoiled=0.00; affected=46.09 |
| hard_swap_text_0.5/clean_plus_fixed | 41.94 | +0.04 | tail_f1=52.20; corrected=55.60; spoiled=71.60; affected=44.21 |
| hard_swap_text_0.5/fixed | 41.10 | -0.80 | tail_f1=51.00; corrected=71.00; spoiled=111.60; affected=42.70 |
| hard_swap_text_0.5/repair_both | 41.57 | -0.33 | tail_f1=52.45; corrected=109.40; spoiled=160.60; affected=44.38 |
| hard_swap_text_0.5/repair_memory | 41.57 | -0.33 | tail_f1=52.48; corrected=113.60; spoiled=164.00; affected=44.48 |
| hard_swap_text_0.5/repair_random | 41.70 | -0.20 | tail_f1=52.60; corrected=112.80; spoiled=159.60; affected=44.52 |

### 9. Projection width and raw neighbor overlap

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| 128/baseline | 45.72 | +0.00 | tail_f1=58.81; corrected=0.00; spoiled=0.00; text overlap=0.373, image overlap=0.450 |
| 128/fixed | 46.47 | +0.75 | tail_f1=59.21; corrected=96.80; spoiled=62.00; text overlap=0.373, image overlap=0.450 |
| 128/local_tuned_blend | 46.82 | +1.10 | tail_f1=59.83; corrected=63.40; spoiled=39.60; text overlap=0.373, image overlap=0.450 |
| 128/rival | 46.97 | +1.25 | tail_f1=59.60; corrected=86.40; spoiled=57.60; text overlap=0.373, image overlap=0.450 |
| 256/baseline | 48.23 | +0.00 | tail_f1=59.97; corrected=0.00; spoiled=0.00; text overlap=0.409, image overlap=0.577 |
| 256/fixed | 49.04 | +0.80 | tail_f1=58.58; corrected=96.00; spoiled=59.20; text overlap=0.409, image overlap=0.577 |
| 256/local_tuned_blend | 49.56 | +1.33 | tail_f1=60.52; corrected=67.20; spoiled=34.80; text overlap=0.409, image overlap=0.577 |
| 256/rival | 49.82 | +1.59 | tail_f1=60.34; corrected=87.60; spoiled=49.60; text overlap=0.409, image overlap=0.577 |
| 512/baseline | 47.59 | +0.00 | tail_f1=58.04; corrected=0.00; spoiled=0.00; text overlap=0.440, image overlap=0.678 |
| 512/fixed | 48.88 | +1.29 | tail_f1=59.83; corrected=79.80; spoiled=49.00; text overlap=0.440, image overlap=0.678 |
| 512/local_tuned_blend | 48.62 | +1.03 | tail_f1=60.20; corrected=51.40; spoiled=38.60; text overlap=0.440, image overlap=0.678 |
| 512/rival | 48.83 | +1.23 | tail_f1=60.22; corrected=71.00; spoiled=50.60; text overlap=0.440, image overlap=0.678 |

### 10. Frozen transfer from Grocery

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline | 48.23 | +0.00 | tail_f1=59.97; corrected=0.00; spoiled=0.00 |
| grocery_frozen | 48.30 | +0.06 | tail_f1=54.79; corrected=136.80; spoiled=110.80 |
| local_tuned_blend | 49.56 | +1.33 | tail_f1=60.52; corrected=67.20; spoiled=34.80 |
| local_vs_frozen | 49.56 | +1.27 | tail_f1=60.52; corrected=106.20; spoiled=99.80 |

## Movies / qwen


### 1. Encoder and method comparison

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline | 50.11 | +0.00 | tail_f1=61.02; corrected=0.00; spoiled=0.00 |
| fixed | 50.36 | +0.25 | tail_f1=60.80; corrected=139.40; spoiled=117.20 |
| local_tuned_blend | 51.25 | +1.14 | tail_f1=60.92; corrected=60.80; spoiled=41.40 |
| rival | 51.20 | +1.09 | tail_f1=60.82; corrected=79.80; spoiled=61.80 |

### 2. Matched cleaning ablation

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline | 50.11 | +0.00 | tail_f1=61.02; corrected=0.00; spoiled=0.00 |
| clean_increment | 51.25 | -0.03 | tail_f1=60.92; corrected=7.20; spoiled=6.80 |
| local_tuned_blend | 51.25 | +1.14 | tail_f1=60.92; corrected=60.80; spoiled=41.40 |
| no_clean | 51.28 | +1.17 | tail_f1=61.06; corrected=60.20; spoiled=41.20 |

### 3. Class balancing and rival retrieval

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| global_prior_0.0 | 48.72 | -1.39 | tail_f1=60.36; corrected=147.80; spoiled=139.60 |
| global_prior_0.5 | 51.10 | +0.99 | tail_f1=60.26; corrected=145.20; spoiled=129.80 |
| rival | 51.20 | +1.09 | tail_f1=60.82; corrected=79.80; spoiled=61.80; candidate_coverage=88.36 |

### 4. Selective retrieval at equal coverage

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline_uncertainty_0.1 | 50.88 | +0.77 | tail_f1=61.27; corrected=64.00; spoiled=47.20; coverage=10.01 |
| baseline_uncertainty_0.25 | 50.36 | +0.25 | tail_f1=61.21; corrected=108.20; spoiled=93.40; coverage=25.01 |
| baseline_uncertainty_0.5 | 50.31 | +0.19 | tail_f1=60.80; corrected=135.40; spoiled=113.20; coverage=50.01 |
| baseline_uncertainty_0.75 | 50.37 | +0.26 | tail_f1=60.80; corrected=139.40; spoiled=116.80; coverage=74.99 |
| neighbor_quality_0.1 | 50.18 | +0.07 | tail_f1=60.97; corrected=15.60; spoiled=10.00; coverage=10.01 |
| neighbor_quality_0.25 | 50.25 | +0.14 | tail_f1=61.27; corrected=32.40; spoiled=21.20; coverage=25.01 |
| neighbor_quality_0.5 | 50.41 | +0.30 | tail_f1=61.68; corrected=75.40; spoiled=55.60; coverage=50.01 |
| neighbor_quality_0.75 | 49.76 | -0.35 | tail_f1=60.29; corrected=108.80; spoiled=93.00; coverage=74.99 |
| random_0.1 | 50.36 | +0.24 | tail_f1=61.39; corrected=17.60; spoiled=13.20; coverage=10.01 |
| random_0.25 | 50.11 | -0.01 | tail_f1=60.83; corrected=37.40; spoiled=31.40; coverage=25.01 |
| random_0.5 | 50.55 | +0.44 | tail_f1=60.30; corrected=72.00; spoiled=57.20; coverage=50.01 |
| random_0.75 | 50.56 | +0.45 | tail_f1=61.05; corrected=107.00; spoiled=86.00; coverage=74.99 |
| ungated | 50.36 | +0.25 | tail_f1=60.80; corrected=139.40; spoiled=117.20 |

### 5. Retrieval inside and outside two hops

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| far | 47.05 | -3.46 | tail_f1=59.61; corrected=116.40; spoiled=170.40 |
| far_low_degree | 41.43 | -1.98 | tail_f1=41.14; corrected=66.40; spoiled=100.20 |
| near | 51.04 | +0.53 | tail_f1=60.93; corrected=243.20; spoiled=269.40 |
| near_low_degree | 43.01 | -0.40 | tail_f1=41.45; corrected=140.00; spoiled=178.80 |

### 6. Local modality and interaction ablation

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| concat | 50.09 | -0.02 | tail_f1=61.15; corrected=120.40; spoiled=117.40 |
| concat_disagreement | 46.43 | -0.51 | tail_f1=57.68; corrected=77.60; spoiled=81.80 |
| concat_low_degree | 43.10 | +0.16 | tail_f1=40.75; corrected=64.60; spoiled=59.60 |
| image | 50.45 | +0.34 | tail_f1=60.84; corrected=116.20; spoiled=92.20 |
| image_disagreement | 47.51 | +0.57 | tail_f1=58.13; corrected=78.00; spoiled=63.80 |
| image_low_degree | 43.89 | +0.95 | tail_f1=41.56; corrected=66.20; spoiled=49.20 |
| interaction | 49.31 | -0.80 | tail_f1=59.59; corrected=146.80; spoiled=150.00 |
| interaction_disagreement | 45.94 | -1.00 | tail_f1=56.75; corrected=99.20; spoiled=103.60 |
| interaction_low_degree | 42.77 | -0.17 | tail_f1=40.40; corrected=83.80; spoiled=78.40 |
| text | 49.48 | -0.63 | tail_f1=61.60; corrected=88.60; spoiled=96.00 |
| text_disagreement | 45.79 | -1.15 | tail_f1=58.72; corrected=52.60; spoiled=69.00 |
| text_low_degree | 42.59 | -0.35 | tail_f1=40.84; corrected=50.40; spoiled=47.00 |

### 7. Joint versus independent retrieval

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| independent_matched | 50.60 | +0.49 | tail_f1=60.50; corrected=130.80; spoiled=126.80 |
| joint_fixed | 50.36 | +0.24 | tail_f1=59.32; corrected=169.40; spoiled=192.40 |
| joint_rank | 50.09 | -0.02 | tail_f1=59.57; corrected=145.60; spoiled=170.00 |
| local_only_matched | 49.76 | -0.36 | tail_f1=59.38; corrected=136.40; spoiled=179.40 |

### 8. Corruption severity

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| drop_image_0.1/baseline | 49.38 | +0.00 | tail_f1=61.36; corrected=0.00; spoiled=0.00; affected=51.38 |
| drop_image_0.1/clean_plus_fixed | 50.18 | +0.80 | tail_f1=62.13; corrected=104.40; spoiled=73.80; affected=53.11 |
| drop_image_0.1/fixed | 49.76 | +0.38 | tail_f1=61.40; corrected=157.60; spoiled=127.80; affected=52.93 |
| drop_image_0.1/repair_both | 49.67 | +0.30 | tail_f1=60.63; corrected=69.00; spoiled=84.40; affected=49.28 |
| drop_image_0.1/repair_memory | 49.80 | +0.42 | tail_f1=61.04; corrected=64.20; spoiled=75.20; affected=49.28 |
| drop_image_0.1/repair_random | 49.70 | +0.32 | tail_f1=60.71; corrected=63.00; spoiled=74.00; affected=49.52 |
| drop_image_0.3/baseline | 47.29 | +0.00 | tail_f1=60.73; corrected=0.00; spoiled=0.00; affected=50.16 |
| drop_image_0.3/clean_plus_fixed | 48.95 | +1.66 | tail_f1=62.50; corrected=131.80; spoiled=82.20; affected=53.26 |
| drop_image_0.3/fixed | 48.45 | +1.16 | tail_f1=61.16; corrected=191.60; spoiled=145.80; affected=53.08 |
| drop_image_0.3/repair_both | 47.63 | +0.34 | tail_f1=60.13; corrected=70.40; spoiled=83.60; affected=49.08 |
| drop_image_0.3/repair_memory | 47.70 | +0.41 | tail_f1=60.62; corrected=65.00; spoiled=78.00; affected=48.92 |
| drop_image_0.3/repair_random | 47.82 | +0.53 | tail_f1=60.60; corrected=65.60; spoiled=77.00; affected=49.16 |
| drop_image_0.5/baseline | 44.83 | +0.00 | tail_f1=56.97; corrected=0.00; spoiled=0.00; affected=49.75 |
| drop_image_0.5/clean_plus_fixed | 47.86 | +3.02 | tail_f1=60.21; corrected=156.00; spoiled=87.60; affected=52.91 |
| drop_image_0.5/fixed | 47.31 | +2.48 | tail_f1=58.93; corrected=230.60; spoiled=157.20; affected=53.29 |
| drop_image_0.5/repair_both | 45.23 | +0.40 | tail_f1=56.61; corrected=72.40; spoiled=87.80; affected=48.79 |
| drop_image_0.5/repair_memory | 45.34 | +0.51 | tail_f1=57.12; corrected=66.20; spoiled=81.60; affected=48.69 |
| drop_image_0.5/repair_random | 45.46 | +0.63 | tail_f1=57.26; corrected=67.20; spoiled=78.60; affected=48.93 |
| drop_text_0.1/baseline | 49.89 | +0.00 | tail_f1=60.47; corrected=0.00; spoiled=0.00; affected=52.57 |
| drop_text_0.1/clean_plus_fixed | 50.97 | +1.08 | tail_f1=61.35; corrected=102.40; spoiled=68.60; affected=55.03 |
| drop_text_0.1/fixed | 50.12 | +0.22 | tail_f1=59.92; corrected=148.20; spoiled=125.40; affected=55.27 |
| drop_text_0.1/repair_both | 50.27 | +0.38 | tail_f1=59.93; corrected=70.60; spoiled=76.40; affected=52.10 |
| drop_text_0.1/repair_memory | 50.37 | +0.48 | tail_f1=60.21; corrected=66.60; spoiled=69.20; affected=51.98 |
| drop_text_0.1/repair_random | 50.33 | +0.44 | tail_f1=60.23; corrected=64.60; spoiled=67.60; affected=52.28 |
| drop_text_0.3/baseline | 48.04 | +0.00 | tail_f1=58.93; corrected=0.00; spoiled=0.00; affected=51.86 |
| drop_text_0.3/clean_plus_fixed | 49.73 | +1.68 | tail_f1=60.08; corrected=124.00; spoiled=78.20; affected=54.02 |
| drop_text_0.3/fixed | 48.75 | +0.70 | tail_f1=57.98; corrected=175.60; spoiled=141.00; affected=53.20 |
| drop_text_0.3/repair_both | 48.50 | +0.46 | tail_f1=58.55; corrected=73.20; spoiled=79.40; affected=51.00 |
| drop_text_0.3/repair_memory | 48.69 | +0.65 | tail_f1=59.16; corrected=70.00; spoiled=71.00; affected=51.30 |
| drop_text_0.3/repair_random | 48.65 | +0.61 | tail_f1=59.12; corrected=67.60; spoiled=69.60; affected=51.40 |
| drop_text_0.5/baseline | 47.37 | +0.00 | tail_f1=59.20; corrected=0.00; spoiled=0.00; affected=52.47 |
| drop_text_0.5/clean_plus_fixed | 48.95 | +1.58 | tail_f1=58.92; corrected=139.40; spoiled=86.40; affected=54.71 |
| drop_text_0.5/fixed | 47.98 | +0.61 | tail_f1=56.63; corrected=192.40; spoiled=154.40; affected=53.75 |
| drop_text_0.5/repair_both | 47.67 | +0.29 | tail_f1=58.09; corrected=73.20; spoiled=82.00; affected=52.00 |
| drop_text_0.5/repair_memory | 47.78 | +0.40 | tail_f1=58.67; corrected=69.40; spoiled=75.80; affected=52.07 |
| drop_text_0.5/repair_random | 47.76 | +0.39 | tail_f1=58.47; corrected=69.40; spoiled=74.20; affected=52.25 |
| hard_swap_image_0.1/baseline | 48.73 | +0.00 | tail_f1=60.91; corrected=0.00; spoiled=0.00; affected=42.69 |
| hard_swap_image_0.1/clean_plus_fixed | 48.31 | -0.41 | tail_f1=61.08; corrected=84.60; spoiled=86.00; affected=34.85 |
| hard_swap_image_0.1/fixed | 47.14 | -1.59 | tail_f1=59.58; corrected=131.40; spoiled=154.40; affected=29.10 |
| hard_swap_image_0.1/repair_both | 49.01 | +0.28 | tail_f1=60.14; corrected=67.80; spoiled=81.60; affected=41.20 |
| hard_swap_image_0.1/repair_memory | 49.16 | +0.43 | tail_f1=60.51; corrected=64.20; spoiled=72.40; affected=41.56 |
| hard_swap_image_0.1/repair_random | 49.12 | +0.40 | tail_f1=60.29; corrected=62.40; spoiled=71.00; affected=41.62 |
| hard_swap_image_0.3/baseline | 44.82 | +0.00 | tail_f1=55.33; corrected=0.00; spoiled=0.00; affected=43.44 |
| hard_swap_image_0.3/clean_plus_fixed | 43.02 | -1.80 | tail_f1=53.08; corrected=72.40; spoiled=119.60; affected=36.80 |
| hard_swap_image_0.3/fixed | 40.59 | -4.23 | tail_f1=50.03; corrected=108.80; spoiled=215.20; affected=31.16 |
| hard_swap_image_0.3/repair_both | 45.07 | +0.25 | tail_f1=55.20; corrected=66.20; spoiled=84.80; affected=41.90 |
| hard_swap_image_0.3/repair_memory | 45.10 | +0.28 | tail_f1=55.14; corrected=60.60; spoiled=75.20; affected=42.18 |
| hard_swap_image_0.3/repair_random | 45.00 | +0.19 | tail_f1=55.23; corrected=59.40; spoiled=76.40; affected=42.00 |
| hard_swap_image_0.5/baseline | 41.09 | +0.00 | tail_f1=51.78; corrected=0.00; spoiled=0.00; affected=42.21 |
| hard_swap_image_0.5/clean_plus_fixed | 38.21 | -2.88 | tail_f1=47.75; corrected=60.60; spoiled=152.80; affected=35.84 |
| hard_swap_image_0.5/fixed | 34.51 | -6.58 | tail_f1=41.76; corrected=90.40; spoiled=281.00; affected=30.02 |
| hard_swap_image_0.5/repair_both | 41.58 | +0.49 | tail_f1=52.41; corrected=68.60; spoiled=89.80; affected=40.95 |
| hard_swap_image_0.5/repair_memory | 41.60 | +0.51 | tail_f1=52.30; corrected=62.80; spoiled=81.20; affected=41.07 |
| hard_swap_image_0.5/repair_random | 41.49 | +0.40 | tail_f1=52.42; corrected=60.20; spoiled=81.20; affected=41.03 |
| hard_swap_text_0.1/baseline | 49.55 | +0.00 | tail_f1=61.79; corrected=0.00; spoiled=0.00; affected=48.38 |
| hard_swap_text_0.1/clean_plus_fixed | 49.70 | +0.15 | tail_f1=60.80; corrected=90.40; spoiled=84.00; affected=41.98 |
| hard_swap_text_0.1/fixed | 48.03 | -1.52 | tail_f1=58.68; corrected=125.00; spoiled=158.00; affected=34.31 |
| hard_swap_text_0.1/repair_both | 50.35 | +0.80 | tail_f1=61.80; corrected=73.60; spoiled=77.20; affected=47.96 |
| hard_swap_text_0.1/repair_memory | 50.41 | +0.87 | tail_f1=62.05; corrected=69.20; spoiled=70.80; affected=47.90 |
| hard_swap_text_0.1/repair_random | 50.37 | +0.82 | tail_f1=61.97; corrected=67.60; spoiled=69.40; affected=48.14 |
| hard_swap_text_0.3/baseline | 46.60 | +0.00 | tail_f1=58.48; corrected=0.00; spoiled=0.00; affected=47.40 |
| hard_swap_text_0.3/clean_plus_fixed | 45.02 | -1.58 | tail_f1=55.17; corrected=76.00; spoiled=124.60; affected=39.90 |
| hard_swap_text_0.3/fixed | 41.95 | -4.65 | tail_f1=51.55; corrected=104.80; spoiled=234.40; affected=32.50 |
| hard_swap_text_0.3/repair_both | 47.43 | +0.83 | tail_f1=58.90; corrected=69.20; spoiled=79.40; affected=46.10 |
| hard_swap_text_0.3/repair_memory | 47.44 | +0.84 | tail_f1=59.17; corrected=65.60; spoiled=73.00; affected=46.20 |
| hard_swap_text_0.3/repair_random | 47.22 | +0.62 | tail_f1=58.66; corrected=64.80; spoiled=73.00; affected=46.26 |
| hard_swap_text_0.5/baseline | 44.38 | +0.00 | tail_f1=55.47; corrected=0.00; spoiled=0.00; affected=47.93 |
| hard_swap_text_0.5/clean_plus_fixed | 41.33 | -3.05 | tail_f1=50.51; corrected=62.80; spoiled=158.40; affected=41.34 |
| hard_swap_text_0.5/fixed | 37.06 | -7.32 | tail_f1=44.81; corrected=82.60; spoiled=296.40; affected=34.30 |
| hard_swap_text_0.5/repair_both | 45.12 | +0.74 | tail_f1=56.04; corrected=65.80; spoiled=86.80; affected=46.86 |
| hard_swap_text_0.5/repair_memory | 45.20 | +0.82 | tail_f1=56.37; corrected=62.20; spoiled=80.40; affected=46.99 |
| hard_swap_text_0.5/repair_random | 44.87 | +0.50 | tail_f1=55.67; corrected=60.40; spoiled=80.60; affected=46.97 |

### 9. Projection width and raw neighbor overlap

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| 128/baseline | 47.27 | +0.00 | tail_f1=59.11; corrected=0.00; spoiled=0.00; text overlap=0.505, image overlap=0.463 |
| 128/fixed | 49.60 | +2.33 | tail_f1=61.74; corrected=169.00; spoiled=102.40; text overlap=0.505, image overlap=0.463 |
| 128/local_tuned_blend | 49.01 | +1.74 | tail_f1=60.76; corrected=72.80; spoiled=46.20; text overlap=0.505, image overlap=0.463 |
| 128/rival | 49.61 | +2.34 | tail_f1=61.34; corrected=97.20; spoiled=61.20; text overlap=0.505, image overlap=0.463 |
| 256/baseline | 50.11 | +0.00 | tail_f1=61.02; corrected=0.00; spoiled=0.00; text overlap=0.557, image overlap=0.495 |
| 256/fixed | 50.36 | +0.25 | tail_f1=60.80; corrected=139.40; spoiled=117.20; text overlap=0.557, image overlap=0.495 |
| 256/local_tuned_blend | 51.25 | +1.14 | tail_f1=60.92; corrected=60.80; spoiled=41.40; text overlap=0.557, image overlap=0.495 |
| 256/rival | 51.20 | +1.09 | tail_f1=60.82; corrected=79.80; spoiled=61.80; text overlap=0.557, image overlap=0.495 |
| 512/baseline | 50.80 | +0.00 | tail_f1=59.82; corrected=0.00; spoiled=0.00; text overlap=0.587, image overlap=0.521 |
| 512/fixed | 51.33 | +0.53 | tail_f1=61.85; corrected=117.20; spoiled=96.40; text overlap=0.587, image overlap=0.521 |
| 512/local_tuned_blend | 51.54 | +0.74 | tail_f1=61.48; corrected=56.20; spoiled=37.00; text overlap=0.587, image overlap=0.521 |
| 512/rival | 51.98 | +1.18 | tail_f1=62.54; corrected=73.80; spoiled=52.20; text overlap=0.587, image overlap=0.521 |

### 10. Frozen transfer from Grocery

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline | 50.11 | +0.00 | tail_f1=61.02; corrected=0.00; spoiled=0.00 |
| grocery_frozen | 48.71 | -1.40 | tail_f1=56.05; corrected=125.40; spoiled=159.40 |
| local_tuned_blend | 51.25 | +1.14 | tail_f1=60.92; corrected=60.80; spoiled=41.40 |
| local_vs_frozen | 51.25 | +2.54 | tail_f1=60.92; corrected=144.20; spoiled=90.80 |

## Toys / roberta-clip


### 1. Encoder and method comparison

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline | 74.29 | +0.00 | tail_f1=67.51; corrected=0.00; spoiled=0.00 |
| fixed | 75.23 | +0.94 | tail_f1=69.43; corrected=125.00; spoiled=89.20 |
| local_tuned_blend | 75.10 | +0.81 | tail_f1=69.30; corrected=84.60; spoiled=57.20 |
| rival | 75.12 | +0.83 | tail_f1=69.26; corrected=62.40; spoiled=37.60 |

### 2. Matched cleaning ablation

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline | 74.29 | +0.00 | tail_f1=67.51; corrected=0.00; spoiled=0.00 |
| clean_increment | 75.10 | +0.08 | tail_f1=69.30; corrected=22.40; spoiled=21.20 |
| local_tuned_blend | 75.10 | +0.81 | tail_f1=69.30; corrected=84.60; spoiled=57.20 |
| no_clean | 75.01 | +0.72 | tail_f1=69.03; corrected=78.80; spoiled=52.60 |

### 3. Class balancing and rival retrieval

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| global_prior_0.0 | 75.15 | +0.87 | tail_f1=69.49; corrected=127.00; spoiled=90.80 |
| global_prior_0.5 | 75.25 | +0.97 | tail_f1=69.50; corrected=124.20; spoiled=89.60 |
| rival | 75.12 | +0.83 | tail_f1=69.26; corrected=62.40; spoiled=37.60; candidate_coverage=93.86 |

### 4. Selective retrieval at equal coverage

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline_uncertainty_0.1 | 74.64 | +0.36 | tail_f1=68.75; corrected=69.20; spoiled=57.80; coverage=10.00 |
| baseline_uncertainty_0.25 | 75.25 | +0.96 | tail_f1=69.68; corrected=119.60; spoiled=85.20; coverage=25.01 |
| baseline_uncertainty_0.5 | 75.25 | +0.96 | tail_f1=69.43; corrected=125.00; spoiled=88.20; coverage=50.01 |
| baseline_uncertainty_0.75 | 75.23 | +0.94 | tail_f1=69.43; corrected=125.00; spoiled=89.20; coverage=74.99 |
| neighbor_quality_0.1 | 74.65 | +0.36 | tail_f1=67.96; corrected=12.40; spoiled=3.40; coverage=10.00 |
| neighbor_quality_0.25 | 74.81 | +0.52 | tail_f1=68.14; corrected=26.80; spoiled=12.80; coverage=25.01 |
| neighbor_quality_0.5 | 75.06 | +0.77 | tail_f1=68.25; corrected=60.60; spoiled=32.20; coverage=50.01 |
| neighbor_quality_0.75 | 75.12 | +0.83 | tail_f1=69.43; corrected=97.20; spoiled=65.20; coverage=74.99 |
| random_0.1 | 74.44 | +0.15 | tail_f1=68.27; corrected=8.60; spoiled=7.60; coverage=10.00 |
| random_0.25 | 74.55 | +0.27 | tail_f1=68.57; corrected=29.00; spoiled=23.80; coverage=25.01 |
| random_0.5 | 74.80 | +0.52 | tail_f1=67.81; corrected=65.60; spoiled=45.20; coverage=50.01 |
| random_0.75 | 75.09 | +0.80 | tail_f1=68.78; corrected=100.60; spoiled=71.00; coverage=74.99 |
| ungated | 75.23 | +0.94 | tail_f1=69.43; corrected=125.00; spoiled=89.20 |

### 5. Retrieval inside and outside two hops

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| far | 73.70 | -0.77 | tail_f1=66.57; corrected=108.00; spoiled=121.00 |
| far_low_degree | 70.89 | +0.37 | tail_f1=65.25; corrected=76.40; spoiled=68.40 |
| near | 77.61 | +3.14 | tail_f1=73.86; corrected=249.60; spoiled=155.40 |
| near_low_degree | 74.80 | +4.28 | tail_f1=72.10; corrected=180.00; spoiled=103.80 |

### 6. Local modality and interaction ablation

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| concat | 73.75 | -0.54 | tail_f1=67.24; corrected=62.40; spoiled=79.80 |
| concat_disagreement | 63.73 | -1.10 | tail_f1=60.35; corrected=36.00; spoiled=57.00 |
| concat_low_degree | 70.14 | -0.21 | tail_f1=64.18; corrected=37.40; spoiled=43.20 |
| image | 73.95 | -0.33 | tail_f1=67.28; corrected=50.20; spoiled=54.00 |
| image_disagreement | 64.28 | -0.54 | tail_f1=60.62; corrected=28.80; spoiled=38.00 |
| image_low_degree | 70.15 | -0.20 | tail_f1=64.13; corrected=30.20; spoiled=34.20 |
| interaction | 73.66 | -0.63 | tail_f1=66.93; corrected=75.60; spoiled=90.00 |
| interaction_disagreement | 63.91 | -0.92 | tail_f1=60.17; corrected=47.20; spoiled=62.60 |
| interaction_low_degree | 70.07 | -0.28 | tail_f1=64.02; corrected=47.20; spoiled=51.80 |
| text | 74.21 | -0.08 | tail_f1=68.11; corrected=62.00; spoiled=63.00 |
| text_disagreement | 64.61 | -0.21 | tail_f1=61.47; corrected=40.00; spoiled=47.00 |
| text_low_degree | 70.72 | +0.38 | tail_f1=65.13; corrected=39.60; spoiled=31.80 |

### 7. Joint versus independent retrieval

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| independent_matched | 74.66 | +0.38 | tail_f1=68.30; corrected=93.60; spoiled=77.80 |
| joint_fixed | 74.34 | +0.05 | tail_f1=68.67; corrected=80.60; spoiled=88.40 |
| joint_rank | 73.96 | -0.33 | tail_f1=67.24; corrected=66.80; spoiled=84.40 |
| local_only_matched | 73.83 | -0.46 | tail_f1=67.36; corrected=82.20; spoiled=105.80 |

### 8. Corruption severity

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| drop_image_0.1/baseline | 73.74 | +0.00 | tail_f1=66.68; corrected=0.00; spoiled=0.00; affected=74.25 |
| drop_image_0.1/clean_plus_fixed | 74.70 | +0.97 | tail_f1=68.60; corrected=94.20; spoiled=60.00; affected=75.65 |
| drop_image_0.1/fixed | 74.90 | +1.16 | tail_f1=68.88; corrected=138.40; spoiled=94.20; affected=76.28 |
| drop_image_0.1/repair_both | 73.43 | -0.31 | tail_f1=67.43; corrected=51.20; spoiled=76.20; affected=73.91 |
| drop_image_0.1/repair_memory | 73.45 | -0.28 | tail_f1=67.48; corrected=51.20; spoiled=75.60; affected=73.96 |
| drop_image_0.1/repair_random | 73.42 | -0.32 | tail_f1=67.38; corrected=51.20; spoiled=76.40; affected=73.91 |
| drop_image_0.3/baseline | 72.10 | +0.00 | tail_f1=64.39; corrected=0.00; spoiled=0.00; affected=71.16 |
| drop_image_0.3/clean_plus_fixed | 73.74 | +1.64 | tail_f1=66.99; corrected=126.40; spoiled=65.00; affected=74.14 |
| drop_image_0.3/fixed | 73.93 | +1.83 | tail_f1=67.42; corrected=176.20; spoiled=107.80; affected=74.07 |
| drop_image_0.3/repair_both | 71.93 | -0.16 | tail_f1=65.03; corrected=57.40; spoiled=77.00; affected=70.98 |
| drop_image_0.3/repair_memory | 71.93 | -0.16 | tail_f1=65.09; corrected=57.00; spoiled=77.00; affected=70.98 |
| drop_image_0.3/repair_random | 71.91 | -0.18 | tail_f1=64.96; corrected=57.20; spoiled=77.40; affected=71.00 |
| drop_image_0.5/baseline | 70.83 | +0.00 | tail_f1=62.53; corrected=0.00; spoiled=0.00; affected=72.08 |
| drop_image_0.5/clean_plus_fixed | 72.99 | +2.16 | tail_f1=65.98; corrected=153.60; spoiled=74.40; affected=75.05 |
| drop_image_0.5/fixed | 73.11 | +2.28 | tail_f1=66.01; corrected=209.60; spoiled=127.80; affected=75.02 |
| drop_image_0.5/repair_both | 70.67 | -0.16 | tail_f1=63.53; corrected=59.60; spoiled=82.40; affected=71.59 |
| drop_image_0.5/repair_memory | 70.67 | -0.16 | tail_f1=63.54; corrected=59.00; spoiled=82.00; affected=71.58 |
| drop_image_0.5/repair_random | 70.64 | -0.19 | tail_f1=63.46; corrected=59.40; spoiled=82.60; affected=71.61 |
| drop_text_0.1/baseline | 73.79 | +0.00 | tail_f1=67.07; corrected=0.00; spoiled=0.00; affected=68.70 |
| drop_text_0.1/clean_plus_fixed | 74.88 | +1.09 | tail_f1=69.58; corrected=102.80; spoiled=67.80; affected=72.32 |
| drop_text_0.1/fixed | 74.90 | +1.11 | tail_f1=69.38; corrected=143.60; spoiled=104.20; affected=72.32 |
| drop_text_0.1/repair_both | 73.46 | -0.33 | tail_f1=67.49; corrected=49.20; spoiled=71.20; affected=67.63 |
| drop_text_0.1/repair_memory | 73.45 | -0.34 | tail_f1=67.46; corrected=49.00; spoiled=71.00; affected=67.54 |
| drop_text_0.1/repair_random | 73.44 | -0.35 | tail_f1=67.44; corrected=49.20; spoiled=71.80; affected=67.58 |
| drop_text_0.3/baseline | 72.70 | +0.00 | tail_f1=66.75; corrected=0.00; spoiled=0.00; affected=68.57 |
| drop_text_0.3/clean_plus_fixed | 74.27 | +1.57 | tail_f1=69.22; corrected=138.20; spoiled=78.20; affected=72.53 |
| drop_text_0.3/fixed | 74.11 | +1.41 | tail_f1=68.82; corrected=184.40; spoiled=126.60; affected=72.43 |
| drop_text_0.3/repair_both | 72.33 | -0.38 | tail_f1=66.79; corrected=53.20; spoiled=75.00; affected=67.95 |
| drop_text_0.3/repair_memory | 72.32 | -0.39 | tail_f1=66.77; corrected=52.80; spoiled=74.80; affected=67.94 |
| drop_text_0.3/repair_random | 72.32 | -0.38 | tail_f1=66.77; corrected=53.40; spoiled=75.40; affected=67.95 |
| drop_text_0.5/baseline | 70.72 | +0.00 | tail_f1=63.69; corrected=0.00; spoiled=0.00; affected=69.44 |
| drop_text_0.5/clean_plus_fixed | 73.05 | +2.33 | tail_f1=67.74; corrected=174.40; spoiled=88.00; affected=72.81 |
| drop_text_0.5/fixed | 72.46 | +1.74 | tail_f1=66.31; corrected=227.00; spoiled=151.60; affected=72.27 |
| drop_text_0.5/repair_both | 70.53 | -0.19 | tail_f1=64.74; corrected=55.40; spoiled=76.40; affected=68.69 |
| drop_text_0.5/repair_memory | 70.52 | -0.20 | tail_f1=64.73; corrected=55.00; spoiled=76.40; affected=68.68 |
| drop_text_0.5/repair_random | 70.53 | -0.19 | tail_f1=64.72; corrected=55.40; spoiled=76.80; affected=68.67 |
| hard_swap_image_0.1/baseline | 72.28 | +0.00 | tail_f1=65.90; corrected=0.00; spoiled=0.00; affected=59.37 |
| hard_swap_image_0.1/clean_plus_fixed | 72.74 | +0.45 | tail_f1=67.33; corrected=81.20; spoiled=72.00; affected=54.49 |
| hard_swap_image_0.1/fixed | 72.24 | -0.04 | tail_f1=66.03; corrected=116.60; spoiled=122.40; affected=49.03 |
| hard_swap_image_0.1/repair_both | 71.96 | -0.32 | tail_f1=66.48; corrected=49.00; spoiled=75.00; affected=58.74 |
| hard_swap_image_0.1/repair_memory | 71.98 | -0.31 | tail_f1=66.52; corrected=49.20; spoiled=74.80; affected=58.84 |
| hard_swap_image_0.1/repair_random | 71.95 | -0.34 | tail_f1=66.45; corrected=49.00; spoiled=75.60; affected=58.70 |
| hard_swap_image_0.3/baseline | 68.47 | +0.00 | tail_f1=60.51; corrected=0.00; spoiled=0.00; affected=58.12 |
| hard_swap_image_0.3/clean_plus_fixed | 67.46 | -1.01 | tail_f1=60.69; corrected=71.60; spoiled=114.00; affected=52.67 |
| hard_swap_image_0.3/fixed | 65.55 | -2.92 | tail_f1=57.99; corrected=97.40; spoiled=203.40; affected=47.09 |
| hard_swap_image_0.3/repair_both | 68.14 | -0.34 | tail_f1=61.28; corrected=51.80; spoiled=79.80; affected=57.52 |
| hard_swap_image_0.3/repair_memory | 68.11 | -0.36 | tail_f1=61.19; corrected=51.40; spoiled=80.00; affected=57.54 |
| hard_swap_image_0.3/repair_random | 68.11 | -0.36 | tail_f1=61.21; corrected=51.80; spoiled=80.80; affected=57.50 |
| hard_swap_image_0.5/baseline | 63.65 | +0.00 | tail_f1=54.23; corrected=0.00; spoiled=0.00; affected=58.06 |
| hard_swap_image_0.5/clean_plus_fixed | 61.39 | -2.26 | tail_f1=53.22; corrected=60.20; spoiled=156.20; affected=52.64 |
| hard_swap_image_0.5/fixed | 58.31 | -5.34 | tail_f1=49.36; corrected=74.80; spoiled=284.60; affected=47.06 |
| hard_swap_image_0.5/repair_both | 63.54 | -0.11 | tail_f1=55.83; corrected=63.40; spoiled=89.00; affected=57.59 |
| hard_swap_image_0.5/repair_memory | 63.52 | -0.13 | tail_f1=55.69; corrected=63.20; spoiled=89.00; affected=57.58 |
| hard_swap_image_0.5/repair_random | 63.54 | -0.11 | tail_f1=55.85; corrected=63.80; spoiled=89.80; affected=57.60 |
| hard_swap_text_0.1/baseline | 72.76 | +0.00 | tail_f1=65.92; corrected=0.00; spoiled=0.00; affected=59.66 |
| hard_swap_text_0.1/clean_plus_fixed | 73.06 | +0.30 | tail_f1=66.77; corrected=79.20; spoiled=70.60; affected=56.76 |
| hard_swap_text_0.1/fixed | 72.61 | -0.16 | tail_f1=66.76; corrected=115.40; spoiled=123.20; affected=51.45 |
| hard_swap_text_0.1/repair_both | 72.42 | -0.34 | tail_f1=65.93; corrected=49.60; spoiled=70.80; affected=58.74 |
| hard_swap_text_0.1/repair_memory | 72.43 | -0.33 | tail_f1=65.96; corrected=49.60; spoiled=70.80; affected=58.65 |
| hard_swap_text_0.1/repair_random | 72.44 | -0.33 | tail_f1=65.94; corrected=49.60; spoiled=70.60; affected=58.84 |
| hard_swap_text_0.3/baseline | 69.71 | +0.00 | tail_f1=62.12; corrected=0.00; spoiled=0.00; affected=60.26 |
| hard_swap_text_0.3/clean_plus_fixed | 69.12 | -0.59 | tail_f1=62.51; corrected=71.20; spoiled=102.20; affected=56.80 |
| hard_swap_text_0.3/fixed | 67.77 | -1.94 | tail_f1=61.61; corrected=98.00; spoiled=178.00; affected=52.93 |
| hard_swap_text_0.3/repair_both | 69.41 | -0.30 | tail_f1=62.67; corrected=54.40; spoiled=79.60; affected=59.29 |
| hard_swap_text_0.3/repair_memory | 69.44 | -0.27 | tail_f1=62.70; corrected=55.00; spoiled=79.60; affected=59.29 |
| hard_swap_text_0.3/repair_random | 69.42 | -0.29 | tail_f1=62.68; corrected=54.60; spoiled=79.80; affected=59.31 |
| hard_swap_text_0.5/baseline | 65.68 | +0.00 | tail_f1=56.46; corrected=0.00; spoiled=0.00; affected=60.56 |
| hard_swap_text_0.5/clean_plus_fixed | 64.54 | -1.15 | tail_f1=56.89; corrected=68.00; spoiled=126.80; affected=56.92 |
| hard_swap_text_0.5/fixed | 62.33 | -3.35 | tail_f1=55.56; corrected=90.00; spoiled=235.00; affected=52.75 |
| hard_swap_text_0.5/repair_both | 65.36 | -0.32 | tail_f1=57.10; corrected=57.20; spoiled=85.60; affected=59.37 |
| hard_swap_text_0.5/repair_memory | 65.39 | -0.29 | tail_f1=57.12; corrected=58.40; spoiled=86.20; affected=59.39 |
| hard_swap_text_0.5/repair_random | 65.37 | -0.31 | tail_f1=57.12; corrected=57.40; spoiled=85.80; affected=59.38 |

### 9. Projection width and raw neighbor overlap

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| 128/baseline | 74.53 | +0.00 | tail_f1=69.23; corrected=0.00; spoiled=0.00; text overlap=0.378, image overlap=0.540 |
| 128/fixed | 75.01 | +0.48 | tail_f1=69.11; corrected=121.40; spoiled=84.20; text overlap=0.378, image overlap=0.540 |
| 128/local_tuned_blend | 75.18 | +0.65 | tail_f1=69.30; corrected=86.80; spoiled=51.40; text overlap=0.378, image overlap=0.540 |
| 128/rival | 75.23 | +0.70 | tail_f1=69.67; corrected=65.00; spoiled=32.40; text overlap=0.378, image overlap=0.540 |
| 256/baseline | 74.29 | +0.00 | tail_f1=67.51; corrected=0.00; spoiled=0.00; text overlap=0.428, image overlap=0.648 |
| 256/fixed | 75.23 | +0.94 | tail_f1=69.43; corrected=125.00; spoiled=89.20; text overlap=0.428, image overlap=0.648 |
| 256/local_tuned_blend | 75.10 | +0.81 | tail_f1=69.30; corrected=84.60; spoiled=57.20; text overlap=0.428, image overlap=0.648 |
| 256/rival | 75.12 | +0.83 | tail_f1=69.26; corrected=62.40; spoiled=37.60; text overlap=0.428, image overlap=0.648 |
| 512/baseline | 75.36 | +0.00 | tail_f1=68.77; corrected=0.00; spoiled=0.00; text overlap=0.464, image overlap=0.736 |
| 512/fixed | 75.84 | +0.48 | tail_f1=69.65; corrected=111.00; spoiled=82.00; text overlap=0.464, image overlap=0.736 |
| 512/local_tuned_blend | 76.03 | +0.67 | tail_f1=69.76; corrected=74.40; spoiled=49.00; text overlap=0.464, image overlap=0.736 |
| 512/rival | 76.04 | +0.68 | tail_f1=69.70; corrected=58.80; spoiled=32.20; text overlap=0.464, image overlap=0.736 |

### 10. Frozen transfer from Grocery

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline | 74.29 | +0.00 | tail_f1=67.51; corrected=0.00; spoiled=0.00 |
| grocery_frozen | 74.66 | +0.37 | tail_f1=68.93; corrected=102.20; spoiled=88.20 |
| local_tuned_blend | 75.10 | +0.81 | tail_f1=69.30; corrected=84.60; spoiled=57.20 |
| local_vs_frozen | 75.10 | +0.44 | tail_f1=69.30; corrected=82.80; spoiled=69.40 |

## Toys / qwen


### 1. Encoder and method comparison

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline | 78.94 | +0.00 | tail_f1=73.97; corrected=0.00; spoiled=0.00 |
| fixed | 79.70 | +0.76 | tail_f1=76.19; corrected=62.00; spoiled=38.20 |
| local_tuned_blend | 79.30 | +0.36 | tail_f1=75.10; corrected=42.80; spoiled=29.00 |
| rival | 79.52 | +0.58 | tail_f1=75.44; corrected=51.60; spoiled=34.00 |

### 2. Matched cleaning ablation

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline | 78.94 | +0.00 | tail_f1=73.97; corrected=0.00; spoiled=0.00 |
| clean_increment | 79.30 | +0.10 | tail_f1=75.10; corrected=8.40; spoiled=6.20 |
| local_tuned_blend | 79.30 | +0.36 | tail_f1=75.10; corrected=42.80; spoiled=29.00 |
| no_clean | 79.20 | +0.26 | tail_f1=74.86; corrected=39.40; spoiled=27.80 |

### 3. Class balancing and rival retrieval

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| global_prior_0.0 | 79.55 | +0.61 | tail_f1=75.92; corrected=60.00; spoiled=39.60 |
| global_prior_0.5 | 79.69 | +0.75 | tail_f1=76.19; corrected=63.00; spoiled=40.00 |
| rival | 79.52 | +0.58 | tail_f1=75.44; corrected=51.60; spoiled=34.00; candidate_coverage=95.19 |

### 4. Selective retrieval at equal coverage

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline_uncertainty_0.1 | 79.49 | +0.55 | tail_f1=75.72; corrected=52.60; spoiled=35.60; coverage=10.00 |
| baseline_uncertainty_0.25 | 79.70 | +0.76 | tail_f1=76.19; corrected=62.00; spoiled=38.20; coverage=25.01 |
| baseline_uncertainty_0.5 | 79.70 | +0.76 | tail_f1=76.19; corrected=62.00; spoiled=38.20; coverage=50.01 |
| baseline_uncertainty_0.75 | 79.70 | +0.76 | tail_f1=76.19; corrected=62.00; spoiled=38.20; coverage=74.99 |
| neighbor_quality_0.1 | 78.92 | -0.02 | tail_f1=73.91; corrected=2.80; spoiled=3.60; coverage=10.00 |
| neighbor_quality_0.25 | 79.05 | +0.11 | tail_f1=74.07; corrected=9.00; spoiled=5.80; coverage=25.01 |
| neighbor_quality_0.5 | 79.31 | +0.37 | tail_f1=74.72; corrected=21.20; spoiled=9.40; coverage=50.01 |
| neighbor_quality_0.75 | 79.37 | +0.43 | tail_f1=75.06; corrected=39.00; spoiled=24.20; coverage=74.99 |
| random_0.1 | 79.13 | +0.19 | tail_f1=74.36; corrected=9.20; spoiled=2.60; coverage=10.00 |
| random_0.25 | 79.25 | +0.31 | tail_f1=74.89; corrected=17.60; spoiled=10.80; coverage=25.01 |
| random_0.5 | 79.53 | +0.59 | tail_f1=75.32; corrected=33.40; spoiled=17.20; coverage=50.01 |
| random_0.75 | 79.67 | +0.73 | tail_f1=75.88; corrected=50.80; spoiled=28.40; coverage=74.99 |
| ungated | 79.70 | +0.76 | tail_f1=76.19; corrected=62.00; spoiled=38.20 |

### 5. Retrieval inside and outside two hops

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| far | 78.83 | -0.17 | tail_f1=74.13; corrected=47.80; spoiled=51.40 |
| far_low_degree | 76.93 | +0.03 | tail_f1=71.86; corrected=34.20; spoiled=30.40 |
| near | 80.59 | +1.59 | tail_f1=76.65; corrected=109.00; spoiled=64.20 |
| near_low_degree | 79.42 | +2.52 | tail_f1=76.83; corrected=82.60; spoiled=40.00 |

### 6. Local modality and interaction ablation

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| concat | 79.10 | +0.16 | tail_f1=74.66; corrected=28.00; spoiled=23.00 |
| concat_disagreement | 65.41 | +0.44 | tail_f1=60.51; corrected=17.80; spoiled=13.80 |
| concat_low_degree | 76.87 | +0.03 | tail_f1=72.43; corrected=17.20; spoiled=16.20 |
| image | 78.81 | -0.13 | tail_f1=74.31; corrected=23.60; spoiled=25.20 |
| image_disagreement | 64.42 | -0.54 | tail_f1=59.35; corrected=12.40; spoiled=17.80 |
| image_low_degree | 76.64 | -0.21 | tail_f1=72.17; corrected=15.60; spoiled=16.60 |
| interaction | 79.11 | +0.17 | tail_f1=74.42; corrected=33.20; spoiled=26.00 |
| interaction_disagreement | 65.48 | +0.52 | tail_f1=59.70; corrected=21.20; spoiled=14.80 |
| interaction_low_degree | 76.88 | +0.04 | tail_f1=72.02; corrected=20.60; spoiled=17.40 |
| text | 79.37 | +0.43 | tail_f1=74.44; corrected=31.40; spoiled=16.80 |
| text_disagreement | 65.88 | +0.91 | tail_f1=59.31; corrected=21.00; spoiled=9.60 |
| text_low_degree | 77.37 | +0.53 | tail_f1=72.29; corrected=20.20; spoiled=9.20 |

### 7. Joint versus independent retrieval

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| independent_matched | 79.57 | +0.63 | tail_f1=75.81; corrected=75.20; spoiled=61.00 |
| joint_fixed | 79.20 | +0.25 | tail_f1=75.46; corrected=71.40; spoiled=76.60 |
| joint_rank | 79.00 | +0.06 | tail_f1=75.24; corrected=60.20; spoiled=71.20 |
| local_only_matched | 79.15 | +0.21 | tail_f1=75.42; corrected=85.60; spoiled=91.60 |

### 8. Corruption severity

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| drop_image_0.1/baseline | 78.83 | +0.00 | tail_f1=74.41; corrected=0.00; spoiled=0.00; affected=79.86 |
| drop_image_0.1/clean_plus_fixed | 79.35 | +0.53 | tail_f1=75.60; corrected=53.20; spoiled=31.40; affected=81.59 |
| drop_image_0.1/fixed | 79.70 | +0.88 | tail_f1=76.49; corrected=72.80; spoiled=42.00; affected=82.13 |
| drop_image_0.1/repair_both | 78.66 | -0.17 | tail_f1=74.06; corrected=33.80; spoiled=43.00; affected=79.76 |
| drop_image_0.1/repair_memory | 78.77 | -0.06 | tail_f1=74.39; corrected=16.40; spoiled=21.00; affected=79.32 |
| drop_image_0.1/repair_random | 78.65 | -0.18 | tail_f1=74.18; corrected=33.60; spoiled=44.20; affected=79.81 |
| drop_image_0.3/baseline | 77.68 | +0.00 | tail_f1=72.59; corrected=0.00; spoiled=0.00; affected=77.05 |
| drop_image_0.3/clean_plus_fixed | 78.62 | +0.94 | tail_f1=74.32; corrected=72.20; spoiled=36.20; affected=78.87 |
| drop_image_0.3/fixed | 79.05 | +1.37 | tail_f1=75.45; corrected=99.20; spoiled=50.40; affected=79.44 |
| drop_image_0.3/repair_both | 77.60 | -0.08 | tail_f1=72.41; corrected=36.40; spoiled=44.40; affected=77.00 |
| drop_image_0.3/repair_memory | 77.70 | +0.02 | tail_f1=72.67; corrected=17.60; spoiled=21.00; affected=76.86 |
| drop_image_0.3/repair_random | 77.60 | -0.08 | tail_f1=72.67; corrected=36.00; spoiled=46.20; affected=77.00 |
| drop_image_0.5/baseline | 76.96 | +0.00 | tail_f1=71.87; corrected=0.00; spoiled=0.00; affected=77.95 |
| drop_image_0.5/clean_plus_fixed | 78.24 | +1.27 | tail_f1=73.99; corrected=89.20; spoiled=41.00; affected=80.13 |
| drop_image_0.5/fixed | 78.69 | +1.72 | tail_f1=74.81; corrected=123.40; spoiled=58.80; affected=80.66 |
| drop_image_0.5/repair_both | 76.91 | -0.05 | tail_f1=71.63; corrected=39.00; spoiled=44.40; affected=77.98 |
| drop_image_0.5/repair_memory | 76.98 | +0.02 | tail_f1=71.81; corrected=20.20; spoiled=21.00; affected=77.93 |
| drop_image_0.5/repair_random | 76.92 | -0.04 | tail_f1=71.85; corrected=39.00; spoiled=45.40; affected=77.97 |
| drop_text_0.1/baseline | 77.97 | +0.00 | tail_f1=73.57; corrected=0.00; spoiled=0.00; affected=69.08 |
| drop_text_0.1/clean_plus_fixed | 78.86 | +0.89 | tail_f1=74.94; corrected=67.40; spoiled=30.60; affected=75.07 |
| drop_text_0.1/fixed | 79.40 | +1.42 | tail_f1=76.26; corrected=92.40; spoiled=42.00; affected=76.43 |
| drop_text_0.1/repair_both | 77.74 | -0.24 | tail_f1=73.32; corrected=35.20; spoiled=47.40; affected=68.16 |
| drop_text_0.1/repair_memory | 77.90 | -0.07 | tail_f1=73.55; corrected=18.00; spoiled=22.80; affected=68.65 |
| drop_text_0.1/repair_random | 77.71 | -0.26 | tail_f1=73.40; corrected=34.40; spoiled=49.00; affected=68.07 |
| drop_text_0.3/baseline | 76.12 | +0.00 | tail_f1=71.63; corrected=0.00; spoiled=0.00; affected=70.35 |
| drop_text_0.3/clean_plus_fixed | 77.90 | +1.77 | tail_f1=74.50; corrected=104.60; spoiled=43.80; affected=74.78 |
| drop_text_0.3/fixed | 78.52 | +2.40 | tail_f1=76.25; corrected=135.40; spoiled=59.60; affected=75.56 |
| drop_text_0.3/repair_both | 75.74 | -0.38 | tail_f1=71.66; corrected=36.00; spoiled=58.20; affected=69.26 |
| drop_text_0.3/repair_memory | 76.02 | -0.10 | tail_f1=71.80; corrected=19.20; spoiled=27.20; affected=69.90 |
| drop_text_0.3/repair_random | 75.75 | -0.37 | tail_f1=71.76; corrected=36.20; spoiled=59.40; affected=69.21 |
| drop_text_0.5/baseline | 74.59 | +0.00 | tail_f1=70.02; corrected=0.00; spoiled=0.00; affected=71.60 |
| drop_text_0.5/clean_plus_fixed | 76.81 | +2.21 | tail_f1=72.59; corrected=141.20; spoiled=52.40; affected=75.71 |
| drop_text_0.5/fixed | 77.60 | +3.01 | tail_f1=74.57; corrected=181.40; spoiled=71.60; affected=76.49 |
| drop_text_0.5/repair_both | 73.96 | -0.64 | tail_f1=69.70; corrected=34.80; spoiled=66.00; affected=70.40 |
| drop_text_0.5/repair_memory | 74.33 | -0.27 | tail_f1=69.86; corrected=18.20; spoiled=30.80; affected=71.06 |
| drop_text_0.5/repair_random | 73.91 | -0.68 | tail_f1=69.69; corrected=35.20; spoiled=69.00; affected=70.33 |
| hard_swap_image_0.1/baseline | 77.95 | +0.00 | tail_f1=73.66; corrected=0.00; spoiled=0.00; affected=72.90 |
| hard_swap_image_0.1/clean_plus_fixed | 78.20 | +0.26 | tail_f1=74.48; corrected=40.80; spoiled=31.80; affected=71.59 |
| hard_swap_image_0.1/fixed | 78.41 | +0.46 | tail_f1=75.12; corrected=57.60; spoiled=44.80; affected=70.72 |
| hard_swap_image_0.1/repair_both | 77.78 | -0.17 | tail_f1=73.37; corrected=34.60; spoiled=43.80; affected=72.61 |
| hard_swap_image_0.1/repair_memory | 77.91 | -0.04 | tail_f1=73.61; corrected=17.40; spoiled=21.00; affected=72.61 |
| hard_swap_image_0.1/repair_random | 77.75 | -0.20 | tail_f1=73.42; corrected=34.00; spoiled=45.00; affected=72.56 |
| hard_swap_image_0.3/baseline | 75.37 | +0.00 | tail_f1=70.09; corrected=0.00; spoiled=0.00; affected=70.61 |
| hard_swap_image_0.3/clean_plus_fixed | 75.33 | -0.05 | tail_f1=70.66; corrected=37.00; spoiled=41.00; affected=69.28 |
| hard_swap_image_0.3/fixed | 75.26 | -0.11 | tail_f1=71.05; corrected=53.00; spoiled=61.00; affected=68.29 |
| hard_swap_image_0.3/repair_both | 75.10 | -0.27 | tail_f1=69.74; corrected=33.20; spoiled=47.20; affected=70.18 |
| hard_swap_image_0.3/repair_memory | 75.29 | -0.08 | tail_f1=70.01; corrected=15.60; spoiled=20.60; affected=70.45 |
| hard_swap_image_0.3/repair_random | 75.07 | -0.30 | tail_f1=69.75; corrected=32.60; spoiled=48.20; affected=70.23 |
| hard_swap_image_0.5/baseline | 72.75 | +0.00 | tail_f1=67.43; corrected=0.00; spoiled=0.00; affected=70.69 |
| hard_swap_image_0.5/clean_plus_fixed | 72.22 | -0.53 | tail_f1=67.11; corrected=30.00; spoiled=49.80; affected=69.51 |
| hard_swap_image_0.5/fixed | 71.86 | -0.89 | tail_f1=67.02; corrected=44.60; spoiled=79.00; affected=68.51 |
| hard_swap_image_0.5/repair_both | 72.47 | -0.27 | tail_f1=66.95; corrected=37.40; spoiled=50.20; affected=70.31 |
| hard_swap_image_0.5/repair_memory | 72.77 | +0.02 | tail_f1=67.34; corrected=20.40; spoiled=19.40; affected=70.71 |
| hard_swap_image_0.5/repair_random | 72.45 | -0.30 | tail_f1=66.87; corrected=37.20; spoiled=51.00; affected=70.34 |
| hard_swap_text_0.1/baseline | 76.78 | +0.00 | tail_f1=70.82; corrected=0.00; spoiled=0.00; affected=59.61 |
| hard_swap_text_0.1/clean_plus_fixed | 76.91 | +0.12 | tail_f1=71.33; corrected=39.40; spoiled=33.20; affected=58.65 |
| hard_swap_text_0.1/fixed | 77.12 | +0.34 | tail_f1=72.34; corrected=56.00; spoiled=48.00; affected=56.91 |
| hard_swap_text_0.1/repair_both | 76.52 | -0.26 | tail_f1=70.65; corrected=32.20; spoiled=45.80; affected=58.70 |
| hard_swap_text_0.1/repair_memory | 76.73 | -0.05 | tail_f1=70.87; corrected=16.20; spoiled=20.20; affected=59.47 |
| hard_swap_text_0.1/repair_random | 76.48 | -0.30 | tail_f1=70.75; corrected=31.60; spoiled=48.20; affected=58.45 |
| hard_swap_text_0.3/baseline | 72.38 | +0.00 | tail_f1=66.56; corrected=0.00; spoiled=0.00; affected=58.63 |
| hard_swap_text_0.3/clean_plus_fixed | 72.20 | -0.18 | tail_f1=67.02; corrected=34.80; spoiled=47.00; affected=57.17 |
| hard_swap_text_0.3/fixed | 72.14 | -0.24 | tail_f1=67.79; corrected=49.40; spoiled=71.20; affected=55.99 |
| hard_swap_text_0.3/repair_both | 72.11 | -0.27 | tail_f1=66.40; corrected=36.40; spoiled=51.60; affected=58.21 |
| hard_swap_text_0.3/repair_memory | 72.34 | -0.04 | tail_f1=66.76; corrected=20.60; spoiled=24.00; affected=58.58 |
| hard_swap_text_0.3/repair_random | 72.10 | -0.28 | tail_f1=66.49; corrected=36.60; spoiled=53.40; affected=58.12 |
| hard_swap_text_0.5/baseline | 68.70 | +0.00 | tail_f1=61.44; corrected=0.00; spoiled=0.00; affected=60.51 |
| hard_swap_text_0.5/clean_plus_fixed | 68.05 | -0.65 | tail_f1=61.27; corrected=31.20; spoiled=59.80; affected=59.00 |
| hard_swap_text_0.5/fixed | 67.81 | -0.89 | tail_f1=61.78; corrected=46.20; spoiled=91.40; affected=57.95 |
| hard_swap_text_0.5/repair_both | 68.32 | -0.38 | tail_f1=61.34; corrected=36.40; spoiled=55.60; affected=59.90 |
| hard_swap_text_0.5/repair_memory | 68.59 | -0.11 | tail_f1=61.49; corrected=19.80; spoiled=24.00; affected=60.36 |
| hard_swap_text_0.5/repair_random | 68.29 | -0.41 | tail_f1=61.35; corrected=37.60; spoiled=59.20; affected=59.84 |

### 9. Projection width and raw neighbor overlap

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| 128/baseline | 77.91 | +0.00 | tail_f1=73.78; corrected=0.00; spoiled=0.00; text overlap=0.562, image overlap=0.539 |
| 128/fixed | 79.02 | +1.11 | tail_f1=75.54; corrected=75.00; spoiled=33.20; text overlap=0.562, image overlap=0.539 |
| 128/local_tuned_blend | 78.91 | +1.00 | tail_f1=75.37; corrected=56.60; spoiled=20.20; text overlap=0.562, image overlap=0.539 |
| 128/rival | 79.10 | +1.19 | tail_f1=75.67; corrected=62.00; spoiled=23.60; text overlap=0.562, image overlap=0.539 |
| 256/baseline | 78.94 | +0.00 | tail_f1=73.97; corrected=0.00; spoiled=0.00; text overlap=0.604, image overlap=0.569 |
| 256/fixed | 79.70 | +0.76 | tail_f1=76.19; corrected=62.00; spoiled=38.20; text overlap=0.604, image overlap=0.569 |
| 256/local_tuned_blend | 79.30 | +0.36 | tail_f1=75.10; corrected=42.80; spoiled=29.00; text overlap=0.604, image overlap=0.569 |
| 256/rival | 79.52 | +0.58 | tail_f1=75.44; corrected=51.60; spoiled=34.00; text overlap=0.604, image overlap=0.569 |
| 512/baseline | 78.84 | +0.00 | tail_f1=74.86; corrected=0.00; spoiled=0.00; text overlap=0.629, image overlap=0.610 |
| 512/fixed | 79.86 | +1.02 | tail_f1=76.28; corrected=60.80; spoiled=25.20; text overlap=0.629, image overlap=0.610 |
| 512/local_tuned_blend | 79.66 | +0.82 | tail_f1=75.77; corrected=44.00; spoiled=15.20; text overlap=0.629, image overlap=0.610 |
| 512/rival | 79.81 | +0.97 | tail_f1=76.34; corrected=46.60; spoiled=20.00; text overlap=0.629, image overlap=0.610 |

### 10. Frozen transfer from Grocery

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline | 78.94 | +0.00 | tail_f1=73.97; corrected=0.00; spoiled=0.00 |
| grocery_frozen | 78.97 | +0.03 | tail_f1=75.47; corrected=85.00; spoiled=92.00 |
| local_tuned_blend | 79.30 | +0.36 | tail_f1=75.10; corrected=42.80; spoiled=29.00 |
| local_vs_frozen | 79.30 | +0.32 | tail_f1=75.10; corrected=79.80; spoiled=59.00 |

## Grocery / roberta-clip


### 1. Encoder and method comparison

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline | 71.67 | +0.00 | tail_f1=46.79; corrected=0.00; spoiled=0.00 |
| fixed | 74.35 | +2.68 | tail_f1=52.34; corrected=88.20; spoiled=35.00 |
| local_tuned_blend | 74.05 | +2.38 | tail_f1=52.11; corrected=84.40; spoiled=42.40 |
| rival | 71.22 | -0.45 | tail_f1=44.63; corrected=29.00; spoiled=38.00 |

### 2. Matched cleaning ablation

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline | 71.67 | +0.00 | tail_f1=46.79; corrected=0.00; spoiled=0.00 |
| clean_increment | 74.05 | +0.00 | tail_f1=52.11; corrected=11.60; spoiled=14.00 |
| local_tuned_blend | 74.05 | +2.38 | tail_f1=52.11; corrected=84.40; spoiled=42.40 |
| no_clean | 74.05 | +2.38 | tail_f1=51.99; corrected=82.20; spoiled=37.80 |

### 3. Class balancing and rival retrieval

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| global_prior_0.0 | 74.35 | +2.68 | tail_f1=52.24; corrected=91.40; spoiled=35.80 |
| global_prior_0.5 | 74.26 | +2.59 | tail_f1=52.01; corrected=87.80; spoiled=36.80 |
| rival | 71.22 | -0.45 | tail_f1=44.63; corrected=29.00; spoiled=38.00; candidate_coverage=89.96 |

### 4. Selective retrieval at equal coverage

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline_uncertainty_0.1 | 73.72 | +2.05 | tail_f1=50.75; corrected=65.80; spoiled=24.20; coverage=10.01 |
| baseline_uncertainty_0.25 | 74.19 | +2.52 | tail_f1=52.04; corrected=84.40; spoiled=34.40; coverage=25.00 |
| baseline_uncertainty_0.5 | 74.35 | +2.68 | tail_f1=52.34; corrected=88.20; spoiled=35.00; coverage=50.00 |
| baseline_uncertainty_0.75 | 74.35 | +2.68 | tail_f1=52.34; corrected=88.20; spoiled=35.00; coverage=75.00 |
| neighbor_quality_0.1 | 72.52 | +0.86 | tail_f1=49.14; corrected=10.00; spoiled=0.40; coverage=10.01 |
| neighbor_quality_0.25 | 73.29 | +1.62 | tail_f1=50.93; corrected=25.80; spoiled=4.20; coverage=25.00 |
| neighbor_quality_0.5 | 73.58 | +1.91 | tail_f1=51.38; corrected=44.20; spoiled=13.40; coverage=50.00 |
| neighbor_quality_0.75 | 73.84 | +2.17 | tail_f1=51.64; corrected=66.00; spoiled=25.80; coverage=75.00 |
| random_0.1 | 71.80 | +0.13 | tail_f1=46.71; corrected=9.20; spoiled=5.00; coverage=10.01 |
| random_0.25 | 72.12 | +0.46 | tail_f1=47.67; corrected=24.40; spoiled=12.80; coverage=25.00 |
| random_0.5 | 72.51 | +0.84 | tail_f1=48.43; corrected=41.60; spoiled=21.20; coverage=50.00 |
| random_0.75 | 73.69 | +2.02 | tail_f1=52.00; corrected=62.40; spoiled=29.00; coverage=75.00 |
| ungated | 74.35 | +2.68 | tail_f1=52.34; corrected=88.20; spoiled=35.00 |

### 5. Retrieval inside and outside two hops

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| far | 71.79 | -0.08 | tail_f1=45.79; corrected=68.00; spoiled=61.60 |
| far_low_degree | 70.02 | +0.58 | tail_f1=47.05; corrected=46.60; spoiled=32.40 |
| near | 74.03 | +2.17 | tail_f1=49.03; corrected=166.60; spoiled=94.20 |
| near_low_degree | 73.08 | +3.64 | tail_f1=50.04; corrected=133.80; spoiled=62.40 |

### 6. Local modality and interaction ablation

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| concat | 72.31 | +0.64 | tail_f1=48.77; corrected=58.60; spoiled=52.80 |
| concat_disagreement | 63.98 | +0.69 | tail_f1=47.38; corrected=39.60; spoiled=41.40 |
| concat_low_degree | 70.05 | +0.75 | tail_f1=48.34; corrected=39.40; spoiled=30.60 |
| image | 71.97 | +0.30 | tail_f1=48.74; corrected=39.40; spoiled=43.60 |
| image_disagreement | 63.51 | +0.23 | tail_f1=47.28; corrected=25.20; spoiled=36.80 |
| image_low_degree | 69.66 | +0.36 | tail_f1=47.80; corrected=27.80; spoiled=25.60 |
| interaction | 72.63 | +0.96 | tail_f1=49.87; corrected=67.80; spoiled=56.40 |
| interaction_disagreement | 64.55 | +1.27 | tail_f1=48.53; corrected=48.80; spoiled=45.00 |
| interaction_low_degree | 70.46 | +1.16 | tail_f1=49.29; corrected=45.00; spoiled=31.00 |
| text | 72.93 | +1.27 | tail_f1=48.38; corrected=67.20; spoiled=30.80 |
| text_disagreement | 65.00 | +1.71 | tail_f1=46.86; corrected=48.80; spoiled=25.60 |
| text_low_degree | 70.96 | +1.66 | tail_f1=48.35; corrected=47.60; spoiled=17.00 |

### 7. Joint versus independent retrieval

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| independent_matched | 73.80 | +2.13 | tail_f1=51.18; corrected=81.60; spoiled=47.00 |
| joint_fixed | 72.51 | +0.84 | tail_f1=49.33; corrected=72.40; spoiled=72.80 |
| joint_rank | 73.21 | +1.54 | tail_f1=50.71; corrected=87.00; spoiled=75.40 |
| local_only_matched | 72.74 | +1.08 | tail_f1=49.41; corrected=80.00; spoiled=74.40 |

### 8. Corruption severity

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| drop_image_0.1/baseline | 70.66 | +0.00 | tail_f1=45.08; corrected=0.00; spoiled=0.00; affected=73.57 |
| drop_image_0.1/clean_plus_fixed | 73.25 | +2.59 | tail_f1=50.47; corrected=74.20; spoiled=23.20; affected=76.90 |
| drop_image_0.1/fixed | 73.84 | +3.18 | tail_f1=51.39; corrected=101.80; spoiled=36.80; affected=77.72 |
| drop_image_0.1/repair_both | 70.34 | -0.31 | tail_f1=44.47; corrected=38.80; spoiled=48.20; affected=73.22 |
| drop_image_0.1/repair_memory | 70.39 | -0.27 | tail_f1=44.68; corrected=38.60; spoiled=47.80; affected=73.27 |
| drop_image_0.1/repair_random | 70.29 | -0.37 | tail_f1=44.39; corrected=39.20; spoiled=49.60; affected=73.27 |
| drop_image_0.3/baseline | 69.38 | +0.00 | tail_f1=44.38; corrected=0.00; spoiled=0.00; affected=74.30 |
| drop_image_0.3/clean_plus_fixed | 72.22 | +2.84 | tail_f1=49.83; corrected=88.80; spoiled=28.80; affected=76.90 |
| drop_image_0.3/fixed | 72.68 | +3.29 | tail_f1=50.03; corrected=125.40; spoiled=51.00; affected=77.33 |
| drop_image_0.3/repair_both | 69.22 | -0.17 | tail_f1=44.58; corrected=38.80; spoiled=50.00; affected=73.93 |
| drop_image_0.3/repair_memory | 69.21 | -0.17 | tail_f1=44.59; corrected=38.40; spoiled=50.00; affected=73.93 |
| drop_image_0.3/repair_random | 69.12 | -0.27 | tail_f1=44.42; corrected=39.20; spoiled=52.40; affected=73.89 |
| drop_image_0.5/baseline | 68.30 | +0.00 | tail_f1=42.82; corrected=0.00; spoiled=0.00; affected=73.84 |
| drop_image_0.5/clean_plus_fixed | 71.75 | +3.45 | tail_f1=50.00; corrected=106.60; spoiled=36.00; affected=76.50 |
| drop_image_0.5/fixed | 72.11 | +3.81 | tail_f1=50.08; corrected=149.00; spoiled=64.60; affected=76.79 |
| drop_image_0.5/repair_both | 68.25 | -0.04 | tail_f1=43.43; corrected=41.20; spoiled=53.80; affected=73.50 |
| drop_image_0.5/repair_memory | 68.25 | -0.05 | tail_f1=43.45; corrected=41.00; spoiled=53.80; affected=73.50 |
| drop_image_0.5/repair_random | 68.22 | -0.08 | tail_f1=43.41; corrected=42.20; spoiled=56.00; affected=73.51 |
| drop_text_0.1/baseline | 70.80 | +0.00 | tail_f1=46.82; corrected=0.00; spoiled=0.00; affected=68.83 |
| drop_text_0.1/clean_plus_fixed | 73.28 | +2.48 | tail_f1=51.36; corrected=80.00; spoiled=25.40; affected=72.98 |
| drop_text_0.1/fixed | 73.76 | +2.96 | tail_f1=51.50; corrected=111.40; spoiled=39.20; affected=74.44 |
| drop_text_0.1/repair_both | 70.33 | -0.47 | tail_f1=45.91; corrected=36.60; spoiled=51.60; affected=68.01 |
| drop_text_0.1/repair_memory | 70.40 | -0.40 | tail_f1=46.20; corrected=37.20; spoiled=51.80; affected=68.07 |
| drop_text_0.1/repair_random | 70.26 | -0.54 | tail_f1=45.76; corrected=37.40; spoiled=53.80; affected=68.13 |
| drop_text_0.3/baseline | 68.21 | +0.00 | tail_f1=42.07; corrected=0.00; spoiled=0.00; affected=69.87 |
| drop_text_0.3/clean_plus_fixed | 70.90 | +2.69 | tail_f1=46.54; corrected=99.00; spoiled=32.20; affected=73.19 |
| drop_text_0.3/fixed | 71.66 | +3.45 | tail_f1=46.94; corrected=147.20; spoiled=52.20; affected=74.73 |
| drop_text_0.3/repair_both | 67.82 | -0.40 | tail_f1=41.78; corrected=33.00; spoiled=53.20; affected=69.11 |
| drop_text_0.3/repair_memory | 67.86 | -0.35 | tail_f1=41.99; corrected=33.40; spoiled=53.20; affected=69.13 |
| drop_text_0.3/repair_random | 67.58 | -0.63 | tail_f1=41.11; corrected=33.20; spoiled=55.80; affected=69.03 |
| drop_text_0.5/baseline | 65.47 | +0.00 | tail_f1=38.84; corrected=0.00; spoiled=0.00; affected=68.83 |
| drop_text_0.5/clean_plus_fixed | 69.37 | +3.90 | tail_f1=45.03; corrected=135.00; spoiled=34.20; affected=73.28 |
| drop_text_0.5/fixed | 70.51 | +5.04 | tail_f1=46.30; corrected=193.40; spoiled=56.60; affected=74.67 |
| drop_text_0.5/repair_both | 65.32 | -0.14 | tail_f1=39.44; corrected=34.20; spoiled=52.80; affected=68.15 |
| drop_text_0.5/repair_memory | 65.35 | -0.11 | tail_f1=39.61; corrected=34.60; spoiled=53.20; affected=68.16 |
| drop_text_0.5/repair_random | 65.10 | -0.37 | tail_f1=38.80; corrected=34.80; spoiled=55.80; affected=68.04 |
| hard_swap_image_0.1/baseline | 69.19 | +0.00 | tail_f1=44.31; corrected=0.00; spoiled=0.00; affected=59.71 |
| hard_swap_image_0.1/clean_plus_fixed | 70.76 | +1.57 | tail_f1=47.62; corrected=62.20; spoiled=35.60; affected=56.14 |
| hard_swap_image_0.1/fixed | 70.85 | +1.66 | tail_f1=48.06; corrected=85.00; spoiled=63.20; affected=51.35 |
| hard_swap_image_0.1/repair_both | 68.95 | -0.24 | tail_f1=43.80; corrected=39.80; spoiled=49.00; affected=59.42 |
| hard_swap_image_0.1/repair_memory | 68.96 | -0.23 | tail_f1=43.90; corrected=39.80; spoiled=49.20; affected=59.42 |
| hard_swap_image_0.1/repair_random | 68.87 | -0.33 | tail_f1=43.64; corrected=39.80; spoiled=50.40; affected=59.53 |
| hard_swap_image_0.3/baseline | 64.69 | +0.00 | tail_f1=40.32; corrected=0.00; spoiled=0.00; affected=58.83 |
| hard_swap_image_0.3/clean_plus_fixed | 64.48 | -0.21 | tail_f1=39.22; corrected=54.80; spoiled=61.40; affected=55.38 |
| hard_swap_image_0.3/fixed | 63.38 | -1.30 | tail_f1=38.10; corrected=71.40; spoiled=118.80; affected=50.32 |
| hard_swap_image_0.3/repair_both | 64.07 | -0.62 | tail_f1=38.81; corrected=39.40; spoiled=53.60; affected=58.42 |
| hard_swap_image_0.3/repair_memory | 64.07 | -0.62 | tail_f1=38.90; corrected=40.00; spoiled=54.60; affected=58.38 |
| hard_swap_image_0.3/repair_random | 64.00 | -0.69 | tail_f1=38.54; corrected=41.80; spoiled=56.00; affected=58.61 |
| hard_swap_image_0.5/baseline | 59.77 | +0.00 | tail_f1=35.26; corrected=0.00; spoiled=0.00; affected=57.69 |
| hard_swap_image_0.5/clean_plus_fixed | 58.83 | -0.94 | tail_f1=32.80; corrected=54.60; spoiled=80.20; affected=54.88 |
| hard_swap_image_0.5/fixed | 56.67 | -3.10 | tail_f1=29.91; corrected=67.40; spoiled=157.00; affected=50.69 |
| hard_swap_image_0.5/repair_both | 59.15 | -0.63 | tail_f1=33.22; corrected=49.80; spoiled=63.80; affected=57.39 |
| hard_swap_image_0.5/repair_memory | 59.13 | -0.65 | tail_f1=33.24; corrected=50.20; spoiled=64.80; affected=57.37 |
| hard_swap_image_0.5/repair_random | 59.02 | -0.75 | tail_f1=32.89; corrected=51.20; spoiled=67.60; affected=57.33 |
| hard_swap_text_0.1/baseline | 68.54 | +0.00 | tail_f1=41.68; corrected=0.00; spoiled=0.00; affected=58.01 |
| hard_swap_text_0.1/clean_plus_fixed | 70.34 | +1.80 | tail_f1=45.62; corrected=63.20; spoiled=30.60; affected=55.79 |
| hard_swap_text_0.1/fixed | 70.19 | +1.65 | tail_f1=44.67; corrected=89.40; spoiled=55.40; affected=52.34 |
| hard_swap_text_0.1/repair_both | 68.21 | -0.33 | tail_f1=41.37; corrected=36.20; spoiled=51.80; affected=57.02 |
| hard_swap_text_0.1/repair_memory | 68.28 | -0.25 | tail_f1=41.65; corrected=36.60; spoiled=51.60; affected=57.02 |
| hard_swap_text_0.1/repair_random | 68.15 | -0.38 | tail_f1=41.38; corrected=36.20; spoiled=54.20; affected=56.90 |
| hard_swap_text_0.3/baseline | 62.86 | +0.00 | tail_f1=33.47; corrected=0.00; spoiled=0.00; affected=57.31 |
| hard_swap_text_0.3/clean_plus_fixed | 63.04 | +0.18 | tail_f1=32.23; corrected=63.20; spoiled=48.40; affected=55.45 |
| hard_swap_text_0.3/fixed | 62.45 | -0.41 | tail_f1=30.90; corrected=92.20; spoiled=91.40; affected=52.78 |
| hard_swap_text_0.3/repair_both | 62.15 | -0.71 | tail_f1=31.87; corrected=33.80; spoiled=58.20; affected=56.10 |
| hard_swap_text_0.3/repair_memory | 62.19 | -0.67 | tail_f1=32.02; corrected=34.00; spoiled=58.20; affected=56.10 |
| hard_swap_text_0.3/repair_random | 62.11 | -0.75 | tail_f1=31.94; corrected=34.20; spoiled=60.60; affected=56.00 |
| hard_swap_text_0.5/baseline | 58.47 | +0.00 | tail_f1=31.14; corrected=0.00; spoiled=0.00; affected=56.69 |
| hard_swap_text_0.5/clean_plus_fixed | 58.02 | -0.44 | tail_f1=29.40; corrected=57.40; spoiled=61.80; affected=54.96 |
| hard_swap_text_0.5/fixed | 57.05 | -1.41 | tail_f1=28.10; corrected=86.40; spoiled=120.80; affected=52.59 |
| hard_swap_text_0.5/repair_both | 57.87 | -0.60 | tail_f1=30.28; corrected=35.40; spoiled=61.80; affected=55.56 |
| hard_swap_text_0.5/repair_memory | 57.87 | -0.60 | tail_f1=30.34; corrected=35.60; spoiled=62.40; affected=55.56 |
| hard_swap_text_0.5/repair_random | 57.90 | -0.57 | tail_f1=30.48; corrected=36.80; spoiled=64.40; affected=55.53 |

### 9. Projection width and raw neighbor overlap

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| 128/baseline | 70.33 | +0.00 | tail_f1=46.50; corrected=0.00; spoiled=0.00; text overlap=0.378, image overlap=0.520 |
| 128/fixed | 73.10 | +2.76 | tail_f1=50.01; corrected=115.60; spoiled=40.40; text overlap=0.378, image overlap=0.520 |
| 128/local_tuned_blend | 72.76 | +2.43 | tail_f1=50.75; corrected=110.20; spoiled=55.60; text overlap=0.378, image overlap=0.520 |
| 128/rival | 70.55 | +0.21 | tail_f1=46.85; corrected=33.40; spoiled=32.20; text overlap=0.378, image overlap=0.520 |
| 256/baseline | 71.67 | +0.00 | tail_f1=46.79; corrected=0.00; spoiled=0.00; text overlap=0.427, image overlap=0.642 |
| 256/fixed | 74.35 | +2.68 | tail_f1=52.34; corrected=88.20; spoiled=35.00; text overlap=0.427, image overlap=0.642 |
| 256/local_tuned_blend | 74.05 | +2.38 | tail_f1=52.11; corrected=84.40; spoiled=42.40; text overlap=0.427, image overlap=0.642 |
| 256/rival | 71.22 | -0.45 | tail_f1=44.63; corrected=29.00; spoiled=38.00; text overlap=0.427, image overlap=0.642 |
| 512/baseline | 73.47 | +0.00 | tail_f1=50.32; corrected=0.00; spoiled=0.00; text overlap=0.465, image overlap=0.724 |
| 512/fixed | 75.38 | +1.91 | tail_f1=54.15; corrected=76.40; spoiled=32.60; text overlap=0.465, image overlap=0.724 |
| 512/local_tuned_blend | 74.08 | +0.60 | tail_f1=51.15; corrected=69.60; spoiled=54.60; text overlap=0.465, image overlap=0.724 |
| 512/rival | 73.22 | -0.25 | tail_f1=49.01; corrected=26.80; spoiled=31.20; text overlap=0.465, image overlap=0.724 |

### 10. Frozen transfer from Grocery

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline | 71.67 | +0.00 | tail_f1=46.79; corrected=0.00; spoiled=0.00 |
| grocery_frozen | 73.31 | +1.64 | tail_f1=50.99; corrected=63.60; spoiled=40.20 |
| local_tuned_blend | 74.05 | +2.38 | tail_f1=52.11; corrected=84.40; spoiled=42.40 |
| local_vs_frozen | 74.05 | +0.74 | tail_f1=52.11; corrected=62.20; spoiled=43.60 |

## Grocery / qwen


### 1. Encoder and method comparison

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline | 75.99 | +0.00 | tail_f1=50.49; corrected=0.00; spoiled=0.00 |
| fixed | 77.90 | +1.91 | tail_f1=55.39; corrected=71.40; spoiled=42.00 |
| local_tuned_blend | 77.43 | +1.43 | tail_f1=53.45; corrected=69.80; spoiled=41.20 |
| rival | 75.92 | -0.08 | tail_f1=50.25; corrected=20.20; spoiled=26.00 |

### 2. Matched cleaning ablation

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline | 75.99 | +0.00 | tail_f1=50.49; corrected=0.00; spoiled=0.00 |
| clean_increment | 77.43 | +0.38 | tail_f1=53.45; corrected=20.00; spoiled=16.20 |
| local_tuned_blend | 77.43 | +1.43 | tail_f1=53.45; corrected=69.80; spoiled=41.20 |
| no_clean | 77.05 | +1.05 | tail_f1=52.43; corrected=61.20; spoiled=36.40 |

### 3. Class balancing and rival retrieval

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| global_prior_0.0 | 77.47 | +1.48 | tail_f1=53.83; corrected=71.40; spoiled=43.20 |
| global_prior_0.5 | 77.67 | +1.68 | tail_f1=54.43; corrected=70.40; spoiled=42.60 |
| rival | 75.92 | -0.08 | tail_f1=50.25; corrected=20.20; spoiled=26.00; candidate_coverage=92.83 |

### 4. Selective retrieval at equal coverage

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline_uncertainty_0.1 | 77.47 | +1.48 | tail_f1=54.29; corrected=55.20; spoiled=32.20; coverage=10.01 |
| baseline_uncertainty_0.25 | 77.81 | +1.81 | tail_f1=55.24; corrected=68.40; spoiled=41.00; coverage=25.00 |
| baseline_uncertainty_0.5 | 77.90 | +1.91 | tail_f1=55.39; corrected=71.40; spoiled=42.00; coverage=50.00 |
| baseline_uncertainty_0.75 | 77.90 | +1.91 | tail_f1=55.39; corrected=71.40; spoiled=42.00; coverage=75.00 |
| neighbor_quality_0.1 | 76.76 | +0.77 | tail_f1=53.09; corrected=5.60; spoiled=1.20; coverage=10.01 |
| neighbor_quality_0.25 | 76.99 | +1.00 | tail_f1=53.63; corrected=13.80; spoiled=4.60; coverage=25.00 |
| neighbor_quality_0.5 | 77.54 | +1.55 | tail_f1=54.61; corrected=28.40; spoiled=7.00; coverage=50.00 |
| neighbor_quality_0.75 | 77.70 | +1.70 | tail_f1=54.79; corrected=50.20; spoiled=22.40; coverage=75.00 |
| random_0.1 | 75.77 | -0.23 | tail_f1=49.31; corrected=5.80; spoiled=5.60; coverage=10.01 |
| random_0.25 | 75.96 | -0.04 | tail_f1=50.30; corrected=14.00; spoiled=13.00; coverage=25.00 |
| random_0.5 | 76.24 | +0.24 | tail_f1=50.51; corrected=32.60; spoiled=24.40; coverage=50.00 |
| random_0.75 | 77.19 | +1.20 | tail_f1=53.47; corrected=50.80; spoiled=31.20; coverage=75.00 |
| ungated | 77.90 | +1.91 | tail_f1=55.39; corrected=71.40; spoiled=42.00 |

### 5. Retrieval inside and outside two hops

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| far | 75.50 | -0.89 | tail_f1=49.79; corrected=56.40; spoiled=74.80 |
| far_low_degree | 74.01 | -1.26 | tail_f1=47.78; corrected=38.60; spoiled=51.60 |
| near | 75.88 | -0.52 | tail_f1=50.23; corrected=101.60; spoiled=106.80 |
| near_low_degree | 75.83 | +0.55 | tail_f1=52.61; corrected=70.40; spoiled=70.00 |

### 6. Local modality and interaction ablation

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| concat | 76.40 | +0.40 | tail_f1=52.74; corrected=99.20; spoiled=107.20 |
| concat_disagreement | 64.51 | -0.52 | tail_f1=45.02; corrected=67.60; spoiled=78.20 |
| concat_low_degree | 75.85 | +1.01 | tail_f1=53.11; corrected=63.80; spoiled=62.60 |
| image | 73.35 | -2.65 | tail_f1=47.15; corrected=77.60; spoiled=153.00 |
| image_disagreement | 56.44 | -8.60 | tail_f1=34.97; corrected=49.40; spoiled=134.80 |
| image_low_degree | 71.93 | -2.91 | tail_f1=46.14; corrected=46.60; spoiled=99.00 |
| interaction | 75.45 | -0.55 | tail_f1=51.55; corrected=103.20; spoiled=133.80 |
| interaction_disagreement | 63.54 | -1.50 | tail_f1=46.17; corrected=70.20; spoiled=95.80 |
| interaction_low_degree | 75.04 | +0.20 | tail_f1=52.62; corrected=67.00; spoiled=81.60 |
| text | 77.24 | +1.24 | tail_f1=53.51; corrected=123.20; spoiled=104.20 |
| text_disagreement | 65.62 | +0.58 | tail_f1=45.26; corrected=91.60; spoiled=87.40 |
| text_low_degree | 76.49 | +1.65 | tail_f1=52.57; corrected=78.80; spoiled=60.40 |

### 7. Joint versus independent retrieval

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| independent_matched | 77.38 | +1.39 | tail_f1=53.07; corrected=67.60; spoiled=40.60 |
| joint_fixed | 77.33 | +1.33 | tail_f1=53.92; corrected=72.40; spoiled=55.80 |
| joint_rank | 77.06 | +1.06 | tail_f1=51.75; corrected=74.80; spoiled=50.60 |
| local_only_matched | 76.82 | +0.82 | tail_f1=51.84; corrected=68.20; spoiled=53.40 |

### 8. Corruption severity

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| drop_image_0.1/baseline | 75.76 | +0.00 | tail_f1=50.19; corrected=0.00; spoiled=0.00; affected=82.34 |
| drop_image_0.1/clean_plus_fixed | 77.41 | +1.65 | tail_f1=53.99; corrected=62.00; spoiled=33.60; affected=83.92 |
| drop_image_0.1/fixed | 77.58 | +1.82 | tail_f1=54.89; corrected=75.00; spoiled=45.40; affected=84.50 |
| drop_image_0.1/repair_both | 75.30 | -0.46 | tail_f1=50.40; corrected=59.60; spoiled=89.40; affected=80.76 |
| drop_image_0.1/repair_memory | 75.45 | -0.31 | tail_f1=50.65; corrected=77.60; spoiled=107.80; affected=80.99 |
| drop_image_0.1/repair_random | 75.45 | -0.31 | tail_f1=49.94; corrected=52.40; spoiled=70.00; affected=81.17 |
| drop_image_0.3/baseline | 75.32 | +0.00 | tail_f1=48.45; corrected=0.00; spoiled=0.00; affected=83.63 |
| drop_image_0.3/clean_plus_fixed | 76.82 | +1.50 | tail_f1=52.22; corrected=66.20; spoiled=41.40; affected=83.90 |
| drop_image_0.3/fixed | 76.43 | +1.11 | tail_f1=51.33; corrected=81.00; spoiled=62.20; affected=83.49 |
| drop_image_0.3/repair_both | 74.79 | -0.53 | tail_f1=48.93; corrected=59.80; spoiled=91.00; affected=81.91 |
| drop_image_0.3/repair_memory | 74.69 | -0.63 | tail_f1=49.02; corrected=78.00; spoiled=117.00; affected=81.21 |
| drop_image_0.3/repair_random | 74.87 | -0.45 | tail_f1=48.55; corrected=51.00; spoiled=74.20; affected=82.11 |
| drop_image_0.5/baseline | 74.96 | +0.00 | tail_f1=48.20; corrected=0.00; spoiled=0.00; affected=82.69 |
| drop_image_0.5/clean_plus_fixed | 76.22 | +1.26 | tail_f1=50.97; corrected=69.40; spoiled=46.60; affected=83.31 |
| drop_image_0.5/fixed | 75.64 | +0.68 | tail_f1=49.24; corrected=85.40; spoiled=66.80; affected=83.01 |
| drop_image_0.5/repair_both | 74.13 | -0.84 | tail_f1=47.61; corrected=60.80; spoiled=97.20; affected=81.30 |
| drop_image_0.5/repair_memory | 74.08 | -0.88 | tail_f1=48.32; corrected=78.20; spoiled=126.40; affected=80.75 |
| drop_image_0.5/repair_random | 74.28 | -0.68 | tail_f1=47.50; corrected=52.00; spoiled=79.60; affected=81.50 |
| drop_text_0.1/baseline | 74.44 | +0.00 | tail_f1=49.25; corrected=0.00; spoiled=0.00; affected=69.24 |
| drop_text_0.1/clean_plus_fixed | 76.56 | +2.12 | tail_f1=53.67; corrected=75.80; spoiled=32.60; affected=74.80 |
| drop_text_0.1/fixed | 77.05 | +2.61 | tail_f1=54.85; corrected=98.00; spoiled=44.60; affected=75.61 |
| drop_text_0.1/repair_both | 73.71 | -0.74 | tail_f1=49.00; corrected=60.20; spoiled=98.40; affected=65.73 |
| drop_text_0.1/repair_memory | 73.33 | -1.11 | tail_f1=47.74; corrected=78.60; spoiled=122.00; affected=64.39 |
| drop_text_0.1/repair_random | 73.73 | -0.71 | tail_f1=48.10; corrected=52.20; spoiled=79.20; affected=65.73 |
| drop_text_0.3/baseline | 71.60 | +0.00 | tail_f1=46.27; corrected=0.00; spoiled=0.00; affected=70.13 |
| drop_text_0.3/clean_plus_fixed | 74.41 | +2.81 | tail_f1=51.43; corrected=110.00; spoiled=45.40; affected=74.36 |
| drop_text_0.3/fixed | 75.22 | +3.62 | tail_f1=53.03; corrected=145.20; spoiled=62.40; affected=75.86 |
| drop_text_0.3/repair_both | 70.45 | -1.15 | tail_f1=45.98; corrected=65.00; spoiled=120.60; affected=66.28 |
| drop_text_0.3/repair_memory | 69.54 | -2.06 | tail_f1=43.01; corrected=87.40; spoiled=153.80; affected=65.13 |
| drop_text_0.3/repair_random | 70.67 | -0.94 | tail_f1=45.56; corrected=57.20; spoiled=97.80; affected=66.87 |
| drop_text_0.5/baseline | 69.26 | +0.00 | tail_f1=45.75; corrected=0.00; spoiled=0.00; affected=70.19 |
| drop_text_0.5/clean_plus_fixed | 72.72 | +3.46 | tail_f1=50.18; corrected=152.20; spoiled=54.60; affected=74.95 |
| drop_text_0.5/fixed | 73.25 | +3.99 | tail_f1=50.58; corrected=197.20; spoiled=81.20; affected=75.96 |
| drop_text_0.5/repair_both | 67.39 | -1.87 | tail_f1=44.20; corrected=68.60; spoiled=145.40; affected=66.57 |
| drop_text_0.5/repair_memory | 65.65 | -3.61 | tail_f1=39.48; corrected=90.80; spoiled=201.00; affected=64.67 |
| drop_text_0.5/repair_random | 67.66 | -1.60 | tail_f1=43.95; corrected=59.40; spoiled=120.60; affected=67.12 |
| hard_swap_image_0.1/baseline | 74.69 | +0.00 | tail_f1=48.30; corrected=0.00; spoiled=0.00; affected=74.85 |
| hard_swap_image_0.1/clean_plus_fixed | 75.89 | +1.20 | tail_f1=51.48; corrected=55.20; spoiled=39.40; affected=72.87 |
| hard_swap_image_0.1/fixed | 75.43 | +0.74 | tail_f1=50.89; corrected=64.60; spoiled=58.00; affected=70.53 |
| hard_swap_image_0.1/repair_both | 74.34 | -0.35 | tail_f1=49.13; corrected=64.60; spoiled=96.20; affected=72.87 |
| hard_swap_image_0.1/repair_memory | 74.32 | -0.37 | tail_f1=49.15; corrected=79.00; spoiled=116.40; affected=71.52 |
| hard_swap_image_0.1/repair_random | 74.51 | -0.18 | tail_f1=48.67; corrected=56.60; spoiled=75.40; affected=73.45 |
| hard_swap_image_0.3/baseline | 72.62 | +0.00 | tail_f1=45.99; corrected=0.00; spoiled=0.00; affected=75.26 |
| hard_swap_image_0.3/clean_plus_fixed | 72.76 | +0.14 | tail_f1=47.62; corrected=54.00; spoiled=69.80; affected=71.73 |
| hard_swap_image_0.3/fixed | 71.57 | -1.05 | tail_f1=44.11; corrected=61.60; spoiled=93.40; affected=70.38 |
| hard_swap_image_0.3/repair_both | 71.73 | -0.89 | tail_f1=45.65; corrected=69.80; spoiled=113.40; affected=72.35 |
| hard_swap_image_0.3/repair_memory | 71.36 | -1.26 | tail_f1=45.80; corrected=85.20; spoiled=150.20; affected=70.46 |
| hard_swap_image_0.3/repair_random | 72.02 | -0.60 | tail_f1=45.61; corrected=60.60; spoiled=90.40; affected=73.00 |
| hard_swap_image_0.5/baseline | 70.23 | +0.00 | tail_f1=43.96; corrected=0.00; spoiled=0.00; affected=73.82 |
| hard_swap_image_0.5/clean_plus_fixed | 69.04 | -1.19 | tail_f1=42.84; corrected=49.20; spoiled=91.20; affected=70.63 |
| hard_swap_image_0.5/fixed | 67.42 | -2.81 | tail_f1=39.04; corrected=53.20; spoiled=125.00; affected=68.78 |
| hard_swap_image_0.5/repair_both | 68.91 | -1.31 | tail_f1=42.48; corrected=75.20; spoiled=128.40; affected=71.38 |
| hard_swap_image_0.5/repair_memory | 68.03 | -2.19 | tail_f1=42.19; corrected=88.20; spoiled=180.80; affected=69.26 |
| hard_swap_image_0.5/repair_random | 69.31 | -0.91 | tail_f1=42.88; corrected=64.20; spoiled=101.60; affected=71.99 |
| hard_swap_text_0.1/baseline | 71.61 | +0.00 | tail_f1=44.38; corrected=0.00; spoiled=0.00; affected=50.41 |
| hard_swap_text_0.1/clean_plus_fixed | 72.76 | +1.15 | tail_f1=48.12; corrected=53.20; spoiled=43.80; affected=46.02 |
| hard_swap_text_0.1/fixed | 72.85 | +1.24 | tail_f1=49.02; corrected=69.20; spoiled=59.40; affected=43.92 |
| hard_swap_text_0.1/repair_both | 70.81 | -0.80 | tail_f1=44.17; corrected=55.80; spoiled=99.80; affected=45.38 |
| hard_swap_text_0.1/repair_memory | 70.78 | -0.82 | tail_f1=44.51; corrected=72.60; spoiled=122.40; affected=43.92 |
| hard_swap_text_0.1/repair_random | 71.11 | -0.49 | tail_f1=44.04; corrected=49.00; spoiled=77.60; affected=46.67 |
| hard_swap_text_0.3/baseline | 65.21 | +0.00 | tail_f1=38.69; corrected=0.00; spoiled=0.00; affected=52.02 |
| hard_swap_text_0.3/clean_plus_fixed | 64.39 | -0.82 | tail_f1=38.19; corrected=49.20; spoiled=84.00; affected=46.46 |
| hard_swap_text_0.3/fixed | 64.10 | -1.11 | tail_f1=38.81; corrected=60.80; spoiled=110.40; affected=44.72 |
| hard_swap_text_0.3/repair_both | 63.61 | -1.60 | tail_f1=37.50; corrected=58.60; spoiled=129.20; affected=46.71 |
| hard_swap_text_0.3/repair_memory | 63.14 | -2.07 | tail_f1=37.17; corrected=79.80; spoiled=169.80; affected=44.70 |
| hard_swap_text_0.3/repair_random | 64.16 | -1.05 | tail_f1=38.02; corrected=52.60; spoiled=104.00; affected=47.75 |
| hard_swap_text_0.5/baseline | 58.77 | +0.00 | tail_f1=34.16; corrected=0.00; spoiled=0.00; affected=51.37 |
| hard_swap_text_0.5/clean_plus_fixed | 56.51 | -2.26 | tail_f1=31.47; corrected=46.80; spoiled=121.40; affected=46.12 |
| hard_swap_text_0.5/fixed | 55.54 | -3.23 | tail_f1=30.52; corrected=54.00; spoiled=154.60; affected=44.51 |
| hard_swap_text_0.5/repair_both | 56.34 | -2.43 | tail_f1=31.69; corrected=65.20; spoiled=163.00; affected=46.55 |
| hard_swap_text_0.5/repair_memory | 55.45 | -3.32 | tail_f1=31.48; corrected=84.80; spoiled=222.80; affected=44.27 |
| hard_swap_text_0.5/repair_random | 57.11 | -1.66 | tail_f1=32.72; corrected=58.20; spoiled=132.20; affected=47.60 |

### 9. Projection width and raw neighbor overlap

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| 128/baseline | 74.34 | +0.00 | tail_f1=49.28; corrected=0.00; spoiled=0.00; text overlap=0.517, image overlap=0.477 |
| 128/fixed | 76.47 | +2.12 | tail_f1=52.84; corrected=91.20; spoiled=41.40; text overlap=0.517, image overlap=0.477 |
| 128/local_tuned_blend | 75.61 | +1.27 | tail_f1=50.46; corrected=89.20; spoiled=56.80; text overlap=0.517, image overlap=0.477 |
| 128/rival | 73.64 | -0.70 | tail_f1=46.00; corrected=25.40; spoiled=32.20; text overlap=0.517, image overlap=0.477 |
| 256/baseline | 75.99 | +0.00 | tail_f1=50.49; corrected=0.00; spoiled=0.00; text overlap=0.576, image overlap=0.511 |
| 256/fixed | 77.90 | +1.91 | tail_f1=55.39; corrected=71.40; spoiled=42.00; text overlap=0.576, image overlap=0.511 |
| 256/local_tuned_blend | 77.43 | +1.43 | tail_f1=53.45; corrected=69.80; spoiled=41.20; text overlap=0.576, image overlap=0.511 |
| 256/rival | 75.92 | -0.08 | tail_f1=50.25; corrected=20.20; spoiled=26.00; text overlap=0.576, image overlap=0.511 |
| 512/baseline | 77.41 | +0.00 | tail_f1=53.72; corrected=0.00; spoiled=0.00; text overlap=0.600, image overlap=0.536 |
| 512/fixed | 78.68 | +1.28 | tail_f1=56.68; corrected=58.00; spoiled=35.00; text overlap=0.600, image overlap=0.536 |
| 512/local_tuned_blend | 77.93 | +0.53 | tail_f1=54.01; corrected=60.40; spoiled=45.60; text overlap=0.600, image overlap=0.536 |
| 512/rival | 77.31 | -0.09 | tail_f1=53.04; corrected=19.20; spoiled=19.60; text overlap=0.600, image overlap=0.536 |

### 10. Frozen transfer from Grocery

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline | 75.99 | +0.00 | tail_f1=50.49; corrected=0.00; spoiled=0.00 |
| grocery_frozen | 77.41 | +1.41 | tail_f1=53.86; corrected=69.60; spoiled=45.20 |
| local_tuned_blend | 77.43 | +1.43 | tail_f1=53.45; corrected=69.80; spoiled=41.20 |
| local_vs_frozen | 77.43 | +0.02 | tail_f1=53.45; corrected=50.40; spoiled=46.20 |

## Reddit-M / roberta-clip


### 1. Encoder and method comparison

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline | 82.14 | +0.00 | tail_f1=67.62; corrected=0.00; spoiled=0.00 |
| fixed | 82.39 | +0.26 | tail_f1=68.29; corrected=192.00; spoiled=149.60 |
| local_tuned_blend | 82.25 | +0.11 | tail_f1=67.95; corrected=106.20; spoiled=105.40 |
| rival | 82.39 | +0.26 | tail_f1=68.20; corrected=91.00; spoiled=72.80 |

### 2. Matched cleaning ablation

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline | 82.14 | +0.00 | tail_f1=67.62; corrected=0.00; spoiled=0.00 |
| clean_increment | 82.25 | -0.05 | tail_f1=67.95; corrected=84.40; spoiled=97.40 |
| local_tuned_blend | 82.25 | +0.11 | tail_f1=67.95; corrected=106.20; spoiled=105.40 |
| no_clean | 82.30 | +0.17 | tail_f1=68.04; corrected=50.40; spoiled=36.60 |

### 3. Class balancing and rival retrieval

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| global_prior_0.0 | 82.38 | +0.25 | tail_f1=68.28; corrected=188.40; spoiled=144.60 |
| global_prior_0.5 | 82.39 | +0.26 | tail_f1=68.29; corrected=192.00; spoiled=149.60 |
| rival | 82.39 | +0.26 | tail_f1=68.20; corrected=91.00; spoiled=72.80; candidate_coverage=96.86 |

### 4. Selective retrieval at equal coverage

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline_uncertainty_0.1 | 82.41 | +0.27 | tail_f1=68.29; corrected=187.00; spoiled=142.60; coverage=10.00 |
| baseline_uncertainty_0.25 | 82.39 | +0.26 | tail_f1=68.29; corrected=192.00; spoiled=149.60; coverage=25.00 |
| baseline_uncertainty_0.5 | 82.39 | +0.26 | tail_f1=68.29; corrected=192.00; spoiled=149.60; coverage=50.00 |
| baseline_uncertainty_0.75 | 82.39 | +0.26 | tail_f1=68.29; corrected=192.00; spoiled=149.60; coverage=75.00 |
| neighbor_quality_0.1 | 82.15 | +0.02 | tail_f1=67.69; corrected=9.00; spoiled=6.80; coverage=10.00 |
| neighbor_quality_0.25 | 82.19 | +0.06 | tail_f1=67.75; corrected=26.40; spoiled=15.20; coverage=25.00 |
| neighbor_quality_0.5 | 82.21 | +0.07 | tail_f1=67.77; corrected=52.00; spoiled=35.00; coverage=50.00 |
| neighbor_quality_0.75 | 82.26 | +0.12 | tail_f1=67.79; corrected=114.20; spoiled=83.00; coverage=75.00 |
| random_0.1 | 82.13 | -0.01 | tail_f1=67.64; corrected=17.20; spoiled=15.60; coverage=10.00 |
| random_0.25 | 82.16 | +0.03 | tail_f1=67.72; corrected=46.20; spoiled=40.40; coverage=25.00 |
| random_0.5 | 82.22 | +0.09 | tail_f1=67.84; corrected=96.40; spoiled=80.00; coverage=50.00 |
| random_0.75 | 82.29 | +0.15 | tail_f1=68.06; corrected=140.80; spoiled=116.40; coverage=75.00 |
| ungated | 82.39 | +0.26 | tail_f1=68.29; corrected=192.00; spoiled=149.60 |

### 5. Retrieval inside and outside two hops

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| far | 82.61 | -0.24 | tail_f1=68.48; corrected=174.80; spoiled=202.80 |
| far_low_degree | 81.73 | -0.25 | tail_f1=69.00; corrected=108.40; spoiled=128.60 |
| near | 84.34 | +1.50 | tail_f1=71.36; corrected=403.20; spoiled=213.20 |
| near_low_degree | 83.91 | +1.93 | tail_f1=72.31; corrected=261.80; spoiled=126.80 |

### 6. Local modality and interaction ablation

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| concat | 82.23 | +0.09 | tail_f1=67.75; corrected=126.00; spoiled=106.80 |
| concat_disagreement | 79.63 | +0.11 | tail_f1=65.66; corrected=102.00; spoiled=86.40 |
| concat_low_degree | 81.17 | +0.08 | tail_f1=67.28; corrected=78.80; spoiled=67.60 |
| image | 82.20 | +0.06 | tail_f1=67.61; corrected=94.60; spoiled=69.60 |
| image_disagreement | 79.60 | +0.09 | tail_f1=65.47; corrected=77.00; spoiled=55.80 |
| image_low_degree | 81.17 | +0.09 | tail_f1=67.34; corrected=60.20; spoiled=43.80 |
| interaction | 82.23 | +0.09 | tail_f1=67.71; corrected=129.40; spoiled=107.60 |
| interaction_disagreement | 79.64 | +0.12 | tail_f1=65.60; corrected=105.00; spoiled=88.40 |
| interaction_low_degree | 81.23 | +0.14 | tail_f1=67.40; corrected=83.80; spoiled=67.00 |
| text | 82.19 | +0.06 | tail_f1=67.66; corrected=48.20; spoiled=34.60 |
| text_disagreement | 79.60 | +0.09 | tail_f1=65.57; corrected=36.60; spoiled=25.60 |
| text_low_degree | 81.16 | +0.07 | tail_f1=67.28; corrected=31.60; spoiled=20.60 |

### 7. Joint versus independent retrieval

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| independent_matched | 82.44 | +0.31 | tail_f1=68.15; corrected=204.20; spoiled=162.80 |
| joint_fixed | 82.36 | +0.23 | tail_f1=68.24; corrected=220.00; spoiled=214.40 |
| joint_rank | 82.35 | +0.21 | tail_f1=68.07; corrected=170.60; spoiled=152.60 |
| local_only_matched | 82.27 | +0.13 | tail_f1=67.89; corrected=207.60; spoiled=212.40 |

### 8. Corruption severity

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| drop_image_0.1/baseline | 80.55 | +0.00 | tail_f1=65.50; corrected=0.00; spoiled=0.00; affected=68.84 |
| drop_image_0.1/clean_plus_fixed | 80.63 | +0.08 | tail_f1=65.77; corrected=154.60; spoiled=144.80; affected=68.94 |
| drop_image_0.1/fixed | 80.75 | +0.20 | tail_f1=66.32; corrected=226.60; spoiled=195.00; affected=68.67 |
| drop_image_0.1/repair_both | 80.38 | -0.17 | tail_f1=65.41; corrected=177.00; spoiled=224.20; affected=67.94 |
| drop_image_0.1/repair_memory | 80.40 | -0.15 | tail_f1=65.48; corrected=186.60; spoiled=235.60; affected=67.62 |
| drop_image_0.1/repair_random | 80.33 | -0.21 | tail_f1=65.34; corrected=213.40; spoiled=273.80; affected=67.55 |
| drop_image_0.3/baseline | 77.17 | +0.00 | tail_f1=60.99; corrected=0.00; spoiled=0.00; affected=67.96 |
| drop_image_0.3/clean_plus_fixed | 77.26 | +0.09 | tail_f1=61.39; corrected=192.00; spoiled=182.80; affected=68.11 |
| drop_image_0.3/fixed | 77.17 | -0.00 | tail_f1=61.76; corrected=304.60; spoiled=302.00; affected=67.77 |
| drop_image_0.3/repair_both | 76.88 | -0.29 | tail_f1=60.68; corrected=188.00; spoiled=266.00; affected=66.97 |
| drop_image_0.3/repair_memory | 76.81 | -0.35 | tail_f1=60.57; corrected=193.20; spoiled=287.60; affected=66.67 |
| drop_image_0.3/repair_random | 76.77 | -0.40 | tail_f1=60.46; corrected=223.00; spoiled=325.00; affected=66.78 |
| drop_image_0.5/baseline | 73.40 | +0.00 | tail_f1=56.37; corrected=0.00; spoiled=0.00; affected=66.97 |
| drop_image_0.5/clean_plus_fixed | 73.54 | +0.13 | tail_f1=56.90; corrected=244.80; spoiled=224.80; affected=67.11 |
| drop_image_0.5/fixed | 73.30 | -0.10 | tail_f1=57.12; corrected=405.80; spoiled=402.80; affected=66.77 |
| drop_image_0.5/repair_both | 73.00 | -0.40 | tail_f1=55.85; corrected=203.00; spoiled=305.20; affected=66.08 |
| drop_image_0.5/repair_memory | 72.92 | -0.49 | tail_f1=55.72; corrected=204.20; spoiled=328.80; affected=65.83 |
| drop_image_0.5/repair_random | 72.82 | -0.58 | tail_f1=55.52; corrected=229.20; spoiled=369.80; affected=65.80 |
| drop_text_0.1/baseline | 81.56 | +0.00 | tail_f1=66.33; corrected=0.00; spoiled=0.00; affected=79.81 |
| drop_text_0.1/clean_plus_fixed | 81.62 | +0.06 | tail_f1=66.14; corrected=149.80; spoiled=131.40; affected=80.08 |
| drop_text_0.1/fixed | 81.70 | +0.14 | tail_f1=66.07; corrected=214.00; spoiled=164.60; affected=80.32 |
| drop_text_0.1/repair_both | 81.46 | -0.10 | tail_f1=66.29; corrected=170.80; spoiled=201.40; affected=79.74 |
| drop_text_0.1/repair_memory | 81.51 | -0.05 | tail_f1=66.32; corrected=180.40; spoiled=206.20; affected=79.67 |
| drop_text_0.1/repair_random | 81.46 | -0.10 | tail_f1=66.25; corrected=204.80; spoiled=238.80; affected=79.71 |
| drop_text_0.3/baseline | 80.41 | +0.00 | tail_f1=64.29; corrected=0.00; spoiled=0.00; affected=80.71 |
| drop_text_0.3/clean_plus_fixed | 80.48 | +0.08 | tail_f1=63.86; corrected=163.00; spoiled=134.60; affected=81.04 |
| drop_text_0.3/fixed | 80.43 | +0.02 | tail_f1=63.08; corrected=243.00; spoiled=195.40; affected=80.89 |
| drop_text_0.3/repair_both | 80.40 | -0.00 | tail_f1=64.53; corrected=172.20; spoiled=196.20; affected=80.74 |
| drop_text_0.3/repair_memory | 80.46 | +0.05 | tail_f1=64.62; corrected=184.00; spoiled=199.60; affected=80.76 |
| drop_text_0.3/repair_random | 80.44 | +0.03 | tail_f1=64.48; corrected=211.40; spoiled=232.80; affected=80.76 |
| drop_text_0.5/baseline | 79.27 | +0.00 | tail_f1=61.85; corrected=0.00; spoiled=0.00; affected=81.10 |
| drop_text_0.5/clean_plus_fixed | 79.33 | +0.06 | tail_f1=60.90; corrected=184.00; spoiled=143.40; affected=81.48 |
| drop_text_0.5/fixed | 79.15 | -0.12 | tail_f1=59.59; corrected=282.20; spoiled=235.20; affected=81.39 |
| drop_text_0.5/repair_both | 79.27 | -0.00 | tail_f1=62.04; corrected=169.60; spoiled=194.60; affected=81.02 |
| drop_text_0.5/repair_memory | 79.32 | +0.04 | tail_f1=62.14; corrected=179.40; spoiled=198.80; affected=81.01 |
| drop_text_0.5/repair_random | 79.31 | +0.03 | tail_f1=61.96; corrected=204.20; spoiled=226.00; affected=81.04 |
| hard_swap_image_0.1/baseline | 77.16 | +0.00 | tail_f1=63.38; corrected=0.00; spoiled=0.00; affected=33.03 |
| hard_swap_image_0.1/clean_plus_fixed | 77.11 | -0.05 | tail_f1=63.50; corrected=137.80; spoiled=153.60; affected=31.86 |
| hard_swap_image_0.1/fixed | 77.22 | +0.06 | tail_f1=63.91; corrected=201.20; spoiled=195.40; affected=31.79 |
| hard_swap_image_0.1/repair_both | 76.95 | -0.21 | tail_f1=63.40; corrected=174.40; spoiled=231.40; affected=31.77 |
| hard_swap_image_0.1/repair_memory | 76.96 | -0.19 | tail_f1=63.43; corrected=184.60; spoiled=243.00; affected=31.51 |
| hard_swap_image_0.1/repair_random | 76.87 | -0.29 | tail_f1=63.33; corrected=210.40; spoiled=287.60; affected=31.01 |
| hard_swap_image_0.3/baseline | 66.33 | +0.00 | tail_f1=53.36; corrected=0.00; spoiled=0.00; affected=30.76 |
| hard_swap_image_0.3/clean_plus_fixed | 66.05 | -0.28 | tail_f1=53.48; corrected=135.40; spoiled=200.00; affected=29.65 |
| hard_swap_image_0.3/fixed | 66.04 | -0.29 | tail_f1=53.75; corrected=215.60; spoiled=275.80; affected=29.47 |
| hard_swap_image_0.3/repair_both | 65.97 | -0.36 | tail_f1=53.42; corrected=181.40; spoiled=275.60; affected=29.54 |
| hard_swap_image_0.3/repair_memory | 65.91 | -0.42 | tail_f1=53.37; corrected=187.60; spoiled=296.40; affected=29.27 |
| hard_swap_image_0.3/repair_random | 65.73 | -0.60 | tail_f1=53.20; corrected=207.40; spoiled=354.40; affected=28.79 |
| hard_swap_image_0.5/baseline | 55.30 | +0.00 | tail_f1=44.27; corrected=0.00; spoiled=0.00; affected=29.58 |
| hard_swap_image_0.5/clean_plus_fixed | 54.86 | -0.45 | tail_f1=44.22; corrected=136.00; spoiled=232.80; affected=28.57 |
| hard_swap_image_0.5/fixed | 54.84 | -0.46 | tail_f1=44.43; corrected=236.40; spoiled=331.20; affected=28.42 |
| hard_swap_image_0.5/repair_both | 54.80 | -0.51 | tail_f1=44.20; corrected=178.40; spoiled=306.40; affected=28.51 |
| hard_swap_image_0.5/repair_memory | 54.69 | -0.62 | tail_f1=44.11; corrected=186.40; spoiled=341.00; affected=28.22 |
| hard_swap_image_0.5/repair_random | 54.41 | -0.89 | tail_f1=43.90; corrected=198.20; spoiled=409.60; affected=27.76 |
| hard_swap_text_0.1/baseline | 80.72 | +0.00 | tail_f1=65.04; corrected=0.00; spoiled=0.00; affected=72.10 |
| hard_swap_text_0.1/clean_plus_fixed | 80.56 | -0.15 | tail_f1=64.92; corrected=129.00; spoiled=157.20; affected=70.09 |
| hard_swap_text_0.1/fixed | 80.44 | -0.28 | tail_f1=64.90; corrected=177.60; spoiled=225.00; affected=67.65 |
| hard_swap_text_0.1/repair_both | 80.58 | -0.14 | tail_f1=64.96; corrected=171.20; spoiled=209.20; affected=71.65 |
| hard_swap_text_0.1/repair_memory | 80.61 | -0.10 | tail_f1=65.00; corrected=180.60; spoiled=215.80; affected=71.46 |
| hard_swap_text_0.1/repair_random | 80.55 | -0.16 | tail_f1=64.94; corrected=205.60; spoiled=251.20; affected=71.57 |
| hard_swap_text_0.3/baseline | 78.09 | +0.00 | tail_f1=60.96; corrected=0.00; spoiled=0.00; affected=72.86 |
| hard_swap_text_0.3/clean_plus_fixed | 77.58 | -0.50 | tail_f1=60.37; corrected=111.40; spoiled=210.80; affected=71.01 |
| hard_swap_text_0.3/fixed | 76.96 | -1.12 | tail_f1=59.69; corrected=149.60; spoiled=364.80; affected=68.46 |
| hard_swap_text_0.3/repair_both | 77.97 | -0.11 | tail_f1=61.06; corrected=180.40; spoiled=222.20; affected=72.53 |
| hard_swap_text_0.3/repair_memory | 78.00 | -0.09 | tail_f1=61.07; corrected=189.00; spoiled=230.40; affected=72.40 |
| hard_swap_text_0.3/repair_random | 77.93 | -0.15 | tail_f1=60.94; corrected=214.00; spoiled=266.00; affected=72.42 |
| hard_swap_text_0.5/baseline | 75.57 | +0.00 | tail_f1=56.85; corrected=0.00; spoiled=0.00; affected=72.99 |
| hard_swap_text_0.5/clean_plus_fixed | 74.72 | -0.86 | tail_f1=55.97; corrected=91.40; spoiled=266.40; affected=71.18 |
| hard_swap_text_0.5/fixed | 73.43 | -2.14 | tail_f1=54.32; corrected=112.40; spoiled=527.00; affected=68.56 |
| hard_swap_text_0.5/repair_both | 75.41 | -0.16 | tail_f1=56.81; corrected=185.20; spoiled=236.20; affected=72.64 |
| hard_swap_text_0.5/repair_memory | 75.44 | -0.14 | tail_f1=56.89; corrected=194.60; spoiled=249.80; affected=72.53 |
| hard_swap_text_0.5/repair_random | 75.41 | -0.16 | tail_f1=56.72; corrected=221.00; spoiled=273.60; affected=72.67 |

### 9. Projection width and raw neighbor overlap

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| 128/baseline | 80.72 | +0.00 | tail_f1=65.55; corrected=0.00; spoiled=0.00; text overlap=0.344, image overlap=0.498 |
| 128/fixed | 80.80 | +0.08 | tail_f1=65.40; corrected=198.80; spoiled=168.60; text overlap=0.344, image overlap=0.498 |
| 128/local_tuned_blend | 81.17 | +0.46 | tail_f1=66.32; corrected=236.60; spoiled=168.40; text overlap=0.344, image overlap=0.498 |
| 128/rival | 80.99 | +0.27 | tail_f1=66.22; corrected=106.00; spoiled=81.00; text overlap=0.344, image overlap=0.498 |
| 256/baseline | 82.14 | +0.00 | tail_f1=67.62; corrected=0.00; spoiled=0.00; text overlap=0.426, image overlap=0.639 |
| 256/fixed | 82.39 | +0.26 | tail_f1=68.29; corrected=192.00; spoiled=149.60; text overlap=0.426, image overlap=0.639 |
| 256/local_tuned_blend | 82.25 | +0.11 | tail_f1=67.95; corrected=106.20; spoiled=105.40; text overlap=0.426, image overlap=0.639 |
| 256/rival | 82.39 | +0.26 | tail_f1=68.20; corrected=91.00; spoiled=72.80; text overlap=0.426, image overlap=0.639 |
| 512/baseline | 83.24 | +0.00 | tail_f1=70.05; corrected=0.00; spoiled=0.00; text overlap=0.487, image overlap=0.717 |
| 512/fixed | 83.41 | +0.17 | tail_f1=70.33; corrected=157.40; spoiled=125.20; text overlap=0.487, image overlap=0.717 |
| 512/local_tuned_blend | 83.29 | +0.05 | tail_f1=70.09; corrected=104.80; spoiled=109.00; text overlap=0.487, image overlap=0.717 |
| 512/rival | 83.38 | +0.14 | tail_f1=70.29; corrected=74.40; spoiled=65.60; text overlap=0.487, image overlap=0.717 |

### 10. Frozen transfer from Grocery

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline | 82.14 | +0.00 | tail_f1=67.62; corrected=0.00; spoiled=0.00 |
| grocery_frozen | 82.31 | +0.17 | tail_f1=68.23; corrected=297.00; spoiled=263.60 |
| local_tuned_blend | 82.25 | +0.11 | tail_f1=67.95; corrected=106.20; spoiled=105.40 |
| local_vs_frozen | 82.25 | -0.06 | tail_f1=67.95; corrected=267.80; spoiled=300.40 |

## Reddit-M / qwen


### 1. Encoder and method comparison

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline | 81.76 | +0.00 | tail_f1=66.48; corrected=0.00; spoiled=0.00 |
| fixed | 81.79 | +0.03 | tail_f1=66.36; corrected=131.20; spoiled=101.40 |
| local_tuned_blend | 82.09 | +0.33 | tail_f1=67.18; corrected=236.40; spoiled=190.80 |
| rival | 81.85 | +0.09 | tail_f1=66.51; corrected=150.40; spoiled=134.40 |

### 2. Matched cleaning ablation

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline | 81.76 | +0.00 | tail_f1=66.48; corrected=0.00; spoiled=0.00 |
| clean_increment | 82.09 | +0.31 | tail_f1=67.18; corrected=232.00; spoiled=191.40 |
| local_tuned_blend | 82.09 | +0.33 | tail_f1=67.18; corrected=236.40; spoiled=190.80 |
| no_clean | 81.77 | +0.01 | tail_f1=66.43; corrected=15.00; spoiled=10.00 |

### 3. Class balancing and rival retrieval

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| global_prior_0.0 | 81.78 | +0.02 | tail_f1=66.30; corrected=131.40; spoiled=101.40 |
| global_prior_0.5 | 81.81 | +0.05 | tail_f1=66.41; corrected=131.60; spoiled=100.40 |
| rival | 81.85 | +0.09 | tail_f1=66.51; corrected=150.40; spoiled=134.40; candidate_coverage=96.73 |

### 4. Selective retrieval at equal coverage

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline_uncertainty_0.1 | 81.80 | +0.04 | tail_f1=66.35; corrected=129.60; spoiled=98.20; coverage=10.00 |
| baseline_uncertainty_0.25 | 81.79 | +0.03 | tail_f1=66.36; corrected=131.20; spoiled=101.40; coverage=25.00 |
| baseline_uncertainty_0.5 | 81.79 | +0.03 | tail_f1=66.36; corrected=131.20; spoiled=101.40; coverage=50.00 |
| baseline_uncertainty_0.75 | 81.79 | +0.03 | tail_f1=66.36; corrected=131.20; spoiled=101.40; coverage=75.00 |
| neighbor_quality_0.1 | 81.76 | +0.00 | tail_f1=66.49; corrected=1.80; spoiled=0.80; coverage=10.00 |
| neighbor_quality_0.25 | 81.78 | +0.02 | tail_f1=66.52; corrected=6.00; spoiled=2.00; coverage=25.00 |
| neighbor_quality_0.5 | 81.82 | +0.06 | tail_f1=66.50; corrected=32.60; spoiled=14.20; coverage=50.00 |
| neighbor_quality_0.75 | 81.77 | +0.01 | tail_f1=66.39; corrected=81.80; spoiled=63.00; coverage=75.00 |
| random_0.1 | 81.73 | -0.03 | tail_f1=66.43; corrected=11.80; spoiled=14.40; coverage=10.00 |
| random_0.25 | 81.74 | -0.02 | tail_f1=66.40; corrected=33.60; spoiled=29.80; coverage=25.00 |
| random_0.5 | 81.73 | -0.03 | tail_f1=66.36; corrected=62.40; spoiled=54.20; coverage=50.00 |
| random_0.75 | 81.77 | +0.01 | tail_f1=66.39; corrected=98.80; spoiled=79.00; coverage=75.00 |
| ungated | 81.79 | +0.03 | tail_f1=66.36; corrected=131.20; spoiled=101.40 |

### 5. Retrieval inside and outside two hops

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| far | 82.32 | -0.24 | tail_f1=67.36; corrected=231.00; spoiled=241.60 |
| far_low_degree | 81.12 | -0.21 | tail_f1=66.67; corrected=156.80; spoiled=164.00 |
| near | 83.73 | +1.16 | tail_f1=69.66; corrected=518.60; spoiled=377.20 |
| near_low_degree | 82.88 | +1.55 | tail_f1=69.93; corrected=341.20; spoiled=236.00 |

### 6. Local modality and interaction ablation

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| concat | 81.99 | +0.23 | tail_f1=66.73; corrected=142.20; spoiled=95.60 |
| concat_disagreement | 78.81 | +0.33 | tail_f1=64.55; corrected=111.20; spoiled=75.60 |
| concat_low_degree | 80.73 | +0.26 | tail_f1=65.62; corrected=95.60; spoiled=61.60 |
| image | 81.97 | +0.21 | tail_f1=66.71; corrected=105.00; spoiled=56.20 |
| image_disagreement | 78.77 | +0.29 | tail_f1=64.55; corrected=80.60; spoiled=44.20 |
| image_low_degree | 80.76 | +0.29 | tail_f1=65.70; corrected=73.80; spoiled=34.40 |
| interaction | 81.94 | +0.18 | tail_f1=66.54; corrected=150.00; spoiled=108.00 |
| interaction_disagreement | 78.76 | +0.28 | tail_f1=64.32; corrected=117.80; spoiled=84.60 |
| interaction_low_degree | 80.68 | +0.21 | tail_f1=65.43; corrected=102.20; spoiled=71.40 |
| text | 81.86 | +0.10 | tail_f1=66.59; corrected=63.80; spoiled=40.00 |
| text_disagreement | 78.62 | +0.13 | tail_f1=64.34; corrected=44.40; spoiled=30.80 |
| text_low_degree | 80.61 | +0.14 | tail_f1=65.52; corrected=44.60; spoiled=25.60 |

### 7. Joint versus independent retrieval

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| independent_matched | 82.23 | +0.47 | tail_f1=67.26; corrected=253.20; spoiled=171.40 |
| joint_fixed | 82.26 | +0.50 | tail_f1=67.26; corrected=301.60; spoiled=239.00 |
| joint_rank | 82.26 | +0.51 | tail_f1=67.17; corrected=306.00; spoiled=240.80 |
| local_only_matched | 82.15 | +0.39 | tail_f1=67.24; corrected=268.00; spoiled=222.00 |

### 8. Corruption severity

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| drop_image_0.1/baseline | 80.39 | +0.00 | tail_f1=64.64; corrected=0.00; spoiled=0.00; affected=70.81 |
| drop_image_0.1/clean_plus_fixed | 80.74 | +0.35 | tail_f1=65.29; corrected=256.80; spoiled=204.20; affected=70.81 |
| drop_image_0.1/fixed | 80.47 | +0.08 | tail_f1=64.47; corrected=161.60; spoiled=117.60; affected=71.57 |
| drop_image_0.1/repair_both | 80.61 | +0.22 | tail_f1=65.08; corrected=318.00; spoiled=298.40; affected=70.11 |
| drop_image_0.1/repair_memory | 80.65 | +0.26 | tail_f1=65.17; corrected=335.80; spoiled=311.60; affected=70.07 |
| drop_image_0.1/repair_random | 80.64 | +0.25 | tail_f1=65.10; corrected=357.80; spoiled=333.60; affected=70.02 |
| drop_image_0.3/baseline | 77.44 | +0.00 | tail_f1=60.42; corrected=0.00; spoiled=0.00; affected=70.11 |
| drop_image_0.3/clean_plus_fixed | 77.68 | +0.24 | tail_f1=60.85; corrected=279.80; spoiled=251.00; affected=69.99 |
| drop_image_0.3/fixed | 77.73 | +0.29 | tail_f1=60.59; corrected=234.00; spoiled=147.80; affected=71.18 |
| drop_image_0.3/repair_both | 77.49 | +0.05 | tail_f1=60.55; corrected=341.60; spoiled=360.60; affected=69.39 |
| drop_image_0.3/repair_memory | 77.51 | +0.07 | tail_f1=60.57; corrected=359.80; spoiled=381.00; affected=69.29 |
| drop_image_0.3/repair_random | 77.50 | +0.06 | tail_f1=60.55; corrected=387.00; spoiled=408.80; affected=69.24 |
| drop_image_0.5/baseline | 73.99 | +0.00 | tail_f1=55.87; corrected=0.00; spoiled=0.00; affected=69.01 |
| drop_image_0.5/clean_plus_fixed | 74.23 | +0.24 | tail_f1=56.38; corrected=302.60; spoiled=277.60; affected=68.99 |
| drop_image_0.5/fixed | 74.33 | +0.34 | tail_f1=56.10; corrected=301.60; spoiled=195.00; affected=69.95 |
| drop_image_0.5/repair_both | 73.97 | -0.02 | tail_f1=55.99; corrected=367.20; spoiled=408.60; affected=68.40 |
| drop_image_0.5/repair_memory | 73.99 | +0.00 | tail_f1=56.01; corrected=388.80; spoiled=432.00; affected=68.32 |
| drop_image_0.5/repair_random | 73.99 | +0.00 | tail_f1=56.06; corrected=419.40; spoiled=463.40; affected=68.31 |
| drop_text_0.1/baseline | 81.06 | +0.00 | tail_f1=65.22; corrected=0.00; spoiled=0.00; affected=78.66 |
| drop_text_0.1/clean_plus_fixed | 81.38 | +0.32 | tail_f1=65.75; corrected=248.60; spoiled=200.60; affected=79.02 |
| drop_text_0.1/fixed | 81.15 | +0.09 | tail_f1=65.21; corrected=154.80; spoiled=109.20; affected=79.52 |
| drop_text_0.1/repair_both | 81.34 | +0.28 | tail_f1=65.69; corrected=318.00; spoiled=286.20; affected=78.77 |
| drop_text_0.1/repair_memory | 81.38 | +0.32 | tail_f1=65.78; corrected=331.20; spoiled=295.00; affected=78.77 |
| drop_text_0.1/repair_random | 81.37 | +0.31 | tail_f1=65.71; corrected=353.80; spoiled=319.80; affected=78.67 |
| drop_text_0.3/baseline | 79.74 | +0.00 | tail_f1=62.92; corrected=0.00; spoiled=0.00; affected=79.70 |
| drop_text_0.3/clean_plus_fixed | 80.05 | +0.31 | tail_f1=63.35; corrected=246.60; spoiled=201.20; affected=79.81 |
| drop_text_0.3/fixed | 79.77 | +0.03 | tail_f1=62.68; corrected=186.60; spoiled=135.00; affected=80.00 |
| drop_text_0.3/repair_both | 80.02 | +0.28 | tail_f1=63.34; corrected=313.20; spoiled=281.60; affected=79.70 |
| drop_text_0.3/repair_memory | 80.08 | +0.34 | tail_f1=63.47; corrected=329.40; spoiled=292.00; affected=79.76 |
| drop_text_0.3/repair_random | 80.04 | +0.30 | tail_f1=63.37; corrected=347.40; spoiled=316.20; affected=79.65 |
| drop_text_0.5/baseline | 78.35 | +0.00 | tail_f1=60.13; corrected=0.00; spoiled=0.00; affected=80.02 |
| drop_text_0.5/clean_plus_fixed | 78.64 | +0.29 | tail_f1=60.56; corrected=241.80; spoiled=200.40; affected=80.20 |
| drop_text_0.5/fixed | 78.25 | -0.09 | tail_f1=59.46; corrected=211.80; spoiled=163.00; affected=80.32 |
| drop_text_0.5/repair_both | 78.60 | +0.26 | tail_f1=60.53; corrected=306.00; spoiled=281.20; affected=80.10 |
| drop_text_0.5/repair_memory | 78.64 | +0.30 | tail_f1=60.68; corrected=319.40; spoiled=294.00; affected=80.11 |
| drop_text_0.5/repair_random | 78.66 | +0.31 | tail_f1=60.71; corrected=341.60; spoiled=315.00; affected=80.09 |
| hard_swap_image_0.1/baseline | 77.39 | +0.00 | tail_f1=62.27; corrected=0.00; spoiled=0.00; affected=39.84 |
| hard_swap_image_0.1/clean_plus_fixed | 77.49 | +0.10 | tail_f1=62.85; corrected=243.60; spoiled=242.00; affected=37.36 |
| hard_swap_image_0.1/fixed | 77.19 | -0.21 | tail_f1=62.17; corrected=124.20; spoiled=145.80; affected=37.12 |
| hard_swap_image_0.1/repair_both | 77.41 | +0.02 | tail_f1=62.78; corrected=310.60; spoiled=335.20; affected=36.97 |
| hard_swap_image_0.1/repair_memory | 77.44 | +0.05 | tail_f1=62.86; corrected=326.80; spoiled=347.80; affected=36.78 |
| hard_swap_image_0.1/repair_random | 77.43 | +0.04 | tail_f1=62.79; corrected=347.00; spoiled=367.40; affected=36.82 |
| hard_swap_image_0.3/baseline | 68.21 | +0.00 | tail_f1=53.43; corrected=0.00; spoiled=0.00; affected=38.21 |
| hard_swap_image_0.3/clean_plus_fixed | 67.94 | -0.28 | tail_f1=53.71; corrected=232.20; spoiled=308.60; affected=36.35 |
| hard_swap_image_0.3/fixed | 67.61 | -0.61 | tail_f1=53.36; corrected=110.20; spoiled=222.80; affected=35.85 |
| hard_swap_image_0.3/repair_both | 67.82 | -0.39 | tail_f1=53.59; corrected=301.00; spoiled=407.80; affected=36.04 |
| hard_swap_image_0.3/repair_memory | 67.84 | -0.38 | tail_f1=53.64; corrected=319.20; spoiled=425.80; affected=35.98 |
| hard_swap_image_0.3/repair_random | 67.86 | -0.36 | tail_f1=53.67; corrected=343.20; spoiled=445.00; affected=36.04 |
| hard_swap_image_0.5/baseline | 58.78 | +0.00 | tail_f1=45.03; corrected=0.00; spoiled=0.00; affected=37.30 |
| hard_swap_image_0.5/clean_plus_fixed | 58.21 | -0.57 | tail_f1=45.12; corrected=231.40; spoiled=365.60; affected=35.70 |
| hard_swap_image_0.5/fixed | 57.66 | -1.12 | tail_f1=44.53; corrected=102.80; spoiled=310.00; affected=35.01 |
| hard_swap_image_0.5/repair_both | 58.11 | -0.67 | tail_f1=44.98; corrected=307.80; spoiled=470.00; affected=35.48 |
| hard_swap_image_0.5/repair_memory | 58.11 | -0.67 | tail_f1=44.99; corrected=328.60; spoiled=491.80; affected=35.41 |
| hard_swap_image_0.5/repair_random | 58.11 | -0.67 | tail_f1=45.04; corrected=350.20; spoiled=514.00; affected=35.40 |
| hard_swap_text_0.1/baseline | 80.26 | +0.00 | tail_f1=64.45; corrected=0.00; spoiled=0.00; affected=70.61 |
| hard_swap_text_0.1/clean_plus_fixed | 80.53 | +0.27 | tail_f1=65.02; corrected=240.00; spoiled=204.00; affected=70.16 |
| hard_swap_text_0.1/fixed | 80.18 | -0.08 | tail_f1=64.14; corrected=129.20; spoiled=117.40; affected=69.67 |
| hard_swap_text_0.1/repair_both | 80.50 | +0.24 | tail_f1=64.93; corrected=310.20; spoiled=288.80; affected=70.06 |
| hard_swap_text_0.1/repair_memory | 80.53 | +0.27 | tail_f1=65.03; corrected=323.40; spoiled=300.20; affected=69.88 |
| hard_swap_text_0.1/repair_random | 80.52 | +0.26 | tail_f1=64.95; corrected=345.00; spoiled=321.40; affected=69.88 |
| hard_swap_text_0.3/baseline | 77.22 | +0.00 | tail_f1=59.46; corrected=0.00; spoiled=0.00; affected=71.15 |
| hard_swap_text_0.3/clean_plus_fixed | 77.46 | +0.23 | tail_f1=60.11; corrected=243.20; spoiled=220.20; affected=70.76 |
| hard_swap_text_0.3/fixed | 76.99 | -0.23 | tail_f1=58.93; corrected=131.60; spoiled=143.00; affected=70.31 |
| hard_swap_text_0.3/repair_both | 77.43 | +0.21 | tail_f1=60.11; corrected=313.80; spoiled=306.00; affected=70.69 |
| hard_swap_text_0.3/repair_memory | 77.48 | +0.25 | tail_f1=60.27; corrected=328.20; spoiled=316.80; affected=70.67 |
| hard_swap_text_0.3/repair_random | 77.43 | +0.21 | tail_f1=60.06; corrected=348.00; spoiled=342.20; affected=70.63 |
| hard_swap_text_0.5/baseline | 74.44 | +0.00 | tail_f1=54.90; corrected=0.00; spoiled=0.00; affected=71.48 |
| hard_swap_text_0.5/clean_plus_fixed | 74.69 | +0.25 | tail_f1=55.76; corrected=250.00; spoiled=233.00; affected=71.34 |
| hard_swap_text_0.5/fixed | 73.90 | -0.55 | tail_f1=53.85; corrected=118.20; spoiled=180.40; affected=70.61 |
| hard_swap_text_0.5/repair_both | 74.69 | +0.25 | tail_f1=55.81; corrected=328.80; spoiled=321.00; affected=71.33 |
| hard_swap_text_0.5/repair_memory | 74.71 | +0.27 | tail_f1=55.87; corrected=343.80; spoiled=336.80; affected=71.31 |
| hard_swap_text_0.5/repair_random | 74.68 | +0.24 | tail_f1=55.76; corrected=365.00; spoiled=363.40; affected=71.26 |

### 9. Projection width and raw neighbor overlap

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| 128/baseline | 79.61 | +0.00 | tail_f1=61.69; corrected=0.00; spoiled=0.00; text overlap=0.371, image overlap=0.449 |
| 128/fixed | 79.65 | +0.05 | tail_f1=61.59; corrected=150.80; spoiled=112.20; text overlap=0.371, image overlap=0.449 |
| 128/local_tuned_blend | 80.45 | +0.85 | tail_f1=63.80; corrected=294.80; spoiled=184.40; text overlap=0.371, image overlap=0.449 |
| 128/rival | 79.95 | +0.35 | tail_f1=62.24; corrected=195.40; spoiled=135.20; text overlap=0.371, image overlap=0.449 |
| 256/baseline | 81.76 | +0.00 | tail_f1=66.48; corrected=0.00; spoiled=0.00; text overlap=0.431, image overlap=0.542 |
| 256/fixed | 81.79 | +0.03 | tail_f1=66.36; corrected=131.20; spoiled=101.40; text overlap=0.431, image overlap=0.542 |
| 256/local_tuned_blend | 82.09 | +0.33 | tail_f1=67.18; corrected=236.40; spoiled=190.80; text overlap=0.431, image overlap=0.542 |
| 256/rival | 81.85 | +0.09 | tail_f1=66.51; corrected=150.40; spoiled=134.40; text overlap=0.431, image overlap=0.542 |
| 512/baseline | 83.01 | +0.00 | tail_f1=67.95; corrected=0.00; spoiled=0.00; text overlap=0.462, image overlap=0.577 |
| 512/fixed | 82.95 | -0.06 | tail_f1=67.80; corrected=117.40; spoiled=107.20; text overlap=0.462, image overlap=0.577 |
| 512/local_tuned_blend | 83.24 | +0.24 | tail_f1=68.62; corrected=223.40; spoiled=192.80; text overlap=0.462, image overlap=0.577 |
| 512/rival | 83.06 | +0.05 | tail_f1=67.85; corrected=137.40; spoiled=126.20; text overlap=0.462, image overlap=0.577 |

### 10. Frozen transfer from Grocery

| Variant | Macro-F1 | Paired Δ | Extra |
| --- | ---: | ---: | --- |
| baseline | 81.76 | +0.00 | tail_f1=66.48; corrected=0.00; spoiled=0.00 |
| grocery_frozen | 81.25 | -0.51 | tail_f1=65.65; corrected=304.40; spoiled=359.00 |
| local_tuned_blend | 82.09 | +0.33 | tail_f1=67.18; corrected=236.40; spoiled=190.80 |
| local_vs_frozen | 82.09 | +0.84 | tail_f1=67.18; corrected=437.60; spoiled=337.40 |
