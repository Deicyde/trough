---
declaration: theorem
origin: cited
lean: Erdos327.erdos_327.parts.i, Erdos327.erdos_327.parts.ii, Erdos327.erdos_327.variants.eventual_density
statement: formalized
---

# Erdős Problem 327

> *References:*
> - [erdosproblems.com/327](https://www.erdosproblems.com/327)
> - [ErGr80] Erdős, P. and Graham, R. L., *Old and new problems and results in combinatorial
>   number theory*. Monographies de L'Enseignement Mathématique (1980).

*Quoted from [FormalConjectures/ErdosProblems/327.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/327.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/327](https://www.erdosproblems.com/327).

The file states 3 research or textbook statements: 3 open. It also has 2 test statements, counted here but not shown.

## `Erdos327.erdos_327.parts.i`

Open: stated without proof.

> Suppose $A\subseteq \{1,\ldots,N\}$ is such that if $a,b\in A$ and $a\neq b$ then
> $a+b\nmid ab$. Can $A$ be 'substantially more' than the odd numbers?
>
> Here this means that a fixed positive density improvement over $1/2$ is possible
> for arbitrarily large $N$.

```lean
theorem erdos_327.parts.i : Question1Weak
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/327.lean, line 66](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/327.lean#L66).

## `Erdos327.erdos_327.parts.ii`

Open: stated without proof.

> What if $a,b\in A$ with $a\neq b$ implies $a+b\nmid 2ab$? Must $\lvert A\rvert=o(N)$?

```lean
theorem erdos_327.parts.ii : Question2
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/327.lean, line 73](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/327.lean#L73).

## `Erdos327.erdos_327.variants.eventual_density`

Open: stated without proof.

> Does the first condition allow a fixed positive density improvement over $1/2$
> for every sufficiently large $N$?

```lean
theorem erdos_327.variants.eventual_density : Question1
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/327.lean, line 79](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/327.lean#L79).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/327.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/327.lean)
- [erdosproblems.com/327](https://www.erdosproblems.com/327)
