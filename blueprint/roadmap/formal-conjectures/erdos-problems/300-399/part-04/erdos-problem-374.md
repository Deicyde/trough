---
declaration: theorem
origin: cited
lean: Erdos374.erdos_374.variants.prime_no_rep, Erdos374.erdos_374.variants.D_empty_above_six, Erdos374.erdos_374.parts.i, Erdos374.erdos_374.parts.ii
statement: formalized
---

# Erdős Problem 374

> *References:*
> - [erdosproblems.com/374](https://www.erdosproblems.com/374)
> - [ErGr76] Erdős, P. and Graham, R. L., On products of factorials.
>   Bull. Inst. Math. Acad. Sinica (1976), 337–355.
> - [LSS14] Luca, F. and Saradha, N. and Shorey, T. N., Squares and factorials in
>   products of factorials. Monatsh. Math. (2014), 385–400.

*Quoted from [FormalConjectures/ErdosProblems/374.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/374.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/374](https://www.erdosproblems.com/374).

The file states 4 research or textbook statements: 2 open and 2 solved. It also has 16 API statements, counted here but not shown.

## `Erdos374.erdos_374.variants.prime_no_rep`

Proved here.

> No $D_k$ contains a prime. Studied by Erdős and Graham [ErGr76].

```lean
theorem erdos_374.variants.prime_no_rep {p k : ℕ} (hp : Nat.Prime p) : ¬ HasRepresentation p k
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/374.lean, line 124](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/374.lean#L124).

## `Erdos374.erdos_374.variants.D_empty_above_six`

Proved here.

> $D_k=\emptyset$ for $k>6$. Studied by Erdős and Graham [ErGr76].

```lean
theorem erdos_374.variants.D_empty_above_six {k : ℕ} (hk : 6 < k) : D k = ∅
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/374.lean, line 311](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/374.lean#L311).

## `Erdos374.erdos_374.parts.i`

Open: stated without proof.

> For any $m\in \mathbb{N}$, let $F(m)$ be the minimal $k\geq 2$ (if it exists) such
> that there are $a_1\lt \cdots \lt a_k=m$ with $a_1!\cdots a_k!$ a square.
> Let $D_k=\{ m : F(m)=k\}$. What is the order of growth of
> $\lvert D_k\cap\{1,\ldots,n\}\rvert$ for $3\leq k\leq 6$?

```lean
theorem erdos_374.parts.i :
    let growth : ℕ → ℕ → ℝ := erdos_374.parts.i.answer
    ∀ k, 3 ≤ k → k ≤ 6 →
      (fun n => (countD k n : ℝ)) =Θ[Filter.atTop] growth k
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/374.lean, line 341](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/374.lean#L341).

## `Erdos374.erdos_374.parts.ii`

Open: stated without proof.

> Is it true that $\lvert D_6\cap \{1,\ldots,n\}\rvert \gg n$?

```lean
theorem erdos_374.parts.ii : PositiveLowerDensitySix
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/374.lean, line 349](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/374.lean#L349).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/374.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/374.lean)
- [erdosproblems.com/374](https://www.erdosproblems.com/374)
