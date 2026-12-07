# Projected retrieval: graph fallback and uncertainty gate

Paired test Macro-F1 percentage points. All methods use the existing 256-dimensional
projected embeddings, the same saved SIGN + Diverse anchor, and the same tuned k,
temperature, modality weights, prior and interpolation coefficient. The local bank
uses training nodes within two undirected hops when at least k valid neighbors exist
in that modality, and otherwise uses the global bank. A common margin threshold is
selected on validation with seeds 173 and 174 at 10%, 25%, 50% or 75% coverage
for global retrieval, then reused for both gated arms on test seeds 42–46.
Selections use cached neighbor lists, so no search latency is measured.

| Dataset / encoder | Anchor (%) | Global Δ | Gate only Δ | Near + fallback Δ | Both Δ | Both − global | 95% paired seed CI | Gate coverage (%) | Near available (%) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| Movies / roberta-clip | 48.23 | +0.80 | +0.29 | +1.51 | +0.74 | -0.06 | [-0.74, +0.62] | 9.7 | 74.9 |
| Movies / qwen | 50.11 | +0.25 | +0.26 | +1.60 | +1.60 | +1.36 | [+0.77, +1.94] | 74.0 | 51.6 |
| Toys / roberta-clip | 74.29 | +0.94 | +0.96 | +1.43 | +1.40 | +0.46 | [+0.32, +0.59] | 48.4 | 28.9 |
| Toys / qwen | 78.94 | +0.76 | +0.76 | +1.02 | +1.02 | +0.26 | [+0.05, +0.47] | 24.6 | 63.3 |
| Grocery / roberta-clip | 71.67 | +2.68 | +2.68 | +2.40 | +2.46 | -0.22 | [-0.38, -0.06] | 49.1 | 55.2 |
| Grocery / qwen | 75.99 | +1.91 | +1.79 | +1.27 | +1.16 | -0.75 | [-1.04, -0.45] | 23.7 | 55.2 |
| Reddit-M / roberta-clip | 82.14 | +0.26 | +0.27 | +0.40 | +0.37 | +0.11 | [+0.06, +0.15] | 9.6 | 18.6 |
| Reddit-M / qwen | 81.76 | +0.03 | +0.03 | +0.03 | +0.03 | -0.00 | [-0.01, +0.00] | 24.7 | 0.7 |
