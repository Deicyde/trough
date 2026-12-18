---
declaration: theorem
origin: cited
lean: OeisA354846.prime_after_deleting_reduced_residue
statement: formalized
---

# A prime after deleting one reduced residue

> For a composite integer $k$, sum all the integers from $1$ to $k-1$ that are coprime to $k$,
> except for one chosen term. Count the choices that give a prime sum. OEIS A354846 gives the
> least composite $k$ with exactly $n$ such choices, or $-1$ if there is no such $k$.
>
> *References:*
> - [OEIS A354846](https://oeis.org/A354846)

*Quoted from [FormalConjectures/OEIS/354846.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/354846.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 10 test statements and 3 API statements, counted here but not shown.

## `OeisA354846.prime_after_deleting_reduced_residue`

Open: stated without proof.

> "Conjecture: for every composite $k$ there is at least one such prime."

```lean
theorem prime_after_deleting_reduced_residue :
    ∀ k : ℕ, Nat.Composite k → 0 < primeSumCount k
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/354846.lean, line 118](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/354846.lean#L118).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/354846.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/354846.lean)
- [OEIS A354846](https://oeis.org/A354846)
