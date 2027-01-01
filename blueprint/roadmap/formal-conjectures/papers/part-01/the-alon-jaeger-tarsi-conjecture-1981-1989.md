---
declaration: theorem
origin: cited
lean: AlonJaegerTarsiConjecture.alon_jaeger_tarsi_conjecture, AlonJaegerTarsiConjecture.alon_jaeger_tarsi_conjecture.variants.prime_field, AlonJaegerTarsiConjecture.alon_jaeger_tarsi_conjecture.variants.f5
statement: formalized
---

# The Alon–Jaeger–Tarsi conjecture (1981 / 1989)

> *References:*
> * [Ja81] Jaeger, F. (1981). "On graphic-minimal spaces." *Ann. Discrete Math.* 8, pp. 123–126.
> * [AT89] Alon, N. and Tarsi, M. (1989). "A nowhere-zero point in linear mappings."
>   *Combinatorica* 9(4), pp. 393–395.
> * [Al99] Alon, N. (1999). "Combinatorial Nullstellensatz."
>   *Combin. Probab. Comput.* 8(1–2), pp. 7–29.
> * [NP25] Nagy, J. and Pach, P. P. (2025). "The Alon–Jaeger–Tarsi conjecture via group ring
>   identities." *J. Eur. Math. Soc.* (published online first, DOI 10.4171/JEMS/1640).
>
> The Alon–Jaeger–Tarsi conjecture asserts that for every finite field $\mathbb{F}$ of size
> at least $4$ and every nonsingular $n \times n$ matrix $A$ over $\mathbb{F}$, there exists
> a nowhere-zero vector $x \in \mathbb{F}^n$ such that $Ax$ is also nowhere-zero.
> Alon and Tarsi [AT89] proved the conjecture for all non-prime finite fields (whenever
> $|\mathbb{F}| = p^k$ with $k \ge 2$), and Nagy and Pach [NP25] proved it for all finite
> fields with $|\mathbb{F}| > 61$ and $|\mathbb{F}| \neq 79$. The conjecture remains open
> for small prime fields $\mathbb{F}_p$ (starting with $p = 5$) in arbitrary dimension $n$.

*Quoted from [FormalConjectures/Paper/AlonJaegerTarsiConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/AlonJaegerTarsiConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 open. It also has 5 test statements, counted here but not shown.

## `AlonJaegerTarsiConjecture.alon_jaeger_tarsi_conjecture`

Open: stated without proof.

> **The Alon–Jaeger–Tarsi conjecture (1981 / 1989).**
>
> For every finite field $\mathbb{F}$ with $|\mathbb{F}| \ge 4$ and every nonsingular
> $n \times n$ matrix $A$ over $\mathbb{F}$, there exists a vector $x \in \mathbb{F}^n$
> such that neither $x$ nor $Ax$ has a zero coordinate.

```lean
theorem alon_jaeger_tarsi_conjecture :
    ∀ (F : Type) [Field F] [Fintype F], 4 ≤ Fintype.card F →
      ∀ (n : ℕ) (A : Matrix (Fin n) (Fin n) F), IsUnit A.det → HasNowhereZeroPair A
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Paper/AlonJaegerTarsiConjecture.lean, line 63](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/AlonJaegerTarsiConjecture.lean#L63).

## `AlonJaegerTarsiConjecture.alon_jaeger_tarsi_conjecture.variants.prime_field`

Open: stated without proof.

> **Prime-field form of the Alon–Jaeger–Tarsi conjecture.**
>
> Because Alon and Tarsi [AT89] established the conjecture for all non-prime finite fields,
> the open heart of the conjecture is the case of prime fields $\mathbb{F}_p$ with $p \ge 5$.

```lean
theorem alon_jaeger_tarsi_conjecture.variants.prime_field :
    ∀ (p : ℕ) [Fact p.Prime], 5 ≤ p →
      ∀ (n : ℕ) (A : Matrix (Fin n) (Fin n) (ZMod p)),
        IsUnit A.det → HasNowhereZeroPair A
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Paper/AlonJaegerTarsiConjecture.lean, line 75](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/AlonJaegerTarsiConjecture.lean#L75).

## `AlonJaegerTarsiConjecture.alon_jaeger_tarsi_conjecture.variants.f5`

Open: stated without proof.

> **The $\mathbb{F}_5$ case of the Alon–Jaeger–Tarsi conjecture.**
>
> The smallest open field for the Alon–Jaeger–Tarsi conjecture is $\mathbb{F}_5$.

```lean
theorem alon_jaeger_tarsi_conjecture.variants.f5 :
    ∀ (n : ℕ) (A : Matrix (Fin n) (Fin n) (ZMod 5)),
      IsUnit A.det → HasNowhereZeroPair A
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Paper/AlonJaegerTarsiConjecture.lean, line 87](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/AlonJaegerTarsiConjecture.lean#L87).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/AlonJaegerTarsiConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/AlonJaegerTarsiConjecture.lean)
