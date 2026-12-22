# Duplex-Sponge Fiat–Shamir

We formalize the duplex-sponge Fiat–Shamir construction of ([Chiesa and Orrù 2025](https://eprint.iacr.org/2025/536), Construction 4.3) and prove perfect and quantitative completeness under the assumptions stated below. For the interaction-layer compiler we also prove soundness and knowledge soundness, adapting ([Chiesa and Orrù 2025](https://eprint.iacr.org/2025/536), Theorems 6.1 and 6.2), and adaptive zero knowledge, adapting ([Chiesa and Orrù 2025](https://eprint.iacr.org/2025/536), Theorem 7.1). Our citations follow the numbered headings in the March 27, 2026 ePrint revision. Some cross-references in that revision refer to Definition 4.2 and Construction 4.3 as theorems.

w

## Preliminaries

Lazy sampling tables and ordered query-answer logs are defined in [Lazy sampling table](../definitions/part-01/def-lazy-sampling-table.md) and [Oracle computation with trace](../definitions/part-01/def-oracle-run.md), respectively.

The oracle notation below follows ([Chiesa and Yogev 2024](https://snargsbook.org/), Chapter 7).

### Notation

With $[n]$ we denote the range $\left\{1, \dots, n\right\}$.

An alphabet $\Sigma$ is a non-empty finite set, containing an element $0 \in \Sigma$ denoted *default value*. The Kleene closure $\Sigma^{*}$ denotes all finite-length strings over $\Sigma$.

Throughout this section, fix the alphabet $\Sigma$, rate $r$, capacity $c$, salt length $\delta$, salt space and encoding, protocol with its statement and message spaces, and codec $\mathsf{cdc}$. The sponge oracle distribution $\mathcal{D}_{\mathfrak S}$ of [Ideal permutation oracle distribution (Chiesa and Orrù 2025, Definition 4.2)](part-01/def-dsfs-oracle-distribution.md) depends on the statement space $\mathcal X$, alphabet, rate and capacity: hash values lie in $\Sigma^{c}$, and the permutation acts on $\Sigma^{r+c}$. Security errors may depend on all these fixed data; we display their query or move budget as the varying argument.

### Basics

Write $f^{-1}(y)$ for the fiber of $f$ over $y$, and $\operatorname{Im}(f)$ for its image. For a relation $\mathcal{R}$, write $L(\mathcal{R})=\{\mathbb{x}:\exists\mathbb{w},\ (\mathbb{x},\mathbb{w})\in\mathcal{R}\}$; $|\mathbb{x}|$ is the chosen instance-size measure. A sampled family $\boldsymbol{f}=(f_i)_i$ has independent components $f_i\leftarrow\mathsf{U}(X_i\to Y_i)$.

We denote $\mathcal{A}^{f}$ the fact that algorithm $\mathcal{A}$ has query access to the function $f$, and $\mathcal{A}^{\boldsymbol{f}}$ the fact that $\mathcal{A}$ has query access to the functions $\boldsymbol{f} = (f_{i})_{i \in \{1,\ldots,\mathsf{k}\}}$. We say that $\mathcal{A}$ is $t$-query if it makes at most $t$ calls in total to the specified public oracles ([Counted prover queries](../definitions/part-03/def-counted-queries.md)), and is $(t_{i})_{i \in \{1,\ldots,\mathsf{k}\}}$-query if, for every $i \in \{1,\ldots,\mathsf{k}\}$, it makes at most $t_{i}$ queries to the $i$-th oracle. We write $a \stackrel{\mathsf{tr}}{\gets} \mathcal{A}^{f}$ to denote the fact that the query-answer trace of $\mathcal{A}$ with respect to the oracle $f$ is $\mathsf{tr}$; we also write $a \stackrel{\mathsf{tr}}{\gets} \mathcal{A}^{\boldsymbol{f}}$ for the case of multiple oracles, in which case $\mathsf{tr}$ additionally includes for each query-answer pair the information about which oracle it is for.

The independently sampled hash and round functions may be implemented by ***lazy sampling*** ([Lazy sampling table](../definitions/part-01/def-lazy-sampling-table.md)), starting from an empty lookup table. Query-answer traces separately record every call, including repeats. The ideal permutation and its inverse instead share a consistent partial bijection. A fresh forward query samples an unused output uniformly; a fresh inverse query samples an unused input uniformly. Repeated queries return the recorded answer.

The paper treats a public-coin IP whose algorithms use private randomness and have no external oracle access. Its transformed argument uses the specified sponge or round oracles, and its query budgets count calls to those public oracles.

### Duplex sponge in overwrite mode

The duplex interface follows ([Bertoni et al. 2012](https://keccak.team/files/SpongeDuplex.pdf)). The overwrite-mode construction of ([Chiesa and Orrù 2025](https://eprint.iacr.org/2025/536), Construction 3.3) uses two oracles:

- a random function $h\colon \mathcal X \to \Sigma^{c}$, and
- a random permutation $p\colon \Sigma^{r+c} \to \Sigma^{r+c}$ (that we sometimes view as a function $p\colon \Sigma^{r} \times \Sigma^{c} \to \Sigma^{r} \times \Sigma^{c}$).

Here $\Sigma$ is a finite (non-empty) alphabet, $c$ is the **capacity**, $r$ is the **rate**, and $r+c$ is the **permutation length**.

The **sponge state**

$$
\mathsf{st}=(s,i_A,i_S)\in\mathsf{DState}
$$

contains the permutation state $s=(s_{\mathrm R},s_{\mathrm C})\in\Sigma^{r}\times\Sigma^{c}$ and two indices $i_A,i_S\in[0,r]$. The indices track absorption and squeezing within the rate segment. On input $\mathbb{x}\in\mathcal X$, initialization sets the rate segment to zero and the capacity segment to $h(\mathbb{x})$. Absorption overwrites rate symbols; squeezing reads rate symbols. Both advance through rate blocks using $p$, as specified below.

## [Duplex sponge in overwrite mode… to Translated prover](part-01/README.md)

- [Duplex sponge in overwrite mode (Chiesa and Orrù 2025, Construction 3.3)](part-01/constr-dsfs-duplex-sponge.md)
- [Sponge state](part-01/def-dsfs-duplex-state.md)
- [Codec (Chiesa and Orrù 2025, adapted from Definition 4.1)](part-01/def-dsfs-codec.md)
- [Decoder bias (Chiesa and Orrù 2025, Definition 4.1)](part-01/def-dsfs-decoder-bias.md)
- [Nondegenerate rounds](part-01/def-dsfs-nondegenerate-rounds.md)
- [Ideal permutation oracle distribution (Chiesa and Orrù 2025, Definition 4.2)](part-01/def-dsfs-oracle-distribution.md)
- [Duplex-Sponge Fiat–Shamir (Chiesa and Orrù 2025, adapted from Construction 4.3)](part-01/constr-dsfs-transformation.md)
- [Perfect completeness of salted DSFS](part-01/thm-dsfs-perfect-completeness.md)
- [Quantitative completeness of salted DSFS](part-01/thm-dsfs-quantitative-completeness.md)
- [Interaction-layer DSFS compiler (Chiesa and Orrù 2025, adapted from Construction 4.3)](part-01/def-dsfs-interaction-compiler.md)
- [Interaction-layer DSFS completeness at fixed salt and sponge oracles](part-01/thm-dsfs-interaction-completeness-fixed.md)
- [Interaction-layer DSFS perfect completeness with a random sponge](part-01/thm-dsfs-interaction-perfect-completeness-random.md)
- [Static codec and rate alignment](part-01/def-dsfs-interaction-static-codec.md)
- [Salted verifier](part-01/def-dsfs-interaction-salted-verifier.md)
- [Soundness budgets](part-01/def-dsfs-interaction-soundness-budget.md)
- [Ideal sponge to sampled histories](part-01/lem-dsfs-interaction-word-game.md)
- [Capacity collisions](part-01/lem-dsfs-interaction-collision.md)
- [Direct verifier](part-01/lem-dsfs-interaction-direct-verifier.md)
- [Decoder-bias hop](part-01/lem-dsfs-interaction-bias-hop.md)
- [Translated prover](part-01/lem-dsfs-interaction-translated-prover.md)

## [Logged DSFS hybrids (Chiesa and… to Adaptive zero knowledge with a…](part-02/README.md)

- [Logged DSFS hybrids (Chiesa and Orrù 2025, Section 5, Figure 4)](part-02/lem-dsfs-interaction-logged-hybrids.md)
- [DSFS soundness (Chiesa and Orrù 2025, adapted from Theorem 6.1)](part-02/thm-dsfs-interaction-soundness.md)
- [DSFS extractor](part-02/def-dsfs-interaction-extractor.md)
- [Extraction hybrids](part-02/lem-dsfs-interaction-direct-extraction.md)
- [Decoder-bias hop and translated prover for extraction](part-02/lem-dsfs-interaction-extraction-fiat-shamir.md)
- [DSFS knowledge soundness (Chiesa and Orrù 2025, adapted from Theorem 6.2)](part-02/thm-dsfs-interaction-knowledge-soundness.md)
- [Nondegenerate rounds](part-02/def-dsfs-interaction-nondegenerate.md)
- [Decoder bias along a path](part-02/def-dsfs-interaction-decoder-bias.md)
- [Zero-knowledge simulator (Chiesa and Orrù 2025, adapted from Construction 7.5)](part-02/def-dsfs-interaction-zk-simulator.md)
- [Adaptive zero knowledge of the compiled reduction](part-02/def-dsfs-interaction-zk.md)
- [Honest permutation budget](part-02/def-dsfs-interaction-honest-budget.md)
- [Real to programmed (Chiesa and Orrù 2025, adapted from Claims 7.6–7.8)](part-02/lem-dsfs-interaction-first-hybrid.md)
- [Programmed to simulated (Chiesa and Orrù 2025, adapted from Claims 7.9–7.11)](part-02/lem-dsfs-interaction-second-hybrid.md)
- [Adaptive zero knowledge (Chiesa and Orrù 2025, adapted from Theorem 7.1)](part-02/thm-dsfs-interaction-zero-knowledge.md)
- [Adaptive zero knowledge with a full-salt or first-message bound](part-02/thm-dsfs-interaction-zk-entropy.md)
