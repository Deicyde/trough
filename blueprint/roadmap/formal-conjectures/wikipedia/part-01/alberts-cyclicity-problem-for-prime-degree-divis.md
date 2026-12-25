---
declaration: theorem
origin: cited
lean: AlbertCyclicityProblem.degree_two_isCyclicDivisionAlgebra, AlbertCyclicityProblem.wedderburn_albert_degree_three_cyclic, AlbertCyclicityProblem.albert_cyclicity_problem, AlbertCyclicityProblem.albert_cyclicity_problem.variants.char_zero
statement: formalized
---

# Albert's cyclicity problem for prime-degree division algebras

> Over a base field $K$, let $D$ be a finite-dimensional central division $K$-algebra of degree $n$,
> so $\dim_K D = n^2$. By [GS17, Proposition 2.5.2], $D$ is a *cyclic algebra* over $K$ precisely
> when $D$ embeds a cyclic Galois field extension $L / K$ of degree $[L : K] = n$.
>
> Every central division algebra of degree $2$ (a quaternion division algebra) is cyclic, and
> Wedderburn [We21] and Albert [Al39, Chapter XI] proved that every central division algebra of
> degree $3$ is cyclic. By contrast, Albert constructed non-cyclic division algebras of composite
> degree $4$. Albert's cyclicity problem asks whether every prime-degree central division algebra
> with degree $p \ge 5$ over an arbitrary base field $K$ must be cyclic.
>
> *References:*
> - [Wikipedia: Brauer group](https://en.wikipedia.org/wiki/Brauer_group#Cyclic_algebras)
> - [We21] J. H. M. Wedderburn, *On division algebras*, Trans. Amer. Math. Soc. **22** (1921),
>   129–135.
> - [Al39] A. A. Albert, *Structure of Algebras*, AMS Colloquium Publications **24**, Amer. Math.
>   Soc., 1939.
> - [GS17] P. Gille and T. Szamuely, *Central Simple Algebras and Galois Cohomology*, 2nd ed.,
>   Cambridge Studies in Advanced Mathematics **165**, Cambridge Univ. Press, 2017.

*Quoted from [FormalConjectures/Wikipedia/AlbertCyclicityProblem.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/AlbertCyclicityProblem.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 2 open, 1 solved and 1 textbook result. It also has 2 test statements and 1 API statement, counted here but not shown.

## `AlbertCyclicityProblem.degree_two_isCyclicDivisionAlgebra`

Textbook result, proved here.

> Every central division $K$-algebra of degree $2$ ($\dim_K D = 4$, i.e. a quaternion division
> algebra) is cyclic [Al39].

```lean
theorem degree_two_isCyclicDivisionAlgebra
    (K D : Type) [Field K] [DivisionRing D] [Algebra K D]
    [Algebra.IsCentral K D] [FiniteDimensional K D]
    (hdim : Module.finrank K D = 4) :
    IsCyclicDivisionAlgebra K D
```

Category `textbook`; AMS [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md), [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md). Declared in [FormalConjectures/Wikipedia/AlbertCyclicityProblem.lean, line 97](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/AlbertCyclicityProblem.lean#L97).

## `AlbertCyclicityProblem.wedderburn_albert_degree_three_cyclic`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000156](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000156).

> **Wedderburn–Albert degree-$3$ theorem**: every central division $K$-algebra of degree $3$
> ($\dim_K D = 9$) is cyclic (proved by Wedderburn [We21] for $\operatorname{char} K \neq 3$ and
> by Albert [Al39, Chapter XI] in characteristic $3$).

```lean
theorem wedderburn_albert_degree_three_cyclic
    (K D : Type) [Field K] [DivisionRing D] [Algebra K D]
    [Algebra.IsCentral K D] [FiniteDimensional K D]
    (hdim : Module.finrank K D = 9) :
    IsCyclicDivisionAlgebra K D
```

Category `research solved`; AMS [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md), [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md). Declared in [FormalConjectures/Wikipedia/AlbertCyclicityProblem.lean, line 141](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/AlbertCyclicityProblem.lean#L141).

## `AlbertCyclicityProblem.albert_cyclicity_problem`

Open: stated without proof.

> **Albert's cyclicity problem**: is every prime-degree central division $K$-algebra $D$ with
> prime degree $p \ge 5$ ($\dim_K D = p^2$) a cyclic division algebra?

```lean
theorem albert_cyclicity_problem :
    ∀ (p : ℕ), p.Prime → 5 ≤ p →
      ∀ (K D : Type) [Field K] [DivisionRing D] [Algebra K D]
        [Algebra.IsCentral K D] [FiniteDimensional K D],
        Module.finrank K D = p ^ 2 → IsCyclicDivisionAlgebra K D
```

Category `research open`; AMS [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md), [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md). Declared in [FormalConjectures/Wikipedia/AlbertCyclicityProblem.lean, line 151](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/AlbertCyclicityProblem.lean#L151).

## `AlbertCyclicityProblem.albert_cyclicity_problem.variants.char_zero`

Open: stated without proof.

> Characteristic-zero specialization of `albert_cyclicity_problem` [GS17] (not stated
> separately on Wikipedia): is every prime-degree central division $K$-algebra with prime degree
> $p \ge 5$ and $\operatorname{char} K = 0$ cyclic? Compare also
> `SymbolLengthMilnorKTheory.symbol_length_problem.variants.degree_two_isLeast` for the single-symbol
> question over $\mathbb{C}(x_1, x_2)$.

```lean
theorem albert_cyclicity_problem.variants.char_zero :
    ∀ (p : ℕ), p.Prime → 5 ≤ p →
      ∀ (K D : Type) [Field K] [CharZero K] [DivisionRing D] [Algebra K D]
        [Algebra.IsCentral K D] [FiniteDimensional K D],
        Module.finrank K D = p ^ 2 → IsCyclicDivisionAlgebra K D
```

Category `research open`; AMS [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md), [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md). Declared in [FormalConjectures/Wikipedia/AlbertCyclicityProblem.lean, line 164](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/AlbertCyclicityProblem.lean#L164).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/AlbertCyclicityProblem.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/AlbertCyclicityProblem.lean)
- [Wikipedia: Brauer group](https://en.wikipedia.org/wiki/Brauer_group#Cyclic_algebras)
