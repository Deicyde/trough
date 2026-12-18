---
declaration: theorem
origin: cited
lean: OeisA5479.lucas_primes_ending_in_seven
statement: formalized
---

# Prime Lucas numbers

> The Lucas numbers satisfy $L_0=2$, $L_1=1$, and $L_{n+2}=L_{n+1}+L_n$.
> OEIS A005479 lists their prime values. The predicate below records membership in that list.
>
> *References:*
> - [A005479](https://oeis.org/A005479)
> - [A000032](https://oeis.org/A000032)

*Quoted from [FormalConjectures/OEIS/5479.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/5479.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 13 test statements, counted here but not shown.

## `OeisA5479.lucas_primes_ending_in_seven`

Open: stated without proof.

> "Conjectures: $7$, $47$ and $2207$ are the only $a(n) \bmod 10 = 7$."

```lean
theorem lucas_primes_ending_in_seven :
    ∀ p, A p → p % 10 = 7 → p = 7 ∨ p = 47 ∨ p = 2207
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/5479.lean, line 93](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/5479.lean#L93).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/5479.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/5479.lean)
- [A005479](https://oeis.org/A005479)
