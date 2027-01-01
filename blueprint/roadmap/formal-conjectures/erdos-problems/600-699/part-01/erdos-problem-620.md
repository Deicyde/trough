---
declaration: theorem
origin: cited
lean: Erdos620.erdos_620, Erdos620.erdos_620.variants.lower_shearer, Erdos620.erdos_620.variants.upper_mubayi_verstraete, Erdos620.erdos_620.variants.exponent_half
statement: formalized
---

# Erdős Problem 620

> *References:*
> - [erdosproblems.com/620](https://www.erdosproblems.com/620)
> - [BoHi91] Bollobás, B. and Hind, H. R., *Graphs without large triangle free subgraphs*.
>   Discrete Math. (1991), 119-131.
> - [ErRo62] Erdős, P. and Rogers, C. A., *The construction of certain graphs*.
>   Canadian J. Math. (1962), 702-707.
> - [MSV26] Morris, R., Sahasrabudhe, J. and Verstraëte, J., *On the Erdős–Rogers function*.
>   arXiv:2607.16118 (2026).
> - [MuVe24] Mubayi, D. and Verstraëte, J., *On the order of the classical Erdős–Rogers functions*.
>   Bull. London Math. Soc. (2025). arXiv:2401.02548.
> - [Sh95] Shearer, J. B., *On the independence number of sparse graphs*.
>   Random Structures Algorithms (1995), 269-271.
> - [Wo13] Wolfovitz, G., *$K_4$-free graphs without large induced triangle-free subgraphs*.
>   Combinatorica (2013), 623-631.

*Quoted from [FormalConjectures/ErdosProblems/620.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/620.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/620](https://www.erdosproblems.com/620).

The file states 4 research or textbook statements: 4 solved. It also has 3 test statements and 3 API statements, counted here but not shown.

## `Erdos620.erdos_620`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-10-000002&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-10-000002&version=1).

> How large must the largest induced triangle-free subgraph of a $K_4$-free graph on $n$
> vertices be? Determine the order of growth of $f(n)$.
>
> Morris, Sahasrabudhe, and Verstraëte [MSV26] proved $f(n) = \Theta(\sqrt{n \log n})$.

```lean
theorem erdos_620 : (fun n : ℕ => (f n : ℝ)) =Θ[atTop] erdos_620.answer
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/620.lean, line 124](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/620.lean#L124).

## `Erdos620.erdos_620.variants.lower_shearer`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000190](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000190).

> The best known lower bound from Shearer [Sh95]:
> $f(n) \gg n^{1/2} (\log n)^{1/2} / \log \log n$.
> Earlier, Bollobás and Hind [BoHi91] proved $f(n) \gg n^{1/2}$.

```lean
theorem erdos_620.variants.lower_shearer :
    (fun n : ℕ => Real.sqrt ((n : ℝ) * Real.log n) / Real.log (Real.log n)) ≪
      (fun n : ℕ => (f n : ℝ))
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/620.lean, line 134](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/620.lean#L134).

## `Erdos620.erdos_620.variants.upper_mubayi_verstraete`

Solved: stated here without proof.

> The best known upper bound from Mubayi and Verstraëte [MuVe24]:
> $f(n) \ll n^{1/2} \log n$.
> This improves Wolfovitz's $f(n) \ll n^{1/2} (\log n)^{120}$ [Wo13], which in turn improved
> Bollobás and Hind's $f(n) \ll n^{7/10 + o(1)}$ [BoHi91].

```lean
theorem erdos_620.variants.upper_mubayi_verstraete :
    (fun n : ℕ => (f n : ℝ)) ≪ (fun n : ℕ => Real.sqrt n * Real.log n)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/620.lean, line 146](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/620.lean#L146).

## `Erdos620.erdos_620.variants.exponent_half`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000040](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000040).

> $f(n) = n^{1/2 + o(1)}$, which follows from the two bounds above. Formally, and weaker than
> them: for every $\varepsilon > 0$, $n^{1/2 - \varepsilon} \le f(n) \le n^{1/2 + \varepsilon}$
> for all sufficiently large $n$.

```lean
theorem erdos_620.variants.exponent_half :
    ∀ ε > (0 : ℝ), ∀ᶠ n : ℕ in atTop,
      (n : ℝ) ^ ((1 : ℝ) / 2 - ε) ≤ (f n : ℝ) ∧ (f n : ℝ) ≤ (n : ℝ) ^ ((1 : ℝ) / 2 + ε)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/620.lean, line 157](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/620.lean#L157).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/620.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/620.lean)
- [erdosproblems.com/620](https://www.erdosproblems.com/620)
