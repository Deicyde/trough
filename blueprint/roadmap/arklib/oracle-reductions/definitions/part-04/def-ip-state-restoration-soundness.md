---
declaration: definition
origin: cited
lean: IP.srSoundness
statement: formalized
---

# State-restoration soundness (Chiesa and Orrù 2025, Definition 3.13) (Chiesa and Yogev 2024, Definition 13.2.2)

Fix a family of salt spaces $\mathsf{Salt}(s,n)$, public-coin IP verifiers $\mathbf{V}$, and verifier message function distributions $\mathcal{D}_{\mathrm{sr}}(s,n)$, with a common relation $\mathcal{R}\subseteq\mathcal X\times\mathcal W$ and size function $|\cdot|$. These public parameters may determine the protocol and message spaces and are supplied to all algorithms; we suppress them in algorithm calls. The verifier has *state-restoration soundness error* $\varepsilon_{\mathrm{IP}}^{\mathrm{sr}}:\mathbb N^3\to[0,\infty]$ if, for every salt-size parameter $s\in\mathbb N$, instance-size bound $n\in\mathbb N$, move budget $t\in\mathbb N$ and every $t$-move malicious SR prover $\widetilde{\mathbf P}^{\mathrm{sr}}$,

$$
\Pr\left[\begin{array}{l|rl}
|\mathbb{x}|\le n\ \land\ \mathbb{x}\notin L(\mathcal{R})
& 1. & \boldsymbol{f}\leftarrow\mathcal{D}_{\mathrm{sr}}(s,n);\\
{}\land b=1
& 2. & (\mathbb{x},\tau,\boldsymbol{\alpha},\boldsymbol{\rho})\leftarrow
\mathsf{Game}^{\mathrm{sr}}_{\mathrm{IP}}(s,\boldsymbol{f},\widetilde{\mathbf P}^{\mathrm{sr}});\\
& 3. & b\leftarrow \mathbf{V}(\mathbb{x},\boldsymbol{\alpha},\boldsymbol{\rho})
\end{array}\right]\le\varepsilon_{\mathrm{IP}}^{\mathrm{sr}}(s,n,t).
$$

The size test restricts the failure event; it neither conditions the sampling nor changes the game.

## Depends on

- [IP state-restoration game (Chiesa and Orrù 2025, Definition 3.12) (Chiesa and Yogev 2024, Definition 13.2.1)](def-ip-state-restoration-game.md)
- [Counted prover queries](../part-03/def-counted-queries.md)

## Lean

Formalized as [`IP.srSoundness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/IP.srSoundness).

## Sources

- [ArkLib blueprint: oracle_reductions/security/state-restoration.tex, line 46](https://github.com/Verified-zkEVM/ArkLib/blob/71a6f3959b24b21f0693ed364663d3f947eb5b53/blueprint/src/oracle_reductions/security/state-restoration.tex#L46)
