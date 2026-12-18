---
declaration: theorem
origin: cited
lean: Erdos468.erdos_468.parts.i, Erdos468.erdos_468.parts.ii, Erdos468.erdos_468.parts.iii
statement: formalized
---

# Erdős Problem 468

> *References:*
> - [erdosproblems.com/468](https://www.erdosproblems.com/468)
> - [ErGr80] P. Erdős and R. L. Graham, *Old and New Problems and Results in Combinatorial
>   Number Theory*, Monogr. Enseign. Math. 28 (1980), p. 93.

*Quoted from [FormalConjectures/ErdosProblems/468.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/468.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/468](https://www.erdosproblems.com/468).

The file states 3 research or textbook statements: 3 open. It also has 5 test statements and 4 API statements, counted here but not shown.

## `Erdos468.erdos_468.parts.i`

Open: stated without proof.

> For any $n$ let $D_n$ be the set of sums of the shape
> $d_1,d_1+d_2,d_1+d_2+d_3,\ldots$ where $1\lt d_1\lt d_2\lt \cdots$ are the divisors of $n$.
> What is the size of $D_n\backslash \cup_{m\lt n}D_m$?

```lean
theorem erdos_468.parts.i : newCount = erdos_468.parts.i.answer
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/468.lean, line 112](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/468.lean#L112).

## `Erdos468.erdos_468.parts.ii`

Open: stated without proof.

> If $f(N)$ is the minimal $n$ such that $N\in D_n$ then is it true that $f(N)=o(N)$?
>
> The witness formulation requires eventual representability and avoids assigning a value to
> $f(N)$ when $N$ has no preimage.

```lean
theorem erdos_468.parts.ii :
    ∀ ε : ℝ, 0 < ε → ∃ N₀ : ℕ, 2 ≤ N₀ ∧
      ∀ N : ℕ, N₀ ≤ N → SmallWitness N ε
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/468.lean, line 120](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/468.lean#L120).

## `Erdos468.erdos_468.parts.iii`

Open: stated without proof.

> Perhaps just for almost all $N$?
>
> This asks whether $f(N)=o(N)$ outside a single exceptional set of natural density zero.

```lean
theorem erdos_468.parts.iii :
    ∃ E : Set ℕ, E.HasDensity 0 ∧
      ∀ ε : ℝ, 0 < ε → ∃ N₀ : ℕ, 2 ≤ N₀ ∧
        ∀ N : ℕ, N₀ ≤ N → N ∉ E → SmallWitness N ε
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/468.lean, line 129](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/468.lean#L129).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/468.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/468.lean)
- [erdosproblems.com/468](https://www.erdosproblems.com/468)
