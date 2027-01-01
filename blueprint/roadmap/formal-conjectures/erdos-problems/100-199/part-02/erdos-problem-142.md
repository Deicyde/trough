---
declaration: theorem
origin: cited
lean: Erdos142.erdos_142, Erdos142.erdos_142.variants.lower, Erdos142.erdos_142.variants.isTheta, Erdos142.erdos_142.variants.three
statement: formalized
---

# Erdős Problem 142

> *References:*
> - [erdosproblems.com/142](https://www.erdosproblems.com/142)
> - [OAI26] OpenAI, *Quasipolynomial Bounds for Arithmetic Progressions* (2026).
>   [Quantitative bound](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Combinatorics/Progressions/Model.lean#L31-L38)
>   and [theorem](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Combinatorics/Progressions/Results/Conclusions.lean#L35-L36).

*Quoted from [FormalConjectures/ErdosProblems/142.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/142.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/142](https://www.erdosproblems.com/142).

The file states 4 research or textbook statements: 3 open and 1 solved.

## `Erdos142.erdos_142`

Open: stated without proof.

> Prove an asymptotic formula for $r_k(N)$, the largest possible size of a subset
> of $\{1, \dots, N\}$ that does not contain any non-trivial $k$-term arithmetic progression.
> That is, find $f_k$ with $r_k(N) / f_k(N) \to 1$ as $N \to \infty$.

```lean
theorem erdos_142 (k : ℕ) : (fun N => (r k N : ℝ)) ~[atTop] erdos_142.answer k
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/142.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/142.lean#L46).

## `Erdos142.erdos_142.variants.lower`

Solved: stated here without proof.

> Show that $r_k(N) = o_k(N / \log N)$, where $r_k(N)$ is the largest possible size of a subset
> of $\{1, \dots, N\}$ that does not contain any non-trivial $k$-term arithmetic progression.
>
> For $k = 2$, we have $r_2(N) = 1$ for $N \ge 1$. For fixed $k \ge 3$, the quantitative
> bound in [OAI26] gives $r_k(N) \le C N \exp(-c(\log\log N)^{1+\eta})$ with
> $C,c,\eta > 0$ depending only on $k$. Putting $t = \log\log N$, the ratio to $N/\log N$
> is at most $C \exp(t-ct^{1+\eta})$, which tends to zero.

```lean
theorem erdos_142.variants.lower (k : ℕ) (hk : 1 < k) :
    (fun N => (r k N : ℝ)) =o[atTop] (fun N : ℕ => N / (N : ℝ).log)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/142.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/142.lean#L59).

## `Erdos142.erdos_142.variants.isTheta`

Open: stated without proof.

> Determine the order of magnitude of $r_k(N)$, the largest possible size of a subset
> of $\{1, \dots, N\}$ that does not contain any non-trivial $k$-term arithmetic progression.
> That is, find $f_k$ with $r_k(N) \asymp_k f_k(N)$.

```lean
theorem erdos_142.variants.isTheta (k : ℕ) :
    (fun N => (r k N : ℝ)) =Θ[atTop] erdos_142.variants.isTheta.answer k
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/142.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/142.lean#L72).

## `Erdos142.erdos_142.variants.three`

Open: stated without proof.

> Prove an asymptotic formula for $r_3(N)$, the largest possible size of a subset
> of $\{1, \dots, N\}$ that does not contain any non-trivial $3$-term arithmetic progression.
> That is, find $f$ with $r_3(N) / f(N) \to 1$ as $N \to \infty$.

```lean
theorem erdos_142.variants.three : (fun N => (r 3 N : ℝ)) ~[atTop] erdos_142.variants.three.answer
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/142.lean, line 87](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/142.lean#L87).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/142.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/142.lean)
- [erdosproblems.com/142](https://www.erdosproblems.com/142)
