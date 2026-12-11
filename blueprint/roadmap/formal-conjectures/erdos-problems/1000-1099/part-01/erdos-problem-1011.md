---
declaration: theorem
origin: cited
lean: Erdos1011.erdos_1011, Erdos1011.erdos_1011.variants.two, Erdos1011.erdos_1011.variants.five_upper, Erdos1011.erdos_1011.variants.five_small, Erdos1011.erdos_1011.variants.five_ge_47
statement: formalized
---

# Erdős Problem 1011

> *References:*
> - [erdosproblems.com/1011](https://www.erdosproblems.com/1011)
> - [Er71] Erdős, P., *Some unsolved problems in graph theory and combinatorial analysis*.
>   Combinatorial Mathematics and its Applications (Proc. Conf., Oxford, 1969) (1971), 97–109.
> - [Go20] Goedgebeur, J.,
>   [On minimal triangle-free 6-chromatic graphs](https://arxiv.org/abs/1707.07581).
>   Journal of Graph Theory 93 (2020), 34–48.
>   [Graph catalogue](https://houseofgraphs.org/TrianglefreeKChrom).
> - K. Kitamura, [the five-colour threshold from order 80](https://github.com/KitaKen1/erdos-1011-lean/blob/c1a089df40579aa3cb1dc3f22c588834691d7176/lean-r5/R5Kernel/Final.lean#L6).

*Quoted from [FormalConjectures/ErdosProblems/1011.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1011.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1011](https://www.erdosproblems.com/1011).

The file states 5 research or textbook statements: 1 open, 3 solved and 1 textbook result. It also has 2 test statements, counted here but not shown.

## `Erdos1011.erdos_1011`

Open: stated without proof.

> Let $f_r(n)$ be minimal such that every graph on $n$ vertices with $\geq f_r(n)$ edges and
> chromatic number $\geq r$ contains a triangle. Determine $f_r(n)$.

```lean
theorem erdos_1011 (r n : ℕ) : IsLeast (thresholds r n) (erdos_1011.answer r n)
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/1011.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1011.lean#L53).

## `Erdos1011.erdos_1011.variants.two`

Textbook result, proved here.

> Turán's theorem gives $f_2(n)=\lfloor n^2/4\rfloor+1$ for $n\geq 2$.

```lean
theorem erdos_1011.variants.two {n : ℕ} (hn : 2 ≤ n) :
    IsLeast (thresholds 2 n) (n ^ 2 / 4 + 1)
```

Category `textbook`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/1011.lean, line 75](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1011.lean#L75).

## `Erdos1011.erdos_1011.variants.five_upper`

Solved: stated here without proof.

> Goedgebeur [Go20] enumerated the triangle-free $5$-chromatic graphs through order $24$ and
> showed that a triangle-free $6$-chromatic graph needs at least $32$ vertices.
> The maximum edge counts at orders $22,23,24$ are $72,80,88$, respectively.

```lean
theorem erdos_1011.variants.five_upper :
    73 ∈ thresholds 5 22 ∧ 81 ∈ thresholds 5 23 ∧ 89 ∈ thresholds 5 24
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/1011.lean, line 173](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1011.lean#L173).

## `Erdos1011.erdos_1011.variants.five_small`

Proved here.

> The thresholds $f_5(22),f_5(23),f_5(24)$ are $73,81,89$, respectively.

```lean
theorem erdos_1011.variants.five_small :
    IsLeast (thresholds 5 22) 73 ∧ IsLeast (thresholds 5 23) 81 ∧
      IsLeast (thresholds 5 24) 89
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/1011.lean, line 179](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1011.lean#L179).

## `Erdos1011.erdos_1011.variants.five_ge_47`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000008](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000008).

> For every $n \ge 47$, the least number of edges forcing a triangle in an $n$-vertex graph
> of chromatic number at least five is $\lfloor (n-6)^2/4 \rfloor + 6$.
> This extends Kitamura's five-colour theorem to orders $47$ through $79$.

```lean
theorem erdos_1011.variants.five_ge_47 {n : ℕ} (hn : 47 ≤ n) :
    IsLeast (thresholds 5 n) ((n - 6) ^ 2 / 4 + 6)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/1011.lean, line 192](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1011.lean#L192).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1011.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1011.lean)
- [erdosproblems.com/1011](https://www.erdosproblems.com/1011)
