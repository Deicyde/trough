---
declaration: theorem
origin: cited
lean: FrobergConjecture.froberg_conjecture, FrobergConjecture.froberg_conjecture.variants.infinite_field, FrobergConjecture.anick_three_variables
statement: formalized
---

# The Fröberg conjecture on Hilbert series of generic ideals

> Let $K$ be an infinite field (such as $\mathbb{C}$), let $R = K[x_1, \dots, x_n]$ be the
> standard $\mathbb{N}$-graded polynomial ring in $n \ge 1$ variables, and fix positive degrees
> $d_1, \dots, d_r \ge 1$. For homogeneous forms $f_j \in R_{d_j}$ generating
> $I = (f_1, \dots, f_r)$, Fröberg [Fr85] proved a lexicographic lower bound for the quotient
> Hilbert function $t \mapsto \dim_K (R / I)_t$ in terms of the power series
>
> $$S_{n; d_1, \dots, d_r}(z) = \frac{\prod_{j=1}^r (1 - z^{d_j})}{(1 - z)^n}
>   = \sum_{t=0}^{\infty} c_t z^t$$
>
> truncated to zero from its first nonpositive coefficient onward, and conjectured that generic
> forms achieve this bound in every degree. Over an infinite field $K$, generic achievement is
> equivalent to the existence of at least one tuple $(f_1, \dots, f_r)$ achieving the bound.
> Anick [An86] proved the conjecture for $n \le 3$ variables; $n \ge 4$ remains open in general.
>
> The ideal Hilbert function `MvPolynomial.hilbertFunction` is defined in
> `FormalConjecturesForMathlib.RingTheory.MvPolynomial.LexPlusPowers`.
>
> *References:*
> - [Wikipedia: Fröberg conjecture](https://en.wikipedia.org/wiki/Fr%C3%B6berg_conjecture)
> - [Fr85] R. Fröberg, *An inequality for Hilbert series of graded algebras*, Math. Scand. **56**
>   (1985), 117–144.
> - [An86] D. J. Anick, *Thin algebras of embedding dimension three*, J. Algebra **100** (1986),
>   235–259.

*Quoted from [FormalConjectures/Wikipedia/FrobergConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/FrobergConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 2 open and 1 solved. It also has 2 test statements and 2 API statements, counted here but not shown.

## `FrobergConjecture.froberg_conjecture`

Open: stated without proof.

> **Fröberg's conjecture** over $\mathbb{C}$: for $n \ge 1$ variables and positive degrees
> $d_1, \dots, d_r \ge 1$, there exist homogeneous polynomials $f_j \in \mathbb{C}[x_1, \dots, x_n]$
> of degrees $d_j$ whose quotient Hilbert function equals `frobergTruncatedCoeff n d t` in every
> degree $t \ge 0$. By Zariski semicontinuity of $\dim_{\mathbb{C}} I_t$ together with Fröberg's
> lexicographic lower bound [Fr85], existence of one such tuple is equivalent to a nonempty
> Zariski-open (generic) set of tuples achieving the bound.

```lean
theorem froberg_conjecture (n r : ℕ) (hn : 1 ≤ n) (d : Fin r → ℕ) (hd : ∀ j, 1 ≤ d j) :
    ∃ f : Fin r → MvPolynomial (Fin n) ℂ,
      (∀ j, (f j).IsHomogeneous (d j)) ∧
      ∀ t : ℕ,
        quotientHilbertFunction (Ideal.span (Set.range f)) t =
          frobergTruncatedCoeff n d t
```

Category `research open`; AMS [13 Commutative algebra](../../by-subject/part-01/13-commutative-algebra/README.md), [14 Algebraic geometry](../../by-subject/part-01/14-algebraic-geometry/README.md). Declared in [FormalConjectures/Wikipedia/FrobergConjecture.lean, line 110](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/FrobergConjecture.lean#L110).

## `FrobergConjecture.froberg_conjecture.variants.infinite_field`

Open: stated without proof.

> **Fröberg's conjecture over an infinite field** [Fr85, p. 120] (not stated separately on
> Wikipedia): the same existence statement over an arbitrary infinite base field $K$.

```lean
theorem froberg_conjecture.variants.infinite_field
    (K : Type*) [Field K] [Infinite K]
    (n r : ℕ) (hn : 1 ≤ n) (d : Fin r → ℕ) (hd : ∀ j, 1 ≤ d j) :
    ∃ f : Fin r → MvPolynomial (Fin n) K,
      (∀ j, (f j).IsHomogeneous (d j)) ∧
      ∀ t : ℕ,
        quotientHilbertFunction (Ideal.span (Set.range f)) t =
          frobergTruncatedCoeff n d t
```

Category `research open`; AMS [13 Commutative algebra](../../by-subject/part-01/13-commutative-algebra/README.md), [14 Algebraic geometry](../../by-subject/part-01/14-algebraic-geometry/README.md). Declared in [FormalConjectures/Wikipedia/FrobergConjecture.lean, line 121](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/FrobergConjecture.lean#L121).

## `FrobergConjecture.anick_three_variables`

Solved: stated here without proof.

> **Anick's theorem** [An86] (not stated on Wikipedia): Fröberg's conjecture holds in
> $1 \le n \le 3$ variables over every infinite field $K$.

```lean
theorem anick_three_variables
    (K : Type*) [Field K] [Infinite K]
    (n r : ℕ) (hn1 : 1 ≤ n) (hn3 : n ≤ 3) (d : Fin r → ℕ) (hd : ∀ j, 1 ≤ d j) :
    ∃ f : Fin r → MvPolynomial (Fin n) K,
      (∀ j, (f j).IsHomogeneous (d j)) ∧
      ∀ t : ℕ,
        quotientHilbertFunction (Ideal.span (Set.range f)) t =
          frobergTruncatedCoeff n d t
```

Category `research solved`; AMS [13 Commutative algebra](../../by-subject/part-01/13-commutative-algebra/README.md), [14 Algebraic geometry](../../by-subject/part-01/14-algebraic-geometry/README.md). Declared in [FormalConjectures/Wikipedia/FrobergConjecture.lean, line 134](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/FrobergConjecture.lean#L134).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/FrobergConjecture.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/FrobergConjecture.lean)
- [Wikipedia: Fröberg conjecture](https://en.wikipedia.org/wiki/Fr%C3%B6berg_conjecture)
