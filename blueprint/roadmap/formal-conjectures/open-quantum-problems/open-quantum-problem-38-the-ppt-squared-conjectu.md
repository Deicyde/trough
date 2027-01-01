---
declaration: theorem
origin: cited
lean: OpenQuantumProblem38.ppt_squared_conjecture, OpenQuantumProblem38.ppt_squared_conjecture.variants.dim_ten, OpenQuantumProblem38.ppt_squared_conjecture.variants.maps, OpenQuantumProblem38.ppt_squared_conjecture.variants.dim_twenty_one, OpenQuantumProblem38.ppt_squared_conjecture.variants.channel_square, OpenQuantumProblem38.ppt_squared_conjecture.variants.dim_two, OpenQuantumProblem38.ppt_squared_conjecture.variants.dim_three, OpenQuantumProblem38.ppt_squared_conjecture.variants.dim_four
statement: formalized
---

# Open Quantum Problem 38: The PPT-squared conjecture

> Two sources prepare independent states on $AB$ and $CD$, each positive under partial transpose
> (PPT). An outcome of a joint measurement on $BC$ leaves a conditional state on $AD$. The
> conjecture asserted that this state is always separable. The corresponding map conjecture
> asserted that the composition of any two PPT maps is entanglement breaking.
>
> Both unrestricted claims are false. OpenAI (2026), Theorems 1.2 and 1.3, constructs a pair
> of PPT maps on $M_{10}(\mathbb C)$ and a single trace-preserving PPT map on $M_{21}(\mathbb C)$
> whose respective composition and square are not entanglement breaking. In the state picture,
> the two normalized Choi matrices serve as sources and projection onto a maximally entangled
> vector on the middle systems produces the normalized Choi matrix of the composition.
> The two-map claim holds in equal dimensions two and three. Dimension four remains open.
>
> ## References
>
> - [Open Quantum Problem 38](https://oqp.iqoqi.oeaw.ac.at/the-ppt-squared-conjecture)
>   and [Formal Conjectures issue #3455](https://github.com/google-deepmind/formal-conjectures/issues/3455).
> - BIRS, *Operator Structures in Quantum Information Theory*, workshop report 12w5084 (2012),
>   [open problems session](https://www.birs.ca/workshops/2012/12w5084/report12w5084.pdf).
> - M. Christandl, A. Müller-Hermes and M. M. Wolf, *When do composed maps become entanglement
>   breaking?* (2019), [arXiv:1807.01266](https://arxiv.org/abs/1807.01266).
> - M. Kennedy, N. A. Manor and V. I. Paulsen, *Composition of PPT maps* (2018),
>   [arXiv:1710.08475](https://arxiv.org/abs/1710.08475).
> - L. Chen, Y. Yang and W. Tang, *The positive partial transpose conjecture for $n=3$* (2019),
>   [arXiv:1807.03636](https://arxiv.org/abs/1807.03636).
> - S. Singh and I. Nechita, *The PPT² conjecture holds for all Choi-type maps* (2022),
>   [arXiv:2011.03809](https://arxiv.org/abs/2011.03809).
> - OpenAI, *Entanglement with zero distillable secret key in local dimension ten* (2026),
>   [paper and scope of the Lean proofs](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/272.md).
> - T. S. Tomar, *The PPT-squared conjecture holds for spin-factor maps* (2026),
>   [Introduction](https://hexagonmath.org/pdf/2611.00386v1), for the status of dimension four.

*Quoted from [FormalConjectures/OpenQuantumProblems/38.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/38.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 8 research or textbook statements: 1 open and 7 solved. It also has 5 test statements and 7 API statements, counted here but not shown.

## `OpenQuantumProblem38.ppt_squared_conjecture`

Solved: stated here without proof.

> The original entanglement-swapping conjecture is false. A maximally entangled measurement
> on the middle systems of the dimension-ten Choi pair yields an entangled output, by
> `swappedUnnormalized_choiMatrix` and OpenAI, Theorem 1.2.

```lean
theorem ppt_squared_conjecture : ¬ PPTSwappingConjecture
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../by-subject/part-02/47-operator-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md), [94 Information and communication, circuits](../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/OpenQuantumProblems/38.lean, line 284](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/38.lean#L284).

## `OpenQuantumProblem38.ppt_squared_conjecture.variants.dim_ten`

Solved: stated here without proof.

> Two PPT maps on $M_{10}(\mathbb C)$ can have a non-entanglement-breaking composition
> (OpenAI, Theorem 1.2).

```lean
theorem ppt_squared_conjecture.variants.dim_ten : ¬ PPTCompositionConjecture 10 10 10
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../by-subject/part-02/47-operator-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md), [94 Information and communication, circuits](../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/OpenQuantumProblems/38.lean, line 290](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/38.lean#L290).

## `OpenQuantumProblem38.ppt_squared_conjecture.variants.maps`

Proved here.

> The two-map conjecture fails in general.

```lean
theorem ppt_squared_conjecture.variants.maps : ¬ ∀ a b c, PPTCompositionConjecture a b c
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../by-subject/part-02/47-operator-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md), [94 Information and communication, circuits](../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/OpenQuantumProblems/38.lean, line 295](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/38.lean#L295).

## `OpenQuantumProblem38.ppt_squared_conjecture.variants.dim_twenty_one`

Solved: stated here without proof.

> A trace-preserving PPT channel on $M_{21}(\mathbb C)$ can have a square that is not
> entanglement breaking (OpenAI, Theorem 1.3).

```lean
theorem ppt_squared_conjecture.variants.dim_twenty_one : ¬ PPTSquareConjecture 21
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../by-subject/part-02/47-operator-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md), [94 Information and communication, circuits](../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/OpenQuantumProblems/38.lean, line 301](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/38.lean#L301).

## `OpenQuantumProblem38.ppt_squared_conjecture.variants.channel_square`

Proved here.

> Even for trace-preserving maps, the channel square conjecture fails in general.

```lean
theorem ppt_squared_conjecture.variants.channel_square : ¬ ∀ d, PPTSquareConjecture d
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../by-subject/part-02/47-operator-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md), [94 Information and communication, circuits](../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/OpenQuantumProblems/38.lean, line 306](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/38.lean#L306).

## `OpenQuantumProblem38.ppt_squared_conjecture.variants.dim_two`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000125](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000125).

> The composition of two qubit PPT maps is entanglement breaking by the
> Peres–Horodecki separability criterion on $\mathbb C^2\otimes\mathbb C^2$.

```lean
theorem ppt_squared_conjecture.variants.dim_two : PPTCompositionConjecture 2 2 2
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../by-subject/part-02/47-operator-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md), [94 Information and communication, circuits](../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/OpenQuantumProblems/38.lean, line 313](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/38.lean#L313).

## `OpenQuantumProblem38.ppt_squared_conjecture.variants.dim_three`

Solved: stated here without proof.

> The two-map assertion holds on $M_3(\mathbb C)$ (Christandl–Müller-Hermes–Wolf and
> Chen–Yang–Tang).

```lean
theorem ppt_squared_conjecture.variants.dim_three : PPTCompositionConjecture 3 3 3
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../by-subject/part-02/47-operator-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md), [94 Information and communication, circuits](../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/OpenQuantumProblems/38.lean, line 319](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/38.lean#L319).

## `OpenQuantumProblem38.ppt_squared_conjecture.variants.dim_four`

Open: stated without proof.

> The composition of any two PPT maps on $M_4(\mathbb C)$ is entanglement breaking.

```lean
theorem ppt_squared_conjecture.variants.dim_four : PPTCompositionConjecture 4 4 4
```

Category `research open`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../by-subject/part-02/47-operator-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md), [94 Information and communication, circuits](../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/OpenQuantumProblems/38.lean, line 324](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/38.lean#L324).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OpenQuantumProblems/38.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/38.lean)
- [Open Quantum Problem 38](https://oqp.iqoqi.oeaw.ac.at/the-ppt-squared-conjecture)
