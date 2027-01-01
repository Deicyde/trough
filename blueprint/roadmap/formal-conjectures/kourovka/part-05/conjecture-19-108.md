---
declaration: theorem
origin: cited
lean: Kourovka.«19.108».kourovka_19_108
statement: formalized
---

# Conjecture 19.108

> by T. Wilde
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 19.108.

*Quoted from [FormalConjectures/Kourovka/19_108.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/19_108.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«19.108».kourovka_19_108`

Open: stated without proof.

> Let $P$ be a finite $p$-group, where $p$ is an odd prime. Let $\chi$ be a complex irreducible
> character of $P$. If $\chi(x)\neq 0$ for some $x\in P$, is it true that the order of $x$ must divide
> $|P|/\chi(1)^{2}$?
>
> An irreducible character is the character of a simple `FDRep ℂ P`; its degree $\chi(1)$ is the
> dimension. Since $\chi(1)^2$ divides $|P|$, the natural-number division is exact.

```lean
theorem kourovka_19_108 :
    ∀ (p : ℕ), p.Prime → p ≠ 2 → ∀ (P : Type) (_ : Group P) (_ : Finite P), IsPGroup p P →
      ∀ V : FDRep ℂ P, CategoryTheory.Simple V → ∀ x : P, V.character x ≠ 0 →
        orderOf x ∣ Nat.card P / Module.finrank ℂ V ^ 2
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/19_108.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/19_108.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/19_108.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/19_108.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
