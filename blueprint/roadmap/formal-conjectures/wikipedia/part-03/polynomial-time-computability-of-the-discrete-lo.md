---
declaration: theorem
origin: cited
lean: PolyTime.isPolyTime_discreteLogDecision
statement: formalized
---

# Polynomial-time computability of the discrete logarithm

> This file formalizes the open problem of whether the discrete logarithm problem
> in the multiplicative group of integers modulo a prime can be computed in
> polynomial time on a deterministic classical Turing machine.
>
> *References:*
> - [Wikipedia: Discrete logarithm](https://en.wikipedia.org/wiki/Discrete_logarithm)
> - [Wikipedia: List of unsolved problems in computer science](https://en.wikipedia.org/wiki/List_of_unsolved_problems_in_computer_science)

*Quoted from [FormalConjectures/Wikipedia/DiscreteLogarithm.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/DiscreteLogarithm.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `PolyTime.isPolyTime_discreteLogDecision`

Open: stated without proof.

> **The discrete logarithm problem**: Can the discrete logarithm decision problem in
> $(\mathbb{Z}/p\mathbb{Z})^\times$ be solved in polynomial time on a deterministic classical computer?
>
> *References:*
> - [Wikipedia: List of unsolved problems in computer science](https://en.wikipedia.org/wiki/List_of_unsolved_problems_in_computer_science#Polynomial_versus_nondeterministic-polynomial_time_for_specific_algorithmic_problems)
> - [Wikipedia: Discrete logarithm](https://en.wikipedia.org/wiki/Discrete_logarithm)

```lean
theorem isPolyTime_discreteLogDecision :
    IsPolyTime discreteLogDecision
```

Category `research open`; AMS [68 Computer science](../../by-subject/part-02/68-computer-science/README.md). Declared in [FormalConjectures/Wikipedia/DiscreteLogarithm.lean, line 63](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/DiscreteLogarithm.lean#L63).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/DiscreteLogarithm.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/DiscreteLogarithm.lean)
- [Wikipedia: Discrete logarithm](https://en.wikipedia.org/wiki/Discrete_logarithm)
