---
declaration: theorem
origin: cited
lean: LonelyRunnerConjecture.lonely_runner_conjecture, LonelyRunnerConjecture.lonely_runner_conjecture.variants.tao_2017, LonelyRunnerConjecture.lonely_runner_conjecture.variants.up_to_five_runners, LonelyRunnerConjecture.lonely_runner_conjecture.variants.up_to_eighteen_runners, LonelyRunnerConjecture.lonely_runner_conjecture.variants.up_to_ten_runners, LonelyRunnerConjecture.lonely_runner_conjecture.variants.prime_reflection, LonelyRunnerConjecture.lonely_runner_conjecture.variants.bounded_one_point_nine, LonelyRunnerConjecture.lonely_runner_conjecture.variants.zhang_question_8_4, LonelyRunnerConjecture.lonely_runner_conjecture.variants.two_entry_modifications
statement: formalized
---

# Lonely runner conjecture

> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/Lonely_runner_conjecture)
> - T. Tao, *Some remarks on the lonely runner conjecture*, Contrib. Discrete Math. 13 (2018), 1–31.
> - V. Bonfioli, *The lonely runner conjecture for eight and nine runners: a kernel-checked proof*,
>   https://github.com/ElVec1o/lonely-runner-eight-and-nine-runners,
>   doi:10.5281/zenodo.24359604 (2026) (formalizing Rosenfeld, arXiv:2509.14111 and arXiv:2512.01912,
>   and Trakulthongchai, arXiv:2511.22427).
> - Y. Zhang, *Tight instances of the lonely runner conjecture: one-entry modifications and the
>   growth of speeds*, arXiv:2608.13599 (2026).
> - D. H. Silver, *Unconditional computer-assisted proofs and Lean 4 verification of the lonely
>   runner conjecture up to 18 runners*, https://github.com/silverdavi/lonely-runner,
>   doi:10.5281/zenodo.24641893 (2026).
> - T. Trakulthongchai, *Nine and ten lonely runners*, Electron. J. Combin. 33 (2) (2026), P2.46
>   (preprint arXiv:2511.22427, 2025).
> - D. H. Silver, *Subproblems, machinery, barriers, and new bounds across the lonely runner
>   conjecture*, https://github.com/silverdavi/lonely-runner, doi:10.5281/zenodo.25420817 (2026).

*Quoted from [FormalConjectures/Wikipedia/LonelyRunnerConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LonelyRunnerConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 9 research or textbook statements: 1 open and 8 solved.

## `LonelyRunnerConjecture.lonely_runner_conjecture`

Open: stated without proof.

> Consider $n$ runners on a circular track of unit length. At the initial time
> $t = 0$, all runners are at the same position and start to run; the runners'
> speeds are constant, all distinct, and may be negative. A runner is said to be
> lonely at time $t$ if they are at a distance (measured along the circle) of at
> least $\frac 1 n$ from every other runner. The lonely runner conjecture states that each
> runner is lonely at some time, no matter the choice of speeds.

```lean
theorem lonely_runner_conjecture (n : ℕ)
    (speed : Fin n ↪ ℝ) (lonely : Fin n → ℝ → Prop)
    (lonely_def :
      ∀ r t, lonely r t ↔
        ∀ r2 : Fin n, r2 ≠ r →
        dist (t * speed r : UnitAddCircle) (t * speed r2) ≥ 1 / n)
    (r : Fin n) : ∃ t ≥ 0, lonely r t
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/LonelyRunnerConjecture.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LonelyRunnerConjecture.lean#L54).

## `LonelyRunnerConjecture.lonely_runner_conjecture.variants.tao_2017`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-10-000047](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-10-000047).

> **Theorem 1.3 (Tao, 2017; arXiv:1701.02048).**
> There exists an absolute constant $c > 0$ such that for all sufficiently large $n$,
> the gap of loneliness satisfies
> $\delta_n \ge \frac{1}{2n} + \frac{c \log n}{n^2 (\log \log n)^2}$.

```lean
theorem lonely_runner_conjecture.variants.tao_2017 :
    ∃ c : ℝ, 0 < c ∧
      (∀ᶠ n : ℕ in Filter.atTop,
        deltaGap n ≥
          ((1 : ℝ) / (2 * (n : ℝ))
            + c * Real.log (n : ℝ) /
                ((n : ℝ) ^ 2 * (Real.log (Real.log (n : ℝ))) ^ 2)))
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/LonelyRunnerConjecture.lean, line 89](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LonelyRunnerConjecture.lean#L89).

## `LonelyRunnerConjecture.lonely_runner_conjecture.variants.up_to_five_runners`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000046](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000046).

> **Up to five runners (`n ≤ 4` nonzero speeds; Betke–Wills 1972, Cusick 1973, Bienia et al. 1998).**
> Proved unconditionally in Lean 4 (`SmallLRC.lean`, `LRC4.lean`; doi:10.5281/zenodo.24641893).

```lean
theorem lonely_runner_conjecture.variants.up_to_five_runners (n : ℕ) (hn : 1 ≤ n) (hle : n ≤ 4) :
    deltaGap n ≥ 1 / ((n : ℝ) + 1)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/LonelyRunnerConjecture.lean, line 108](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LonelyRunnerConjecture.lean#L108).

## `LonelyRunnerConjecture.lonely_runner_conjecture.variants.up_to_eighteen_runners`

Solved: stated here without proof.

> **Up to eighteen runners (`n ≤ 17` nonzero speeds; Silver 2026, doi:10.5281/zenodo.24641893).**
> Unconditional Lean 4 proofs cover `1 ≤ n ≤ 7` in `silverdavi/lonely-runner` (`SmallLRC.lean`,
> `LRC4.lean`–`LRC7.lean`) and `n = 7, 8` (eight and nine runners) in Bonfioli's formalization
> (`ElVec1o/lonely-runner-eight-and-nine-runners`, doi:10.5281/zenodo.24359604, formalizing
> Rosenfeld arXiv:2509.14111, Trakulthongchai arXiv:2511.22427, and Rosenfeld arXiv:2512.01912).
> In `silverdavi/lonely-runner`, cases `8 ≤ n ≤ 17` are proved by a computer-assisted prime sieve
> with forced divisors $D_{16} = 882{,}161{,}280$ and $D_{17} = 1{,}764{,}322{,}560$ and open
> prime-gate certificates; the Lean 4 master theorems for `8 ≤ n ≤ 17` take those externally checked
> certificates and geometry-of-numbers inputs as hypotheses.

```lean
theorem lonely_runner_conjecture.variants.up_to_eighteen_runners
    (n : ℕ) (hn : 1 ≤ n) (hle : n ≤ 17) :
    deltaGap n ≥ 1 / ((n : ℝ) + 1)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/LonelyRunnerConjecture.lean, line 124](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LonelyRunnerConjecture.lean#L124).

## `LonelyRunnerConjecture.lonely_runner_conjecture.variants.up_to_ten_runners`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000065&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000065&version=1).

> **Up to ten runners (`n ≤ 9` nonzero speeds; Rosenfeld 2025 for `n = 7, 8`, Trakulthongchai 2025
> for `n = 8, 9`).**
> Proved unconditionally in the Lean 4 kernel across `1 ≤ n ≤ 9` (`LRC89`,
> doi:10.5281/zenodo.25420817), with `n = 7, 8` also independently formalized in Lean 4 by Bonfioli
> (`ElVec1o/lonely-runner-eight-and-nine-runners`, doi:10.5281/zenodo.24359604).

```lean
theorem lonely_runner_conjecture.variants.up_to_ten_runners
    (n : ℕ) (hn : 1 ≤ n) (hle : n ≤ 9) :
    deltaGap n ≥ 1 / ((n : ℝ) + 1)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/LonelyRunnerConjecture.lean, line 138](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LonelyRunnerConjecture.lean#L138).

## `LonelyRunnerConjecture.lonely_runner_conjecture.variants.prime_reflection`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000046](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000046).

> **Prime-reflection bounded-speed theorem (Silver 2026, `BoundedLRC.lean`).**
> Whenever $q$ is prime with $3n + 4 \le 2q$ and $q \le 2n + 1$, every $n$-tuple of distinct
> velocities in $\{1, \dots, q - 1\}$ satisfies `deltaTuple v ≥ 1 / (n + 1)`. Combined with prime-gap
> bounds, this proves the lonely runner conjecture whenever all speeds are at most $1.9 n$.

```lean
theorem lonely_runner_conjecture.variants.prime_reflection {n q : ℕ} (hq : q.Prime)
    (hq_lo : 3 * n + 4 ≤ 2 * q) (hq_hi : q ≤ 2 * n + 1)
    (v : Fin n ↪ ℤ) (hv : ∀ i, 1 ≤ v i ∧ v i ≤ (q : ℤ) - 1) :
    deltaTuple v ≥ 1 / ((n : ℝ) + 1)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/LonelyRunnerConjecture.lean, line 151](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LonelyRunnerConjecture.lean#L151).

## `LonelyRunnerConjecture.lonely_runner_conjecture.variants.bounded_one_point_nine`

Solved: stated here without proof.

> **Bounded speeds `max v ≤ 1.9 n` (Silver 2026, doi:10.5281/zenodo.24641893).**
> Every $n$-tuple ($n \ge 1$) of distinct positive integer velocities bounded by $1.9 n$ satisfies
> `deltaTuple v ≥ 1 / (n + 1)`.

```lean
theorem lonely_runner_conjecture.variants.bounded_one_point_nine {n : ℕ} (hn : 1 ≤ n)
    (v : Fin n ↪ ℤ) (hpos : ∀ i, 0 < v i)
    (hbound : ∀ i, (v i : ℝ) ≤ (19 / 10 : ℝ) * (n : ℝ)) :
    deltaTuple v ≥ 1 / ((n : ℝ) + 1)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/LonelyRunnerConjecture.lean, line 163](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LonelyRunnerConjecture.lean#L163).

## `LonelyRunnerConjecture.lonely_runner_conjecture.variants.zhang_question_8_4`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000046](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000046).

> **Resolution of Zhang's Question 8.4 (arXiv:2608.13599; Silver 2026, `DeletionLRC.lean`).**
> Does deleting speed $r \in \{1, \dots, n - 1\}$ from $\{1, \dots, n\}$ strictly raise the maximum
> loneliness above $1 / n$ for every $n \ge 3$? Answered affirmatively and proved unconditionally in
> Lean 4.

```lean
theorem lonely_runner_conjecture.variants.zhang_question_8_4 :
    ∀ n r : ℕ, 3 ≤ n → 1 ≤ r → r ≤ n - 1 →
      ∃ t : AddCircle (1 : ℝ), ∀ i ∈ (Finset.Icc 1 n).erase r,
        (1 : ℝ) / (n : ℝ) < dist ((i : ℤ) • t : AddCircle (1 : ℝ)) 0
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/LonelyRunnerConjecture.lean, line 177](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LonelyRunnerConjecture.lean#L177).

## `LonelyRunnerConjecture.lonely_runner_conjecture.variants.two_entry_modifications`

Solved: stated here without proof.

> **Arbitrary two-entry modifications of `{1, ..., n}` (Silver 2026, doi:10.5281/zenodo.24641893).**
> Every $n$-element set of positive integer velocities sharing at least $n - 2$ elements with
> $\{1, \dots, n\}$ satisfies the lonely runner conjecture.

```lean
theorem lonely_runner_conjecture.variants.two_entry_modifications {n : ℕ}
    (s : Finset ℕ) (hcard : s.card = n) (hpos : ∀ v ∈ s, 0 < v)
    (hinter : n - 2 ≤ (s ∩ Finset.Icc 1 n).card) :
    ∃ t : AddCircle (1 : ℝ), ∀ v ∈ s,
      1 / ((n : ℝ) + 1) ≤ dist ((v : ℤ) • t : AddCircle (1 : ℝ)) 0
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/LonelyRunnerConjecture.lean, line 189](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LonelyRunnerConjecture.lean#L189).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/LonelyRunnerConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LonelyRunnerConjecture.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Lonely_runner_conjecture)
