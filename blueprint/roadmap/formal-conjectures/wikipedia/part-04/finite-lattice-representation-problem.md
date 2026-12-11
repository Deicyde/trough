---
declaration: theorem
origin: cited
lean: FiniteLatticeRepresentationProblem.finite_lattice_representation_problem, FiniteLatticeRepresentationProblem.finite_lattice_representation_problem.variants.upper_interval
statement: formalized
---

# Finite lattice representation problem

> Grätzer and Schmidt (1963) showed that algebraic lattices coincide up to isomorphism with
> congruence lattices of universal algebras. Restricting to finite carriers asks if every finite
> nonempty lattice $L$ can be realized as $\operatorname{Con}(A)$ for a finite algebra $A$.
>
> This module formalises the equivalent subgroup-interval formulation established by Pálfy and
> Pudlák [PP80]: every finite nonempty lattice $L$ arises as $\operatorname{Con}(A)$ for a finite
> algebra $A$ precisely when every finite nonempty lattice $L$ embeds isomorphically onto a subgroup
> interval $[H, K]$ inside $\operatorname{Sub}(G)$ for a finite group $G$, or equivalently onto an
> upper subgroup interval $[H, \top]$.
>
> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/Finite_lattice_representation_problem)
> - [Wikipedia](https://en.wikipedia.org/wiki/List_of_unsolved_problems_in_mathematics#Algebra)
> - [PP80] P. P. Pálfy and P. Pudlák, *Congruence lattices of finite algebras and intervals in
>   subgroup lattices of finite groups*, Algebra Universalis **11** (1980), no. 1, 22–27,
>   [DOI 10.1007/BF02483080](https://doi.org/10.1007/BF02483080).

*Quoted from [FormalConjectures/Wikipedia/FiniteLatticeRepresentationProblem.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/FiniteLatticeRepresentationProblem.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 4 test statements and 1 API statement, counted here but not shown.

## `FiniteLatticeRepresentationProblem.finite_lattice_representation_problem`

Open: stated without proof.

> **Finite lattice representation problem** (Pálfy–Pudlák subgroup-interval form [PP80]). Is
> every finite nonempty lattice $L$ order-isomorphic to `Set.Icc H K` inside $\operatorname{Sub}(G)$
> for some finite group $G$? Lean's `Lattice` typeclass permits an empty carrier, so `[Nonempty L]`
> is included to match standard mathematical lattices.

```lean
theorem finite_lattice_representation_problem :
    ∀ (L : Type) [Lattice L] [Finite L] [Nonempty L], IsSubgroupLatticeInterval L
```

Category `research open`; AMS [06 Order, lattices, ordered algebraic structures](../../by-subject/part-01/06-order-lattices-ordered-algebraic-structures/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/FiniteLatticeRepresentationProblem.lean, line 163](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/FiniteLatticeRepresentationProblem.lean#L163).

## `FiniteLatticeRepresentationProblem.finite_lattice_representation_problem.variants.upper_interval`

Open: stated without proof.

> **Upper-interval variant** ([PP80]; see `isSubgroupLatticeInterval_iff_exists_Icc_top`). Is
> every finite nonempty lattice $L$ order-isomorphic to the overgroup interval `Set.Icc H ⊤` for
> some finite group $G$ and subgroup $H \le G$? (Stated in [PP80] rather than on Wikipedia.)

```lean
theorem finite_lattice_representation_problem.variants.upper_interval :
    ∀ (L : Type) [Lattice L] [Finite L] [Nonempty L],
      ∃ (G : Type) (_ : Group G) (_ : Finite G) (H : Subgroup G),
        Nonempty (L ≃o Set.Icc H ⊤)
```

Category `research open`; AMS [06 Order, lattices, ordered algebraic structures](../../by-subject/part-01/06-order-lattices-ordered-algebraic-structures/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/FiniteLatticeRepresentationProblem.lean, line 171](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/FiniteLatticeRepresentationProblem.lean#L171).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/FiniteLatticeRepresentationProblem.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/FiniteLatticeRepresentationProblem.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Finite_lattice_representation_problem)
