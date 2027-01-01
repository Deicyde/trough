---
declaration: theorem
origin: cited
lean: Mathoverflow484861.fermat_quintic_ratPoints_not_dense, Mathoverflow484861.fermat_quintic_ratPoints_not_dense.variants.equalSums
statement: formalized
---

# Rational points on the Fermat quintic surface

> *Reference:* [mathoverflow/484861](https://mathoverflow.net/questions/484861)
> asked by user [*Joseph Harrison*](https://mathoverflow.net/users/533352/joseph-harrison)
>
> The Fermat quintic surface $V : X_0^5 + X_1^5 + X_2^5 + X_3^5 = 0$ in $\mathbb{P}^3$ is a smooth
> surface of general type. Hindry and Silverman [HS00, §F.5.2] record that it is not known whether
> $V$ satisfies the Bombieri–Lang conjecture, i.e. whether $V$ has only finitely many rational
> points outside its rational and elliptic curves. The question asks whether this is now known,
> and also asks about the surfaces $X_0^d + X_1^d = X_2^d + X_3^d$ for $d \geq 6$. In the comments,
> J. Silverman notes that, to his knowledge, Bombieri–Lang is not known for these surfaces over
> $\mathbb{Q}$ (it would follow from a suitable $abcd$-conjecture).
>
> We state the weak Bombieri–Lang conjecture for $V$: the rational points are not Zariski dense.
> This implies the formulation of the question. The Zariski closure of $V(\mathbb{Q})$ is then a
> proper closed subset of $V$, i.e. a finite union of curves and points, and by Faltings' theorem
> each component curve of geometric genus at least $2$ has only finitely many rational points. So
> all but finitely many rational points lie on finitely many curves of geometric genus $0$ or $1$,
> hence on rational or elliptic curves. We do not claim the converse: deducing non-density from
> the formulation of the question would need the union of the rational and elliptic curves of $V$
> to lie in a proper closed subset (or finitely many of them to suffice), and we know of no such
> result for $V$.
>
> Concretely, a rational point of $\mathbb{P}^3$ is represented by a nonzero vector in
> $\mathbb{Q}^4$, and non-density means that some homogeneous $g \in \mathbb{Q}[X_0, \dots, X_3]$
> vanishes at all rational points of the surface $f = 0$ without vanishing on the whole surface
> over $\overline{\mathbb{Q}}$. As $f$ defines a smooth, hence geometrically irreducible, surface,
> the latter condition is $f \nmid g$ by the Nullstellensatz. Requiring $g$ to have rational
> coefficients and to be homogeneous loses no generality.
>
> The surface $V$ contains exactly $3 \cdot 5^2 = 75$ lines [SSvL10]; three of them are defined
> over $\mathbb{Q}$, e.g. $X_0 = -X_1$, $X_2 = -X_3$. We know of no rational point of $V$ off these
> three lines (points with a zero coordinate lie on them, by Fermat's Last Theorem for exponent $5$), and a
> search of all integer points with $|X_i| \leq 600$ finds no others; the same holds for
> $X_0^d + X_1^d = X_2^d + X_3^d$, $d = 6$, and (with $|X_i| \le 200$) for $7 \leq d \leq 10$.
>
> A general hypersurface version of the conjecture is in
> [formal-conjectures PR 5314](https://github.com/google-deepmind/formal-conjectures/pull/5314).
>
> *References:*
> - [HS00] M. Hindry and J. H. Silverman, *Diophantine Geometry: An Introduction*, Graduate Texts
>   in Mathematics 201, Springer, 2000, §F.5.2. https://doi.org/10.1007/978-1-4612-1210-2
> - [SSvL10] M. Schütt, T. Shioda and R. van Luijk, *Lines on Fermat surfaces*, J. Number Theory
>   130 (2010), 1939–1963. https://doi.org/10.1016/j.jnt.2010.01.008
> - [Wikipedia](https://en.wikipedia.org/wiki/Bombieri%E2%80%93Lang_conjecture)

*Quoted from [FormalConjectures/Mathoverflow/484861.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/484861.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 2 test statements, counted here but not shown.

## `Mathoverflow484861.fermat_quintic_ratPoints_not_dense`

Open: stated without proof.

> **Weak Bombieri–Lang for the Fermat quintic surface.** The rational points of
> $X_0^5 + X_1^5 + X_2^5 + X_3^5 = 0$ are not Zariski dense; equivalently, all but finitely many of
> them lie on finitely many curves of geometric genus $0$ or $1$.

```lean
theorem fermat_quintic_ratPoints_not_dense : RatPointsNotDense fermatQuintic
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [14 Algebraic geometry](../../by-subject/part-01/14-algebraic-geometry/README.md). Declared in [FormalConjectures/Mathoverflow/484861.lean, line 110](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/484861.lean#L110).

## `Mathoverflow484861.fermat_quintic_ratPoints_not_dense.variants.equalSums`

Open: stated without proof.

> **Weak Bombieri–Lang for $X_0^d + X_1^d = X_2^d + X_3^d$, $d \geq 6$.** The rational points of
> this surface (smooth, of general type) are not Zariski dense. For odd $d$ the surface is
> isomorphic to a Fermat surface via $X_2 \mapsto -X_2$, $X_3 \mapsto -X_3$.

```lean
theorem fermat_quintic_ratPoints_not_dense.variants.equalSums (d : ℕ) (hd : 6 ≤ d) :
    RatPointsNotDense (equalSums d)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [14 Algebraic geometry](../../by-subject/part-01/14-algebraic-geometry/README.md). Declared in [FormalConjectures/Mathoverflow/484861.lean, line 117](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/484861.lean#L117).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/484861.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/484861.lean)
- [mathoverflow/484861](https://mathoverflow.net/questions/484861)
