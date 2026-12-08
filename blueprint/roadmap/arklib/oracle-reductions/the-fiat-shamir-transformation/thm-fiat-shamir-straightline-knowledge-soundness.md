---
declaration: theorem
origin: cited
lean: CanonicalFS.knowledgeSoundness_of_srKnowledgeSoundnessWithExtractor
statement: formalized
proof: formalized
---

# Straightline basic Fiat–Shamir knowledge soundness adapted from (Chiesa and Orrù 2025, Theorem 3.19) (Chiesa and Yogev 2024, Theorem 14.4.1, straightline case)

For each $\lambda$, suppose that the IP family has straightline state-restoration knowledge-soundness error $\kappa_{\mathrm{IP}}^{\mathrm{sr}}(\lambda;s,n,t)$, witnessed by one SR extractor family for all salt sizes, instance-size bounds, and move budgets. Then the basic-FS argument has adaptive straightline knowledge-soundness error satisfying, for every $\lambda,n,t$,

$$
\kappa_{\mathrm{NARG}}(\lambda,n,t)
\le\kappa_{\mathrm{IP}}^{\mathrm{sr}}(\lambda;s(\lambda,n),n,t).
$$

The bound holds for the extractor family constructed from the supplied SR extractor as in [Basic Fiat–Shamir extractor from a state-restoration extractor](def-basic-fs-straightline-extractor.md). This family is fixed before the query budget and adversary. Here straightline refers to the log-based interface of [Adaptive NARG knowledge soundness (Chiesa and Yogev 2024, Definition 7.1.5), adapted from (Chiesa and Orrù 2025, Definition 3.6)](../definitions/part-03/def-adaptive-narg-knowledge-soundness.md). The extractor can use private randomness and receives both public query logs. The paper's deterministic extractor receives the prover's log as its only query log. The Lean statement gives a bound on error.

## Depends on

- [Basic Fiat–Shamir (Chiesa and Orrù 2025, Construction 3.17) (Chiesa and Yogev 2024, Construction 14.1.1)](constr-basic-fiat-shamir.md)
- [Adaptive NARG knowledge soundness (Chiesa and Yogev 2024, Definition 7.1.5), adapted from (Chiesa and Orrù 2025, Definition 3.6)](../definitions/part-03/def-adaptive-narg-knowledge-soundness.md)
- [State-restoration knowledge soundness (Chiesa and Yogev 2024, Definition 13.2.3), adapted from (Chiesa and Orrù 2025, Definition 3.14)](../definitions/part-04/def-sr-knowledge-soundness.md)
- [Basic Fiat–Shamir extractor from a state-restoration extractor](def-basic-fs-straightline-extractor.md)

## Proof depends on

- [Basic Fiat–Shamir soundness (Chiesa and Orrù 2025, Theorem 3.18) (Chiesa and Yogev 2024, Theorem 14.3.1)](thm-basic-fs-soundness.md)

## Proof

Take the supplied SR extractor family and use [Basic Fiat–Shamir extractor from a state-restoration extractor](def-basic-fs-straightline-extractor.md) at salt size $s(\lambda,n)$. This defines one NARG extractor family for all public parameters and query budgets.

Fix the parameters and a malicious argument prover, and construct the SR prover as in the soundness proof. Under the same coupling, $\mathsf{tr}_P$ is exactly its SR move–response trace, while $\mathsf{tr}_V$ recovers the verifier messages used by the SR game. Hence the SR extractor receives the same instance, salt, transcript, and move trace in both experiments. Coupling its randomness as well makes its returned witness (including $\bot$) and the verifier decision agree. Therefore the event

$$
|\mathbb{x}|\le n
\quad\land\quad b=1
\quad\land\quad\bigl(\mathbb{w}=\bot\ \lor\ (\mathbb{x},\mathbb{w})\notin\mathcal{R}\bigr)
$$

has the same probability in the two experiments. The SR prover makes at most $t$ moves, so the assumed SR knowledge-soundness bound applies.

## Lean

Formalized as [`CanonicalFS.knowledgeSoundness_of_srKnowledgeSoundnessWithExtractor`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/CanonicalFS.knowledgeSoundness_of_srKnowledgeSoundnessWithExtractor).

## Sources

- [ArkLib blueprint: oracle_reductions/fiat_shamir_basic.tex, line 160](https://github.com/Verified-zkEVM/ArkLib/blob/30b8a9bbe53b192bede1b8e1a2940512073ffa4b/blueprint/src/oracle_reductions/fiat_shamir_basic.tex#L160)
