---
declaration: theorem
origin: cited
lean: Kourovka.«20.49».kourovka_20_49, Kourovka.«20.49».kourovka_20_49.variants.solvable, Kourovka.«20.49».kourovka_20_49.variants.three_generated
statement: formalized
---

# Conjecture 20.49

> by A. Lucchini
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v50), Problem 20.49.
>
> - [DL13] E. Detomi and A. Lucchini, *Probabilistic generation of finite groups with a unique
>   minimal normal subgroup*, J. London Math. Soc. (2), 87, no. 3 (2013), 689–706.

*Quoted from [FormalConjectures/Kourovka/20_49.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/20_49.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 1 open and 2 solved.

## `Kourovka.«20.49».kourovka_20_49`

Open: stated without proof.

> Is it true that any finite group contains a $2$-generated subgroup with the same exponent?

```lean
theorem kourovka_20_49 :
    ∀ (G : Type) (_ : Group G), Finite G →
      ∃ a b : G, Monoid.exponent (Subgroup.closure {a, b}) = Monoid.exponent G
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/20_49.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/20_49.lean#L39).

## `Kourovka.«20.49».kourovka_20_49.variants.solvable`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-14-000017](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-14-000017).

> Any finite soluble group contains a $2$-generated subgroup with the same exponent.
> The notebook records this case as known. It gives no reference for it.

```lean
theorem kourovka_20_49.variants.solvable :
    ∀ (G : Type) (_ : Group G), Finite G → Group.IsSolvable G →
      ∃ a b : G, Monoid.exponent (Subgroup.closure {a, b}) = Monoid.exponent G
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/20_49.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/20_49.lean#L50).

## `Kourovka.«20.49».kourovka_20_49.variants.three_generated`

Solved: stated here without proof.

> Any finite group contains a $3$-generated subgroup with the same exponent [DL13].

```lean
theorem kourovka_20_49.variants.three_generated :
    ∀ (G : Type) (_ : Group G), Finite G →
      ∃ a b c : G, Monoid.exponent (Subgroup.closure {a, b, c}) = Monoid.exponent G
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/20_49.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/20_49.lean#L59).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/20_49.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/20_49.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v50)
