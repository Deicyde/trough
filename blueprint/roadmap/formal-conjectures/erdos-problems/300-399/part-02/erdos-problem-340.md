---
declaration: theorem
origin: cited
lean: Erdos340.erdos_340, Erdos340.erdos_340.variants.isTheta, Erdos340.erdos_340.variants.third, Erdos340.erdos_340.variants.sub_hasPosDensity, Erdos340.erdos_340.variants._22_mem_sub, Erdos340.erdos_340.variants._33_mem_sub, Erdos340.erdos_340.variants.all_mem_sub, Erdos340.erdos_340.variants.cofinite_sub, Erdos340.erdos_340.variants.co_density_zero_sub
statement: formalized
---

# Erdős Problem 340

> *Reference:* [erdosproblems.com/340](https://www.erdosproblems.com/340)

*Quoted from [FormalConjectures/ErdosProblems/340.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/340.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/340](https://www.erdosproblems.com/340).

The file states 9 research or textbook statements: 7 open, 1 solved and 1 textbook result. It also has 10 test statements, counted here but not shown.

## `Erdos340.erdos_340`

Open: stated without proof.

> Let $A = \{1, 2, 4, 8, 13, 21, 31, 45, 66, 81, 97, \ldots\}$ be the greedy Sidon sequence:
> we begin with $1$ and iteratively include the next smallest integer that preserves the
> Sidon property (i.e. there are no non-trivial solutions to $a + b = c + d$). What is the
> order of growth of $A$? Is it true that $|A \cap \{1, \ldots, N\}| \gg N^{1/2 - \varepsilon}$
> for all $\varepsilon > 0$ and large $N$?

```lean
theorem erdos_340 (ε : ℝ) (hε : ε > 0) :
    (fun n : ℕ ↦ √n / n ^ ε) =O[atTop]
      fun n : ℕ ↦ ((Set.range greedySidon ∩ Set.Icc 1 n).ncard : ℝ)
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/340.lean, line 80](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/340.lean#L80).

## `Erdos340.erdos_340.variants.isTheta`

Open: stated without proof.

> What is the order of growth of $A$?
> Here we ask for the order of the counting function $|A \cap \{1, \ldots, N\}|$.

```lean
theorem erdos_340.variants.isTheta :
    (fun n : ℕ ↦ ((Set.range greedySidon ∩ Set.Icc 1 n).ncard : ℝ)) =Θ[atTop]
      erdos_340.variants.isTheta.answer
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/340.lean, line 92](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/340.lean#L92).

## `Erdos340.erdos_340.variants.third`

Textbook result, stated without proof.

> It is trivial that this sequence grows at least like $\gg N^{1/3}$.

```lean
theorem erdos_340.variants.third (ε : ℝ) (hε : ε > 0) :
    (fun n : ℕ ↦ (n : ℝ) ^ ((1 : ℝ) / 3)) =O[atTop]
      fun n : ℕ ↦ ((Set.range greedySidon ∩ Set.Icc 1 n).ncard : ℝ)
```

Category `textbook`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/340.lean, line 101](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/340.lean#L101).

## `Erdos340.erdos_340.variants.sub_hasPosDensity`

Open: stated without proof.

> Erdős and Graham [ErGr80] also asked about the difference set $A - A$ and whether this has
> positive density.
>
> [ErGr80] Erdős, P. and Graham, R., Old and new problems and results in combinatorial number
> theory. Monographies de L'Enseignement Mathematique (1980).

```lean
theorem erdos_340.variants.sub_hasPosDensity :
    Set.HasPosDensity (Set.range greedySidon - Set.range greedySidon)
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/340.lean, line 114](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/340.lean#L114).

## `Erdos340.erdos_340.variants._22_mem_sub`

Proved here.

> Erdős and Graham [ErGr80] also asked about the difference set $A - A$ and whether this
> contains $22$, which it does.
>
> [ErGr80] Erdős, P. and Graham, R., Old and new problems and results in combinatorial number
> theory. Monographies de L'Enseignement Mathematique (1980).

```lean
theorem erdos_340.variants._22_mem_sub :
    22 ∈ Set.range greedySidon - Set.range greedySidon
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/340.lean, line 126](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/340.lean#L126).

## `Erdos340.erdos_340.variants._33_mem_sub`

Open: stated without proof.

> The smallest integer which is unknown to be in $A - A$ is $33$.

```lean
theorem erdos_340.variants._33_mem_sub :
    33 ∈ Set.range greedySidon - Set.range greedySidon
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/340.lean, line 136](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/340.lean#L136).

## `Erdos340.erdos_340.variants.all_mem_sub`

Open: stated without proof.

> It may be true that all or almost all integers are in $A - A$.
> This is the version with all integers.

```lean
theorem erdos_340.variants.all_mem_sub :
    ∀ z : ℤ, ∃ i j : ℕ, (greedySidon i : ℤ) - greedySidon j = z
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/340.lean, line 145](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/340.lean#L145).

## `Erdos340.erdos_340.variants.cofinite_sub`

Open: stated without proof.

> It may be true that all or almost all integers are in $A - A$.

```lean
theorem erdos_340.variants.cofinite_sub :
    ∀ᶠ n in cofinite, n ∈ Set.range greedySidon - Set.range greedySidon
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/340.lean, line 174](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/340.lean#L174).

## `Erdos340.erdos_340.variants.co_density_zero_sub`

Open: stated without proof.

> It may be true that all or almost all integers are in $A - A$.

```lean
theorem erdos_340.variants.co_density_zero_sub :
    ∃ S : Set ℕ, S.HasDensity 0 ∧ ∀ n ∈ Sᶜ, n ∈ Set.range greedySidon - Set.range greedySidon
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/340.lean, line 182](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/340.lean#L182).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/340.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/340.lean)
- [erdosproblems.com/340](https://www.erdosproblems.com/340)
