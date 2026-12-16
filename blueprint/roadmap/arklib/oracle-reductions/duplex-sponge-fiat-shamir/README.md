# Duplex-Sponge Fiat–Shamir

We formalize the duplex-sponge Fiat–Shamir construction of ([Chiesa and Orrù 2025](https://eprint.iacr.org/2025/536), Construction 4.3) and prove perfect and quantitative completeness under the assumptions stated below. Our citations follow the numbered headings in the March 27, 2026 ePrint revision. Some cross-references in that revision refer to Definition 4.2 and Construction 4.3 as theorems.

w

## Preliminaries

Lazy sampling tables and ordered query-answer logs are defined in [Lazy sampling table](../definitions/part-01/def-lazy-sampling-table.md) and [Oracle computation with trace](../definitions/part-01/def-oracle-run.md), respectively.

The oracle notation below follows ([Chiesa and Yogev 2024](https://snargsbook.org/), Chapter 7).

### Notation

With $[n]$ we denote the range $\left\{1, \dots, n\right\}$.

An alphabet $\Sigma$ is a non-empty finite set, containing an element $0 \in \Sigma$ denoted *default value*. The Kleene closure $\Sigma^{*}$ denotes all finite-length strings over $\Sigma$.

Throughout this section, fix the alphabet $\Sigma$, rate $r$, capacity $c$, salt length $\delta$, salt space and encoding, protocol with its statement and message spaces, and codec $\mathsf{cdc}$. The sponge oracle distribution $\mathcal{D}_{\mathfrak S}$ of [Ideal permutation oracle distribution (Chiesa and Orrù 2025, Definition 4.2)](def-dsfs-oracle-distribution.md) depends on the statement space $\mathcal X$, alphabet, rate and capacity: hash values lie in $\Sigma^{c}$, and the permutation acts on $\Sigma^{r+c}$. Security errors may depend on all these fixed data; we display their query or move budget as the varying argument.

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

- [Duplex sponge in overwrite mode (Chiesa and Orrù 2025, Construction 3.3)](constr-dsfs-duplex-sponge.md)

### Duplex Sponge Formalization Details

- [Sponge state](def-dsfs-duplex-state.md)

## Duplex-Sponge Fiat–Shamir Transformation

### Codec and DSFS Formalization Details

- [Codec (Chiesa and Orrù 2025, adapted from Definition 4.1)](def-dsfs-codec.md)

[Surjective decoders] Lean additionally requires decoder surjectivity so every verifier message has an encoded preimage. The paper also imposes a quantitative decoder bias bound in ([Chiesa and Orrù 2025](https://eprint.iacr.org/2025/536), Definition 4.1); Lean states it separately in [Decoder bias (Chiesa and Orrù 2025, Definition 4.1)](def-dsfs-decoder-bias.md). The preimage-sampling argument in ([Chiesa and Orrù 2025](https://eprint.iacr.org/2025/536), Section 5.8) uses the surjectivity hypothesis in ([Chiesa and Orrù 2025](https://eprint.iacr.org/2025/536), Lemma 3.2).

- [Decoder bias (Chiesa and Orrù 2025, Definition 4.1)](def-dsfs-decoder-bias.md)
- [Nondegenerate rounds](def-dsfs-nondegenerate-rounds.md)
- [Ideal permutation oracle distribution (Chiesa and Orrù 2025, Definition 4.2)](def-dsfs-oracle-distribution.md)
- [Duplex-Sponge Fiat–Shamir (Chiesa and Orrù 2025, adapted from Construction 4.3)](constr-dsfs-transformation.md)

[Optimized prover]

The prover in ([Chiesa and Orrù 2025](https://eprint.iacr.org/2025/536), Construction 4.3) omits the final absorb and squeeze, since no later prover message depends on them. The optimized prover follows this rule for general schedules: it stops after its last prover message and absorbs a message only if a later verifier message precedes another prover message. CO25's prover has no ambient oracle. In ArkLib the prover also runs a handler for each verifier message, and the optimized prover skips the handlers of the verifier messages it omits. With a stateful ambient oracle, this can change the state seen by the verifier: a skipped handler could set a flag required for acceptance. The optimized completeness results therefore require every omitted verifier message handler to preserve the ambient state. The condition is automatic if the final round is a prover message or the ambient state type is `Unit`. Under that condition, the optimized prover's messages and final ambient state have the same distribution as the full walk's, so the optimized argument inherits the perfect and quantitative completeness guarantees of the default full-walk prover.

Perfect completeness

- [Perfect completeness of salted DSFS](thm-dsfs-perfect-completeness.md)

[Byte-facing execution] For the protocol-facing DSFS compiler, the serialization law of [NARG byte serialization](../the-fiat-shamir-transformation/def-narg-serializer.md) preserves honest execution of the argument in [Duplex-Sponge Fiat–Shamir (Chiesa and Orrù 2025, adapted from Construction 4.3)](constr-dsfs-transformation.md).

- [Quantitative completeness of salted DSFS](thm-dsfs-quantitative-completeness.md)
