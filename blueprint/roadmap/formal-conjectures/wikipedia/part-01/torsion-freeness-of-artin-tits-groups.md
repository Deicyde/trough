---
declaration: theorem
origin: cited
lean: ArtinTitsGroup.artin_tits_group_torsion_free, ArtinTitsGroup.spherical_torsion_free, ArtinTitsGroup.right_angled_torsion_free
statement: formalized
---

# Torsion-Freeness of Artin–Tits Groups

> From a symmetric Coxeter matrix $M = (m_{ij})_{i, j \in B}$ (`CoxeterMatrix B`, where $m_{ii} = 1$
> and $m_{ij} = 0$ encodes $m_{ij} = \infty$), one constructs the *Artin–Tits group* $A(M)$ generated
> by $\{s_i : i \in B\}$ subject to the homogeneous alternating braid relations
>
> $$\underbrace{s_i s_j s_i \cdots}_{m_{ij}\text{ factors}}
>   = \underbrace{s_j s_i s_j \cdots}_{m_{ij}\text{ factors}}$$
>
> for every pair $(i, j)$ with $m_{ij} \ge 2$, omitting the reflection relations $s_i^2 = 1$ of the
> associated Coxeter group $W(M)$ (`M.Group`).
>
> A central conjecture in combinatorial and geometric group theory asserts that every Artin–Tits
> group $A(M)$ has trivial torsion (`Monoid.IsTorsionFree`). Deligne (1972) and Brieskorn and Saito
> (1972) established torsion-freeness whenever $M$ has spherical type ($W(M)$ finite), and the same
> conclusion holds in the right-angled case ($m_{ij} \in \{2, \infty\}$ for $i \ne j$; see Charney
> 2007). For arbitrary finite-rank Coxeter matrices, torsion-freeness was proved in September 2026
> [OAI26, Corollary 10.1(i)].
>
> *References:*
> - [Wikipedia: Artin–Tits group](https://en.wikipedia.org/wiki/Artin%E2%80%93Tits_group)
> - E. Brieskorn and K. Saito, *Artin-Gruppen und Coxeter-Gruppen*, Invent. Math. **17** (1972),
>   245–271.
> - P. Deligne, *Les immeubles des groupes de tresses généralisés*, Invent. Math. **17** (1972),
>   273–302.
> - R. Charney, *An introduction to right-angled Artin groups*, Geom. Dedicata **125** (2007),
>   141–158.
> - [OAI26] OpenAI, *Harmonic heights and the Artin $K(\pi, 1)$ conjecture*, OpenAI Math Release
>   preprint (2026), Corollary 10.1(i).
>   https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/Harmonic-heights-and-the-Artin-K-pi-1-conjecture-September-23-2026/paper.pdf

*Quoted from [FormalConjectures/Wikipedia/ArtinTitsGroup.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/ArtinTitsGroup.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 solved. It also has 2 test statements and 2 API statements, counted here but not shown.

## `ArtinTitsGroup.artin_tits_group_torsion_free`

Solved: stated here without proof.

> **Artin–Tits Torsion-Freeness Conjecture**: For every finite index set $B$ and Coxeter matrix
> $M$ on $B$, the Artin–Tits group $A(M)$ has trivial torsion (`Monoid.IsTorsionFree`). Note that
> uniqueness of roots (`IsMulTorsionFree`) already fails in the $3$-strand braid group, where
> $(s_1 s_2)^3 = (s_2 s_1)^3$ with $s_1 s_2 \ne s_2 s_1$.
>
> This was proved for finite-rank Artin–Tits groups in September 2026 [OAI26, Corollary 10.1(i)],
> using a finite-dimensional classifying space arising from contractibility of the Salvetti cover;
> see the
> [checked contractibility statement](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/lean/ComparatorChallenges/HarmonicArtin.lean)
> (whose presentation differs from `relators M` only by trivial length-zero and diagonal relations)
> and [verification log](https://github.com/mathcommunity/oai-math-revised/blob/main/checks/comparator-2026-10-26/logs/HarmonicArtin.log).

```lean
theorem artin_tits_group_torsion_free {B : Type} [Finite B] (M : CoxeterMatrix B) :
    Monoid.IsTorsionFree (ofMatrix M)
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/ArtinTitsGroup.lean, line 116](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/ArtinTitsGroup.lean#L116).

## `ArtinTitsGroup.spherical_torsion_free`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000046](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000046).

> **Deligne–Brieskorn–Saito Theorem** (1972): Every spherical-type Artin–Tits group—one whose
> associated Coxeter group `M.Group` is finite—is torsion-free.

```lean
theorem spherical_torsion_free {B : Type} [Finite B] (M : CoxeterMatrix B)
    (hfin : Finite M.Group) :
    Monoid.IsTorsionFree (ofMatrix M)
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/ArtinTitsGroup.lean, line 124](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/ArtinTitsGroup.lean#L124).

## `ArtinTitsGroup.right_angled_torsion_free`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000060](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000060).

> **Right-Angled Torsion-Freeness**: When $B$ is finite and off-diagonal Coxeter entries satisfy
> $m_{ij} \in \{2, \infty\}$ (`M i j = 2 ∨ M i j = 0`), the Artin–Tits group $A(M)$ is torsion-free
> (see Charney 2007).

```lean
theorem right_angled_torsion_free {B : Type} [Finite B] (M : CoxeterMatrix B)
    (hra : ∀ i j : B, i ≠ j → M i j = 2 ∨ M i j = 0) :
    Monoid.IsTorsionFree (ofMatrix M)
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/ArtinTitsGroup.lean, line 134](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/ArtinTitsGroup.lean#L134).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/ArtinTitsGroup.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/ArtinTitsGroup.lean)
- [Wikipedia: Artin–Tits group](https://en.wikipedia.org/wiki/Artin%E2%80%93Tits_group)
