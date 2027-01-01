---
declaration: theorem
origin: cited
lean: DanzerProblem.danzer_problem
statement: formalized
---

# Danzer's problem

> A set $\mathfrak{D} \subset \mathbb{R}^n$ has the *Danzer property* if it meets every convex body of
> volume $1$, and it has *finite density* if
>
> $$\limsup_{T \to \infty} \frac{\#(\mathfrak{D} \cap B(\mathbf{0}, T))}{T^n} < \infty.$$
>
> **Danzer's problem** (Danzer, 1965) asks whether, in dimension $n \ge 2$, there is a set of finite
> density with the Danzer property. The problem is open in every dimension $n \ge 2$. It is
> conjectured by some authors that no such set exists.
>
> The requirement that the volume be $1$ is immaterial: scaling shows that it may be replaced by any
> fixed positive volume. By John's theorem, the problem is equivalent to the same question with
> "convex body" replaced by "box" (a rectangular parallelepiped in some orthonormal frame).
>
> Conway's dead fly problem, formalised in `FormalConjectures/Other/DeadFly.lean`, is a variant in
> the plane in which finite density is replaced by the stronger condition of uniform discreteness.
>
> *References:*
> - [Wikipedia: Danzer set](https://en.wikipedia.org/wiki/Danzer_set)
> - F. Adiceam,
>   *Around the Danzer problem and the construction of dense forests*,
>   L'Enseign. Math. 68 (2022), 25–60. [arXiv:2010.06756](https://arxiv.org/abs/2010.06756)
> - R. P. Bambah and A. C. Woods, *On a problem of Danzer*, Pacific J. Math. 37 (1971), 295–301.
> - Y. Solomon and B. Weiss, *Dense forests and Danzer sets*, Ann. Sci. Éc. Norm. Supér. 49 (2016),
>   1053–1074.

*Quoted from [FormalConjectures/Wikipedia/DanzerProblem.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/DanzerProblem.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 6 test statements and 4 API statements, counted here but not shown.

## `DanzerProblem.danzer_problem`

Open: stated without proof.

> **Danzer's problem (1965).** In every dimension $n \ge 2$, does there exist a set of finite
> density in $\mathbb{R}^n$ that meets every convex body of volume $1$?
>
> This is stated as the existence claim; whether it holds is unknown.

```lean
theorem danzer_problem (n : ℕ) (hn : 2 ≤ n) :
    ∃ D : Set (Space n), HasFiniteDensity D ∧ HasDanzerProperty D
```

Category `research open`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Wikipedia/DanzerProblem.lean, line 86](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/DanzerProblem.lean#L86).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/DanzerProblem.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/DanzerProblem.lean)
- [Wikipedia: Danzer set](https://en.wikipedia.org/wiki/Danzer_set)
