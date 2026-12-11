---
declaration: theorem
origin: cited
lean: ComplexityTheory.NP_ne_coNP, ComplexityTheory.P_eq_BPP, ComplexityTheory.coP_eq_P, ComplexityTheory.P_subset_NP, ComplexityTheory.P_subset_coNP, ComplexityTheory.P_subset_BPP
statement: formalized
---

# Relations between complexity classes

> This file states open conjectures and textbook facts about the relations between the complexity
> classes P, NP, coNP and BPP. The P versus NP problem is in
> `FormalConjectures.Millennium.PvsNP`.
>
> *References:*
> - [Wikipedia, P (complexity)](https://en.wikipedia.org/wiki/P_(complexity))
> - [Wikipedia, co-NP](https://en.wikipedia.org/wiki/Co-NP)
> - [Wikipedia, BPP (complexity)](https://en.wikipedia.org/wiki/BPP_(complexity))

*Quoted from [FormalConjectures/Wikipedia/ComplexityClasses.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/ComplexityClasses.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 6 research or textbook statements: 2 open and 4 textbook results.

## `ComplexityTheory.NP_ne_coNP`

Open: stated without proof.

> **NP ≠ coNP**:
>
> The conjecture that the complexity classes NP and coNP are not equal.

```lean
theorem NP_ne_coNP : NP ≠ coNP
```

Category `research open`; AMS [68 Computer science](../../by-subject/part-02/68-computer-science/README.md). Declared in [FormalConjectures/Wikipedia/ComplexityClasses.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/ComplexityClasses.lean#L43).

## `ComplexityTheory.P_eq_BPP`

Open: stated without proof.

> **P = BPP**:
>
> The conjecture that the complexity classes P and BPP are equal.

```lean
theorem P_eq_BPP : P = BPP
```

Category `research open`; AMS [68 Computer science](../../by-subject/part-02/68-computer-science/README.md). Declared in [FormalConjectures/Wikipedia/ComplexityClasses.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/ComplexityClasses.lean#L51).

## `ComplexityTheory.coP_eq_P`

Textbook result, stated without proof.

> The theorem that the set of complements of languages in P is itself P.
>
> This can be proven by observing that the boolean negation function is computable in polynomial time,
> and that compositions of poly-time computable functions are also poly-time computable.

```lean
theorem coP_eq_P :
    { L | Lᶜ ∈ P } = P
```

Category `textbook`; AMS [68 Computer science](../../by-subject/part-02/68-computer-science/README.md). Declared in [FormalConjectures/Wikipedia/ComplexityClasses.lean, line 60](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/ComplexityClasses.lean#L60).

## `ComplexityTheory.P_subset_NP`

Textbook result, stated without proof. A Lean proof is at [https://github.com/AItoBit/p-subset-np/blob/beaeee15c37af6efac518426e117861c00ff3acc/PSubsetNP.lean#L358](https://github.com/AItoBit/p-subset-np/blob/beaeee15c37af6efac518426e117861c00ff3acc/PSubsetNP.lean#L358).

> The theorem that P is a subset of NP.
>
> This can be proven by observing that for any language in P,
> we can construct a verifier that ignores the witness and simply runs the poly-time decider for the
> language.

```lean
theorem P_subset_NP :
    P ⊆ NP
```

Category `textbook`; AMS [68 Computer science](../../by-subject/part-02/68-computer-science/README.md). Declared in [FormalConjectures/Wikipedia/ComplexityClasses.lean, line 73](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/ComplexityClasses.lean#L73).

## `ComplexityTheory.P_subset_coNP`

Textbook result, proved here.

> The theorem that P is a subset of coNP.

```lean
theorem P_subset_coNP :
    P ⊆ coNP
```

Category `textbook`; AMS [68 Computer science](../../by-subject/part-02/68-computer-science/README.md). Declared in [FormalConjectures/Wikipedia/ComplexityClasses.lean, line 81](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/ComplexityClasses.lean#L81).

## `ComplexityTheory.P_subset_BPP`

Textbook result, stated without proof.

> The theorem that P is a subset of BPP.
>
> This can be proven by observing that for any language in P,
> we can construct a randomized decider that ignores the random bits
> and simply runs the poly-time decider for the language.

```lean
theorem P_subset_BPP :
    P ⊆ BPP
```

Category `textbook`; AMS [68 Computer science](../../by-subject/part-02/68-computer-science/README.md). Declared in [FormalConjectures/Wikipedia/ComplexityClasses.lean, line 96](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/ComplexityClasses.lean#L96).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/ComplexityClasses.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/ComplexityClasses.lean)
- [Wikipedia, P (complexity)](https://en.wikipedia.org/wiki/P_%28complexity%29)
