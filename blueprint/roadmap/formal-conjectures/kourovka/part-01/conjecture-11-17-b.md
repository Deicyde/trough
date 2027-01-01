---
declaration: theorem
origin: cited
lean: Kourovka.«11.17b».kourovka_11_17b
statement: formalized
---

# Conjecture 11.17(b)

> by R. Brandl
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 11.17.

*Quoted from [FormalConjectures/Kourovka/11_17b.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/11_17b.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«11.17b».kourovka_11_17b`

Open: stated without proof.

> Let $G$ be a finite group and let $d=d(G)$ be the least positive integer such that $G$
> satisfies a law $[x,{}_{r}y]=[x,{}_{r+d}y]$ for some nonnegative integer $r=r(G)$.
> b) If $G$ is a nonabelian simple group, does the exponent of $G$ divide $d(G)$?
>
> I have checked part b) for ${\mathbb{A}}_{n}$, $PSL(2,q)$, and a number of sporadic groups.
>
> The hypothesis `∃ x y : G, x * y ≠ y * x` says that $G$ is nonabelian. Part a), on the exponent
> of $G/F(G)$, is not stated.

```lean
theorem kourovka_11_17b :
    ∀ (G : Type) (_ : Group G), Finite G → IsSimpleGroup G → (∃ x y : G, x * y ≠ y * x) →
      Monoid.exponent G ∣ lawPeriod G
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/11_17b.lean, line 63](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/11_17b.lean#L63).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/11_17b.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/11_17b.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
