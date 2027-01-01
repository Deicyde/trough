---
declaration: theorem
origin: cited
lean: SeymourSelfMinorConjecture.seymour_self_minor_conjecture, SeymourSelfMinorConjecture.seymour_self_minor_conjecture.variants.thomas
statement: formalized
---

# Seymour's self-minor conjecture

> Seymour conjectured that every infinite graph is a proper minor of itself. Oporowski [Op90]
> constructed a counterexample of size continuum. The conjecture remains open for countable graphs.
> Pitz [Pi26] proved that the countable case is equivalent to Thomas's conjecture [Th89] that the
> countable graphs are well-quasi-ordered by the minor relation. Georgakopoulos [Ge25] proved that
> every infinite graph without a ray is a proper minor of itself.
>
> *References:*
> * [Open Problem Garden](https://www.openproblemgarden.org/op/seymours_self_minor_conjecture)
> * [Op90] Oporowski, B. (1990). "A counterexample to Seymour's self-minor conjecture."
>   *J. Graph Theory* 14, pp. 521--524.
>   [doi:10.1002/jgt.3190140502](https://doi.org/10.1002/jgt.3190140502)
> * [Th89] Thomas, R. (1989). "Well-quasi-ordering infinite graphs with forbidden finite planar
>   minor." *Trans. Amer. Math. Soc.* 312, pp. 279--313.
> * [Ge25] Georgakopoulos, A. (2025). "On better-quasi-ordering under graph minors."
>   [arXiv:2510.19285](https://arxiv.org/abs/2510.19285)
> * [Pi26] Pitz, M. (2026). "On well-quasi-ordering, self-minors and the number of minor types of
>   countable graphs." [arXiv:2612.37394](https://arxiv.org/abs/2612.37394)

*Quoted from [FormalConjectures/Other/SeymourSelfMinorConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/SeymourSelfMinorConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 3 test statements and 1 API statement, counted here but not shown.

## `SeymourSelfMinorConjecture.seymour_self_minor_conjecture`

Open: stated without proof.

> **Seymour's self-minor conjecture**, countable case. Every countably infinite graph is a proper
> minor of itself.
>
> The original conjecture had no restriction on the cardinality. It fails for some uncountable
> graphs [Op90].

```lean
theorem seymour_self_minor_conjecture (V : Type) [Countable V] [Infinite V] (G : SimpleGraph V) :
    IsProperSelfMinor G
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/SeymourSelfMinorConjecture.lean, line 76](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/SeymourSelfMinorConjecture.lean#L76).

## `SeymourSelfMinorConjecture.seymour_self_minor_conjecture.variants.thomas`

Open: stated without proof.

> **Thomas's conjecture** [Th89]. The countable graphs are well-quasi-ordered by the minor relation:
> in every sequence $G_0, G_1, \dots$ of countable graphs, some $G_i$ is a minor of some $G_j$ with
> $i < j$. This is equivalent to `seymour_self_minor_conjecture` [Pi26].

```lean
theorem seymour_self_minor_conjecture.variants.thomas (V : ℕ → Type) [∀ i, Countable (V i)]
    (G : ∀ i, SimpleGraph (V i)) : ∃ i j, i < j ∧ IsMinor (G i) (G j)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/SeymourSelfMinorConjecture.lean, line 86](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/SeymourSelfMinorConjecture.lean#L86).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Other/SeymourSelfMinorConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/SeymourSelfMinorConjecture.lean)
- [Open Problem Garden](https://www.openproblemgarden.org/op/seymours_self_minor_conjecture)
