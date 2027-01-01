---
declaration: theorem
origin: cited
lean: Kourovka.«14.53».kourovka_14_53
statement: formalized
---

# Conjecture 14.53

> by L. Lévai, L. Pyber
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 14.53.

*Quoted from [FormalConjectures/Kourovka/14_53.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/14_53.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«14.53».kourovka_14_53`

Open: stated without proof.

> Conjecture: Let $G$ be a profinite group such that the set of solutions of the equation $x^{n}=1$
> has positive Haar measure. Then $G$ has an open subgroup $H$ and an element $t$ such that all
> elements of the coset $tH$ have order dividing $n$.
>
> This is true in the case $n=2$. This is also proved for $n=3$ (A. Abdollahi, M. S. Malekan, Adv.
> Group Theory Appl., 13 (2022), 71–81). Significant progress was obtained in (S. Kionke, N. Otmen, T.
> Toti, M. Vannacci, T. Weigel, Preprint, 2025, https://arxiv.org/abs/2507.19086).

```lean
theorem kourovka_14_53 :
    ∀ (G : Type) (_ : Group G) (_ : TopologicalSpace G) (_ : IsTopologicalGroup G)
      (_ : CompactSpace G) (_ : T2Space G) (_ : TotallyDisconnectedSpace G)
      (_ : MeasurableSpace G) (_ : BorelSpace G) (n : ℕ), 0 < n →
        0 < MeasureTheory.Measure.haar {x : G | x ^ n = 1} →
          ∃ (H : Subgroup G) (t : G), IsOpen (H : Set G) ∧ ∀ h ∈ H, (t * h) ^ n = 1
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/14_53.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/14_53.lean#L42).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/14_53.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/14_53.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
