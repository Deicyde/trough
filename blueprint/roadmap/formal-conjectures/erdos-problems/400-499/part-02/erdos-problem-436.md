---
declaration: theorem
origin: cited
lean: Erdos436.erdos_436.parts.i, Erdos436.erdos_436.parts.ii, Erdos436.erdos_436.variants.two_two, Erdos436.erdos_436.variants.three_two, Erdos436.erdos_436.variants.four_two, Erdos436.erdos_436.variants.five_two, Erdos436.erdos_436.variants.six_two, Erdos436.erdos_436.variants.seven_two, Erdos436.erdos_436.variants.three_three, Erdos436.erdos_436.variants.even_three, Erdos436.erdos_436.variants.ge_four, Erdos436.erdos_436.parts.iii
statement: formalized
---

# Erdős Problem 436

> *References:*
> - [erdosproblems.com/436](https://www.erdosproblems.com/436)
> - [ErGr80] Erdős, P. and Graham, R., *Old and new problems and results in combinatorial number
>   theory*. Monographies de L'Enseignement Mathematique (1980).
> - [LeLe62] Lehmer, D. H. and Lehmer, Emma, *On runs of residues*. Proc. Amer. Math. Soc. (1962),
>   102-106.
> - [LLMS62] Lehmer, D. H. and Lehmer, E. and Mills, W. H. and Selfridge, J. L., *Machine proof of a
>   theorem on cubic residues*. Math. Comp. (1962), 407-415.
> - [BiMi63] Bierstedt, R. G. and Mills, W. H., *On the bound for a pair of consecutive quartic
>   residues of a prime*. Proc. Amer. Math. Soc. (1963), 628-632.
> - [LLM63] Lehmer, D. H. and Lehmer, Emma and Mills, W. H., *Pairs of consecutive power residues*.
>   Canadian J. Math. (1963), 172-177.
> - [BLL64] Brillhart, John and Lehmer, D. H. and Lehmer, Emma, *Bounds for pairs of consecutive
>   seventh and higher power residues*. Math. Comp. (1964), 397-407.
> - [Gr64g] Graham, R. L., *On quadruples of consecutive $k$th power residues*. Proc. Amer. Math.
>   Soc. (1964), 196-197.
> - [Du65] Dunton, M., *Bounds for pairs of cubic residues*. Proc. Amer. Math. Soc. (1965),
>   330-332.
> - [Hi91] Hildebrand, Adolf, *On consecutive $k$th power residues. II*. Michigan Math. J. (1991),
>   241-253.

*Quoted from [FormalConjectures/ErdosProblems/436.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/436.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/436](https://www.erdosproblems.com/436).

The file states 12 research or textbook statements: 1 open and 11 solved. It also has 1 test statement, counted here but not shown.

## `Erdos436.erdos_436.parts.i`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000015](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000015).

> If $p$ is a prime and $k, m \geq 2$, let $r(k, m, p)$ be the minimal $r$ such that
> $r, r + 1, \ldots, r + m - 1$ are all $k$th power residues modulo $p$, and let
> $\Lambda(k, m) = \limsup_{p \to \infty} r(k, m, p)$. Is $\Lambda(k, 2)$ finite for all $k$?
>
> A question of Lehmer and Lehmer [LeLe62]. Hildebrand [Hi91] proved that $\Lambda(k, 2)$ is finite
> for all $k \geq 2$.

```lean
theorem erdos_436.parts.i : ∀ k ≥ 2, Λ k 2 < ⊤
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/436.lean, line 78](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/436.lean#L78).

## `Erdos436.erdos_436.parts.ii`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000112](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000112).

> Is $\Lambda(k, 3)$ finite for all odd $k$?
>
> Lehmer, Lehmer, Mills and Selfridge [LLMS62] proved $\Lambda(3, 3) = 23532$.
>
> The answer is yes: Russell gave a Lean proof, registered as
> [PALOMAR-2026-12-21-000112](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000112).

```lean
theorem erdos_436.parts.ii : ∀ k ≥ 3, Odd k → Λ k 3 < ⊤
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/436.lean, line 91](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/436.lean#L91).

## `Erdos436.erdos_436.variants.two_two`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000015](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000015).

> Lehmer and Lehmer [LeLe62] proved $\Lambda(2, 2) = 9$.

```lean
theorem erdos_436.variants.two_two : Λ 2 2 = 9
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/436.lean, line 97](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/436.lean#L97).

## `Erdos436.erdos_436.variants.three_two`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000015](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000015).

> Dunton [Du65] proved $\Lambda(3, 2) = 77$.

```lean
theorem erdos_436.variants.three_two : Λ 3 2 = 77
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/436.lean, line 103](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/436.lean#L103).

## `Erdos436.erdos_436.variants.four_two`

Solved: stated here without proof.

> Bierstedt and Mills [BiMi63] proved $\Lambda(4, 2) = 1224$.

```lean
theorem erdos_436.variants.four_two : Λ 4 2 = 1224
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/436.lean, line 108](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/436.lean#L108).

## `Erdos436.erdos_436.variants.five_two`

Solved: stated here without proof.

> Lehmer, Lehmer and Mills [LLM63] proved $\Lambda(5, 2) = 7888$.

```lean
theorem erdos_436.variants.five_two : Λ 5 2 = 7888
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/436.lean, line 113](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/436.lean#L113).

## `Erdos436.erdos_436.variants.six_two`

Solved: stated here without proof.

> Lehmer, Lehmer and Mills [LLM63] proved $\Lambda(6, 2) = 202124$.

```lean
theorem erdos_436.variants.six_two : Λ 6 2 = 202124
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/436.lean, line 118](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/436.lean#L118).

## `Erdos436.erdos_436.variants.seven_two`

Solved: stated here without proof.

> Brillhart, Lehmer and Lehmer [BLL64] proved $\Lambda(7, 2) = 1649375$.

```lean
theorem erdos_436.variants.seven_two : Λ 7 2 = 1649375
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/436.lean, line 123](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/436.lean#L123).

## `Erdos436.erdos_436.variants.three_three`

Solved: stated here without proof.

> Lehmer, Lehmer, Mills and Selfridge [LLMS62] proved $\Lambda(3, 3) = 23532$.

```lean
theorem erdos_436.variants.three_three : Λ 3 3 = 23532
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/436.lean, line 128](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/436.lean#L128).

## `Erdos436.erdos_436.variants.even_three`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000015](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000015).

> Lehmer and Lehmer [LeLe62] proved $\Lambda(k, 3) = \infty$ for all even $k$.

```lean
theorem erdos_436.variants.even_three : ∀ k ≥ 2, Even k → Λ k 3 = ⊤
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/436.lean, line 134](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/436.lean#L134).

## `Erdos436.erdos_436.variants.ge_four`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000015](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000015).

> Graham [Gr64g] proved $\Lambda(k, l) = \infty$ for all $k \geq 2$ and $l \geq 4$.

```lean
theorem erdos_436.variants.ge_four : ∀ k ≥ 2, ∀ l ≥ 4, Λ k l = ⊤
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/436.lean, line 140](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/436.lean#L140).

## `Erdos436.erdos_436.parts.iii`

Open: stated without proof.

> How large are they? Determine the growth rate of $\Lambda(k, 2)$ and $\Lambda(k, 3)$ as
> functions of $k$.
>
> Here growth is specified up to positive constant factors, with the second function
> restricted to odd $k$. The comparison takes place in $\mathbb{N}\cup\{\infty\}$, so it
> also records infinite values without assuming an answer to the finiteness question.

```lean
theorem erdos_436.parts.iii :
    let f : (ℕ → ℕ∞) × (ℕ → ℕ∞) := erdos_436.parts.iii.answer
    ∃ C D : ℕ, 0 < C ∧ 0 < D ∧ ∀ᶠ k : ℕ in atTop,
      runLimsup k 2 ≤ C * f.1 k ∧ f.1 k ≤ D * runLimsup k 2 ∧
        (Odd k → runLimsup k 3 ≤ C * f.2 k ∧ f.2 k ≤ D * runLimsup k 3)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/436.lean, line 176](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/436.lean#L176).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/436.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/436.lean)
- [erdosproblems.com/436](https://www.erdosproblems.com/436)
