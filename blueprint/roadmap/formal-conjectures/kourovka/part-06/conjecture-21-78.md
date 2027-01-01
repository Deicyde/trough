---
declaration: theorem
origin: cited
lean: Kourovka.«21.78».kourovka_21_78
statement: formalized
---

# Conjecture 21.78

> by P. Kropholler
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 21.78.

*Quoted from [FormalConjectures/Kourovka/21_78.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/21_78.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«21.78».kourovka_21_78`

Open: stated without proof.

> Let $p$ be a prime and let $G$ be a pro-$p$ group. Suppose that all of the (continuous
> Galois) cohomology groups $H^n(G, \mathbb{F}_p)$ of $G$ with coefficients in the field
> of $p$ elements are finite. Does it necessarily follow that the cohomology ring
> $H^*(G, \mathbb{F}_p)$ is finitely generated?
>
> The answer is known to be yes if $G$ is abelian-by-($p$-adic analytic) (J. King, 1999).

```lean
theorem kourovka_21_78 :
    ∀ (p : ℕ) [Fact p.Prime] (G : Type) [Group G]
      [TopologicalSpace G] [IsTopologicalGroup G] [CompactSpace G] [T2Space G]
      [TotallyDisconnectedSpace G],
      IsProPGroup p G →
      (∀ n : ℕ, Finite (ContCohomology p G n)) →
      IsFinitelyGeneratedCohomologyRing p G
```

Category `research open`; AMS [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/21_78.lean, line 169](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/21_78.lean#L169).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/21_78.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/21_78.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
