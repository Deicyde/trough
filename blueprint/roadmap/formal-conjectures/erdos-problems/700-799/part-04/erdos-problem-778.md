---
declaration: theorem
origin: cited
lean: Erdos778.erdos_778.parts.i, Erdos778.erdos_778.parts.ii, Erdos778.erdos_778.parts.iii, Erdos778.erdos_778.variants.clique_succ, Erdos778.erdos_778.variants.clique_add_three, Erdos778.erdos_778.variants.clique_density, Erdos778.erdos_778.variants.biased_four, Erdos778.erdos_778.variants.star_succ, Erdos778.erdos_778.variants.star_density
statement: formalized
---

# Erdős Problem 778

> Alice and Bob alternately colour the edges of $K_n$, Alice red and Bob blue, with Alice moving
> first, until every edge is coloured. The problem asks three questions about who has a winning
> strategy:
>
> 1. Alice wins if her largest red clique is larger than every blue clique. Does Bob win for
>    $n \ge 3$?
> 2. Bob colours two edges after each edge that Alice colours, and Bob wins if his largest blue
>    clique is strictly larger than every red clique. Does Bob win for $n > 3$?
> 3. Alice wins if the maximum degree of the red graph is larger than the maximum degree of the blue
>    graph. Who wins?
>
> All three games are instances of the biased game `Clique_{(p,q)}(n)` of [MaSp24]: the first player
> claims `p` unclaimed edges per turn and the second player claims `q`, and a player who must move
> when fewer edges remain claims all of them. The game is encoded by the finite minimax recursion
> `FirstWins`.
>
> *References:*
> - [erdosproblems.com/778](https://www.erdosproblems.com/778)
> - [Gu83] Guy, R. K., *A miscellany of Erdős problems*. Amer. Math. Monthly 90 (1983), 118-120.
> - [MaSp24] Malekshahian, A. and Spiro, S., *On a clique-building game of Erdős*.
>   [arXiv:2410.18304](https://arxiv.org/abs/2410.18304) (2024).

*Quoted from [FormalConjectures/ErdosProblems/778.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/778.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/778](https://www.erdosproblems.com/778).

The file states 9 research or textbook statements: 3 open and 6 solved. It also has 2 test statements, counted here but not shown.

## `Erdos778.erdos_778.parts.i`

Open: stated without proof.

> Does Bob have a winning strategy in the clique game on $K_n$ for every $n \ge 3$? Erdős believed
> that he does [Gu83].
>
> For $n = 2$ Alice wins by claiming the only edge.

```lean
theorem erdos_778.parts.i : ∀ n ≥ 3, ¬ AliceWinsClique n
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/ErdosProblems/778.lean, line 122](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/778.lean#L122).

## `Erdos778.erdos_778.parts.ii`

Open: stated without proof.

> If Bob claims two edges for each edge that Alice claims, and Bob needs a strictly larger clique
> than Alice, does Bob have a winning strategy for every $n > 3$?

```lean
theorem erdos_778.parts.ii : ∀ n > 3, ¬ AliceWinsBiasedClique 2 n
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/ErdosProblems/778.lean, line 130](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/778.lean#L130).

## `Erdos778.erdos_778.parts.iii`

Open: stated without proof.

> In the degree game Alice wins if the maximum degree of the red graph is larger than the maximum
> degree of the blue graph. Who wins?

```lean
theorem erdos_778.parts.iii : {n | AliceWinsStar n} = erdos_778.parts.iii.answer
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/ErdosProblems/778.lean, line 141](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/778.lean#L141).

## `Erdos778.erdos_778.variants.clique_succ`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000124](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000124).

> If Alice wins the clique game on $K_n$ for some $n \ge 2$, then Bob wins it on $K_{n+1}$ and on
> $K_{n+2}$ [MaSp24, Propositions 5 and 6].

```lean
theorem erdos_778.variants.clique_succ {n : ℕ} (hn : 2 ≤ n) (h : AliceWinsClique n) :
    ¬ AliceWinsClique (n + 1) ∧ ¬ AliceWinsClique (n + 2)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/ErdosProblems/778.lean, line 150](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/778.lean#L150).

## `Erdos778.erdos_778.variants.clique_add_three`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000124](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000124).

> If Alice wins the clique game on $K_n$ for some $n \ge 25$, then Bob wins it on $K_{n+3}$
> [MaSp24, Proposition 7].

```lean
theorem erdos_778.variants.clique_add_three {n : ℕ} (hn : 25 ≤ n) (h : AliceWinsClique n) :
    ¬ AliceWinsClique (n + 3)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/ErdosProblems/778.lean, line 160](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/778.lean#L160).

## `Erdos778.erdos_778.variants.clique_density`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000124](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000124).

> The set of $n$ for which Bob wins the clique game on $K_n$ has lower density at least $3/4$
> [MaSp24, Theorem 1].

```lean
theorem erdos_778.variants.clique_density :
    3 / 4 ≤ {n | ¬ AliceWinsClique n}.lowerDensity
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/ErdosProblems/778.lean, line 170](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/778.lean#L170).

## `Erdos778.erdos_778.variants.biased_four`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000124](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000124).

> Bob wins the biased clique game in which he claims four edges per turn, for all sufficiently
> large $n$ [MaSp24, Theorem 3].

```lean
theorem erdos_778.variants.biased_four :
    ∀ᶠ n in Filter.atTop, ¬ AliceWinsBiasedClique 4 n
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/ErdosProblems/778.lean, line 180](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/778.lean#L180).

## `Erdos778.erdos_778.variants.star_succ`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000270](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000270).

> If Alice wins the degree game on $K_n$ for some $n \ge 3$, then Bob wins it on $K_{n+1}$ and on
> $K_{n+2}$ [MaSp24, Propositions 9 and 10].

```lean
theorem erdos_778.variants.star_succ {n : ℕ} (hn : 3 ≤ n) (h : AliceWinsStar n) :
    ¬ AliceWinsStar (n + 1) ∧ ¬ AliceWinsStar (n + 2)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/ErdosProblems/778.lean, line 190](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/778.lean#L190).

## `Erdos778.erdos_778.variants.star_density`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000270](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000270).

> The set of $n$ for which Bob wins the degree game on $K_n$ has lower density at least $2/3$
> [MaSp24, Theorem 2].

```lean
theorem erdos_778.variants.star_density :
    2 / 3 ≤ {n | ¬ AliceWinsStar n}.lowerDensity
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/ErdosProblems/778.lean, line 200](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/778.lean#L200).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/778.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/778.lean)
- [erdosproblems.com/778](https://www.erdosproblems.com/778)
