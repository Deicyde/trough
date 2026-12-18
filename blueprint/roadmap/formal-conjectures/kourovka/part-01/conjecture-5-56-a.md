---
declaration: theorem
origin: cited
lean: Kourovka.«5.56a».kourovka_5_56a
statement: formalized
---

# Conjecture 5.56(a)

> by J. Wiegold
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 5.56(a).

*Quoted from [FormalConjectures/Kourovka/5_56a.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/5_56a.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«5.56a».kourovka_5_56a`

Open: stated without proof.

> Let $p$ be a prime greater than 3. Is it true that every finite group of exponent $p$ can be
> embedded in the commutator subgroup of a finite group of exponent $p$?
>
> An embedding of $G$ in the commutator subgroup of $K$ is an injective homomorphism from $G$ to
> $K$ whose image lies in the commutator subgroup of $K$.

```lean
theorem kourovka_5_56a :
    ∀ p : ℕ, p.Prime → 3 < p →
      ∀ (G : Type) (_ : Group G), Finite G → Monoid.exponent G = p →
        ∃ (K : Type) (_ : Group K) (f : G →* K), Finite K ∧ Monoid.exponent K = p ∧
          Function.Injective f ∧ ∀ g : G, f g ∈ commutator K
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/5_56a.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/5_56a.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/5_56a.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/5_56a.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
