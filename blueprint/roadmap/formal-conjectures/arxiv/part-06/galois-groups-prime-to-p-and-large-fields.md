---
declaration: theorem
origin: cited
lean: Arxiv.«2610.41843».galois_prime_to_p_large
statement: formalized
---

# Galois groups prime to $p$ and large fields

> A field $K$ is *large* (in the sense of Pop) if every smooth algebraic curve over $K$ with a
> $K$-rational point has infinitely many $K$-rational points. Jarden proved that $K$ is large when
> its absolute Galois group is a pro-$p$ group, that is, when every finite Galois extension of $K$
> has degree a power of $p$. Johnson conjectures the complementary statement: if $p$ is prime to the
> absolute Galois group of $K$, that is, $p$ divides the degree of no finite Galois extension of
> $K$, then $K$ is large. The conjecture would imply the expected classification of stable fields of
> positive characteristic.
>
> To state it, a smooth curve is replaced by an affine curve given by a standard smooth $K$-algebra
> of relative dimension one. Every smooth curve with a $K$-point has such an affine open
> neighbourhood of that point, so this is equivalent to the definition above.
>
> *Reference:* [arxiv/2610.41843](https://arxiv.org/abs/2610.41843)
> **A conjecture on Galois groups and large fields**
> by *Will Johnson*

*Quoted from [FormalConjectures/Arxiv/2610.41843/GaloisGroupsAndLargeFields.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2610.41843/GaloisGroupsAndLargeFields.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2610.41843».galois_prime_to_p_large`

Open: stated without proof.

> **Johnson's conjecture.** Let $p$ be a prime and let $K$ be a field such that $p$ divides the degree
> of no finite Galois extension of $K$. Then $K$ is large: every affine smooth curve over $K$ with a
> $K$-rational point has infinitely many $K$-rational points.

```lean
theorem galois_prime_to_p_large (p : ℕ) (hp : p.Prime) (K : Type u) [Field K]
    (hK : ∀ (L : Type u) [Field L] [Algebra K L] [FiniteDimensional K L] [IsGalois K L],
      ¬ p ∣ Module.finrank K L)
    (A : Type u) [CommRing A] [Algebra K A] [Algebra.IsStandardSmoothOfRelativeDimension 1 K A]
    (hA : Nonempty (A →ₐ[K] K)) :
    Infinite (A →ₐ[K] K)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md), [14 Algebraic geometry](../../by-subject/part-01/14-algebraic-geometry/README.md). Declared in [FormalConjectures/Arxiv/2610.41843/GaloisGroupsAndLargeFields.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2610.41843/GaloisGroupsAndLargeFields.lean#L53).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2610.41843/GaloisGroupsAndLargeFields.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2610.41843/GaloisGroupsAndLargeFields.lean)
- [arxiv/2610.41843](https://arxiv.org/abs/2610.41843)
