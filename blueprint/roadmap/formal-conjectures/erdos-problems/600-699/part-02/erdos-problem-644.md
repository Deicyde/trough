---
declaration: theorem
origin: cited
lean: Erdos644.erdos_644.variants.elementary_upper_bound, Erdos644.erdos_644.variants.r_eq_three, Erdos644.erdos_644.variants.r_eq_four, Erdos644.erdos_644.variants.r_eq_five, Erdos644.erdos_644.variants.r_eq_six, Erdos644.erdos_644.variants.seven_eighths_upper_bound, Erdos644.erdos_644.variants.four_m_lower_bound, Erdos644.erdos_644.parts.i, Erdos644.erdos_644.parts.ii
statement: formalized
---

# Erdős Problem 644

> *References:*
> - [erdosproblems.com/644](https://www.erdosproblems.com/644)
> - [EFKT92] Erdős, P. and Fon-Der-Flaass, D. and Kostochka, A. V. and Tuza, Zs., Small transversals in
>   uniform hypergraphs. Siberian Adv. Math. (1992), 82-88.
> - [FKW99] Fon-Der-Flaass, D. G. and Kostochka, A. V. and Woodall, D. R., Transversals in uniform
>   hypergraphs with property (7,2). Discrete Math. 207 (1999), 277-284.

*Quoted from [FormalConjectures/ErdosProblems/644.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/644.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/644](https://www.erdosproblems.com/644).

The file states 9 research or textbook statements: 2 open, 6 solved and 1 textbook result. It also has 4 test statements, counted here but not shown.

## `Erdos644.erdos_644.variants.elementary_upper_bound`

Textbook result, proved here.

> For $r \geq 3$, the transversal bound satisfies $f(k,r) \leq 2k$.

```lean
theorem erdos_644.variants.elementary_upper_bound (k r : ℕ) (hr : 3 ≤ r) :
    Hypergraph.subfamilyTransversalBound k r 2 ≤ ((2 * k : ℕ) : ℕ∞)
```

Category `textbook`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/644.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/644.lean#L39).

## `Erdos644.erdos_644.variants.r_eq_three`

Proved here.

> Erdős, Fon-Der-Flaass, Kostochka, and Tuza [EFKT92] proved that $f(k, 3) = 2k$ for all $k \geq 1$.

```lean
theorem erdos_644.variants.r_eq_three (k : ℕ) (hk : 1 ≤ k) :
    Hypergraph.subfamilyTransversalBound k 3 2 = ((2 * k : ℕ) : ℕ∞)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/644.lean, line 73](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/644.lean#L73).

## `Erdos644.erdos_644.variants.r_eq_four`

Solved: stated here without proof.

> Erdős, Fon-Der-Flaass, Kostochka, and Tuza [EFKT92] proved that
> $f(k, 4) = \lceil \frac{3}{2}k \rceil$ for all $k \geq 2$.

```lean
theorem erdos_644.variants.r_eq_four (k : ℕ) (hk : 2 ≤ k) :
    Hypergraph.subfamilyTransversalBound k 4 2 = (((3 * k + 1) / 2 : ℕ) : ℕ∞)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/644.lean, line 86](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/644.lean#L86).

## `Erdos644.erdos_644.variants.r_eq_five`

Solved: stated here without proof.

> Erdős, Fon-Der-Flaass, Kostochka, and Tuza [EFKT92] proved that
> $f(k, 5) = \lceil \frac{5}{4}k \rceil$ for all $k \geq 3$.

```lean
theorem erdos_644.variants.r_eq_five (k : ℕ) (hk : 3 ≤ k) :
    Hypergraph.subfamilyTransversalBound k 5 2 = (((5 * k + 3) / 4 : ℕ) : ℕ∞)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/644.lean, line 95](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/644.lean#L95).

## `Erdos644.erdos_644.variants.r_eq_six`

Solved: stated here without proof.

> Erdős, Fon-Der-Flaass, Kostochka, and Tuza [EFKT92] proved that $f(k, 6) = k$ for all $k \geq 2$.

```lean
theorem erdos_644.variants.r_eq_six (k : ℕ) (hk : 2 ≤ k) :
    Hypergraph.subfamilyTransversalBound k 6 2 = (k : ℕ∞)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/644.lean, line 114](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/644.lean#L114).

## `Erdos644.erdos_644.variants.seven_eighths_upper_bound`

Solved: stated here without proof.

> Fon-Der-Flaass, Kostochka, and Woodall [FKW99] proved that
> $f(k, 7) \leq \lceil \frac{7}{8}k \rceil$ for all $k \geq 8$.

```lean
theorem erdos_644.variants.seven_eighths_upper_bound (k : ℕ) (hk : 8 ≤ k) :
    Hypergraph.subfamilyTransversalBound k 7 2 ≤ (((7 * k + 7) / 8 : ℕ) : ℕ∞)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/644.lean, line 123](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/644.lean#L123).

## `Erdos644.erdos_644.variants.four_m_lower_bound`

Solved: stated here without proof.

> Fon-Der-Flaass, Kostochka, and Woodall [FKW99] proved that $f(4m, 7) \geq 3m + 1$ for all
> $m \geq 4$.

```lean
theorem erdos_644.variants.four_m_lower_bound (m : ℕ) (hm : 4 ≤ m) :
    ((3 * m + 1 : ℕ) : ℕ∞) ≤ Hypergraph.subfamilyTransversalBound (4 * m) 7 2
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/644.lean, line 132](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/644.lean#L132).

## `Erdos644.erdos_644.parts.i`

Open: stated without proof.

> Let $f(k,r)$ be minimal such that if $A_1,A_2,\ldots$ is a family of sets, all of size $k$, such
> that for every collection of $r$ of the $A_is$ there is some pair $\{x,y\}$ which intersects all of
> the $A_j$, then there is some set of size $f(k,r)$ which intersects all of the sets $A_i$. Is it
> true that
>
> $$f(k,7)=(1+o(1))\frac{3}{4}k?$$

```lean
theorem erdos_644.parts.i :
    (fun k ↦ ((Hypergraph.subfamilyTransversalBound k 7 2).toNat : ℝ)) ~[atTop]
      (fun k ↦ (3 / 4 : ℝ) * k)
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/644.lean, line 144](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/644.lean#L144).

## `Erdos644.erdos_644.parts.ii`

Open: stated without proof.

> Is it true that for any $r\geq 3$ there exists some constant $c_r$ such that
>
> $$f(k,r)=(1+o(1))c_rk?$$

```lean
theorem erdos_644.parts.ii :
    ∀ r : ℕ, 3 ≤ r → ∃ c : ℝ, 0 < c ∧
    (fun k ↦ ((Hypergraph.subfamilyTransversalBound k r 2).toNat : ℝ)) ~[atTop]
      (fun k ↦ c * k)
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/644.lean, line 154](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/644.lean#L154).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/644.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/644.lean)
- [erdosproblems.com/644](https://www.erdosproblems.com/644)
