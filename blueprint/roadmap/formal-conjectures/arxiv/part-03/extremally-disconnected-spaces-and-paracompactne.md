---
declaration: theorem
origin: cited
lean: Arxiv.«2205.11204».question_43
statement: formalized
---

# Extremally disconnected spaces and paracompactness

> *Reference:* [arxiv/2205.11204](https://arxiv.org/abs/2205.11204)
> **Problems on $\beta\mathbb{N}$**
> by *Klaas Pieter Hart, Jan van Mill*
>
> The question number is that of version 5.
>
> * [KuPa79] Kunen, K. and Parsons, L., *Projective covers of ordinal subspaces*.
>   Topology Proc. 3 (1978), no. 2, 407–428 (1979).
> * [vD79] van Douwen, E. K., *A basically disconnected normal space $\Phi$ with
>   $|\beta\Phi - \Phi| = 1$*. Canadian J. Math. 31 (1979), no. 5, 911–914.

*Quoted from [FormalConjectures/Arxiv/2205.11204/ExtremallyDisconnected.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2205.11204/ExtremallyDisconnected.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2205.11204».question_43`

Open: stated without proof.

> Question 43. Is there an extremally disconnected normal locally compact space that is not
> paracompact?
>
> Van Douwen attributes this question to Grant Woods [vD79]. Normal spaces are Hausdorff here. The
> answer is yes if there is a weakly compact cardinal [KuPa79]. The statement has no additional
> set-theoretic hypotheses.

```lean
theorem question_43 :
    ∃ (X : Type) (_ : TopologicalSpace X), T2Space X ∧ ExtremallyDisconnected X ∧
      NormalSpace X ∧ LocallyCompactSpace X ∧ ¬ ParacompactSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Arxiv/2205.11204/ExtremallyDisconnected.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2205.11204/ExtremallyDisconnected.lean#L48).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2205.11204/ExtremallyDisconnected.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2205.11204/ExtremallyDisconnected.lean)
- [arxiv/2205.11204](https://arxiv.org/abs/2205.11204)
