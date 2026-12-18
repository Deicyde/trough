---
declaration: theorem
origin: cited
lean: Erdos37.erdos_37, Erdos37.erdos_37.variants.ruzsa_lower, Erdos37.erdos_37.variants.ruzsa_sharp
statement: formalized
---

# Erdős Problem 37

> *References:*
> - [erdosproblems.com/37](https://www.erdosproblems.com/37)
> - [Er56] Erdős, P., *Problems and results in additive number theory*. Colloque sur la Théorie des
>   Nombres, Bruxelles, 1955 (1956), 127-137.
> - [Er61] Erdős, Paul, *Some unsolved problems*. Magyar Tud. Akad. Mat. Kutató Int. Közl. (1961),
>   221-254.
> - [Er73] Erdős, P., *Problems and results on combinatorial number theory*. A survey of
>   combinatorial theory (Proc. Internat. Sympos., Colorado State Univ., Fort Collins, Colo., 1971)
>   (1973), 117-138.
> - [ErGr80] Erdős, P. and Graham, R., *Old and new problems and results in combinatorial number
>   theory*. Monographies de L'Enseignement Mathematique (1980).
> - [Ru87] Ruzsa, I., *Essential Components*. Proc. London Math. Soc. (1987), 38-56.

*Quoted from [FormalConjectures/ErdosProblems/37.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/37.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/37](https://www.erdosproblems.com/37).

The file states 3 research or textbook statements: 3 solved.

## `Erdos37.erdos_37`

Solved: stated here without proof.

> We say that $A\subset \mathbb{N}$ is an essential component if $d_s(A+B)>d_s(B)$ for every
> $B\subset \mathbb{N}$ with $0\lt d_s(B)<1$ where $d_s$ is the Schnirelmann density.
>
> Can a lacunary set $A\subset\mathbb{N}$ be an essential component?
>
> The answer is no by Ruzsa [Ru87], who proved that if $A$ is an essential component then there
> exists some constant $c>0$ such that $\lvert A\cap \{1,\ldots,N\}\rvert \geq (\log N)^{1+c}$
> for all large $N$. Furthermore, Ruzsa proves that this is best possible, in that for any $c>0$
> there exists an essential component $A$ for which $\lvert A\cap \{1,\ldots,N\}\rvert \leq
> (\log N)^{1+c}$ for all large $N$.
>
> See also [1146](https://www.erdosproblems.com/1146) for whether $\{2^m3^n\}$ is an essential
> component.
>
> As in Problem 1146, the sumset convention adjoins zero to both sets; this avoids making
> non-essentiality automatic whenever the original set omits zero.

```lean
theorem erdos_37 : ¬ ∃ a : ℕ → ℕ, StrictMono a ∧ IsLacunary a ∧ (Set.range a).IsEssentialComponent
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/37.lean, line 63](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/37.lean#L63).

## `Erdos37.erdos_37.variants.ruzsa_lower`

Solved: stated here without proof.

> Ruzsa [Ru87] proved that if $A$ is an essential component then there exists some constant $c>0$
> such that $\lvert A\cap \{1,\ldots,N\}\rvert \geq (\log N)^{1+c}$ for all large $N$.

```lean
theorem erdos_37.variants.ruzsa_lower (A : Set ℕ) (hA : A.IsEssentialComponent) :
    ∃ c : ℝ, 0 < c ∧ ∀ᶠ N : ℕ in atTop,
      Real.log N ^ (1 + c) ≤ ((A ∩ Set.Icc 1 N).ncard : ℝ)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/37.lean, line 71](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/37.lean#L71).

## `Erdos37.erdos_37.variants.ruzsa_sharp`

Solved: stated here without proof.

> Ruzsa [Ru87] proved that for any $c>0$ there exists an essential component $A$ for which
> $\lvert A\cap \{1,\ldots,N\}\rvert \leq (\log N)^{1+c}$ for all large $N$.

```lean
theorem erdos_37.variants.ruzsa_sharp (c : ℝ) (hc : 0 < c) :
    ∃ A : Set ℕ, A.IsEssentialComponent ∧ ∀ᶠ N : ℕ in atTop,
      ((A ∩ Set.Icc 1 N).ncard : ℝ) ≤ Real.log N ^ (1 + c)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/37.lean, line 81](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/37.lean#L81).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/37.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/37.lean)
- [erdosproblems.com/37](https://www.erdosproblems.com/37)
