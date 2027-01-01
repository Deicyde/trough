---
declaration: theorem
origin: cited
lean: Kourovka.«20.12».kourovka_20_12
statement: formalized
---

# Conjecture 20.12

> by G. M. Bergman
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 20.12.

*Quoted from [FormalConjectures/Kourovka/20_12.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/20_12.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«20.12».kourovka_20_12`

Open: stated without proof.

> Let us say that a group $G$ has the unique $n$-fold product property (u.-$n$-p.) if for every
> $n$-tuple of finite nonempty subsets $A_{1},\dots,A_{n}\subseteq G$ there exists $g\in G$ which
> can be written in one and only one way as $g=a_{1}\cdots a_{n}$ with $a_{i}\in A_{i}$. It is
> easy to see that u.-$n$-p. implies u.-$m$-p. for $n\geqslant m$ (since some of the $A_{i}$ can
> be $\{1\}$). Are the conditions u.-$n$-p. ($n\geqslant 2$) all equivalent to u.-2-p., the usual
> unique product condition?

```lean
theorem kourovka_20_12 :
    ∀ (G : Type) (_ : Group G) (n : ℕ), 2 ≤ n → (HasUniqueNProd n G ↔ HasUniqueNProd 2 G)
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/20_12.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/20_12.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/20_12.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/20_12.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
