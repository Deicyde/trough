---
declaration: theorem
origin: cited
lean: ModularIsomorphismProblemOddPrime.modular_isomorphism_problem_odd_prime
statement: formalized
---

# Modular isomorphism problem for odd primes

> Let $p$ be a prime and let $G$ be a finite $p$-group. The modular isomorphism problem asks whether
> the group algebra $\mathbb{F}_p[G]$ determines $G$ up to isomorphism: if $H$ is another finite
> $p$-group and $\mathbb{F}_p[G] \cong \mathbb{F}_p[H]$ as $\mathbb{F}_p$-algebras, must $G \cong H$?
>
> García-Lucas, Margolis and del Río disproved the problem for $p = 2$ by exhibiting non-isomorphic
> groups of order $2^9 = 512$ with isomorphic modular group algebras. For every odd prime the problem
> remains open. Tuzzolo proved the positive answer for odd primes when the groups have exponent $p$
> and nilpotency class less than $p$.
>
> *References:*
> - [Bra63] R. Brauer, *Representations of finite groups*, Lectures on Modern Mathematics, Vol. I,
>   Wiley, 1963, Problem 2*.
> - [Pas65] D. S. Passman, *The group algebras of groups of order $p^4$ over a modular field*,
>   Michigan Math. J. **12** (1965), 405–415.
> - [Mar22] L. Margolis, *The modular isomorphism problem: a survey*, Jahresber. Dtsch. Math.-Ver.
>   **124** (2022), 157–196.
> - [GLMdR22] Á. García-Lucas, L. Margolis and Á. del Río, *Non-isomorphic $2$-groups with
>   isomorphic modular group algebras*, J. Reine Angew. Math. **783** (2022), 269–274.
> - [Tuz26] D. Tuzzolo, *Short Jennings series and the modular isomorphism problem*,
>   arXiv:2610.40868, 2026.
>
> *AMS classification:* 20C05, 16S34, 20D15.

*Quoted from [FormalConjectures/Paper/ModularIsomorphismProblemOddPrime.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/ModularIsomorphismProblemOddPrime.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 5 test statements, counted here but not shown.

## `ModularIsomorphismProblemOddPrime.modular_isomorphism_problem_odd_prime`

Open: stated without proof.

> Does the modular group algebra determine a finite $p$-group of odd order? For an odd prime $p$ and
> finite $p$-groups $G$ and $H$, does an isomorphism $\mathbb{F}_p[G] \cong \mathbb{F}_p[H]$ of
> $\mathbb{F}_p$-algebras imply that $G$ and $H$ are isomorphic?

```lean
theorem modular_isomorphism_problem_odd_prime :
    ∀ (p : ℕ), p.Prime → p ≠ 2 →
      ∀ (G H : Type) [Group G] [Group H] [Fintype G] [Fintype H],
        IsPGroup p G → IsPGroup p H →
          Nonempty (MonoidAlgebra (ZMod p) G ≃ₐ[ZMod p] MonoidAlgebra (ZMod p) H) →
            Nonempty (G ≃* H)
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Paper/ModularIsomorphismProblemOddPrime.lean, line 115](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/ModularIsomorphismProblemOddPrime.lean#L115).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/ModularIsomorphismProblemOddPrime.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/ModularIsomorphismProblemOddPrime.lean)
