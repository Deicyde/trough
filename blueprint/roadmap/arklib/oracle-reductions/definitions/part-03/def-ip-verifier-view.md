---
declaration: definition
origin: cited
lean: Reduction.honestVerifierView
statement: formalized
---

# Honest-verifier view (public-coin case) (Chiesa and Orrù 2025, Definition 7.2) (Chiesa and Yogev 2024, Definition 13.1.6)

Let $\mathrm{IP}=(\mathbf{P},\mathbf{V})$ be an ordinary public-coin IP with $\mathsf{k}$ rounds. The honest verifier's *view* on the instance–witness pair $(\mathbb{x},\mathbb{w})$, denoted $\mathsf{View}_{\mathrm{IP}}(\mathbf{P},\mathbb{x},\mathbb{w})$, is the random variable

$$
(\mathbb{x},\boldsymbol{\rho},\boldsymbol{\alpha}),
$$

where:

- $\boldsymbol{\rho}$ consists of independent uniform verifier messages $\rho_{i}\in\mathcal M_{\mathbf{V},i}$;
- $\boldsymbol{\alpha}$ consists of the prover messages received in the honest interaction between $\mathbf{P}(\mathbb{x},\mathbb{w})$ and $\mathbf{V}$, with $\rho_{i}$ revealed only after the prover message in round $i$.

The prover is probabilistic and uses private randomness independent of the verifier messages. The verifier has no other randomness.

## Depends on

- [Public-coin IP structure (Chiesa and Yogev 2024, Definition 13.1.3)](../part-01/def-public-coin-ip-structure.md)
- [Protocol Transcript](../part-01/def-transcript.md)
- [Prover Execution to Round](../part-01/def-prover-run-to-round.md)
- [Oracle computation with trace](../part-01/def-oracle-run.md)

## Lean

Formalized as [`Reduction.honestVerifierView`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Reduction.honestVerifierView).

## Sources

- [ArkLib blueprint: oracle_reductions/security/zero-knowledge.tex, line 3](https://github.com/Verified-zkEVM/ArkLib/blob/71a6f3959b24b21f0693ed364663d3f947eb5b53/blueprint/src/oracle_reductions/security/zero-knowledge.tex#L3)
