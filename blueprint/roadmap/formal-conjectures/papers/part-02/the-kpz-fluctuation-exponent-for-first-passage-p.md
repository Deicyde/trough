---
declaration: theorem
origin: cited
lean: FppFluctuationExponent.fpp_fluctuation_exponent_conjecture
statement: formalized
---

# The KPZ fluctuation exponent for first-passage percolation on $\mathbb{Z}^2$

> First-passage percolation assigns i.i.d. nonnegative weights to the edges of a lattice and studies
> the induced random metric. On the nearest-neighbour graph of $\mathbb{Z}^2$, the first-passage time
> $T(u,v)$ is the infimum of the total weight of a walk from $u$ to $v$. Hammersley and Welsh
> introduced the model in 1965. The subadditive ergodic theorem gives linear growth of
> $T((0,0),(n,0))$. The open problem is the size of the fluctuations about that mean.
>
> Physicists predict that the fluctuations lie in the Kardar–Parisi–Zhang universality class. In
> two dimensions the predicted fluctuation exponent is $\chi = 1/3$, so
>
> $$\operatorname{Var} T((0,0),(n,0)) = n^{2/3+o(1)}.$$
>
> Auffinger, Damron and Hanson record this prediction in Section 3.1 of their survey and ask, in
> Question 13, for a proof that $\chi = 1/3$ when $d = 2$. The meaning of the asymptotic is not
> unique. The statement below uses the logarithmic form
>
> $$\lim_{n\to\infty} \frac{\log \operatorname{Var} T((0,0),(n,0))}{\log n} = \frac{2}{3}.$$
>
> The edge weights are i.i.d. exponential random variables of rate $1$. This law is continuous, so a
> minimizing walk exists almost surely, and it satisfies the moment hypotheses of the known variance
> bounds.
>
> ## Known bounds
> - Kesten proved $\operatorname{Var} T((0,0),(n,0)) = O(n)$.
> - Newman and Piza, and for exponential weights Pemantle and Peres, proved a lower bound of order
>   $\log n$.
> - Benjamini, Kalai and Schramm, and later Benaïm and Rossignol, proved
>   $\operatorname{Var} T((0,0),(n,0)) = O(n/\log n)$ for a class of laws that includes the
>   exponential. Damron, Hanson and Sosoe extended the sublinear bound.
> - The same $2/3$ exponent is known in directed last-passage models that are believed to share the
>   KPZ class. For undirected first-passage percolation the exponent remains open, including the
>   weaker claim $\chi < 1/2$.
>
> *References:*
> - [HW65] Hammersley, J. M. and Welsh, D. J. A., *First-passage percolation, subadditive processes,
>   stochastic networks, and generalized renewal theory*, Bernoulli–Bayes–Laplace Anniversary Volume,
>   Springer, 1965, 61–110.
> - [Kes93] Kesten, H., *On the speed of convergence in first-passage percolation*, Ann. Appl. Probab.
>   3 (1993), 296–338.
> - [NP95] Newman, C. M. and Piza, M. S. T., *Divergence of shape fluctuations in two dimensions*,
>   Ann. Probab. 23 (1995), 977–1005.
> - [BKS03] Benjamini, I., Kalai, G. and Schramm, O., *First passage percolation has sublinear
>   distance variance*, Ann. Probab. 31 (2003), 1970–1978.
> - [[ADH17]](https://arxiv.org/abs/1511.03262) Auffinger, A., Damron, M. and Hanson, J., *50 years of first-passage percolation*,
>   University Lecture Series 68, Amer. Math. Soc., 2017. arXiv:1511.03262.
> - [DHS15] Damron, M., Hanson, J. and Sosoe, P., *Sublinear variance in first-passage percolation
>   for general distributions*, Probab. Theory Related Fields 163 (2015), 223–258.

*Quoted from [FormalConjectures/Paper/FppFluctuationExponentConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/FppFluctuationExponentConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 6 test statements and 22 API statements, counted here but not shown.

## `FppFluctuationExponent.fpp_fluctuation_exponent_conjecture`

Open: stated without proof.

> **KPZ fluctuation exponent for first-passage percolation on $\mathbb{Z}^2$.**
> Equip the edges of the nearest-neighbour lattice with i.i.d. exponential weights of rate $1$.
> Then the variance of the first-passage time from $(0,0)$ to $(n,0)$ satisfies
>
> $$\lim_{n\to\infty} \frac{\log \operatorname{Var} T((0,0),(n,0))}{\log n} = \frac{2}{3}.$$
>
> This is the prediction $\chi = 1/3$ recorded in [[ADH17](https://arxiv.org/abs/1511.03262), Section 3.1, Question 13].

```lean
theorem fpp_fluctuation_exponent_conjecture :
    Tendsto (fun n : ℕ => Real.log (axialVariance n) / Real.log n) atTop (𝓝 (2 / 3))
```

Category `research open`; AMS [60 Probability theory and stochastic processes](../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/Paper/FppFluctuationExponentConjecture.lean, line 357](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/FppFluctuationExponentConjecture.lean#L357).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/FppFluctuationExponentConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/FppFluctuationExponentConjecture.lean)
- [\[ADH17\]](https://arxiv.org/abs/1511.03262)
