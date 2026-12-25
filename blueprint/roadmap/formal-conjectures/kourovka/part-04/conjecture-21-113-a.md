---
declaration: theorem
origin: cited
lean: Kourovka.«21.113a».kourovka_21_113a
statement: formalized
---

# Conjecture 21.113(a)

> by G. Robinson
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 21.113.
>
> - [Ro25] G. R. Robinson, *A generalized character related to the local structure and
>   representation theory of a finite group*,
>   [arXiv:2505.03976](https://arxiv.org/abs/2505.03976) (2025).

*Quoted from [FormalConjectures/Kourovka/21_113a.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/21_113a.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«21.113a».kourovka_21_113a`

Open: stated without proof.

> Let $G$ be a finite group and $p$ be a prime. Let $\Psi_{p,G}$ be the class function of $G$
> which vanishes on all $p$-singular elements of $G$ and whose value at each $p$-regular element
> $x$ of $G$ is the number of $p$-elements of $C_{G}(x)$. (a) Is it true that $\Psi_{p,G}$ is a
> character of $G$?
>
> It is known that $\Psi_{p,G}$ is a character when $G\cong S_{n}$ for any positive integer $n$
> and any prime $p$ (T. Scharf, J. Algebra, 139, no. 2 (1991), 446–457). It is also known for
> $G\cong PSL(2,q)$ and $G\cong SL(2,q)$ for every prime power $q$ and every prime $p$ [Ro25].
>
> A character of $G$ is the character of a finite-dimensional complex representation of $G$.
> Part (b), on projective $RG$-modules, is not stated.

```lean
theorem kourovka_21_113a :
    ∀ (G : Type) (_ : Group G), Finite G → ∀ p : ℕ, p.Prime →
      ∃ V : FDRep ℂ G, V.character = Psi p G
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/21_113a.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/21_113a.lean#L61).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/21_113a.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/21_113a.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
