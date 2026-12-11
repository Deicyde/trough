---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture171.conjecture171, WrittenOnTheWallII.GraphConjecture171.conjecture171.variants.positive_even_distance
statement: formalized
---

# Written on the Wall II - Conjecture 171

> *References:*
> - [E. DeLaViña, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html), entry 171 (August 8, 2005).
> - [takumayellow/math-autoresearch, Lower bounds for the spanning-tree leaf number (p0010)](https://github.com/takumayellow/math-autoresearch/tree/c24c95c4e0f706f5e236ad6b5bd68ca9a851710c/papers/p0010_wowii_ls_lower_bounds).
>
> For a finite nontrivial connected simple graph $G$, let $L_s(G)$ denote the maximum number of
> leaves over all spanning trees of $G$, let $\mathrm{distEven}(v)$ denote the number of vertices at
> even distance from $v$, let $B(G) = \{v \mid \mathrm{ecc}(v) = \mathrm{diam}(G)\}$ denote the
> periphery of $G$, and let $\mathrm{dist}_{\mathrm{avg}}(B(G))$ denote the mean distance over
> distinct pairs of vertices in $B(G)$. Conjecture 171 proposed that
>
> $$L_s(G) \ge \frac{\max_v \mathrm{distEven}(v) - 1}{\mathrm{dist}_{\mathrm{avg}}(B(G))}.$$
>
> The conjecture is **false**, even for trees. Forming a tree $T$ of order $399$ from a root with
> $26$ arms of length $14$ by attaching $1$ leaf at the end of the first arm, $33$ leaves at the end
> of the second arm, and leaving the other $24$ arms unchanged gives diameter $30$, $L_s(T) = 58$,
> $|B(T)| = 34$, and $\mathrm{dist}_{\mathrm{avg}}(B(T)) = 62/17$. Its odd-depth bipartition class
> has size $216$, so $\max_v \mathrm{distEven}(v) = 216$ (and $215$ under the strictly positive
> even-distance convention), whereas $(216 - 1) / (62 / 17) = 3655 / 62 > 58$ and
> $(215 - 1) / (62 / 17) = 1819 / 31 > 58$.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture171.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture171.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 solved.

## `WrittenOnTheWallII.GraphConjecture171.conjecture171`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000009](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000009).

> WOWII [Conjecture 171](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html):
> does every finite nontrivial connected simple graph $G$ satisfy
> $L_s(G) \ge (\max_v \mathrm{distEven}(v) - 1) / \mathrm{dist}_{\mathrm{avg}}(B(G))$,
> where $B(G)$ is the periphery (`maxEccentricityVertices G`) and $\mathrm{distEven}(v)$ includes
> $v$ itself at distance $0$?
>
> This is false: a $399$-vertex tree has $L_s(T) = 58$, $\max_v \mathrm{distEven}(v) = 216$, and
> $\mathrm{dist}_{\mathrm{avg}}(B(T)) = 62 / 17$, giving $(216 - 1) / (62 / 17) = 3655 / 62 > 58$.
> The linked Palomar proof certifies the failure of the equivalent cross-multiplied inequality on this tree.

```lean
theorem conjecture171 :
    ¬ ∀ (V : Type) [Fintype V] [DecidableEq V] [Nontrivial V]
      (G : SimpleGraph V) [DecidableRel G.Adj], G.Connected →
        let maxDistEven := (Finset.univ.image (distEven G)).max' (by simp)
        ((maxDistEven : ℝ) - 1) / distAvgSet G (maxEccentricityVertices G) ≤ Ls G
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture171.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture171.lean#L67).

## `WrittenOnTheWallII.GraphConjecture171.conjecture171.variants.positive_even_distance`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000009](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000009).

> Variant of WOWII Conjecture 171 counting only strictly positive even distances from $v$
> ($0 < \mathrm{dist}_G(v, w)$ and $2 \mid \mathrm{dist}_G(v, w)$). The same $399$-vertex tree
> refutes this reading as well, giving $(215 - 1) / (62 / 17) = 1819 / 31 > 58 = L_s(T)$.

```lean
theorem conjecture171.variants.positive_even_distance :
    ¬ ∀ (V : Type) [Fintype V] [DecidableEq V] [Nontrivial V]
      (G : SimpleGraph V) [DecidableRel G.Adj], G.Connected →
        let maxDistEvenPos := (Finset.univ.image (distEvenPos G)).max' (by simp)
        ((maxDistEvenPos : ℝ) - 1) / distAvgSet G (maxEccentricityVertices G) ≤ Ls G
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture171.lean, line 81](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture171.lean#L81).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture171.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture171.lean)
- [E. DeLaViña, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
