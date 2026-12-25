---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture190.conjecture190
statement: formalized
---

# Written on the Wall II - Conjecture 190

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 9 December 2026) lists this conjecture as open. It notes related results of
> Mafuta (2-connected hBcfree graphs with $\delta \ge L_s/2$ are Hamiltonian) and Mukwembi (claw-free
> graphs with $\delta > (L_s + 1)/2$ are Hamiltonian).
>
> Proved unconditionally by Xiqiu Yan and Youming Liu (v2 proof and complete 0-`sorry` Lean 4
> formalization across 363 modules using only standard axioms
> `[propext, Classical.choice, Quot.sound]`:
> [10.5281/zenodo.25337507](https://doi.org/10.5281/zenodo.25337507), superseding v1
> [10.5281/zenodo.25140112](https://doi.org/10.5281/zenodo.25140112)).
> The v2 proof retires the flawed v1 non-1-tough shortcut and all external `nauty-geng` searches,
> handles the $s \le 2$ branch directly from $L_s \le 3$ (the $\delta = 1, \sigma = 2$
> double-triangle-plus-pendant graph has $L_s = 5$ and violates $(L_s + 1)/2 \le \sigma$), and
> closes all $s \ge 3$ cases inside Lean 4.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture190.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture190.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture190.conjecture190`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000242&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000242&version=1).

> WOWII [Conjecture 190](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html):
>
> Let $G$ be a simple connected graph on $n > 1$ vertices. If
>
> $$\frac{L_s(G) + 1}{2} \le \sigma(G),$$
>
> then $G$ has a Hamiltonian path. Here $L_s(G)$ is the largest number of leaves of a spanning tree
> of $G$ and $\sigma(G)$ is the second smallest degree.
>
> Proved unconditionally by Xiqiu Yan and Youming Liu (case split on $\sigma(G) \le 2$,
> $\delta(G) \ge \sigma(G)$, and $\delta(G) < \sigma(G)$ for $\sigma(G) \in \{3, \dots, 10\}$ and
> $\sigma(G) \ge 11$).

```lean
theorem conjecture190 [Nontrivial α] (G : SimpleGraph α) [DecidableRel G.Adj] (h : G.Connected)
    (hG : (G.Ls + 1) / 2 ≤ G.secondSmallestDegree) :
    ∃ a b : α, ∃ p : G.Walk a b, p.IsHamiltonian
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture190.lean, line 63](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture190.lean#L63).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture190.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/WrittenOnTheWallII/GraphConjecture190.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
