---
declaration: theorem
origin: cited
lean: HolographicSuperbalance.exists_non_superbalanced_facet_witness
statement: formalized
---

# Superbalance in the six-party holographic entropy cone

> Ju and Czech exhibit non-superbalanced facet inequalities beyond subadditivity for seven
> named regions, and leave the six-region case open. We use the minimum-cut model of the
> static holographic entropy cone.
>
> * X.-X. Ju and B. Czech, [Not All Holographic Entropy Inequalities Are Free of Area Law
>   Ultraviolet Divergences](https://arxiv.org/abs/2611.21726),
>   Sections III–V and Appendix B, equations (4), (8), (10), and (11), and Lemma L2.
> * N. Bao et al., [The holographic entropy cone](https://arxiv.org/abs/1505.07839).

*Quoted from [FormalConjectures/Arxiv/2611.21726/HolographicSuperbalance.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2611.21726/HolographicSuperbalance.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `HolographicSuperbalance.exists_non_superbalanced_facet_witness`

Open: stated without proof.

> Does the six-party static holographic entropy cone have a non-superbalanced facet
> beyond subadditivity? In the equivalent witness formulation, a valid inequality has
> positive pairing with a Bell pair on distinct colors `a` and `b`, yet is saturated by
> a graph with positive mutual information between those colors.

```lean
theorem exists_non_superbalanced_facet_witness :
    ∃ (n : ℕ) (G : BoundaryWeightedGraph (Fin n) (Fin 7))
      (a b : Fin 7) (c : Finset (Fin 7) → ℝ),
      a ≠ b ∧ IsValidInequality c ∧
      0 < entropyPairing c (bellEntropy a b) ∧
      entropyPairing c G.entropy = 0 ∧
      0 < mutualInformation G.entropy a b
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md), [81 Quantum theory](../../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/Arxiv/2611.21726/HolographicSuperbalance.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2611.21726/HolographicSuperbalance.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2611.21726/HolographicSuperbalance.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2611.21726/HolographicSuperbalance.lean)
