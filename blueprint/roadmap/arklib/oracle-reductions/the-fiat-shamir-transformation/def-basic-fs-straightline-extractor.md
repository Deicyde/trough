---
declaration: definition
origin: cited
lean: CanonicalFS.publicCoinExtractor
statement: formalized
---

# Basic Fiat–Shamir extractor from a state-restoration extractor

Let $\mathbf E^{\mathrm{sr}}$ be a straightline SR knowledge extractor. Define the basic-FS extractor $\mathcal E_{\mathrm{std}}$ on an instance $\mathbb{x}$, NARG string $(\tau,\boldsymbol{\alpha})$, and public query–answer logs $\mathsf{tr}_P,\mathsf{tr}_V$ of the argument prover and verifier as follows:

1. For each $i\in[\mathsf{k}_{\mathrm V}]$, read from $\mathsf{tr}_V$ the answer $\rho_i$ to

    $$
    f_i(\mathbb{x},\tau,
    \alpha_1,\ldots,\alpha_{m_i}).
    $$

    If this query is absent, use a fixed default message in $\mathcal M_{\mathbf{V},i}$.

2. Return

    $$
    \mathbb{w}\leftarrow\mathbf E^{\mathrm{sr}}
    (\mathbb{x},\tau,\boldsymbol{\alpha},\boldsymbol{\rho},\mathsf{tr}_P).
    $$

The verifier log reconstructs the full IP transcript; the prover log is the SR move–response trace supplied to $\mathbf E^{\mathrm{sr}}$. The extractor may use private randomness, makes no public oracle queries, and does not invoke the prover. It returns $\bot$ if $\mathbf E^{\mathrm{sr}}$ does. On logs from the argument verifier, every required query is present, so the default messages are unused.

## Depends on

- [State-restoration knowledge soundness (Chiesa and Yogev 2024, Definition 13.2.3), adapted from (Chiesa and Orrù 2025, Definition 3.14)](../definitions/part-04/def-sr-knowledge-soundness.md)
- [Adaptive NARG knowledge soundness (Chiesa and Yogev 2024, Definition 7.1.5), adapted from (Chiesa and Orrù 2025, Definition 3.6)](../definitions/part-03/def-adaptive-narg-knowledge-soundness.md)
- [Basic Fiat–Shamir (Chiesa and Orrù 2025, Construction 3.17) (Chiesa and Yogev 2024, Construction 14.1.1)](constr-basic-fiat-shamir.md)

## Lean

Formalized as [`CanonicalFS.publicCoinExtractor`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/CanonicalFS.publicCoinExtractor).

## Sources

- [ArkLib blueprint: oracle_reductions/fiat_shamir_basic.tex, line 138](https://github.com/Verified-zkEVM/ArkLib/blob/30b8a9bbe53b192bede1b8e1a2940512073ffa4b/blueprint/src/oracle_reductions/fiat_shamir_basic.tex#L138)
