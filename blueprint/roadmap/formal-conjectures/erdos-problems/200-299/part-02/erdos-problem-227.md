---
declaration: theorem
origin: cited
lean: Erdos227.erdos_227, Erdos227.limit_mem_Icc, Erdos227.tendsto_maxTerm_div_maxModulus_polynomial
statement: formalized
---

# Erdős Problem 227

> *References:*
> - [erdosproblems.com/227](https://www.erdosproblems.com/227)
> - [ClHa64] Clunie, J. and Hayman, W. K., *The maximum term of a power series*.
>   J. Analyse Math. **12** (1964), 143–186.
>   [DOI](https://doi.org/10.1007/BF02807433)

*Quoted from [FormalConjectures/ErdosProblems/227.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/227.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/227](https://www.erdosproblems.com/227).

The file states 3 research or textbook statements: 1 solved and 2 textbook results. It also has 1 test statement, counted here but not shown.

## `Erdos227.erdos_227`

Solved: stated here without proof.

> Let $f=\sum_{n=0}^\infty a_nz^n$ be an entire function which is not a polynomial.
> Is it true that if
>
> $$\lim_{r\to\infty}\frac{\max_n\lvert a_nr^n\rvert}
> {\max_{\lvert z\rvert=r}\lvert f(z)\rvert}$$
>
> exists then it must be $0$?
>
> This was disproved in general by Clunie and Hayman [ClHa64], who showed that the limit
> can take any value in $[0,1/2]$.

```lean
theorem erdos_227 : ¬ Statement
```

Category `research solved`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/227.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/227.lean#L53).

## `Erdos227.limit_mem_Icc`

Textbook result, proved here.

> For every entire function, any limit of $\mu(r)/M(r)$ lies in $[0,1]$.

```lean
theorem limit_mem_Icc {f : ℂ → ℂ} (hf : Differentiable ℂ f) {L : ℝ}
    (h : Tendsto (fun r => maxTerm f r / maxModulus f r) atTop (𝓝 L)) : L ∈ Set.Icc 0 1
```

Category `textbook`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/227.lean, line 58](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/227.lean#L58).

## `Erdos227.tendsto_maxTerm_div_maxModulus_polynomial`

Textbook result, proved here.

> For a nonzero polynomial, $\mu(r)/M(r)$ tends to $1$.

```lean
theorem tendsto_maxTerm_div_maxModulus_polynomial (p : ℂ[X]) (hp : p ≠ 0) :
    Tendsto (fun r => maxTerm (fun z => p.eval z) r / maxModulus (fun z => p.eval z) r)
      atTop (𝓝 1)
```

Category `textbook`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/227.lean, line 64](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/227.lean#L64).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/227.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/227.lean)
- [erdosproblems.com/227](https://www.erdosproblems.com/227)
