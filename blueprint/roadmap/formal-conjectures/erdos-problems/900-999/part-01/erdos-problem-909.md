---
declaration: theorem
origin: cited
lean: Erdos909.erdos_909, Erdos909.erdos_909.variants.one
statement: formalized
---

# Erdős Problem 909

> *References:*
> - [erdosproblems.com/909](https://www.erdosproblems.com/909)
> - [AnKe67] Anderson, R. D. and Keisler, J. E., *An example in dimension theory*. Proc. Amer.
>   Math. Soc. (1967), 709--713.

*Quoted from [FormalConjectures/ErdosProblems/909.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/909.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/909](https://www.erdosproblems.com/909).

The file states 2 research or textbook statements: 2 solved.

## `Erdos909.erdos_909`

Solved: stated here without proof.

> Let $n\geq 2$. Is there a space $S$ of dimension $n$ such that $S^2$ also has dimension $n$?
>
> The space of rational points in Hilbert space has this property for $n=1$. This was proved for
> general $n$ by Anderson and Keisler [AnKe67].
>
> Dimension is the small inductive dimension `smallInductiveDimension`. The space $S$ is required
> to be separable and metrizable, as are the examples of [AnKe67]; on such spaces the small
> inductive dimension agrees with the large inductive and the covering dimensions.

```lean
theorem erdos_909 :
    ∀ n : ℕ, 2 ≤ n → ∃ (S : Type) (_ : TopologicalSpace S),
      MetrizableSpace S ∧ SeparableSpace S ∧
        smallInductiveDimension S = n ∧ smallInductiveDimension (S × S) = n
```

Category `research solved`; AMS [54 General topology](../../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/ErdosProblems/909.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/909.lean#L46).

## `Erdos909.erdos_909.variants.one`

Solved: stated here without proof.

> The case $n = 1$: the space of rational points in Hilbert space has dimension $1$, and so does its
> square.

```lean
theorem erdos_909.variants.one :
    smallInductiveDimension erdosSpace = 1 ∧
      smallInductiveDimension (erdosSpace × erdosSpace) = 1
```

Category `research solved`; AMS [54 General topology](../../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/ErdosProblems/909.lean, line 62](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/909.lean#L62).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/909.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/909.lean)
- [erdosproblems.com/909](https://www.erdosproblems.com/909)
