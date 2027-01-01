---
declaration: theorem
origin: cited
lean: Mathoverflow368734.mathoverflow_368734
statement: formalized
---

# Mathoverflow 368734: Nonlinear integer polynomials inducing permutations of order $p$ modulo $p$

> For a nonconstant linear polynomial, the translation $x\mapsto x+1$ induces a permutation of
> order $p$ on $\mathbb{Z}/p\mathbb{Z}$ for every prime $p$. This file asks whether some integer
> polynomial of degree at least $2$ induces a permutation of order $p$ for infinitely many
> primes $p$.
>
> *References:*
> - [mathoverflow/368734](https://mathoverflow.net/questions/368734).
> - Asked by *user158636*.

*Quoted from [FormalConjectures/Mathoverflow/368734.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/368734.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow368734.mathoverflow_368734`

Open: stated without proof.

> Is there an integer polynomial $Q$ of degree at least $2$ such that, for infinitely many
> primes $p$, the reduction of $Q$ modulo $p$ is a permutation of $\mathbb{Z}/p\mathbb{Z}$ whose
> order in the symmetric group is $p$?

```lean
theorem mathoverflow_368734 :
    ∃ Q : Polynomial ℤ, 2 ≤ Q.natDegree ∧
      {p : ℕ | p.Prime ∧ ∃ σ : Equiv.Perm (ZMod p),
        (∀ x : ZMod p, σ x = (Q.map (Int.castRingHom (ZMod p))).eval x) ∧
        orderOf σ = p}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/368734.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/368734.lean#L42).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/368734.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/368734.lean)
- [mathoverflow/368734](https://mathoverflow.net/questions/368734)
