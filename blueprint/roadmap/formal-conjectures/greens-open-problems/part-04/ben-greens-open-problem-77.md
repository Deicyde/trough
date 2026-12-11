---
declaration: theorem
origin: cited
lean: Green77.green_77
statement: formalized
---

# Ben Green's Open Problem 77

> *References:*
> - [Ben Green's Open Problem 77](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.77)
> - [OAI26] OpenAI, *A power improvement in the Heilbronn triangle lower bound*. OpenAI Math Release
>   preprint (2026).
>   https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-power-improvement-in-the-Heilbronn-triangle-lower-bound-September-25-2026/main.pdf

*Quoted from [FormalConjectures/GreensOpenProblems/77.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/GreensOpenProblems/77.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `Green77.green_77`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-07-000019&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-07-000019&version=1).

> Given $n$ points in the unit disc, must there be a triangle of area at most $n^{-2+o(1)}$
> determined by them?
>
> No. OpenAI [OAI26] gives a Lean proof that there are $\eta > 0$ and an unbounded sequence of
> sizes $n$ for which some $n$ points in the unit square determine only triangles of area at least
> $n^{-2+\eta}$. A translate of the unit square lies in the unit disc, so
> $\alpha(n) \ge n^{-2+\eta}$ for these $n$. [OAI26, Theorem 1.1] states the bound for all large
> $n$ (`Erdos507.erdos_507.variants.lower_power`).

```lean
theorem green_77 :
    ¬ ∃ (o : ℕ → ℝ), Tendsto o atTop (𝓝 0) ∧
      α ≪ fun n ↦ n ^ (-2 + o n)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/GreensOpenProblems/77.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/GreensOpenProblems/77.lean#L49).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/GreensOpenProblems/77.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/GreensOpenProblems/77.lean)
- [Ben Green's Open Problem 77](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.77)
