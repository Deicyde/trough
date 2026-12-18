---
declaration: theorem
origin: cited
lean: Kourovka.«21.25».kourovka_21_25
statement: formalized
---

# Conjecture 21.25

> by T. C. Burness
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v51), Problem 21.25.
>
> - [BG22] T. C. Burness and R. M. Guralnick, *On the generation of simple groups by Sylow
>   subgroups*, [arXiv:2204.04311](https://arxiv.org/abs/2204.04311).

*Quoted from [FormalConjectures/Kourovka/21_25.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/21_25.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«21.25».kourovka_21_25`

Open: stated without proof.

> (T. Breuer, R. M. Guralnick). Let $G$ be a finite simple group and let $p_{1},p_{2}$ be any (not
> necessarily distinct) prime divisors of $|G|$. Then can we always find Sylow $p_{i}$-subgroups
> $H_{i}$ such that $G=\langle H_{1},H_{2}\rangle$?
>
> A cyclic group of prime order is a finite simple group. For such a group $p_1 = p_2 = |G|$ and
> $H_1 = H_2 = G$, so the statement holds.
>
> The answer is "yes" for nonabelian $G$ when one of the two primes is $2$. This follows from [BG22]
> combined with work of Breuer and Guralnick, as the abstract of [BG22] says.

```lean
theorem kourovka_21_25 :
    ∀ (G : Type) (_ : Group G), Finite G → IsSimpleGroup G →
      ∀ p₁ p₂ : ℕ, p₁.Prime → p₂.Prime → p₁ ∣ Nat.card G → p₂ ∣ Nat.card G →
        ∃ (H₁ : Sylow p₁ G) (H₂ : Sylow p₂ G), (H₁ : Subgroup G) ⊔ (H₂ : Subgroup G) = ⊤
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/21_25.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/21_25.lean#L47).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/21_25.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/21_25.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v51)
