---
declaration: theorem
origin: cited
lean: NonInnerAutomorphism.gaschutz_non_inner_p_power_automorphism, NonInnerAutomorphism.gaschutz_hasNonInnerAut_of_card_gt_prime, NonInnerAutomorphism.abdollahi_class_two_non_inner_order_p, NonInnerAutomorphism.berkovich_non_inner_automorphism_order_p
statement: formalized
---

# Finite $p$-Group Non-Inner Automorphisms

> Wolfgang Gaschütz (1966) proved that every non-abelian finite $p$-group $G$ admits a
> $p$-power-order non-inner automorphism; in that 1966 paper Gaschütz deduced that every finite
> $p$-group of cardinality exceeding $p$ possesses an outer automorphism.
>
> Whether every non-abelian finite $p$-group $G$ admits a non-inner automorphism of exact order $p$
> (posed by Yakov Berkovich in 1973 as Problem 4.13 of the Kourovka Notebook) remains an open
> question. Among known special cases, Alireza Abdollahi (2007) proved an affirmative answer whenever
> $G$ has nilpotency class $2$.
>
> *References:*
> - [Wikipedia: Inner automorphism](https://en.wikipedia.org/wiki/Inner_automorphism)
> - W. Gaschütz, *Nichtabelsche $p$-Gruppen besitzen äussere $p$-Automorphismen*, J. Algebra **4**
>   (1966), 1–2.
> - A. Abdollahi, *Finite $p$-groups of class $2$ have noninner automorphisms of order $p$*,
>   J. Algebra **312** (2007), 876–879.
> - V. D. Mazurov and E. I. Khukhro (eds.), *The Kourovka Notebook: Unsolved Problems in Group
>   Theory*, Problem 4.13 (Ya. G. Berkovich, 1973).

*Quoted from [FormalConjectures/Wikipedia/NonInnerAutomorphism.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/NonInnerAutomorphism.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 1 open and 3 solved. It also has 1 test statement and 2 API statements, counted here but not shown.

## `NonInnerAutomorphism.gaschutz_non_inner_p_power_automorphism`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000028](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000028).

> **Gaschütz's Theorem** (1966): Every non-abelian finite $p$-group $G$ admits a non-inner
> automorphism whose order in $\operatorname{Aut}(G)$ is a power of $p$.

```lean
theorem gaschutz_non_inner_p_power_automorphism
    (p : ℕ) (hp : p.Prime) (G : Type*) [Group G] [Finite G]
    (hG : IsPGroup p G) (hnonab : ¬ ∀ a b : G, a * b = b * a) :
    ∃ φ : MulAut G, φ ∉ (MulAut.conj (G := G)).range ∧ ∃ k : ℕ, orderOf φ = p ^ k
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/NonInnerAutomorphism.lean, line 94](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/NonInnerAutomorphism.lean#L94).

## `NonInnerAutomorphism.gaschutz_hasNonInnerAut_of_card_gt_prime`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000028](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000028).

> **Gaschütz's Outer Automorphism Corollary** (1966): Every finite $p$-group $G$ of cardinality
> $|G| > p$ admits a non-inner automorphism. Stated from Gaschütz (1966), combining the non-abelian
> theorem above with elementary automorphisms on abelian $p$-groups of order exceeding $p$.

```lean
theorem gaschutz_hasNonInnerAut_of_card_gt_prime
    (p : ℕ) (hp : p.Prime) (G : Type*) [Group G] [Finite G]
    (hG : IsPGroup p G) (hcard : p < Nat.card G) :
    HasNonInnerAut G
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/NonInnerAutomorphism.lean, line 105](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/NonInnerAutomorphism.lean#L105).

## `NonInnerAutomorphism.abdollahi_class_two_non_inner_order_p`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000060](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000060).

> **Abdollahi's Class-$2$ Theorem** (2007): Every non-abelian finite $p$-group $G$ of nilpotency
> class $2$ ($[G, G] \le Z(G)$) admits a non-inner automorphism of exact order $p$.

```lean
theorem abdollahi_class_two_non_inner_order_p
    (p : ℕ) (hp : p.Prime) (G : Type*) [Group G] [Finite G]
    (hG : IsPGroup p G) (hnonab : ¬ ∀ a b : G, a * b = b * a)
    (hclass2 : commutator G ≤ Subgroup.center G) :
    ∃ φ : MulAut G, φ ∉ (MulAut.conj (G := G)).range ∧ orderOf φ = p
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/NonInnerAutomorphism.lean, line 115](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/NonInnerAutomorphism.lean#L115).

## `NonInnerAutomorphism.berkovich_non_inner_automorphism_order_p`

Open: stated without proof.

> **Non-Inner Automorphism of Order $p$ Question** (Berkovich 1973, Kourovka Problem 4.13): Does
> every non-abelian finite $p$-group $G$ admit a non-inner automorphism of exact order $p$? Note that
> Wikipedia's second sentence omits both "finite" and "non-inner" as shorthand inherited from the
> subsection heading and preceding sentence (inner automorphisms of order $p$ always exist by Cauchy's
> theorem on $G / Z(G)$).

```lean
theorem berkovich_non_inner_automorphism_order_p
    (p : ℕ) (hp : p.Prime) (G : Type*) [Group G] [Finite G]
    (hG : IsPGroup p G) (hnonab : ¬ ∀ a b : G, a * b = b * a) :
    ∃ φ : MulAut G, φ ∉ (MulAut.conj (G := G)).range ∧ orderOf φ = p
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/NonInnerAutomorphism.lean, line 128](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/NonInnerAutomorphism.lean#L128).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/NonInnerAutomorphism.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/NonInnerAutomorphism.lean)
- [Wikipedia: Inner automorphism](https://en.wikipedia.org/wiki/Inner_automorphism)
