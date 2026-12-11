---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture189.conjecture189, WrittenOnTheWallII.GraphConjecture189.conjecture189.variants.ore_traceable, WrittenOnTheWallII.GraphConjecture189.conjecture189.variants.ediam_le_two, WrittenOnTheWallII.GraphConjecture189.conjecture189.variants.isBipartite, WrittenOnTheWallII.GraphConjecture189.conjecture189.variants.isTree, WrittenOnTheWallII.GraphConjecture189.conjecture189.variants.dirac_ore_obstruction
statement: formalized
---

# Written on the Wall II - Conjecture 189

> **Verbatim statement (WOWII #189, status O):**
> > If G is a simple connected graph with n > 1 such that maximum { dist_even(v) : dist_even(v) is the number of vertices at even distance from v } ≤ 1 + σ(G), then G has a Hamiltonian path.
>
> **Source:** http://cms.uhd.edu/faculty/delavinae/research/wowII/all.html#conj189
>
> *References:*
> - [DeLaVina] [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/)
>   (current PDF:
>   [Conjecture 189](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=110)).
> - [Or61] Ø. Ore, *Arc coverings of graphs*, Ann. Mat. Pura Appl. (4) 55 (1961), 315–321.
> - [Ch26] Y. Chen, *Formalized Results on Written on the Wall II, Erdős Problems 561 and 719,
>   Tree Hitting-Time Asymmetry, and OEIS A217785 in Lean 4*,
>   [yingchen066/lhd-extremal-graphs-lean](https://github.com/yingchen066/lhd-extremal-graphs-lean)
>   (2026), registered as
>   [PALOMAR-2026-12-04-000016](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016).

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture189.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture189.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 6 research or textbook statements: 1 open, 4 solved and 1 textbook result.

## `WrittenOnTheWallII.GraphConjecture189.conjecture189`

Open: stated without proof.

> WOWII [Conjecture 189](http://cms.uhd.edu/faculty/delavinae/research/wowII/all.html#conj189)
> (status O):
>
> For a simple connected graph `G`, if `max_v distEven(v) ≤ 1 + σ(G)`,
> then `G` has a Hamiltonian path.
>
> Here `distEven(v)` is the number of vertices at even distance from `v`, and
> `σ(G)` is the **second-smallest degree** of `G`'s degree sequence (per
> WOWII defEntry 65).

```lean
theorem conjecture189 (G : SimpleGraph α) [DecidableRel G.Adj] (h : G.Connected)
    (hσ : (Finset.univ.image (distEven G)).max' (by simp) ≤ 1 + secondSmallestDegree G) :
    ∃ a b : α, ∃ p : G.Walk a b, p.IsHamiltonian
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture189.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture189.lean#L61).

## `WrittenOnTheWallII.GraphConjecture189.conjecture189.variants.ore_traceable`

Textbook result, stated without proof. A Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1).

> Ore's traceability theorem [Or61]: every nonempty finite simple graph satisfying
> $\deg(u) + \deg(v) \ge |V| - 1$ for all distinct non-adjacent vertices $u \ne v$ admits a
> Hamiltonian path; WOWII Conjecture 189 reduces directly to this condition when
> $\operatorname{ediam}(G) \le 2$ (`conjecture189.variants.ediam_le_two`) [Ch26].

```lean
theorem conjecture189.variants.ore_traceable {β : Type*} [Fintype β] [DecidableEq β] [Nonempty β]
    (G : SimpleGraph β) [DecidableRel G.Adj]
    (hore : ∀ u v : β, u ≠ v → ¬ G.Adj u v → Fintype.card β - 1 ≤ G.degree u + G.degree v) :
    ∃ a b : β, ∃ p : G.Walk a b, p.IsHamiltonian
```

Category `textbook`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture189.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture189.lean#L74).

## `WrittenOnTheWallII.GraphConjecture189.conjecture189.variants.ediam_le_two`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1).

> The conjecture holds for all nontrivial finite connected graphs of extended diameter at most $2$
> [Ch26].

```lean
theorem conjecture189.variants.ediam_le_two (G : SimpleGraph α) [DecidableRel G.Adj]
    (h : G.Connected) (hdiam : G.ediam ≤ 2)
    (hσ : (Finset.univ.image (distEven G)).max' (by simp) ≤ 1 + secondSmallestDegree G) :
    ∃ a b : α, ∃ p : G.Walk a b, p.IsHamiltonian
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture189.lean, line 86](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture189.lean#L86).

## `WrittenOnTheWallII.GraphConjecture189.conjecture189.variants.isBipartite`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1).

> The conjecture holds for all nontrivial finite connected bipartite graphs [Ch26].

```lean
theorem conjecture189.variants.isBipartite (G : SimpleGraph α) [DecidableRel G.Adj]
    (h : G.Connected) (hbip : G.IsBipartite)
    (hσ : (Finset.univ.image (distEven G)).max' (by simp) ≤ 1 + secondSmallestDegree G) :
    ∃ a b : α, ∃ p : G.Walk a b, p.IsHamiltonian
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture189.lean, line 97](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture189.lean#L97).

## `WrittenOnTheWallII.GraphConjecture189.conjecture189.variants.isTree`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1).

> The conjecture holds for all nontrivial finite trees [Ch26].

```lean
theorem conjecture189.variants.isTree (G : SimpleGraph α) [DecidableRel G.Adj]
    (hT : G.IsTree)
    (hσ : (Finset.univ.image (distEven G)).max' (by simp) ≤ 1 + secondSmallestDegree G) :
    ∃ a b : α, ∃ p : G.Walk a b, p.IsHamiltonian
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture189.lean, line 108](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture189.lean#L108).

## `WrittenOnTheWallII.GraphConjecture189.conjecture189.variants.dirac_ore_obstruction`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000016&version=1).

> WOWII Conjecture 189 does not reduce to Dirac's or Ore's degree condition: for every $t \ge 1$,
> there exists a $(3t - 1)$-regular connected graph on $7t$ vertices (the clique blow-up $C_7[K_t]$)
> satisfying $\max_v \operatorname{dist}_{\mathrm{even}}(v) = 2t + 1 \le 1 + \sigma(G)$ while
> exceeding $2\sigma(G)$ by unbounded vertex excess $|V| - 2\sigma(G) = t + 2 \to \infty$ [Ch26].

```lean
theorem conjecture189.variants.dirac_ore_obstruction (t : ℕ) (ht : 1 ≤ t) :
    ∃ (G : SimpleGraph (Fin 7 × Fin t)) (_ : DecidableRel G.Adj),
      (∀ u v : Fin 7 × Fin t, G.Adj u v ↔
        u ≠ v ∧ (u.1 = v.1 ∨ u.1 + 1 = v.1 ∨ v.1 + 1 = u.1)) ∧
      G.Connected ∧
      (∀ u : Fin 7 × Fin t, G.degree u = 3 * t - 1) ∧
      secondSmallestDegree G = 3 * t - 1 ∧
      (∀ u : Fin 7 × Fin t, distEven G u = 2 * t + 1) ∧
      (Finset.univ.image (distEven G)).max'
        (Finset.Nonempty.image ⟨((0 : Fin 7), ⟨0, ht⟩), Finset.mem_univ _⟩ _) ≤
        1 + secondSmallestDegree G ∧
      Fintype.card (Fin 7 × Fin t) = 2 * secondSmallestDegree G + (t + 2)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture189.lean, line 122](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture189.lean#L122).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture189.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture189.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/)
