---
declaration: theorem
origin: cited
lean: Arxiv.«2205.11204».question_40
statement: formalized
---

# Homogeneous compact spaces that map onto $\mathbb{N}^*$

> *Reference:* [arxiv/2205.11204](https://arxiv.org/abs/2205.11204)
> **Problems on $\beta\mathbb{N}$**
> by *Klaas Pieter Hart, Jan van Mill*
>
> The question number is that of version 5.
>
> * [vD78] van Douwen, E. K., *Nonhomogeneity of products of preimages and $\pi$-weight*.
>   Proc. Amer. Math. Soc. 69 (1978), no. 1, 183–192.

*Quoted from [FormalConjectures/Arxiv/2205.11204/HomogeneousPreimages.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2205.11204/HomogeneousPreimages.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Arxiv.«2205.11204».question_40`

Open: stated without proof.

> Question 40. Let $X$ be a compact space that can be mapped onto $\mathbb{N}^*$. Is $X$
> non-homogeneous?
>
> Here $\mathbb{N}^*$ is the space of free ultrafilters on $\mathbb{N}$, and compact spaces are
> Hausdorff. The answer is yes if the weight of $X$ is at most $\mathfrak{c}$ [vD78]. A positive
> answer in general gives a negative answer to `Homogeneous.homogeneousSpace_exists_surjective`.

```lean
theorem question_40 :
    ∀ (X : Type) (_ : TopologicalSpace X), T2Space X → CompactSpace X →
      (∃ f : X → {p : Ultrafilter ℕ // (p : Filter ℕ) ≤ cofinite}, Continuous f ∧ f.Surjective) →
        ¬ HomogeneousSpace X
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Arxiv/2205.11204/HomogeneousPreimages.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2205.11204/HomogeneousPreimages.lean#L59).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2205.11204/HomogeneousPreimages.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2205.11204/HomogeneousPreimages.lean)
- [arxiv/2205.11204](https://arxiv.org/abs/2205.11204)
