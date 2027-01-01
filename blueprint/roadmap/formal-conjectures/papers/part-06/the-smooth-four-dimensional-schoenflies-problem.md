---
declaration: theorem
origin: cited
lean: SmoothSchoenfliesFour.smooth_schoenflies_four
statement: formalized
---

# The smooth four-dimensional Schoenflies problem

> *References:*
> * [Open Problem Garden](https://openproblemgarden.org/op/smooth_4_dimensional_schoenflies_problem)
> * [Ga24] D. Gabai, *3-spheres in the 4-sphere and pseudo-isotopies of $S^1 \times S^3$*,
>   [arXiv:2212.02004](https://arxiv.org/abs/2212.02004).
> * [Sc84] M. Scharlemann, *The four-dimensional Schoenflies conjecture is true for genus two
>   imbeddings*, Topology **23** (1984), 211–217.

*Quoted from [FormalConjectures/Paper/SmoothSchoenfliesFour.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/SmoothSchoenfliesFour.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 5 test statements, counted here but not shown.

## `SmoothSchoenfliesFour.smooth_schoenflies_four`

Open: stated without proof.

> The smooth four-dimensional Schoenflies problem: every smooth embedding of the $3$-sphere into
> the $4$-sphere is unknotted.
>
> Equivalently, both complementary closures of the embedded sphere are diffeomorphic to the closed
> $4$-ball. The topological form is a theorem of Mazur and Brown. The smooth form remains open.
> The claimed 2026 disproof of the smooth four-dimensional Poincaré conjecture does not settle it.

```lean
theorem smooth_schoenflies_four :
    ∀ f : Sphere 3 → Sphere 4, IsSmoothEmbedding (𝓡 3) (𝓡 4) ∞ f → IsUnknotted f
```

Category `research open`; AMS [57 Manifolds and cell complexes](../../by-subject/part-02/57-manifolds-and-cell-complexes/README.md). Declared in [FormalConjectures/Paper/SmoothSchoenfliesFour.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/SmoothSchoenfliesFour.lean#L72).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/SmoothSchoenfliesFour.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/SmoothSchoenfliesFour.lean)
- [Open Problem Garden](https://openproblemgarden.org/op/smooth_4_dimensional_schoenflies_problem)
