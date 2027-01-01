---
declaration: theorem
origin: cited
lean: Kourovka.«13.44».kourovka_13_44
statement: formalized
---

# Conjecture 13.44

> by I. V. Protasov
>
> *References:*
> - [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 13.44.
> - [Ni26] Nilradical, *Four colours need five translates*,
>   [result page](https://nilradical.ai/results/kourovka-13-44/)
>   and [Lean proof](https://github.com/alunik/kourovka-lean/blob/7aadd605c7b65bc4c4adf8860caf630a09271a82/Kourovka/Problem1344/Protasov/Notebook.lean) (2026).

*Quoted from [FormalConjectures/Kourovka/13_44.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/13_44.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `Kourovka.«13.44».kourovka_13_44`

Solved: stated here without proof.

> For any partition of an arbitrary group $G$ into finitely many subsets
> $G=A_{1}\cup\cdots\cup A_{n}$, there exists a subset of the partition $A_{i}$ and a finite subset
> $F\subseteq G$, such that $G=A_{i}^{-1}A_{i}F$ (I. V. Protasov, Siberian Math. J., 34, no. 5 (1993),
> 938–952). Can the subset $F$ always be chosen so that $|F|\leqslant n$? This is true for amenable
> groups.
>
> The partition is given by a surjective colouring $c : G \to \{0,\dots,n-1\}$, so all $n$ parts are
> non-empty, and $A_i=c^{-1}(i)$.
>
> The answer is negative by [Ni26]: the free group of countably infinite rank has a partition into
> $n=4$ non-empty parts such that $A_{i}^{-1}A_{i}F\neq G$ for every part $A_i$ and every $F$ with
> $|F|\leqslant 4$. The proof is formalized in Lean.

```lean
theorem kourovka_13_44 :
    ¬ ∀ (G : Type) (_ : Group G) (n : ℕ) (c : G → Fin n), Function.Surjective c →
      ∃ (i : Fin n) (F : Finset G), F.card ≤ n ∧
        ∀ g : G, ∃ a b f : G, c a = i ∧ c b = i ∧ f ∈ F ∧ g = a⁻¹ * b * f
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/13_44.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/13_44.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/13_44.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/13_44.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
