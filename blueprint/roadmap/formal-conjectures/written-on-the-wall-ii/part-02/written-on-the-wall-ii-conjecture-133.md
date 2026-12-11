---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture133.conjecture133, WrittenOnTheWallII.GraphConjecture133.conjecture133.variants.hasC4, WrittenOnTheWallII.GraphConjecture133.conjecture133.variants.c4Free_sos_bound, WrittenOnTheWallII.GraphConjecture133.conjecture133.variants.radius_le_one, WrittenOnTheWallII.GraphConjecture133.conjecture133.variants.isTree
statement: formalized
---

# Written on the Wall II - Conjecture 133

> *References:*
> - [DeLaVina] [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/)
> - [Ch26] Y. Chen, *Formalized Results on Written on the Wall II, Erdős Problems 561 and 719,
>   Tree Hitting-Time Asymmetry, and OEIS A217785 in Lean 4*,
>   [yingchen066/lhd-extremal-graphs-lean](https://github.com/yingchen066/lhd-extremal-graphs-lean)
>   (2026), registered as
>   [PALOMAR-2026-12-04-000016](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016).

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture133.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture133.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 5 research or textbook statements: 1 open and 4 solved.

## `WrittenOnTheWallII.GraphConjecture133.conjecture133`

Open: stated without proof.

> WOWII [Conjecture 133](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/):
>
> For a simple connected graph $G$,
> $\operatorname{path}(G) \ge \operatorname{rad}(G) +
> (\mathrm{avg}_v\, l(v))^{cC_4(G)}$,
> where $\operatorname{path}(G)$ is the path number of the graph (number of vertices of a largest induced path),
> $\operatorname{rad}(G)$ is the radius (minimum eccentricity, as a natural number),
> $\mathrm{avg}_v\, l(v) = l(G)$ is the average independence number of vertex
> neighbourhoods, and $cC_4(G)$ is the $C_4$-free characteristic function
> (1 if $G$ is $C_4$-free, not necessarily induced, and 0 otherwise).

```lean
theorem conjecture133 (G : SimpleGraph α) [DecidableRel G.Adj] (h : G.Connected) :
    let rad := G.radius.toNat
    let hasC4 := ∃ a b c d : α, a ≠ b ∧ a ≠ c ∧ a ≠ d ∧ b ≠ c ∧ b ≠ d ∧ c ≠ d ∧
      G.Adj a b ∧ G.Adj b c ∧ G.Adj c d ∧ G.Adj d a
    let cC4 : ℕ := if hasC4 then 0 else 1
    (rad : ℝ) + l G ^ cC4 ≤ (path G : ℝ)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture133.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture133.lean#L53).

## `WrittenOnTheWallII.GraphConjecture133.conjecture133.variants.hasC4`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1).

> The $C_4$-containing ($cC_4(G) = 0$) branch of WOWII Conjecture 133 holds unconditionally for
> every nontrivial finite connected graph $G$ via shortest-walk induced paths [Ch26].

```lean
theorem conjecture133.variants.hasC4 (G : SimpleGraph α) [DecidableRel G.Adj]
    (h : G.Connected)
    (hC4 : ∃ a b c d : α, a ≠ b ∧ a ≠ c ∧ a ≠ d ∧ b ≠ c ∧ b ≠ d ∧ c ≠ d ∧
      G.Adj a b ∧ G.Adj b c ∧ G.Adj c d ∧ G.Adj d a) :
    let rad := G.radius.toNat
    let hasC4 := ∃ a b c d : α, a ≠ b ∧ a ≠ c ∧ a ≠ d ∧ b ≠ c ∧ b ≠ d ∧ c ≠ d ∧
      G.Adj a b ∧ G.Adj b c ∧ G.Adj c d ∧ G.Adj d a
    let cC4 : ℕ := if hasC4 then 0 else 1
    (rad : ℝ) + l G ^ cC4 ≤ (path G : ℝ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture133.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture133.lean#L67).

## `WrittenOnTheWallII.GraphConjecture133.conjecture133.variants.c4Free_sos_bound`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1).

> In the $C_4$-free ($cC_4(G) = 1$) branch of WOWII Conjecture 133, the conjectured lower-bound
> term $l(G)$ satisfies the sharp global upper bound
> $n \, l(G)(l(G) - 1) \le n(n - 1) - 2|E(G)|$ (attained on $K_2$, $K_3$, $C_5$, and the Petersen
> graph) [Ch26].

```lean
theorem conjecture133.variants.c4Free_sos_bound {β : Type*} [Fintype β] [DecidableEq β]
    (G : SimpleGraph β) [DecidableRel G.Adj]
    (h_noC4 : ¬ ∃ a b c d : β, a ≠ b ∧ a ≠ c ∧ a ≠ d ∧ b ≠ c ∧ b ≠ d ∧ c ≠ d ∧
      G.Adj a b ∧ G.Adj b c ∧ G.Adj c d ∧ G.Adj d a) :
    let n : ℝ := Fintype.card β
    n * l G * (l G - 1) ≤ n * (n - 1) - 2 * (G.edgeFinset.card : ℝ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture133.lean, line 86](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture133.lean#L86).

## `WrittenOnTheWallII.GraphConjecture133.conjecture133.variants.radius_le_one`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1).

> WOWII Conjecture 133 holds unconditionally for all nontrivial finite connected graphs of radius at
> most $1$ [Ch26].

```lean
theorem conjecture133.variants.radius_le_one (G : SimpleGraph α) [DecidableRel G.Adj]
    (h : G.Connected) (hrad : G.radius.toNat ≤ 1) :
    let rad := G.radius.toNat
    let hasC4 := ∃ a b c d : α, a ≠ b ∧ a ≠ c ∧ a ≠ d ∧ b ≠ c ∧ b ≠ d ∧ c ≠ d ∧
      G.Adj a b ∧ G.Adj b c ∧ G.Adj c d ∧ G.Adj d a
    let cC4 : ℕ := if hasC4 then 0 else 1
    (rad : ℝ) + l G ^ cC4 ≤ (path G : ℝ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture133.lean, line 100](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture133.lean#L100).

## `WrittenOnTheWallII.GraphConjecture133.conjecture133.variants.isTree`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1).

> WOWII Conjecture 133 holds unconditionally for all nontrivial finite trees [Ch26].

```lean
theorem conjecture133.variants.isTree (G : SimpleGraph α) [DecidableRel G.Adj]
    (hT : G.IsTree) :
    let rad := G.radius.toNat
    let hasC4 := ∃ a b c d : α, a ≠ b ∧ a ≠ c ∧ a ≠ d ∧ b ≠ c ∧ b ≠ d ∧ c ≠ d ∧
      G.Adj a b ∧ G.Adj b c ∧ G.Adj c d ∧ G.Adj d a
    let cC4 : ℕ := if hasC4 then 0 else 1
    (rad : ℝ) + l G ^ cC4 ≤ (path G : ℝ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture133.lean, line 114](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture133.lean#L114).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture133.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture133.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/)
