---
declaration: theorem
origin: cited
lean: ComplexityTheory.P_ne_NP
statement: formalized
---

# P versus NP

> Since $\mathsf{P} \subseteq \mathsf{NP}$, separating the classes requires a binary language in
> $\mathsf{NP}$ that no deterministic polynomial-time machine decides. For such a language,
> a polynomial-time verifier accepts exactly the positive instances given a suitable certificate
> of polynomially bounded length.
>
> The verifier takes a pair of binary strings. For an input of length $n$ and a certificate of
> length $m$, the encoded pair has length $6n + 3m + 1$
> (`BitstringEncoding.length_bitEncode_prod_bitstring`).
>
> *References:*
> - Stephen Cook,
>   [The P versus NP Problem](https://www.claymath.org/wp-content/uploads/2022/06/pvsnp.pdf), §1.
> - [Wikipedia](https://en.wikipedia.org/wiki/P_versus_NP_problem)
> - [The Clay Institute](https://www.claymath.org/millennium/p-vs-np/)

*Quoted from [FormalConjectures/Millennium/PvsNP.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Millennium/PvsNP.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 API statement, counted here but not shown.

## `ComplexityTheory.P_ne_NP`

Open: stated without proof.

> **P ≠ NP**:
>
> The conjecture that the complexity classes P and NP are not equal.

```lean
theorem P_ne_NP : P ≠ NP
```

Category `research open`; AMS [68 Computer science](../by-subject/part-02/68-computer-science/README.md). Declared in [FormalConjectures/Millennium/PvsNP.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Millennium/PvsNP.lean#L49).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Millennium/PvsNP.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Millennium/PvsNP.lean)
- [The P versus NP Problem](https://www.claymath.org/wp-content/uploads/2022/06/pvsnp.pdf)
