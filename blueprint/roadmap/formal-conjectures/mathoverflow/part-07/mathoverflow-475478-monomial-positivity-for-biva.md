---
declaration: theorem
origin: cited
lean: Mathoverflow475478.mathoverflow_475478, Mathoverflow475478.mathoverflow_475478.variants.monomial
statement: formalized
---

# Mathoverflow 475478: Monomial positivity for bivariate dual Jacobi-Trudi matrices

> Alan Sokal conjectured that replacing each elementary symmetric function $e_k$ in the dual
> Jacobi-Trudi matrix for a Schur function $s_\lambda$ by $e_k(x)e_k(y)$ gives a determinant that
> is nonnegative in the basis $m_\lambda(x)m_\mu(y)$. Richard Stanley proposed the stronger
> conjecture that the homomorphism $f$ defined by $f(e_k(z))=e_k(x)e_k(y)$ sends every monomial
> symmetric function to a monomial-positive function.
>
> We use finite sets of variables: for a fixed degree, taking sufficiently many variables gives
> the same coefficients as in the ring of symmetric functions. A separately symmetric polynomial
> is monomial-positive if and only if all of its monomial coefficients are nonnegative.
>
> *References:*
> - [mathoverflow/475478](https://mathoverflow.net/questions/475478).
> - Asked by [*Richard Stanley*](https://mathoverflow.net/users/2807/richard-stanley).
> - [AKOS25] R. Angarone, J. S. Kim, J. Oh and D. Soskin, *Hadamard products of dual
>   Jacobi-Trudi matrices*, [arXiv:2511.08969](https://arxiv.org/abs/2511.08969).

*Quoted from [FormalConjectures/Mathoverflow/475478.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/475478.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow475478.mathoverflow_475478`

Open: stated without proof.

> Sokal's conjecture: for every partition $\lambda$, the dual Jacobi-Trudi determinant with
> $e_k$ replaced by $e_k(x)e_k(y)$ has nonnegative coefficients.

```lean
theorem mathoverflow_475478 :
    ∀ (μ : YoungDiagram) (N : ℕ) (d : (Fin N ⊕ Fin N) →₀ ℕ),
      0 ≤ (dualJacobiTrudi N μ).coeff d
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Mathoverflow/475478.lean, line 62](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/475478.lean#L62).

## `Mathoverflow475478.mathoverflow_475478.variants.monomial`

Open: stated without proof.

> Stanley's stronger conjecture: the homomorphism sending $e_k(z)$ to $e_k(x)e_k(y)$ maps
> every monomial symmetric function to a monomial-positive function. The polynomial $P$ expresses
> $m_\mu$ in the elementary symmetric functions $e_1,\ldots,e_{n+1}$, which are algebraically
> independent in $n+1$ variables.

```lean
theorem mathoverflow_475478.variants.monomial :
    ∀ (n : ℕ) (μ : n.Partition),
      ∃ P : MvPolynomial (Fin (n + 1)) ℚ,
        aeval (fun k : Fin (n + 1) => esymm (Fin (n + 1)) ℚ (k.val + 1)) P =
          msymm (Fin (n + 1)) ℚ μ ∧
        ∀ (N : ℕ) (d : (Fin N ⊕ Fin N) →₀ ℕ),
          0 ≤ (aeval (fun k : Fin (n + 1) => elementaryProduct N (k.val + 1)) P).coeff d
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Mathoverflow/475478.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/475478.lean#L72).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/475478.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/475478.lean)
- [mathoverflow/475478](https://mathoverflow.net/questions/475478)
