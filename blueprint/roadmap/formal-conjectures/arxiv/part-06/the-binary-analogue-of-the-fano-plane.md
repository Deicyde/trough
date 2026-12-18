---
declaration: theorem
origin: cited
lean: Arxiv.«2611.30333».binary_fano_plane
statement: formalized
---

# The binary analogue of the Fano plane

> Can one choose three-dimensional subspaces of $\mathbb F_2^7$ so that each two-dimensional
> subspace lies in exactly one of them? This is the existence question for a binary
> $2$-$(7,3,1)_2$ subspace design.
>
> *Reference:* S. Kurz, *Alpha-points of a putative binary q-analog of the Fano plane*,
> [Section 1](https://arxiv.org/abs/2611.30333).

*Quoted from [FormalConjectures/Arxiv/2611.30333/BinaryFanoPlane.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2611.30333/BinaryFanoPlane.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 3 test statements and 1 API statement, counted here but not shown.

## `Arxiv.«2611.30333».binary_fano_plane`

Open: stated without proof.

> Does the binary analogue of the Fano plane, an $S_2(2,3,7)$, exist?

```lean
theorem binary_fano_plane : ∃ D, IsBinarySteinerSystem 7 D
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [51 Geometry](../../by-subject/part-02/51-geometry/README.md). Declared in [FormalConjectures/Arxiv/2611.30333/BinaryFanoPlane.lean, line 77](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2611.30333/BinaryFanoPlane.lean#L77).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2611.30333/BinaryFanoPlane.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2611.30333/BinaryFanoPlane.lean)
- [Section 1](https://arxiv.org/abs/2611.30333)
