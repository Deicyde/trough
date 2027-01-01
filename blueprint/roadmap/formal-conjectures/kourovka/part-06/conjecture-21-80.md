---
declaration: theorem
origin: cited
lean: Kourovka.«21.80».kourovka_21_80
statement: formalized
---

# Conjecture 21.80

> by Y. Lodha, A. Navas
>
> *References:*
> - [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 21.80.
> - [Ni26] Nilradical, *A finitely generated left-orderable group with two conjugacy classes*,
>   [result page](https://nilradical.ai/results/kourovka-21-80/)
>   and [Lean proof](https://github.com/alunik/kourovka-lean/blob/cddd1590dcb0baae8061bdd512e913a94aab054f/Kourovka/Problem2180/K2180/Theorem.lean) (2026).

*Quoted from [FormalConjectures/Kourovka/21_80.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/21_80.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `Kourovka.«21.80».kourovka_21_80`

Solved: stated here without proof.

> Do there exist finitely generated left-orderable groups with only one nontrivial conjugacy class?
>
> A group is left-orderable if it has a linear order such that $a\leqslant b$ implies $ca\leqslant
> cb$. D. Osin constructed torsion-free finitely generated groups with only one nontrivial conjugacy
> class; see 9.10 in Archive.
>
> The answer is affirmative by [Ni26], with a proof formalized in Lean.

```lean
theorem kourovka_21_80 :
    ∃ (G : Type) (_ : Group G), Group.FG G ∧ Nontrivial G ∧
      (∀ a b : G, a ≠ 1 → b ≠ 1 → IsConj a b) ∧
        ∃ _ : LinearOrder G, ∀ a b c : G, a ≤ b → c * a ≤ c * b
```

Category `research solved`; AMS [06 Order, lattices, ordered algebraic structures](../../by-subject/part-01/06-order-lattices-ordered-algebraic-structures/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/21_80.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/21_80.lean#L46).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/21_80.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/21_80.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
