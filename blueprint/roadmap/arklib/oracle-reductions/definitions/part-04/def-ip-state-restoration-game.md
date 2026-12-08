---
declaration: definition
origin: cited
lean: IP.srGame
statement: formalized
---

# IP state-restoration game (Chiesa and Orrù 2025, Definition 3.12) (Chiesa and Yogev 2024, Definition 13.2.1)

Fix $\mathrm{IP}$ with $\mathsf{k}$ rounds as in [State-restoration prover (Chiesa and Yogev 2024, Definition 13.2.1)](../part-03/def-sr-prover.md). The IP state-restoration game takes as input a salt-size parameter $s\in\mathbb N$ with associated salt space $\mathsf{Salt}$, verifier-message functions $\boldsymbol{f}=(f_{i})_{i\in[\mathsf{k}]}$ and an SR prover $\widetilde{\mathbf P}^{\mathrm{sr}}$, and returns a statement $\mathbb{x}$, a chosen salt $\tau\in\mathsf{Salt}$, prover messages $\boldsymbol{\alpha}=(\alpha_1,\ldots,\alpha_{\mathsf{k}})$, and verifier messages $\boldsymbol{\rho}=(\rho_1,\ldots,\rho_{\mathsf{k}})$:

$$
\begin{gathered}
\mathsf{Game}^{\mathrm{sr}}_{\mathrm{IP}}(s,\boldsymbol{f},\widetilde{\mathbf P}^{\mathrm{sr}}):\\
\left[\begin{array}{rl}
1. & \text{Repeat until }\widetilde{\mathbf P}^{\mathrm{sr}}\text{ ends its moves:}\\
(a) & \quad\text{receive }(i,\mathbb{x}',\tau',(\alpha'_j)_{j\in[i]})
\text{ from }\widetilde{\mathbf P}^{\mathrm{sr}};\\
(b) & \quad\rho':=f_{i}(\mathbb{x}',\tau',\alpha'_1,\ldots,\alpha'_{i});\\
(c) & \quad\text{send }\rho'\text{ to }\widetilde{\mathbf P}^{\mathrm{sr}}.\\
2. & \text{Receive the final output }(\mathbb{x},\tau,\boldsymbol{\alpha})
\text{ from }\widetilde{\mathbf P}^{\mathrm{sr}}.\\
3. & \text{For }i=1,\ldots,\mathsf{k}:
\quad\rho_{i}:=f_{i}(\mathbb{x},\tau,\alpha_1,\ldots,\alpha_{i}).\\
4. & \text{Return }(\mathbb{x},\tau,\boldsymbol{\alpha},\boldsymbol{\rho}).
\end{array}\right]
\end{gathered}
$$

The vectors $\boldsymbol{\alpha}$ and $\boldsymbol{\rho}$ specify the full transcript $(\alpha_1,\rho_1,\ldots,\alpha_{\mathsf{k}},\rho_{\mathsf{k}})$. The move–response trace $\mathsf{tr}^{\mathrm{sr}}$ is the ordered list of pairs $\bigl((i,\mathbb{x}',\tau',\alpha'_1,\ldots,\alpha'_{i}),\rho'\bigr)$ from Step 1. A *$t$-move* prover performs at most $t$ iterations of Step 1, under the counting convention of [Counted prover queries](../part-03/def-counted-queries.md).

## Depends on

- [State-restoration prover (Chiesa and Yogev 2024, Definition 13.2.1)](../part-03/def-sr-prover.md)
- [Protocol Transcript](../part-01/def-transcript.md)
- [Counted prover queries](../part-03/def-counted-queries.md)

## Lean

Formalized as [`IP.srGame`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/IP.srGame).

## Sources

- [ArkLib blueprint: oracle_reductions/security/state-restoration.tex, line 20](https://github.com/Verified-zkEVM/ArkLib/blob/30b8a9bbe53b192bede1b8e1a2940512073ffa4b/blueprint/src/oracle_reductions/security/state-restoration.tex#L20)
