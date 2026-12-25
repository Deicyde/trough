---
declaration: theorem
origin: cited
lean: MixedLogitVanishingDerivatives.unique_vanishing_order
statement: formalized
---

# Vanishing derivatives of mixed-logit shares

> Bajari, Fox, Kim, and Ryan conjecture that for $A>1$, the function
> $g_A(c)=e^c/(A+e^c)$ has a zero derivative at $c=0$ at at most one positive order.
> We state the equivalent assertion for the integer polynomials
> $P_0(X)=X$ and $P_{n+1}(X)=X(1-X)P_n'(X)$.
>
> `Real.iteratedDeriv_exp_div` proves that $g_A^{(n)}(0)=P_n(1/(1+A))$.
> The change of variables $x=1/(1+A)$ maps $A>1$ onto $0\lt x<1/2$, as proved by
> `Real.one_div_one_add_mem_Ioo` and `Real.exists_one_div_one_add_eq`.
> The source selects a good with minimum intercept among at least two inside goods.
> This gives $A>1$; conversely, every $A>1$ occurs with two equal intercepts
> $-\log(A-1)$.
>
> ## References
>
> * P. Bajari, J. T. Fox, K. Kim, and S. P. Ryan,
>   *The Random Coefficients Logit Model Is Identified*
>   ([September 2010 author manuscript](https://hdl.handle.net/1721.1/101264)),
>   Appendix A.3, equation (15), footnote 16, printed p. 18 (PDF p. 19).

*Quoted from [FormalConjectures/Paper/MixedLogitVanishingDerivatives.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/MixedLogitVanishingDerivatives.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 API statement, counted here but not shown.

## `MixedLogitVanishingDerivatives.unique_vanishing_order`

Open: stated without proof.

> **Bajari–Fox–Kim–Ryan's vanishing-derivative conjecture.** At any real
> $0\lt x<1/2$, two positive-order sigmoid derivative polynomials can vanish together only if
> their orders agree. The endpoint $x=1/2$ is excluded because both $P_2$ and $P_4$ vanish there.

```lean
theorem unique_vanishing_order (x : ℝ) (hx : x ∈ Set.Ioo (0 : ℝ) (1 / 2))
    (m n : ℕ) (hm : 1 ≤ m) (hn : 1 ≤ n)
    (hmx : Polynomial.aeval x (Polynomial.sigmoidDerivPoly m) = 0)
    (hnx : Polynomial.aeval x (Polynomial.sigmoidDerivPoly n) = 0) : m = n
```

Category `research open`; AMS [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md), [26 Real functions](../../by-subject/part-01/26-real-functions/README.md). Declared in [FormalConjectures/Paper/MixedLogitVanishingDerivatives.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/MixedLogitVanishingDerivatives.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/MixedLogitVanishingDerivatives.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/MixedLogitVanishingDerivatives.lean)
- [September 2010 author manuscript](https://hdl.handle.net/1721.1/101264)
