---
declaration: theorem
origin: cited
lean: Erdos624.erdos_624
statement: formalized
---

# Erdős Problem 624

> *Reference:* [erdosproblems.com/624](https://www.erdosproblems.com/624)

*Quoted from [FormalConjectures/ErdosProblems/624.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/624.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/624](https://www.erdosproblems.com/624).

The file states 1 research or textbook statement: 1 solved.

## `Erdos624.erdos_624`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-07-000016&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-07-000016&version=1).

> Let $X$ be a finite set of size $n$ and $H(n)$ be such that there is a function
> $f:\{A : A\subseteq X\}\to X$ so that for every $Y\subseteq X$ with $\lvert Y\rvert \geq H(n)$
> we have $\left\{ f(A) : A\subseteq Y\right\}=X$.
> Prove that $H(n)-\log_2 n \to \infty$.
>
> This is false (Howe, Huffman, Kohlmeyer, and Kruer, 2026): $H(n) - \log_2 n = O(1)$
> (the linked formal proof establishes $H(2^{8k}) \le 8k + 31$ for all $k \ge 30$).

```lean
theorem erdos_624 :
    ¬ atTop.Tendsto (fun n : ℕ => H n - Real.logb 2 (n : ℝ)) atTop
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/624.lean, line 65](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/624.lean#L65).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/624.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/624.lean)
- [erdosproblems.com/624](https://www.erdosproblems.com/624)
