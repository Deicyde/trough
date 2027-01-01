---
declaration: theorem
origin: cited
lean: Kourovka.«18.40».kourovka_18_40, Kourovka.«18.40».kourovka_18_40.variants.free_group
statement: formalized
---

# Conjecture 18.40

> by D. Calegari
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 18.40.

*Quoted from [FormalConjectures/Kourovka/18_40.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_40.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 1 open and 1 solved. It also has 2 test statements, counted here but not shown.

## `Kourovka.«18.40».kourovka_18_40`

Open: stated without proof.

> The commutator length $cl(g)$ of $g\in[G,G]$ is the least number of commutators in $G$ whose product
> is $g$, and the stable commutator length is $scl(g):=\lim_{n\to\infty}cl(g^{n})/n$. Conjecture: Let
> $G$ be a hyperbolic group. Then the stable commutator length takes on rational values on $[G,G]$.

```lean
theorem kourovka_18_40 :
    ∀ (G : Type) (_ : Group G), Group.IsHyperbolic G → ∀ g ∈ commutator G,
      ∃ q : ℚ, IsStableCommutatorLength g q
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/18_40.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_40.lean#L50).

## `Kourovka.«18.40».kourovka_18_40.variants.free_group`

Solved: stated here without proof.

> The conjecture is true for free groups (D. Calegari, J. Amer. Math. Soc., 22, no. 4 (2009),
> 941–961).

```lean
theorem kourovka_18_40.variants.free_group :
    ∀ (α : Type) (g : FreeGroup α), g ∈ commutator (FreeGroup α) →
      ∃ q : ℚ, IsStableCommutatorLength g q
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/18_40.lean, line 58](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_40.lean#L58).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/18_40.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_40.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
