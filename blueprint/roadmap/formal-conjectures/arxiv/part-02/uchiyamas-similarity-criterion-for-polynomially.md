---
declaration: theorem
origin: cited
lean: Arxiv.«1901.03883».uchiyama_criterion_polynomially_bounded
statement: formalized
---

# Uchiyama's similarity criterion for polynomially bounded operators

> Let $S$ be the unilateral shift on the Hardy space $H^2$ and let $h_\lambda(z) =
> 1/(1 - \bar\lambda z)$ be the reproducing kernels. Uchiyama's criterion: let $T$ be a contraction
> on a Hilbert space $H$ and let $X : H \to H^2$ be a quasiaffinity (injective with dense range)
> with $XT = SX$. If $\|X^* h_\lambda\| \ge c (1 - |\lambda|^2)^{-1/2}$ for some $c > 0$ and all
> $|\lambda| < 1$, then $T$ is similar to $S$. Gamal' shows that this fails for power bounded
> operators and says that it remains open whether it holds for polynomially bounded operators.
>
> We model $H^2$ by its space of Taylor coefficients $\ell^2(\mathbb{N})$. Then $S$ is the right
> shift, $h_\lambda$ has coefficients $\bar\lambda^n$, and
> $\|X^* h_\lambda\| = \sup_{\|x\| \le 1} |\sum_n (Xx)_n \lambda^n|$.
>
> *References:*
> - [arXiv:1901.03883](https://arxiv.org/abs/1901.03883)
> - [On power bounded operators with holomorphic eigenvectors. II](https://doi.org/10.14232/actasm-020-283-1)
>   by *Maria F. Gamal'*, Acta Sci. Math. (Szeged) 86 (2020), 549–562

*Quoted from [FormalConjectures/Arxiv/1901.03883/PolynomiallyBoundedUchiyama.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/1901.03883/PolynomiallyBoundedUchiyama.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«1901.03883».uchiyama_criterion_polynomially_bounded`

Open: stated without proof.

> Does Uchiyama's criterion hold for polynomially bounded operators? Let $T$ be polynomially
> bounded on $H$ and let $X : H \to H^2$ be a quasiaffinity with $XT = SX$. If
> $\|X^* h_\lambda\| \ge c (1 - |\lambda|^2)^{-1/2}$ for some $c > 0$ and all $|\lambda| < 1$, is
> $T$ similar to $S$?

```lean
theorem uchiyama_criterion_polynomially_bounded :
    ∀ (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
      (T : H →L[ℂ] H) (X : H →L[ℂ] H2),
      PolyBounded T → Function.Injective X → DenseRange X → ShiftIntertwines T X →
      (∃ c > 0, ∀ l : ℂ, ‖l‖ < 1 → ∃ x : H, ‖x‖ ≤ 1 ∧
        c / Real.sqrt (1 - ‖l‖ ^ 2) ≤ ‖∑' n, X x n * l ^ n‖) →
      ∃ Y : H ≃L[ℂ] H2, ShiftIntertwines T Y
```

Category `research open`; AMS [47 Operator theory](../../by-subject/part-02/47-operator-theory/README.md). Declared in [FormalConjectures/Arxiv/1901.03883/PolynomiallyBoundedUchiyama.lean, line 66](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/1901.03883/PolynomiallyBoundedUchiyama.lean#L66).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/1901.03883/PolynomiallyBoundedUchiyama.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/1901.03883/PolynomiallyBoundedUchiyama.lean)
- [arXiv:1901.03883](https://arxiv.org/abs/1901.03883)
