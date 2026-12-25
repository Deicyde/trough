---
declaration: theorem
origin: cited
lean: Kourovka.«14.74».kourovka_14_74
statement: formalized
---

# Conjecture 14.74

> by L. Pyber
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v51), Problem 14.74.

*Quoted from [FormalConjectures/Kourovka/14_74.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/14_74.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«14.74».kourovka_14_74`

Open: stated without proof.

> Let $k(G)$ denote the number of conjugacy classes of a finite group $G$. Is it true that
> $k(G)\leqslant k(P_{1})\cdots k(P_{s})$, where $P_{1},\ldots,P_{s}$ are Sylow subgroups of $G$
> such that $|G|=|P_{1}|\cdots|P_{s}|$?
>
> The condition $|G|=|P_{1}|\cdots|P_{s}|$ means that there is one Sylow $p$-subgroup $P_p$ for
> each prime $p$ dividing $|G|$. All Sylow $p$-subgroups are conjugate, hence isomorphic, so
> $k(P_p)$ does not depend on the choice of $P_p$.

```lean
theorem kourovka_14_74 :
    ∀ (G : Type) (_ : Group G), Finite G →
      ∀ P : (p : (Nat.card G).primeFactors) → Sylow (p : ℕ) G,
        Nat.card (ConjClasses G) ≤
          ∏ p : (Nat.card G).primeFactors, Nat.card (ConjClasses (P p))
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/14_74.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/14_74.lean#L42).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/14_74.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/14_74.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v51)
