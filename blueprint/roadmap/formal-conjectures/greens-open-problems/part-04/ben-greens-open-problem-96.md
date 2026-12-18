---
declaration: theorem
origin: cited
lean: Green96.green_96, Green96.green_96.variants.finite_union_independent
statement: formalized
---

# Ben Green's Open Problem 96

> *References:*
> - [Gr24] [Green, Ben. "100 open problems." (2024).](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.96)
> - [KK07] Kahane, J.-P. and Katznelson, Y., *Entiers aléatoires, ensembles de Sidon, densité dans
>   le groupe de Bohr et ensembles d'analyticité*. Note, with an abridged English version (2007).
>   [arXiv:0705.4261](https://arxiv.org/abs/0705.4261)
> - [KK08] Kahane, J.-P. and Katznelson, Y., *Entiers aléatoires et analyse harmonique*.
>   J. Anal. Math. 105 (2008), 363--378.
> - [Pi83] Pisier, G., *Arithmetic characterizations of Sidon sets*.
>   Bull. Amer. Math. Soc. (N.S.) 8 (1983), no. 1, 87--89.
> - [Le26] Lewko, M., *The Sidon Decomposition Problem in Abelian Groups of Bounded Torsion*.
>   [arXiv:2606.06669](https://arxiv.org/abs/2606.06669) (2026).

*Quoted from [FormalConjectures/GreensOpenProblems/96.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/GreensOpenProblems/96.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Green96.green_96`

Open: stated without proof.

> Is every set $\Lambda \subset \mathbb{Z}$ either a Sidon set, or a set of analyticity?
>
> This is the Dichotomy Problem. As [Gr24] stresses, "Sidon" is the harmonic-analysis notion:
> $\Lambda$ is Sidon if and only if $A(\Lambda) = c_0(\Lambda)$, and $\Lambda$ is a set of analyticity
> if only analytic functions $F$ act on $A(\Lambda)$. We use the definition of [KK07]: "$\Lambda$ is a
> set of analyticity if only analytic functions operate in $A(\Lambda)$, that is, every function $F$
> defined on $\mathbb{R}$ such that $F \circ \varphi \in A(\Lambda)$ for every real-valued
> $\varphi \in A(\Lambda)$ is analytic in some neighborhood of $0$." No set is both: [KK07] notes that
> Sidon sets are not sets of analyticity. For more on the problem [Gr24] recommends [KK08].

```lean
theorem green_96 : ∀ Λ : Set ℤ, IsSidon Λ ∨ IsSetOfAnalyticity Λ
```

Category `research open`; AMS [42 Harmonic analysis on Euclidean spaces](../../by-subject/part-02/42-harmonic-analysis-on-euclidean-spaces/README.md), [43 Abstract harmonic analysis](../../by-subject/part-02/43-abstract-harmonic-analysis/README.md). Declared in [FormalConjectures/GreensOpenProblems/96.lean, line 90](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/GreensOpenProblems/96.lean#L90).

## `Green96.green_96.variants.finite_union_independent`

Open: stated without proof.

> [Gr24] also asks: "a beautiful open question is whether every Sidon subset of $\mathbb{Z}$ (in the
> commutative harmonic analysis sense) is a finite union of independent sets, that is to say sets
> $A \subset \mathbb{Z}$, all of whose finite subset sums are distinct (for example, the powers of
> two)." Green notes that [Pi83] showed that $S \subset \mathbb{Z}$ is Sidon if and only if there is a
> $\delta > 0$ such that every finite $S' \subset S$ contains an independent set $A$ with
> $|A| \geq \delta |S'|$. This characterisation needs $0 \notin S$, since the only independent subset
> of $S' = \{0\}$ is empty; it is stated for sets not containing $0$ in [Le26, Theorem 1.1], where
> independent sets are called quasi-independent (no nontrivial sum with coefficients in
> $\{-1, 0, 1\}$ vanishes, which is the same condition).
>
> We assume $0 \notin \Lambda$: no independent set contains $0$, while $\{0\}$ is a Sidon set, so
> without this hypothesis the answer would be no for a trivial reason.

```lean
theorem green_96.variants.finite_union_independent :
    ∀ Λ : Set ℤ, (0 : ℤ) ∉ Λ → IsSidon Λ →
      ∃ (n : ℕ) (A : Fin n → Set ℤ), (∀ i, IsIndependent (A i)) ∧ Λ = ⋃ i, A i
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [42 Harmonic analysis on Euclidean spaces](../../by-subject/part-02/42-harmonic-analysis-on-euclidean-spaces/README.md), [43 Abstract harmonic analysis](../../by-subject/part-02/43-abstract-harmonic-analysis/README.md). Declared in [FormalConjectures/GreensOpenProblems/96.lean, line 116](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/GreensOpenProblems/96.lean#L116).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/GreensOpenProblems/96.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/GreensOpenProblems/96.lean)
- [Green, Ben. "100 open problems." (2024).](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.96)
