---
declaration: theorem
origin: cited
lean: Mathoverflow210811.mathoverflow_210811, Mathoverflow210811.kriesell_conjecture, Mathoverflow210811.kriesell_conjecture.variants.katona_soltesz_varga, Mathoverflow210811.generalized_kriesell_conjecture_false
statement: formalized
---

# Mathoverflow 210811

> Small degree vertices in minimally tough graphs, and Kriesell's conjecture.
>
> *References:*
> - [mathoverflow/210811](https://mathoverflow.net/questions/210811)
>   asked by user [*Daniel Soltész*](https://mathoverflow.net/users/38267/daniel-solt%c3%a9sz)
> - [KSV18] Katona, Gyula Y. and Soltész, Dániel and Varga, Kitti, *Properties of minimally
>   $t$-tough graphs*. Discrete Math. 341 (2018), 221-231.
>   [arXiv:1604.02746](https://arxiv.org/abs/1604.02746)
> - [KaVa18] Katona, Gyula Y. and Varga, Kitti, *Minimal toughness in special graph classes*.
>   [arXiv:1802.00055](https://arxiv.org/abs/1802.00055)
> - [ZhSu24] Zheng, Wei and Sun, Lei, *Disproof of a conjecture on minimally $t$-tough graphs*.
>   Discrete Math. 347 (2024), 113982.
> - [Ha25] Hasanvand, Morteza, *On the existence of minimally tough graphs having large minimum
>   degrees*. [arXiv:2505.08131](https://arxiv.org/abs/2505.08131)

*Quoted from [FormalConjectures/Mathoverflow/210811.lean](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Mathoverflow/210811.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [9eff2f0c](https://github.com/google-deepmind/formal-conjectures/tree/9eff2f0c9a99a20a3509096edee655025c1c44f1), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 2 open and 2 solved. It also has 4 test statements, counted here but not shown.

## `Mathoverflow210811.mathoverflow_210811`

Open: stated without proof.

> Is it true that there exists $\varepsilon > 0$ such that any minimally $\varepsilon$-tough
> graph has a vertex of degree $1$?
>
> The toughness of a finite non-complete graph is rational, so we ask for a rational
> $\varepsilon$: for irrational $\varepsilon$ there are no minimally $\varepsilon$-tough graphs.
> For every positive rational $t$ there are minimally $t$-tough graphs [KSV18].
>
> Every non-complete $t$-tough graph has minimum degree at least $\lceil 2t \rceil$, and Katona
> and Varga [KaVa18] conjectured that every minimally $t$-tough graph has a vertex of degree
> $\lceil 2t \rceil$, which is $1$ for $0 < t \leq 1/2$. This generalised Kriesell conjecture
> is false for some $t$ slightly larger than $1$ [ZhSu24], see
> `Mathoverflow210811.generalized_kriesell_conjecture_false`.

```lean
theorem mathoverflow_210811 :
    ∃ ε : ℚ, 0 < ε ∧ ∀ (V : Type) [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj],
      IsMinimallyTough G ε → ∃ v, G.degree v = 1
```

Category `research open`; AMS [05 Combinatorics](../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Mathoverflow/210811.lean, line 124](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Mathoverflow/210811.lean#L124).

## `Mathoverflow210811.kriesell_conjecture`

Open: stated without proof.

> **Kriesell's conjecture**: every minimally $1$-tough graph has a vertex of degree $2$.

```lean
theorem kriesell_conjecture (V : Type) [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (hG : IsMinimallyTough G 1) : ∃ v, G.degree v = 2
```

Category `research open`; AMS [05 Combinatorics](../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Mathoverflow/210811.lean, line 133](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Mathoverflow/210811.lean#L133).

## `Mathoverflow210811.kriesell_conjecture.variants.katona_soltesz_varga`

Solved: stated here without proof.

> Katona, Soltész and Varga [KSV18, Theorem 1.7] proved that every minimally $1$-tough graph on
> $n$ vertices has a vertex of degree at most $\frac{n}{3} + 1$.

```lean
theorem kriesell_conjecture.variants.katona_soltesz_varga (V : Type) [Fintype V]
    (G : SimpleGraph V) [DecidableRel G.Adj] (hG : IsMinimallyTough G 1) :
    ∃ v, (G.degree v : ℝ) ≤ (Fintype.card V : ℝ) / 3 + 1
```

Category `research solved`; AMS [05 Combinatorics](../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Mathoverflow/210811.lean, line 142](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Mathoverflow/210811.lean#L142).

## `Mathoverflow210811.generalized_kriesell_conjecture_false`

Solved: stated here without proof.

> The generalised Kriesell conjecture of Katona and Varga [KaVa18] says that every minimally
> $t$-tough graph has a vertex of degree $\lceil 2t \rceil$, for every $t > 0$. Zheng and Sun
> [ZhSu24] disproved it: for every integer $k \geq 2$ there is a $4$-regular minimally
> $\left(1 + \frac{1}{2k - 1}\right)$-tough graph, while $\lceil 2t \rceil = 3$ for
> $1 < t \leq 3/2$. See also [Ha25].

```lean
theorem generalized_kriesell_conjecture_false :
    ¬ ∀ t : ℝ, 0 < t → ∀ (V : Type) [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj],
      IsMinimallyTough G t → ∃ v, G.degree v = ⌈2 * t⌉₊
```

Category `research solved`; AMS [05 Combinatorics](../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Mathoverflow/210811.lean, line 155](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Mathoverflow/210811.lean#L155).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/210811.lean at 9eff2f0c](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Mathoverflow/210811.lean)
- [mathoverflow/210811](https://mathoverflow.net/questions/210811)
