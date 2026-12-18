---
declaration: theorem
origin: cited
lean: Erdos322.erdos_322, Erdos322.erdos_322.variants.hypothesis_K_star
statement: formalized
---

# Erdős Problem 322

> *References:*
> - [erdosproblems.com/322](https://www.erdosproblems.com/322)
> - [Er36] Erdős, Paul, *On the Representation of an Integer as the Sum of k k-th Powers*. J. London
>   Math. Soc. (1936), 133-136.
> - [Er65b] Erdős, Paul, *Some recent advances and current problems in number theory*. Lectures on
>   Modern Mathematics, Vol. III (1965), 196-244.
> - [Gu04] Guy, Richard K., *Unsolved problems in number theory*. (2004), xviii+437.
> - [Ma36] Mahler, Kurt, *Note on Hypothesis K of Hardy and Littlewood*. J. London Math. Soc. (1936),
>   136-138.

*Quoted from [FormalConjectures/ErdosProblems/322.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/322.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/322](https://www.erdosproblems.com/322).

The file states 2 research or textbook statements: 2 open.

## `Erdos322.erdos_322`

Open: stated without proof.

> Let $k\geq 3$ and $A\subset \mathbb{N}$ be the set of $k$th powers. What is the order of growth of $1_A^{(k)}(n)$, i.e. the number of representations of $n$ as the sum of $k$ many $k$th powers? Does there exist some $c>0$ and infinitely many $n$ such that
>
> $$1_A^{(k)}(n) >n^c?$$

```lean
theorem erdos_322 :
    ∀ k : ℕ, 3 ≤ k → ∃ c > (0 : ℝ),
      {n : ℕ | (n : ℝ) ^ c < representationCount k n}.Infinite
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/322.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/322.lean#L49).

## `Erdos322.erdos_322.variants.hypothesis_K_star`

Open: stated without proof.

> **Hardy and Littlewood's Hypothesis $K^*$.** For each $k\geq 3$, let $A$ be the set of
> positive $k$th powers. For all $\epsilon>0$ and all $N$,
>
> $$\sum_{n\leq N} 1_A^{(k)}(n)^2 \ll_{k,\epsilon} N^{1+\epsilon}.$$

```lean
theorem erdos_322.variants.hypothesis_K_star :
    ∀ k : ℕ, 3 ≤ k → ∀ ε > (0 : ℝ), ∃ C > (0 : ℝ), ∀ N : ℕ,
      (∑ n ∈ Finset.Icc 1 N, (representationCount k n : ℝ) ^ 2) ≤
        C * (N : ℝ) ^ (1 + ε)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/322.lean, line 60](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/322.lean#L60).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/322.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/322.lean)
- [erdosproblems.com/322](https://www.erdosproblems.com/322)
