---
declaration: theorem
origin: cited
lean: Erdos982.erdos_982, Erdos982.erdos_982.variants.concyclic, Erdos982.erdos_982.variants.near_circle
statement: formalized
---

# Erdős Problem 982

> *Reference:* [erdosproblems.com/982](https://www.erdosproblems.com/982)

*Quoted from [FormalConjectures/ErdosProblems/982.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/982.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/982](https://www.erdosproblems.com/982).

The file states 3 research or textbook statements: 1 open and 2 solved.

## `Erdos982.erdos_982`

Open: stated without proof.

> If $n$ distinct points in $\mathbb{R}^2$ form a convex polygon then some vertex has at least
> $\lfloor\frac{n}{2}\rfloor$ different distances to other vertices.

```lean
theorem erdos_982 (n : ℕ) (hn : 3 ≤ n) (p : Fin n → ℝ²) (hp : Function.Injective p)
    (hp' : EuclideanGeometry.IsConvexPolygon p) :
    ∃ (i : Fin n), { d : ℝ | ∃ j : Fin n, j ≠ i ∧ d = dist (p i) (p j) }.ncard ≥ n / 2
```

Category `research open`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/982.lean, line 37](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/982.lean#L37).

## `Erdos982.erdos_982.variants.concyclic`

Solved: stated here; a Lean proof is at [https://github.com/arex1337/formal-conjectures-proofs/blob/3b7d581c75fd00e482deabfb20675cf3ccfaf49f/Erdos982/GeneralCircle.lean](https://github.com/arex1337/formal-conjectures-proofs/blob/3b7d581c75fd00e482deabfb20675cf3ccfaf49f/Erdos982/GeneralCircle.lean).

> For distinct points on a common circle, every vertex has at least
> $\lfloor\frac{n}{2}\rfloor$ different distances to the other vertices.
> This does not require convexity or the assumption $3 \leq n$.

```lean
theorem erdos_982.variants.concyclic {n : ℕ} (p : Fin n → ℝ²) (hp : Function.Injective p)
    (c : ℝ²) (R : ℝ) (hR : ∀ j, dist (p j) c = R) (i : Fin n) :
    { d : ℝ | ∃ j : Fin n, j ≠ i ∧ d = dist (p i) (p j) }.ncard ≥ n / 2
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/982.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/982.lean#L50).

## `Erdos982.erdos_982.variants.near_circle`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000056&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000056&version=1).

> Let $n$ points of the plane lie in the annulus
> $R(1 - \varepsilon) \leq |p - c| \leq R(1 + \varepsilon)$ and be pairwise at distance at
> least $s$. If $8\varepsilon(1 + \varepsilon)R^2 < s^2(1 - \varepsilon)$, then every point has at
> least $\lfloor\frac{n}{2}\rfloor$ different distances to the other points.
>
> This does not require convexity or the assumption $3 \leq n$. The case $\varepsilon = 0$ is the
> concyclic case.

```lean
theorem erdos_982.variants.near_circle {n : ℕ} (p : Fin n → ℝ²) (c : ℝ²) (R ε s : ℝ)
    (hR : 0 < R) (hε0 : 0 ≤ ε) (hε1 : ε < 1) (hs0 : 0 ≤ s)
    (hs : 8 * ε * (1 + ε) * R ^ 2 < s ^ 2 * (1 - ε))
    (hann : ∀ j, R * (1 - ε) ≤ dist (p j) c ∧ dist (p j) c ≤ R * (1 + ε))
    (hsep : ∀ j k, j ≠ k → s ≤ dist (p j) (p k)) (i : Fin n) :
    { d : ℝ | ∃ j : Fin n, j ≠ i ∧ d = dist (p i) (p j) }.ncard ≥ n / 2
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/982.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/982.lean#L67).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/982.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/982.lean)
- [erdosproblems.com/982](https://www.erdosproblems.com/982)
