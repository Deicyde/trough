---
declaration: theorem
origin: cited
lean: Erdos809.erdos_809, Erdos809.erdos_809.variants.burr_erdos_graham_sos, Erdos809.erdos_809.variants.bucic_chen_ma, Erdos809.erdos_809.variants.seven_cycle, Erdos809.erdos_809.variants.five_cycle
statement: formalized
---

# Erdős Problem 809

> *References:*
> - [erdosproblems.com/809](https://www.erdosproblems.com/809)
> - [BEGS89] Burr, S. A., Erdős, P., Graham, R. L. and Sós, V. T., *Maximal antiramsey graphs and
>   the strong chromatic number*. J. Graph Theory (1989), 263-282.
> - [Er91] Erdős, P., *Problems and results in combinatorial analysis and combinatorial number
>   theory*. Graph theory, combinatorics, and applications, Vol. 1 (Kalamazoo, MI, 1988) (1991),
>   397-406.
> - [BCM26] Bucić, M., Chen, K. and Ma, J., *On a maximal anti-Ramsey conjecture of Burr, Erdős,
>   Graham, and Sós*. arXiv:2603.18952 (2026).
> - [Sh26] Shahab, A., *The Burr–Erdős–Graham–Sós conjecture for the seven-cycle* (2026).
>   [PDF](https://github.com/Asad-Shahab/erdos-809-lean/blob/main/paper/erdos809_manuscript.pdf)

*Quoted from [FormalConjectures/ErdosProblems/809.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/809.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/809](https://www.erdosproblems.com/809).

The file states 5 research or textbook statements: 5 solved.

## `Erdos809.erdos_809`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-09-000006&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-09-000006&version=1).

> Is it true that, for all $k \geq 3$,
>
> $$\chi_S(n, \lfloor n^2/4 \rfloor + 1, C_{2k+1}) \sim \frac{n^2}{8}?$$
>
> Bucić, Chen, and Ma [BCM26] proved this for all $k \geq 4$, and Shahab [Sh26] proved the case
> $k = 3$.
>
> The [checked statement bridge](https://github.com/Asad-Shahab/erdos-809-lean/blob/15f8839e2a21f64fc5558714506ebba465926eda/Erdos809/Verification/FormalConjecturesBridge.lean#L37-L40)
> relates the registered result to the formulation below.

```lean
theorem erdos_809 : ∀ k, 3 ≤ k →
    (fun n ↦ (strongChromaticNum (cycleGraph (2 * k + 1)) n (n ^ 2 / 4 + 1) : ℝ)) ~[atTop]
      fun n ↦ (n : ℝ) ^ 2 / 8
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/809.lean, line 62](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/809.lean#L62).

## `Erdos809.erdos_809.variants.burr_erdos_graham_sos`

Solved: stated here without proof.

> Burr, Erdős, Graham, and Sós [BEGS89] proved that
> $\chi_S(n, \lfloor n^2/4 \rfloor + 1, C_{2k+1}) \gg_k n^2$ for every $k \geq 3$.

```lean
theorem erdos_809.variants.burr_erdos_graham_sos (k : ℕ) (hk : 3 ≤ k) :
    ∃ c > (0 : ℝ), ∀ᶠ n in atTop,
      c * n ^ 2 ≤ strongChromaticNum (cycleGraph (2 * k + 1)) n (n ^ 2 / 4 + 1)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/809.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/809.lean#L72).

## `Erdos809.erdos_809.variants.bucic_chen_ma`

Solved: stated here without proof.

> Bucić, Chen, and Ma [BCM26] proved that
> $\chi_S(n, \lfloor n^2/4 \rfloor + 1, C_{2k+1}) \sim n^2/8$ for every $k \geq 4$.
>
> The [independently checked Lean bridge](https://github.com/Asad-Shahab/erdos-809-lean/blob/15f8839e2a21f64fc5558714506ebba465926eda/Erdos809/Verification/FormalConjecturesBridge.lean#L21-L24)
> proves this variant in the catalogue's formulation.

```lean
theorem erdos_809.variants.bucic_chen_ma (k : ℕ) (hk : 4 ≤ k) :
    (fun n ↦ (strongChromaticNum (cycleGraph (2 * k + 1)) n (n ^ 2 / 4 + 1) : ℝ)) ~[atTop]
      fun n ↦ (n : ℝ) ^ 2 / 8
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/809.lean, line 85](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/809.lean#L85).

## `Erdos809.erdos_809.variants.seven_cycle`

Solved: stated here without proof.

> Shahab [Sh26] proved that $\chi_S(n, \lfloor n^2/4 \rfloor + 1, C_7) \sim n^2/8$.
>
> The [independently checked Lean bridge](https://github.com/Asad-Shahab/erdos-809-lean/blob/15f8839e2a21f64fc5558714506ebba465926eda/Erdos809/Verification/FormalConjecturesBridge.lean#L26-L34)
> proves this variant in the catalogue's formulation.

```lean
theorem erdos_809.variants.seven_cycle :
    (fun n ↦ (strongChromaticNum (cycleGraph 7) n (n ^ 2 / 4 + 1) : ℝ)) ~[atTop]
      fun n ↦ (n : ℝ) ^ 2 / 8
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/809.lean, line 97](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/809.lean#L97).

## `Erdos809.erdos_809.variants.five_cycle`

Solved: stated here without proof.

> Erdős and Simonovits proved (as reported in [BEGS89]) that
> $\chi_S(n, \lfloor n^2/4 \rfloor + 1, C_5) = \lfloor n/2 \rfloor + 3$ for all large $n$.

```lean
theorem erdos_809.variants.five_cycle :
    ∀ᶠ n in atTop, strongChromaticNum (cycleGraph 5) n (n ^ 2 / 4 + 1) = n / 2 + 3
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/809.lean, line 107](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/809.lean#L107).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/809.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/809.lean)
- [erdosproblems.com/809](https://www.erdosproblems.com/809)
