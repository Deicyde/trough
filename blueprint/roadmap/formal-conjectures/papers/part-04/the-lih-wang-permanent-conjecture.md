---
declaration: theorem
origin: cited
lean: LihWang.permanent_convexity
statement: formalized
---

# The Lih–Wang permanent conjecture

> K.-W. Lih and E. T. H. Wang proposed this inequality in *A convexity inequality on the permanent
> of doubly stochastic matrices*, Congressus Numerantium 36 (1982), 189–198.
>
> *References:*
> * [Udayan and Somasundaram, equation (3)](https://doi.org/10.1515/spma-2024-0006)
> * [Open Problems in Numerical Linear Algebra, MI-17](https://github.com/ajt60gaibb/OpenProblemsInNLA/tree/main/matrix-inequalities-and-norms/MI-17)

*Quoted from [FormalConjectures/Paper/LihWang.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/LihWang.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `LihWang.permanent_convexity`

Open: stated without proof.

> Let $A$ be a doubly stochastic matrix of order $n \ge 3$, and let $J$ have every entry
> $1/n$. For $1/2 \le t \le 1$, the permanent of $tJ + (1-t)A$ is at most
> $t \operatorname{per}(J) + (1-t) \operatorname{per}(A)$.

```lean
theorem permanent_convexity (n : ℕ) (hn : 3 ≤ n) (A : Matrix (Fin n) (Fin n) ℝ)
    (hA : A ∈ doublyStochastic ℝ (Fin n)) (t : ℝ) (ht : t ∈ Set.Icc (1 / 2) 1) :
    let J : Matrix (Fin n) (Fin n) ℝ := Matrix.of fun _ _ ↦ (n : ℝ)⁻¹
    (t • J + (1 - t) • A).permanent ≤ t * J.permanent + (1 - t) * A.permanent
```

Category `research open`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Paper/LihWang.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/LihWang.lean#L39).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/LihWang.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/LihWang.lean)
- [Udayan and Somasundaram, equation (3)](https://doi.org/10.1515/spma-2024-0006)
