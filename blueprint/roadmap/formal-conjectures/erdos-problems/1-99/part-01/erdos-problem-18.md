---
declaration: theorem
origin: cited
lean: Erdos18.factorial_isPractical, Erdos18.erdos_18a, Erdos18.erdos_18b, Erdos18.erdos_18c, Erdos18.erdos_18_upper_bound, Erdos18.erdos_18_vose
statement: formalized
---

# Erdős Problem 18

> *Reference:*
> * [erdosproblems.com/18](https://www.erdosproblems.com/18)
> * [ErGr80] Erdős, P. and Graham, R. L. (1980). Old and New Problems and Results in Combinatorial Number
> Theory. Monographies de L'Enseignement Mathématique, 28. Université de Genève. (See the
> sections on Egyptian fractions or practical numbers).
> * [Er81h] Erdős, P., *Some problems and results on additive and multiplicative number theory*.
>   Analytic number theory (Philadelphia, Pa., 1980) (1981), 171–182.
> * [Vo85] Vose, Michael D., Egyptian fractions. Bull. London Math. Soc. (1985), 21-24.

*Quoted from [FormalConjectures/ErdosProblems/18.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/18.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/18](https://www.erdosproblems.com/18).

The file states 6 research or textbook statements: 3 open, 2 solved and 1 textbook result. It also has 9 test statements, counted here but not shown.

## `Erdos18.factorial_isPractical`

Textbook result, proved here.

> $h(n!)$ is well-defined since $n!$ is practical for $n ≥ 1$.

```lean
theorem factorial_isPractical (n : ℕ) : Nat.IsPractical n.factorial
```

Category `textbook`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/18.lean, line 184](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/18.lean#L184).

## `Erdos18.erdos_18a`

Open: stated without proof.

> **Conjecture 1.**
> Are there infinitely many practical numbers $m$ such that $h(m) < (\log \log m)^{O(1)}$?
>
> More precisely: does there exist a constant $C > 0$ such that for infinitely many
> practical numbers $m$, we have $h(m) < (\log \log m)^C$?
>
> Erdős [Er81h] offered \$250 for a proof or disproof of this question.

```lean
theorem erdos_18a :
    ∃ C : ℝ, 0 < C ∧ ∃ᶠ m in atTop, Nat.IsPractical m ∧
      (practicalH m : ℝ) < (log (log m)) ^ C
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/18.lean, line 238](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/18.lean#L238).

## `Erdos18.erdos_18b`

Open: stated without proof.

> **Conjecture 2.**
> Is it true that $h(n!) < n^{o(1)}$? That is, for all $\varepsilon > 0$,
> is $h(n!) < n^\varepsilon$ for sufficiently large $n$?

```lean
theorem erdos_18b :
    ∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, (practicalH n.factorial : ℝ) < (n : ℝ) ^ ε
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/18.lean, line 249](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/18.lean#L249).

## `Erdos18.erdos_18c`

Open: stated without proof.

> **Conjecture 3.**
> Or perhaps even $h(n!) < (\log n)^{O(1)}$?

```lean
theorem erdos_18c :
    ∃ C : ℝ, 0 < C ∧ ∀ᶠ n : ℕ in atTop, (practicalH n.factorial : ℝ) < (log n) ^ C
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/18.lean, line 258](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/18.lean#L258).

## `Erdos18.erdos_18_upper_bound`

Solved: stated here; a Lean proof is at [https://github.com/linrock/math-proofs/blob/b246a4165f55ada0614aa2b85c8bc6381522e808/erdos-18/Solution.lean#L31](https://github.com/linrock/math-proofs/blob/b246a4165f55ada0614aa2b85c8bc6381522e808/erdos-18/Solution.lean#L31).

> **Erdős's Theorem.**
> Erdős proved that $h(n!) < n$ for all $n \ge 1$.

```lean
theorem erdos_18_upper_bound :
    ∀ᶠ n : ℕ in atTop, practicalH (Nat.factorial n) < n
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/18.lean, line 299](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/18.lean#L299).

## `Erdos18.erdos_18_vose`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000040](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000040).

> **Vose's Theorem.**
> Vose proved the existence of infinitely many practical numbers $m$ such that
> $h(m) \ll (\log m)^{1/2}$. This gives a positive answer to a weaker form of Conjecture 1.

```lean
theorem erdos_18_vose :
    ∃ C : ℝ, 0 < C ∧ ∃ᶠ m in atTop, Nat.IsPractical m ∧
      (practicalH m : ℝ) < C * (log m) ^ (1 / 2 : ℝ)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/18.lean, line 310](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/18.lean#L310).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/18.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/18.lean)
- [erdosproblems.com/18](https://www.erdosproblems.com/18)
