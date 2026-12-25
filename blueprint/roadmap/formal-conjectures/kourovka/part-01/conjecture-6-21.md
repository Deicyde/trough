---
declaration: theorem
origin: cited
lean: Kourovka.«6.21».kourovka_6_21
statement: formalized
---

# Conjecture 6.21

> by V. D. Mazurov
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 6.21.

*Quoted from [FormalConjectures/Kourovka/6_21.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/6_21.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«6.21».kourovka_6_21`

Open: stated without proof.

> G. Higman proved that, for any prime number $p$, there exists a natural number $\chi(p)$ such that
> the nilpotency class of any finite group $G$ having an automorphism of order $p$ without
> non-trivial fixed points does not exceed $\chi(p)$. At the same time he showed that
> $\chi(p)\geqslant(p^{2}-1)/4$ for any such Higman's function $\chi$. Find the best possible
> Higman's function. Is it the function defined by equalities $\chi(p)=(p^{2}-1)/4$ for $p>2$ and
> $\chi(2)=1$? This is known to be true for $p\leqslant 7$.
>
> By Higman's lower bound, the question is whether the class is at most $(p^2-1)/4$ for every prime
> $p>2$; the case $p=2$ (the group is abelian) is classical. Class at most $c$ means
> `(⊤ : Subgroup G).lowerCentralSeries c = ⊥`.

```lean
theorem kourovka_6_21 :
    ∀ p : ℕ, p.Prime → 2 < p → ∀ (G : Type) (_ : Group G), Finite G → ∀ φ : MulAut G,
      orderOf φ = p → (∀ g : G, φ g = g → g = 1) →
        (⊤ : Subgroup G).lowerCentralSeries ((p ^ 2 - 1) / 4) = ⊥
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/6_21.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/6_21.lean#L44).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/6_21.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/6_21.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
