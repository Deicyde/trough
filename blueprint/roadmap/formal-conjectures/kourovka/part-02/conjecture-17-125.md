---
declaration: theorem
origin: cited
lean: Kourovka.«17.125».kourovka_17_125
statement: formalized
---

# Conjecture 17.125

> by P. Shumyatsky
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v51), Problem 17.125.
>
> - [LMS12] A. Lucchini, M. Morigi and P. Shumyatsky, *Boundedly generated subgroups of finite
>   groups*, Forum Math., 24 (2012), 875–887.

*Quoted from [FormalConjectures/Kourovka/17_125.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/17_125.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«17.125».kourovka_17_125`

Open: stated without proof.

> Does every finite group $G$ contain a pair of conjugate elements $a,b$ such that
> $\pi(G)=\pi(\langle a,b\rangle)$?
>
> Here $\pi(G)$ is the set of prime divisors of $|G|$. The elements $a$ and $b$ may be equal, as
> they must be in an abelian group.
>
> The notebook says that this is true for soluble groups. Every finite group $G$ contains a
> $2$-generator subgroup $H$ such that $\pi(G)=\pi(H)$ [LMS12].

```lean
theorem kourovka_17_125 :
    ∀ (G : Type) (_ : Group G), Finite G →
      ∃ a b : G, IsConj a b ∧
        (Nat.card (Subgroup.closure ({a, b} : Set G))).primeFactors =
          (Nat.card G).primeFactors
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/17_125.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/17_125.lean#L46).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/17_125.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/17_125.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v51)
