---
declaration: theorem
origin: cited
lean: Kourovka.«20.48».kourovka_20_48
statement: formalized
---

# Conjecture 20.48

> by M. Lewis
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 20.48.

*Quoted from [FormalConjectures/Kourovka/20_48.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/20_48.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«20.48».kourovka_20_48`

Open: stated without proof.

> Suppose that $P$ is a finite $p$-group with a non-trivial partition (which is equivalent to
> having proper Hughes subgroup $H_{p}(P):=\langle g\in P\mid g^{p}\neq 1\rangle\neq P$). If $P$
> admits a fixed-point-free automorphism of prime order, must $P$ be of exponent $p$?
>
> The statement uses the Hughes subgroup. An automorphism is fixed-point-free if it fixes only the
> identity element. Its order may be any prime.
>
> A group $P$ with $H_p(P) \neq P$ is not trivial, so it has exponent $p$ exactly when $g^p = 1$
> for all $g \in P$.

```lean
theorem kourovka_20_48 :
    ∀ (P : Type) (_ : Group P), Finite P → ∀ p : ℕ, p.Prime → IsPGroup p P →
      Subgroup.closure {g : P | g ^ p ≠ 1} ≠ ⊤ →
      (∃ φ : MulAut P, (orderOf φ).Prime ∧ ∀ g : P, φ g = g → g = 1) →
      Monoid.exponent P = p
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/20_48.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/20_48.lean#L44).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/20_48.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/20_48.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
