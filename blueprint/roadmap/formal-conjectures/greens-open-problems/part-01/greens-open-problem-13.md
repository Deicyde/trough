---
declaration: theorem
origin: cited
lean: Green13.green_13, Green13.green_13.variants.some_exponent, Green13.green_13.variants.deng_tidor_zhao, Green13.green_13.variants.shi_dong, Green13.green_13.variants.symmetricColouringConjecture, Green13.green_13.variants.of_symmetricColouringConjecture
statement: formalized
---

# Green's Open Problem 13

> *References:*
> - [Gr24] [Green, Ben. "100 open problems." (2024).](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.13)
> - [Go20] Gowers, W. T. "A uniform set with fewer than expected arithmetic progressions of
>   length 4." Acta Mathematica Hungarica 161.2 (2020): 756-767.
> - [DTZ25] Deng, Mingyang, Jonathan Tidor, and Yufei Zhao. "Uniform sets with few progressions
>   via colourings." Mathematical Proceedings of the Cambridge Philosophical Society 179.1 (2025):
>   79-103. [arXiv:2307.06914](https://arxiv.org/abs/2307.06914)
> - [ShDo26] Shi, Ruizhe, and Yiqi Dong. "An improved upper bound for colorings without
>   symmetrically colored $k$-term arithmetic progressions." (2026).
>   [arXiv:2607.20752](https://arxiv.org/abs/2607.20752)
> - [Da26] Davis, Cinna. [Ruzsa's question on progressions in uniform
>   sets](https://itsdavis.com/solved-conjectures/results/ruzsa-uniform-progressions/) (2026).

*Quoted from [FormalConjectures/GreensOpenProblems/13.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/13.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 6 research or textbook statements: 3 open and 3 solved. It also has 10 test statements, counted here but not shown.

## `Green13.green_13`

Open: stated without proof.

> Suppose that $A \subset \mathbb{Z}/N\mathbb{Z}$ has density $\alpha$ and is Fourier uniform (that
> is, all Fourier coefficients of $1_A - \alpha$ are $o(N)$). Does $A$ contain at least
> $\gg \alpha^{100} N^2$ 4-term arithmetic progressions?
>
> At most $4N$ pairs $(n, d)$ have $d = 0$, $2d = 0$ or $3d = 0$ in $\mathbb{Z}/N\mathbb{Z}$, so
> counting these degenerate progressions does not change the answer.
> The answer is no for every exponent below $5$ (`green_13.variants.shi_dong`).
>
> [Da26] reports a construction for every fixed exponent without independent mathematical review.

```lean
theorem green_13 : ManyFourAPs 100
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/13.lean, line 85](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/13.lean#L85).

## `Green13.green_13.variants.some_exponent`

Open: stated without proof.

> The exponent $100$ stands for some absolute constant: Gowers [Go20] states the same question,
> due to Ruzsa, with $\alpha^{1000}$ and writes that "1000" is "just an informal way of referring to
> some absolute constant". Deng, Tidor and Zhao conjecture that no exponent works
> [DTZ25, Conjecture 1.4].

```lean
theorem green_13.variants.some_exponent : ∃ C : ℝ, ManyFourAPs C
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/13.lean, line 95](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/13.lean#L95).

## `Green13.green_13.variants.deng_tidor_zhao`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000054](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000054).

> Deng, Tidor and Zhao [DTZ25, Corollary 1.9] show that the minimum 4-AP density of a
> Fourier-uniform set of density $\alpha$ is $O(\alpha^{3 + \frac{1}{2}\log_3 22})$, where
> $3 + \frac{1}{2}\log_3 22 \approx 4.406$. Gowers's construction [Go20], with a tensor power trick,
> gives the exponent $4 + c$ with $c \approx 2 \times 10^{-8}$ [DTZ25, Section 1.1]. So the statement
> fails for every exponent below $3 + \frac{1}{2}\log_3 22$.

```lean
theorem green_13.variants.deng_tidor_zhao :
    ∀ C : ℝ, C < 3 + Real.logb 3 22 / 2 → ¬ ManyFourAPs C
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/13.lean, line 108](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/13.lean#L108).

## `Green13.green_13.variants.shi_dong`

Solved: stated here without proof.

> Shi and Dong [ShDo26] improve the bound of [DTZ25] to $O_\varepsilon(\alpha^{5 - \varepsilon})$
> for every $\varepsilon > 0$, so the statement fails for every exponent below $5$.

```lean
theorem green_13.variants.shi_dong : ∀ C : ℝ, C < 5 → ¬ ManyFourAPs C
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/13.lean, line 117](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/13.lean#L117).

## `Green13.green_13.variants.symmetricColouringConjecture`

Open: stated without proof.

> [DTZ25, Conjecture 1.6]. If true, the answer to Green's question is no
> (`green_13.variants.of_symmetricColouringConjecture`).

```lean
theorem green_13.variants.symmetricColouringConjecture : SymmetricColouringConjecture
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/13.lean, line 140](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/13.lean#L140).

## `Green13.green_13.variants.of_symmetricColouringConjecture`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000054](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000054).

> [DTZ25, Theorem 1.7]: the colouring conjecture implies Ruzsa's question [DTZ25, Conjecture 1.4],
> that the minimum 4-AP density of a Fourier-uniform set of density $\alpha$ is less than
> $\alpha^C$ for every $C$ and all sufficiently small $\alpha$. In particular the statement then
> fails for every exponent.

```lean
theorem green_13.variants.of_symmetricColouringConjecture :
    SymmetricColouringConjecture → ∀ C : ℝ, ¬ ManyFourAPs C
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/13.lean, line 152](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/13.lean#L152).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/GreensOpenProblems/13.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/13.lean)
- [Green, Ben. "100 open problems." (2024).](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.13)
