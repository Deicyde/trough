---
declaration: theorem
origin: cited
lean: Kourovka.«10.60».kourovka_10_60, Kourovka.«10.60».kourovka_10_60.variants.p_group
statement: formalized
---

# Conjecture 10.60

> by A. I. Sozutov
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 10.60.

*Quoted from [FormalConjectures/Kourovka/10_60.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/10_60.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Kourovka.«10.60».kourovka_10_60`

Open: stated without proof.

> Does every periodic group ($p$-group) $A$ of regular automorphisms of an abelian group have
> non-trivial centre?
>
> Editors' comment (2001): The answer is affirmative if $A$ contains an element of order 2 or 3
> (A. Kh. Zhurtov, Siberian Math. J., 41, no. 2 (2000), 268–275).
>
> The group $A$ acts faithfully on the abelian group $V$, and the automorphisms are regular: no
> non-identity element of $A$ fixes a non-zero element of $V$. The trivial group has trivial
> centre, so $A$ is assumed non-trivial.

```lean
theorem kourovka_10_60 :
    ∀ (A : Type) (_ : Group A) (V : Type) (_ : AddCommGroup V) (_ : DistribMulAction A V),
      FaithfulSMul A V → IsMulTorsion A → Nontrivial A →
        (∀ (a : A) (v : V), a • v = v → a = 1 ∨ v = 0) → Subgroup.center A ≠ ⊥
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/10_60.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/10_60.lean#L43).

## `Kourovka.«10.60».kourovka_10_60.variants.p_group`

Open: stated without proof.

> The same question for a $p$-group $A$ of regular automorphisms of an abelian group.

```lean
theorem kourovka_10_60.variants.p_group :
    ∀ (p : ℕ), p.Prime → ∀ (A : Type) (_ : Group A) (V : Type) (_ : AddCommGroup V)
      (_ : DistribMulAction A V), FaithfulSMul A V → IsPGroup p A → Nontrivial A →
        (∀ (a : A) (v : V), a • v = v → a = 1 ∨ v = 0) → Subgroup.center A ≠ ⊥
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/10_60.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/10_60.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/10_60.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/10_60.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
