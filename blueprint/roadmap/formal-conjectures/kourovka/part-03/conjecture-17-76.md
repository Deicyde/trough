---
declaration: theorem
origin: cited
lean: Kourovka.«17.76».kourovka_17_76
statement: formalized
---

# Conjecture 17.76

> by D. MacHale
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 17.76.
>
> - [Sk26] S. V. Skresanov, *On finite groups with exactly one noncommutator*,
>   Siberian Electron. Math. Rep. 23 (2026), no. 1, 603–607,
>   [arXiv:2509.17587](https://arxiv.org/abs/2509.17587).
> - [HS26] O. Hatem and D. Siniora, *A Group with Exactly One Noncommutator*,
>   Int. J. Group Theory 15 (2026), no. 3, 161–167,
>   [arXiv:2511.00541](https://arxiv.org/abs/2511.00541).

*Quoted from [FormalConjectures/Kourovka/17_76.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/17_76.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `Kourovka.«17.76».kourovka_17_76`

Solved: stated here without proof.

> Is there a finite group $G$ with $|G| > 2$ in which exactly one element is not a commutator?
>
> The answer is yes. Skresanov [Sk26] constructs an infinite series of such groups, whose smallest
> member has order $16609443840$, and Hatem and Siniora [HS26] find two such groups of order
> $368640$.

```lean
theorem kourovka_17_76 :
    ∃ (G : Type) (_ : Group G), Finite G ∧ 2 < Nat.card G ∧ ∃! x : G, x ∉ commutatorSet G
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/17_76.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/17_76.lean#L47).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/17_76.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/17_76.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
