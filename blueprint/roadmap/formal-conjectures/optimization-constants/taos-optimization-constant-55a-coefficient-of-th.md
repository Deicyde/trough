---
declaration: theorem
origin: cited
lean: Constant55a.c55a_eq_one, Constant55a.c55a_lower_bound, Constant55a.c55a_lower_bound_improved, Constant55a.c55a_upper_bound_first, Constant55a.c55a_le_4, Constant55a.c55a_le_3_569, Constant55a.c55a_upper_bound, Constant55a.c55a_upper_bound_improved
statement: formalized
---

# Tao's Optimization Constant 55a / Coefficient of the acyclic chromatic index

> *References:*
> * Tao's optimization constant 55a:
>   <https://teorth.github.io/optimizationproblems/constants/55a.html>
> * [AMR1991] N. Alon, C. McDiarmid, B. Reed, *Acyclic coloring of graphs*, Random Structures
>   Algorithms 2(3) (1991), 277–288.
> * [MR1998] M. Molloy, B. Reed, *Further algorithmic aspects of the local lemma*, Proc. 30th ACM
>   Symposium on Theory of Computing (STOC 1998), 524–529.
> * [ASZ01] N. Alon, B. Sudakov, A. Zaks, *Acyclic edge colorings of graphs*,
>   J. Graph Theory 37 (2001), 157–167. [doi:10.1002/jgt.1010](https://doi.org/10.1002/jgt.1010)
> * [EP2013] L. Esperet, A. Parreau, *Acyclic edge-coloring using entropy compression*,
>   European J. Combin. 34(6) (2013), 1019–1027. [arXiv:1206.1535](https://arxiv.org/abs/1206.1535)
> * [FLP2020] P. M. S. Fialho, B. N. B. de Lima, A. Procacci, *A new bound on the acyclic edge
>   chromatic number*, Discrete Math. 343(11) (2020), 112037.
>   [arXiv:1912.04436](https://arxiv.org/abs/1912.04436)
> * [KLS2026] L. Kirousis, J. Livieratos, A. Singh, *An improvement on the bound for the acyclic
>   chromatic index* (2026). [arXiv:2602.14859](https://arxiv.org/abs/2602.14859)
> * [Rex2026] rexmhall09, *Acyclic chromatic index: $C_{55} \le 3.048$, proof note and
>   ball-arithmetic certificate* (1 Dec 2026).
>   <https://github.com/rexmhall09/acyclic-chromatic-index-bound/tree/ef9e2301be6460972904ac895094855d99619411>
> * [Feng2026-55a] K. Feng, *Rational supersolution and verification for the acyclic chromatic
>   index* (8 Dec 2026).
>   <https://github.com/kelvinfkr/tao-55a-certificate-20261208/tree/9c7f4d3e0305c7063f2f15064fa77a30acb8915b>

*Quoted from [FormalConjectures/OptimizationConstants/55a.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OptimizationConstants/55a.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 8 research or textbook statements: 3 open and 5 solved.

## `Constant55a.c55a_eq_one`

Open: stated without proof.

> $C_{55a}$ is conjectured to be $1$. This would follow from the acyclic edge coloring
> conjecture $\chi_a'(G) \le \Delta + 2$ [ASZ01, Conjecture 1].

```lean
theorem c55a_eq_one : C55a = 1
```

Category `research open`; AMS [05 Combinatorics](../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/OptimizationConstants/55a.lean, line 66](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OptimizationConstants/55a.lean#L66).

## `Constant55a.c55a_lower_bound`

Solved: stated here without proof.

> The trivial lower bound: $\chi_a'(G) \ge \Delta(G)$, since the edges at a vertex of maximum
> degree need distinct colours, and stars $K_{1,n}$ have arbitrarily large maximum degree.

```lean
theorem c55a_lower_bound : 1 ≤ C55a
```

Category `research solved`; AMS [05 Combinatorics](../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/OptimizationConstants/55a.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OptimizationConstants/55a.lean#L72).

## `Constant55a.c55a_lower_bound_improved`

Open: stated without proof.

> Can the trivial lower bound $1$ be improved? A positive answer would disprove the
> acyclic edge coloring conjecture.

```lean
theorem c55a_lower_bound_improved : 1 < C55a
```

Category `research open`; AMS [05 Combinatorics](../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/OptimizationConstants/55a.lean, line 78](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OptimizationConstants/55a.lean#L78).

## `Constant55a.c55a_upper_bound_first`

Solved: stated here without proof.

> The first upper bound: $\chi_a'(G) \le 64\Delta$ [AMR1991], improved to
> $\chi_a'(G) \le 16\Delta$ [MR1998].

```lean
theorem c55a_upper_bound_first : C55a ≤ 16
```

Category `research solved`; AMS [05 Combinatorics](../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/OptimizationConstants/55a.lean, line 84](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OptimizationConstants/55a.lean#L84).

## `Constant55a.c55a_le_4`

Solved: stated here without proof.

> An intermediate upper bound: $\chi_a'(G) \le 4(\Delta - 1)$ [EP2013].

```lean
theorem c55a_le_4 : C55a ≤ 4
```

Category `research solved`; AMS [05 Combinatorics](../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/OptimizationConstants/55a.lean, line 89](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OptimizationConstants/55a.lean#L89).

## `Constant55a.c55a_le_3_569`

Solved: stated here without proof.

> An intermediate upper bound: $\chi_a'(G) \le 3.569(\Delta - 1)$ [FLP2020].

```lean
theorem c55a_le_3_569 : C55a ≤ 3.569
```

Category `research solved`; AMS [05 Combinatorics](../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/OptimizationConstants/55a.lean, line 94](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OptimizationConstants/55a.lean#L94).

## `Constant55a.c55a_upper_bound`

Solved: stated here without proof.

> The best upper bound listed without an asterisk on Tao's page:
> $\chi_a'(G) \le \lceil 3.142(\Delta - 1) \rceil + 1$ [KLS2026]. Refinements of its argument,
> listed there with an asterisk (minimal verification), give $C_{55a} \le 3.048$ [Rex2026] and
> $C_{55a} \le 3.047766084$ [Feng2026-55a].

```lean
theorem c55a_upper_bound : C55a ≤ 3.142
```

Category `research solved`; AMS [05 Combinatorics](../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/OptimizationConstants/55a.lean, line 102](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OptimizationConstants/55a.lean#L102).

## `Constant55a.c55a_upper_bound_improved`

Open: stated without proof.

> Can the upper bound be improved to below $3.047$, beyond the claimed bounds of [Rex2026] and
> [Feng2026-55a]?

```lean
theorem c55a_upper_bound_improved : C55a < 3.047
```

Category `research open`; AMS [05 Combinatorics](../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/OptimizationConstants/55a.lean, line 108](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OptimizationConstants/55a.lean#L108).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OptimizationConstants/55a.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OptimizationConstants/55a.lean)
- [https://teorth.github.io/optimizationproblems/constants/55a.html](https://teorth.github.io/optimizationproblems/constants/55a.html)
