---
declaration: theorem
origin: cited
lean: Arxiv.«2309.09788».van_dam_haemers_conjecture
statement: formalized
---

# The van Dam–Haemers conjecture

> *Reference:* [Koval and Kwan, Conjecture 1.2](https://arxiv.org/html/2309.09788v2#S1).
>
> A finite simple graph is determined by its adjacency spectrum if every finite simple graph
> with the same adjacency spectrum is isomorphic to it. The spectrum counts eigenvalues
> with multiplicity.
>
> As $n \to \infty$, the proportion of unlabelled simple graphs on $n$ vertices that are
> determined by their adjacency spectrum tends to $1$. Each isomorphism class is counted once.
>
> Each spectrum realized by a spectrum-determined graph corresponds to exactly one isomorphism
> class. The denominator uses the asymptotic count $2^{\binom{n}{2}}/n!$ of unlabelled graphs.

*Quoted from [FormalConjectures/Arxiv/2309.09788/VanDamHaemersConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2309.09788/VanDamHaemersConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2309.09788».van_dam_haemers_conjecture`

Open: stated without proof.

> The proportion of unlabelled graphs determined by their adjacency spectrum tends to one
> as the number of vertices tends to infinity.

```lean
theorem van_dam_haemers_conjecture :
    Filter.Tendsto (fun n : ℕ =>
      ((determinedSpectra n).ncard : ℝ) / ((2 : ℝ) ^ (Nat.choose n 2) / (Nat.factorial n : ℝ)))
      Filter.atTop (nhds (1 : ℝ))
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2309.09788/VanDamHaemersConjecture.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2309.09788/VanDamHaemersConjecture.lean#L59).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2309.09788/VanDamHaemersConjecture.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2309.09788/VanDamHaemersConjecture.lean)
- [Koval and Kwan, Conjecture 1.2](https://arxiv.org/html/2309.09788v2#S1)
