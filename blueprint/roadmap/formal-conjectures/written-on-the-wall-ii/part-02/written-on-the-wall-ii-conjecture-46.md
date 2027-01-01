---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture46.conjecture46
statement: formalized
---

# Written on the Wall II - Conjecture 46

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 13 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture46.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture46.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture46.conjecture46`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1).

> WOWII [Conjecture 46](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$f(G) \ge \left\lfloor \mathrm{path}(G) - 1 + \tfrac{1}{3} \, (n \bmod \Delta(G)) \right\rfloor,$$
>
> where $f(G)$ is the order of a largest induced forest, $\mathrm{path}(G)$ is the order of a largest
> induced path, and $n \bmod \Delta(G)$ is the remainder of $n$ divided by the maximum degree. The
> statement assumes at least two vertices, so that $\Delta(G) \ge 1$, as definition 32 requires.
>
> The claim is false. Take a clique on $0, \dots, 6$ and the path $0, 7, 8, 9, 10, 11, 12$. Here
> $n = 13$ and $\Delta = 7$, so $n \bmod \Delta = 6$. An induced forest has at most two vertices of
> the clique, and $1, 0, 7, \dots, 12$ is an induced path, so $f = \mathrm{path} = 8$. The right side
> is $\lfloor 8 - 1 + 2 \rfloor = 9$.

```lean
theorem conjecture46 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] [Nontrivial α]
      (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      ⌊(G.path : ℝ) - 1 + ((Fintype.card α % G.maxDegree : ℕ) : ℝ) / 3⌋ ≤
        (G.largestInducedForestSize : ℤ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture46.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture46.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture46.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture46.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
