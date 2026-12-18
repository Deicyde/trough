---
declaration: theorem
origin: cited
lean: Arxiv.«1907.12482».every_ryser_design_type_one
statement: formalized
---

# The Ryser design conjecture

> A Ryser design on $v$ points has $v$ blocks, constant intersection size $\lambda$, and at
> least two block sizes, all greater than $\lambda$. The Ryser design conjecture asserts that
> every such design arises by retaining one block of a symmetric design and taking its symmetric
> difference with every other block.
>
> *References:*
> * T. D. Parulekar and S. S. Sane,
>   [Some results on the Ryser design conjecture](https://doi.org/10.1002/jcd.21699),
>   *Journal of Combinatorial Designs* **28** (2020), 349–357, Definitions 1.1–1.2.
> * [Author's text](https://arxiv.org/html/1907.12482v3)

*Quoted from [FormalConjectures/Arxiv/1907.12482/RyserDesign.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/1907.12482/RyserDesign.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 7 test statements, counted here but not shown.

## `Arxiv.«1907.12482».every_ryser_design_type_one`

Open: stated without proof.

> Every Ryser design is of Type-1.

```lean
theorem every_ryser_design_type_one :
    ∀ (v lam : ℕ) (D : Finset (Finset (Fin v))), IsRyserDesign lam D → IsTypeOne D
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [51 Geometry](../../by-subject/part-02/51-geometry/README.md). Declared in [FormalConjectures/Arxiv/1907.12482/RyserDesign.lean, line 116](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/1907.12482/RyserDesign.lean#L116).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/1907.12482/RyserDesign.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/1907.12482/RyserDesign.lean)
- [Some results on the Ryser design conjecture](https://doi.org/10.1002/jcd.21699)
