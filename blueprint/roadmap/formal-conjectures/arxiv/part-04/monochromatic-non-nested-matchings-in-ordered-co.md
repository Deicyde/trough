---
declaration: theorem
origin: cited
lean: Arxiv.«2511.02892».ramsey_non_nested, Arxiv.«2511.02892».ramsey_non_nested.variants.three_mul_sub_one
statement: formalized
---

# Monochromatic non-nested matchings in ordered complete graphs

> Order the vertices of the complete graph $K_m$ as $1, 2, \dots, m$. Two independent edges $ij$
> and $st$ with $i < j$ and $s < t$ are *nested* if $i < s < t < j$ or $s < i < j < t$. A matching
> is *non-nested* if no two of its edges are nested.
>
> We write the edge with endpoints $i < j$ as the pair `(i, j)`.
>
> *References:*
> - J. Barát, *Non-nested matching*, Problem 1.1 in A. Onderko (ed.), *Open problems of the 33rd
>   Workshop on Cycles and Colourings*, [arXiv:2511.02892](https://arxiv.org/abs/2511.02892) (2025).
> - J. Barát, A. Gyárfás and G. Tóth, *Monochromatic spanning trees and matchings in ordered
>   complete graphs*, J. Graph Theory 105 (4) (2024), 523–541.
>   [arXiv:2210.10135](https://arxiv.org/abs/2210.10135)
> - J. Barát, A. Freschi and G. Tóth, *Matchings avoiding ordered patterns*,
>   [arXiv:2512.15461](https://arxiv.org/abs/2512.15461) (2025).

*Quoted from [FormalConjectures/Arxiv/2511.02892/NonNestedMatching.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2511.02892/NonNestedMatching.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 5 test statements, counted here but not shown.

## `Arxiv.«2511.02892».ramsey_non_nested`

Open: stated without proof.

> Determine the smallest $m$ such that in every $2$-colouring of the edges of the ordered
> complete graph $K_m$ there is a monochromatic non-nested matching of size $n$.
> ([Problem 1.1](https://arxiv.org/pdf/2511.02892#page=2))
>
> The answer lies between $3n - 1$ and $4n - 2$.

```lean
theorem ramsey_non_nested (n : ℕ) (hn : 1 ≤ n) :
    IsLeast {m | HasMonoNonNestedMatching m n} (ramsey_non_nested.answer n)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2511.02892/NonNestedMatching.lean, line 88](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2511.02892/NonNestedMatching.lean#L88).

## `Arxiv.«2511.02892».ramsey_non_nested.variants.three_mul_sub_one`

Open: stated without proof.

> Every $2$-coloured ordered complete graph on $3n - 1$ vertices contains a monochromatic
> non-nested matching of size $n$ ([Conjecture 2.5](https://arxiv.org/pdf/2210.10135#page=5) of
> Barát, Gyárfás and Tóth). Since some $2$-colouring of $K_{3n-2}$ has no monochromatic matching of
> size $n$, the conjecture says that the answer to
> [Problem 1.1](https://arxiv.org/pdf/2511.02892#page=2) is $3n - 1$.

```lean
theorem ramsey_non_nested.variants.three_mul_sub_one (n : ℕ) (hn : 1 ≤ n) :
    IsLeast {m | HasMonoNonNestedMatching m n} (3 * n - 1)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2511.02892/NonNestedMatching.lean, line 98](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2511.02892/NonNestedMatching.lean#L98).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2511.02892/NonNestedMatching.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2511.02892/NonNestedMatching.lean)
- [arXiv:2511.02892](https://arxiv.org/abs/2511.02892)
