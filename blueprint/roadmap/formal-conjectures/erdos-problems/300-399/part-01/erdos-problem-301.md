---
declaration: theorem
origin: cited
lean: Erdos301.erdos_301.parts.i.liminf, Erdos301.erdos_301.parts.i.limsup, Erdos301.erdos_301.parts.ii, Erdos301.erdos_301.variants.lower_half, Erdos301.erdos_301.variants.upper_twenty_five_twenty_eighths
statement: formalized
---

# Erdős Problem 301

> *References:*
> - [erdosproblems.com/301](https://www.erdosproblems.com/301)
> - [ErGr80] Erdős, P. and Graham, R., *Old and new problems and results in combinatorial number
>   theory*. Monographies de L'Enseignement Mathematique (1980), 39.

*Quoted from [FormalConjectures/ErdosProblems/301.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/301.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/301](https://www.erdosproblems.com/301).

The file states 5 research or textbook statements: 3 open and 2 solved. It also has 1 test statement, counted here but not shown.

## `Erdos301.erdos_301.parts.i.liminf`

Open: stated without proof.

> Let $f(N)$ be the size of the largest $A \subseteq \{1, \ldots, N\}$ such that there are no
> solutions to
>
> $$\frac{1}{a} = \frac{1}{b_1} + \cdots + \frac{1}{b_k}$$
>
> with distinct $a, b_1, \ldots, b_k \in A$. What is $\liminf_{N \to \infty} f(N) / N$?

```lean
theorem erdos_301.parts.i.liminf (f : ℕ → ℕ) (hf : ∀ N, IsMaxNoUnitFractionSumCard N (f N)) :
    liminf (fun N : ℕ => (f N : ℝ) / N) atTop = erdos_301.parts.i.liminf.answer
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/301.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/301.lean#L61).

## `Erdos301.erdos_301.parts.i.limsup`

Open: stated without proof.

> Let $f(N)$ be the size of the largest $A \subseteq \{1, \ldots, N\}$ such that there are no
> solutions to
>
> $$\frac{1}{a} = \frac{1}{b_1} + \cdots + \frac{1}{b_k}$$
>
> with distinct $a, b_1, \ldots, b_k \in A$. What is $\limsup_{N \to \infty} f(N) / N$?

```lean
theorem erdos_301.parts.i.limsup (f : ℕ → ℕ) (hf : ∀ N, IsMaxNoUnitFractionSumCard N (f N)) :
    limsup (fun N : ℕ => (f N : ℝ) / N) atTop = erdos_301.parts.i.limsup.answer
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/301.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/301.lean#L74).

## `Erdos301.erdos_301.parts.ii`

Open: stated without proof.

> In particular, is $f(N) = (\tfrac{1}{2} + o(1))N$?

```lean
theorem erdos_301.parts.ii (f : ℕ → ℕ) (hf : ∀ N, IsMaxNoUnitFractionSumCard N (f N)) :
    Tendsto (fun N : ℕ => (f N : ℝ) / N) atTop (𝓝 ((1 : ℝ) / 2))
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/301.lean, line 82](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/301.lean#L82).

## `Erdos301.erdos_301.variants.lower_half`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000120](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000120).

> Taking $A = \{1, \ldots, N\} \cap (N/2, N]$ gives the lower bound
>
> $$f(N) \geq (1/2 + o(1))N.$$

```lean
theorem erdos_301.variants.lower_half (f : ℕ → ℕ) (hf : ∀ N, IsMaxNoUnitFractionSumCard N (f N))
    (ε : ℝ) (hε : 0 < ε) :
    ∀ᶠ N : ℕ in atTop, ((1 : ℝ) / 2 - ε) * N ≤ f N
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/301.lean, line 93](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/301.lean#L93).

## `Erdos301.erdos_301.variants.upper_twenty_five_twenty_eighths`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000120](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000120).

> Wouter van Doorn proved the upper bound
>
> $$f(N) \leq (25/28 + o(1))N.$$

```lean
theorem erdos_301.variants.upper_twenty_five_twenty_eighths (f : ℕ → ℕ)
    (hf : ∀ N, IsMaxNoUnitFractionSumCard N (f N)) (ε : ℝ) (hε : 0 < ε) :
    ∀ᶠ N : ℕ in atTop, (f N : ℝ) ≤ ((25 : ℝ) / 28 + ε) * N
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/301.lean, line 105](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/301.lean#L105).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/301.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/301.lean)
- [erdosproblems.com/301](https://www.erdosproblems.com/301)
