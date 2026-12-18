---
declaration: theorem
origin: cited
lean: Kourovka.«20.115».kourovka_20_115
statement: formalized
---

# Conjecture 20.115

> by T. Wilde
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 20.115.
>
> - [Wi06] T. Wilde, *Orders of elements and zeros and heights of characters in a finite group*,
>   [arXiv:math/0604337](https://arxiv.org/abs/math/0604337).
> - [MNT26] G. Malle, G. Navarro and Pham Huu Tiep, *Zeros of characters and orders of elements in
>   finite groups*, [arXiv:2605.04513](https://arxiv.org/abs/2605.04513).

*Quoted from [FormalConjectures/Kourovka/20_115.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/20_115.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«20.115».kourovka_20_115`

Open: stated without proof.

> Let $\chi$ be a complex irreducible character of a finite group $G$. If $\chi(x)\neq 0$ for some
> $x\in G$, must the order $o(x)$ of $x$ divide $|G|/\chi(1)$?
>
> The character $\chi$ is the character of a simple finite-dimensional complex representation $V$
> of $G$, and $\chi(1)$ is the dimension of $V$. The degree $\chi(1)$ divides $|G|$, so $o(x)$
> divides $|G|/\chi(1)$ exactly when $o(x)\chi(1)$ divides $|G|$.
>
> The notebook adds: this is known to be true if $G$ is solvable, and it is known that
> $(o(x)\chi(1))^{4}$ divides $|G|^{5}$ for arbitrary $G$.
>
> This is the conjecture of [Wi06]. It is reduced to a statement on nearly simple groups in [MNT26].

```lean
theorem kourovka_20_115 :
    ∀ (G : Type) (_ : Group G) (_ : Finite G) (V : FDRep ℂ G), Simple V →
      ∀ x : G, V.character x ≠ 0 → orderOf x * Module.finrank ℂ V ∣ Nat.card G
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/20_115.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/20_115.lean#L53).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/20_115.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/20_115.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
