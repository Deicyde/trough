---
declaration: definition
origin: cited
lean: IP.SRProver
statement: formalized
---

# State-restoration prover (Chiesa and Yogev 2024, Definition 13.2.1)

Let $\mathrm{IP}$ be a public-coin IP with $\mathsf{k}$ rounds, each consisting of a prover message followed by a verifier message. Let $\mathsf{Salt}$ be the salt space, and let $\boldsymbol{f}=(f_{i})_{i\in[\mathsf{k}]}$ be the functions used to obtain verifier messages. An *IP state-restoration prover* $\widetilde{\mathbf P}^{\mathrm{sr}}$ is a probabilistic algorithm that makes moves as follows:

1. The prover outputs $(i,\mathbb{x},\tau,(\alpha_1,\ldots,\alpha_{i}))$, where $\mathbb{x}$ is a statement, $\tau\in\mathsf{Salt}$ is a chosen salt, and $(\alpha_1,\ldots,\alpha_{i})$ are prover messages.
2. The game sets $\rho_{i}:=f_{i}(\mathbb{x},\tau,\alpha_1,\ldots,\alpha_{i})$.
3. The game sends $\rho_{i}$ to the prover.

The prover repeats these steps until it decides to stop, then outputs $(\mathbb{x},\tau,(\alpha_1,\ldots,\alpha_{\mathsf{k}}))$. We say that the prover is *$t$-move* if it stops after at most $t$ moves ([Counted prover queries](../part-03/def-counted-queries.md)). The same prover interface is used for soundness and knowledge soundness. The implementation supports arbitrary protocol schedules; the displays use alternating rounds for readability.

## Depends on

- [Public-coin IP structure (Chiesa and Yogev 2024, Definition 13.1.3)](../part-01/def-public-coin-ip-structure.md)
- [Protocol Transcript](../part-01/def-transcript.md)

## Lean

Formalized as [`IP.SRProver`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/IP.SRProver).

## Sources

- [ArkLib blueprint: oracle_reductions/security/state-restoration.tex, line 3](https://github.com/Verified-zkEVM/ArkLib/blob/deda46959a269473aa40b40a587028b86041a274/blueprint/src/oracle_reductions/security/state-restoration.tex#L3)
