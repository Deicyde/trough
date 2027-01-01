---
declaration: theorem
origin: cited
lean: Erdos635.erdos_635.parts.i, Erdos635.erdos_635.parts.ii, Erdos635.erdos_635.variants.t_eq_one, Erdos635.erdos_635.variants.logarithmic_lower_bound
statement: formalized
---

# Erdős Problem 635

> *References:*
> - [erdosproblems.com/635](https://www.erdosproblems.com/635)
> - [Gu83] Guy, R., _A Miscellany of Erdős Problems_. Amer. Math. Monthly (1983), 118–120.
> - [Ru99] Ruzsa, I., _Erdős and the Integers_. J. Number Theory (1999), 115–163.
> - [El79] Elliott, P. D. T. A., _Probabilistic number theory. I_. Springer-Verlag (1979).
> - [Discussion](https://www.erdosproblems.com/forum/thread/635)

*Quoted from [FormalConjectures/ErdosProblems/635.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/635.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/635](https://www.erdosproblems.com/635).

The file states 4 research or textbook statements: 1 open and 3 solved. It also has 2 API statements, counted here but not shown.

## `Erdos635.erdos_635.parts.i`

Open: stated without proof.

> Let $t\geq 1$ and $A\subseteq \{1,\ldots,N\}$ be such that whenever $a,b\in A$ with
> $b-a\geq t$ we have $b-a\nmid b$. How large can $\lvert A\rvert$ be?

```lean
theorem erdos_635.parts.i : (fun (t : ℕ+) (N : ℕ) ↦ maxCard t N) = erdos_635.parts.i.answer
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/635.lean, line 70](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/635.lean#L70).

## `Erdos635.erdos_635.parts.ii`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000081&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000081&version=1).

> Is it true that $\lvert A\rvert \leq (\frac{1}{2}+o_t(1))N$?
>
> The second question has been resolved in the affirmative by ChatGPT-5.2 (prompted by Leeham);
> Tao has since observed that a positive answer also follows fairly quickly from an inequality
> due to Elliott [El79].

```lean
theorem erdos_635.parts.ii : ∀ t : ℕ, 1 ≤ t → ∀ ε : ℝ, 0 < ε → ∃ N₀ : ℕ, ∀ N ≥ N₀,
      ∀ A : Finset ℕ, A ⊆ Finset.Icc 1 N → IsAdmissible t A →
        (A.card : ℝ) ≤ (1 / 2 + ε) * N
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/635.lean, line 82](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/635.lean#L82).

## `Erdos635.erdos_635.variants.t_eq_one`

Proved here.

> Erdős observes that when $t=1$ the maximum possible is
> $\lvert A\rvert=\lfloor\frac{N+1}{2}\rfloor$, achieved by taking $A$ to be all odd numbers
> in $\{1,\ldots,N\}$. Pair consecutive numbers as $\{1,2\},\{3,4\},\ldots$, with the
> last odd number unpaired if necessary. Each pair contributes at most one element, since a
> difference of one divides the larger endpoint. The odd numbers attain the bound: a positive
> difference between odd numbers is even and cannot divide the odd larger endpoint.

```lean
theorem erdos_635.variants.t_eq_one (N : ℕ) : maxCard 1 N = (N + 1) / 2
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/635.lean, line 96](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/635.lean#L96).

## `Erdos635.erdos_635.variants.logarithmic_lower_bound`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000081&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000081&version=1).

> Erdős observes that when $t=2$ there exists such an $A$ with
> $\lvert A\rvert \geq \frac{N}{2}+c\log N$ for some constant $c>0$: take $A$ to be the union
> of all odd numbers together with numbers of the shape $2^k$ with $k$ odd.

```lean
theorem erdos_635.variants.logarithmic_lower_bound :
    ∃ c : ℝ, 0 < c ∧ ∃ N₀ : ℕ, ∀ N ≥ N₀, ∃ A : Finset ℕ,
      A ⊆ Finset.Icc 1 N ∧ IsAdmissible 2 A ∧
        (N : ℝ) / 2 + c * Real.log N ≤ A.card
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/635.lean, line 135](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/635.lean#L135).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/635.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/635.lean)
- [erdosproblems.com/635](https://www.erdosproblems.com/635)
