---
declaration: theorem
origin: cited
lean: CanonicalFS.soundness_of_srSoundness
statement: formalized
proof: formalized
---

# Basic Fiat–Shamir soundness (Chiesa and Orrù 2025, Theorem 3.18) (Chiesa and Yogev 2024, Theorem 14.3.1)

For each $\lambda$, suppose that the IP family has state-restoration soundness error $\varepsilon_{\mathrm{IP}}^{\mathrm{sr}}(\lambda;s,n,t)$ for all salt sizes, instance-size bounds, and move budgets. Then the basic-FS argument has adaptive soundness error satisfying, for every $\lambda,n,t$,

$$
\varepsilon_{\mathrm{NARG}}(\lambda,n,t)
\le\varepsilon_{\mathrm{IP}}^{\mathrm{sr}}(\lambda;s(\lambda,n),n,t).
$$

## Depends on

- [Basic Fiat–Shamir (Chiesa and Orrù 2025, Construction 3.17) (Chiesa and Yogev 2024, Construction 14.1.1)](constr-basic-fiat-shamir.md)
- [State-restoration soundness (Chiesa and Orrù 2025, Definition 3.13) (Chiesa and Yogev 2024, Definition 13.2.2)](../definitions/part-04/def-ip-state-restoration-soundness.md)
- [Adaptive NARG soundness (Chiesa and Orrù 2025, Definition 3.5) (Chiesa and Yogev 2024, Definition 7.1.4)](../definitions/part-03/def-narg-adaptive-soundness.md)

## Proof

Fix $\lambda,n,t$ and a $t$-query malicious argument prover $\tilde{\mathcal{P}}$. Construct an SR prover by running $\tilde{\mathcal{P}}$, forwarding each round-oracle query as the identical SR move, and returning $(\mathbb{x},\tau,\boldsymbol{\alpha})$ when $\tilde{\mathcal{P}}$ returns $(\mathbb{x},(\tau,\boldsymbol{\alpha}))$. Each public query gives exactly one move, so the SR prover makes at most $t$ moves.

Couple the two executions by using the same round functions and prover randomness. Their answers and prover outputs agree. The SR game and argument verifier then reconstruct the same full transcript and apply the same IP verifier. Thus the event

$$
|\mathbb{x}|\le n
\quad\land\quad\mathbb{x}\notin L(\mathcal{R})
\quad\land\quad b=1
$$

has the same probability in both experiments. A missing output is nonaccepting in both. The final transcript-reconstruction queries do not count toward the adversary's budget in either experiment. Applying the SR soundness bound gives the claimed inequality.

## Lean

Formalized as [`CanonicalFS.soundness_of_srSoundness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/CanonicalFS.soundness_of_srSoundness).

## Sources

- [ArkLib blueprint: oracle_reductions/fiat_shamir_basic.tex, line 112](https://github.com/Verified-zkEVM/ArkLib/blob/30b8a9bbe53b192bede1b8e1a2940512073ffa4b/blueprint/src/oracle_reductions/fiat_shamir_basic.tex#L112)
