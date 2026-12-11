---
declaration: theorem
origin: cited
lean: LagariasOdlyzko.almost_no_above_critical_density
statement: formalized
---

# Lagarias–Odlyzko: sharpness of the low-density subset-sum attack

> Lagarias and Odlyzko attack a subset-sum instance `(a, M)`, `M = ∑ eᵢ aᵢ` with `e ∈ {0,1}ⁿ`, by
> finding a shortest vector of the lattice `L(a, M)`, which contains the planted vector `(e, 0)`.
> They prove (Thm 3.3) that for a fixed binary vector `e` with `∑ eᵢ ≤ n/2` and density
> `d(a) = n / log₂ max aᵢ < 1/1.54725 = 0.6463…`, the planted vector is the shortest nonzero vector
> for almost all `a`. In §5(2) they conjecture that this is sharp, with the cutoff `1/c₀` in place
> of `1/1.54725` and with an average over the binary vectors `e` as well:
>
> > "(2) We conjecture that Theorem 3.3 is sharp in the sense that there is a critical density β₀
> > below which Theorem 3.3 is true for "almost all" subset sum problems of density d(a) ≤ β for any
> > β < β₀ and true for "almost no" subset sum problems with d(a) ≥ β for any fixed β > β₀; here we
> > average not only over all sets a₁, …, aₙ of the given density, but also over all binary vectors
> > e, so that Σ eᵢ ~ n/2 holds for almost all of them. Furthermore, we conjecture that this critical
> > density is β₀ = (c₀)⁻¹ = 0.645…, …" [LO85, §5(2), pp. 242–243]
>
> (Quotation transcribed from an OCR text of the journal scan; ellipses as in our transcription.)
> Here `c₀ = lim (1/n) log₂ #{x ∈ ℤⁿ : ‖x‖² ≤ n/2} = 1.5472433…` [LO85, (5.2)]; the printed
> (5.2) omits the factor `1/n`, and the normalized limit is the exponential growth rate used in the
> discussion right after (5.2). Equation (5.1) gives `β₀ = (c₀)⁻¹`, so `β₀ = 0.6463107…`; LO's
> printed decimal "0.645…" is not the expansion of `(c₀)⁻¹`, and we use the defining expression
> `(c₀)⁻¹`.
>
> This file states the "almost no" half: above density `1/c₀`, for almost every weight vector
> `a ∈ [1, B]ⁿ` with `B = ⌊2^{n/d}⌋` (i.e. among all `a` of density `≥ d`), *no* 0/1 vector `e` of
> weight `≥ (1/2 − δ)n` makes `(e, 0)` a shortest vector of `L(a, M(a, e))`. This is uniform in `e`,
> hence implies the version averaged over `e` with `∑ eᵢ ~ n/2`. The "almost all" half (densities
> below `1/c₀`, averaged over `e`) is not stated here; it is not LO's Theorem 3.3, which fixes `e`
> with `∑ eᵢ ≤ n/2` and has the cutoff `1/1.54725`.
>
> *References:*
> * [LO85] Lagarias, J. C., and Odlyzko, A. M. (1985). "Solving low-density subset sum problems."
>   *J. ACM* 32(1), pp. 229--246. [doi:10.1145/2455.2461](https://doi.org/10.1145/2455.2461)
> * [Ah26] Ahmed, A. (2026). "The planted vector is almost never shortest above the critical
>   density: the 'almost no' half of the Lagarias–Odlyzko sharpness conjecture." IACR Cryptology
>   ePrint Archive, Paper 2026/3090. [eprint.iacr.org/2026/3090](https://eprint.iacr.org/2026/3090).
>   Proves the statement below; the formal proof is linked in its attribute.

*Quoted from [FormalConjectures/Paper/LagariasOdlyzko.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/LagariasOdlyzko.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `LagariasOdlyzko.almost_no_above_critical_density`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000077](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000077).

> **The "almost no" half of the Lagarias–Odlyzko sharpness conjecture** [LO85, §5(2)].
>
> For every density `d > 1/c₀ = 0.6463…` there is `δ > 0` such that for every `η > 0` and all large
> `n`, among the weight vectors `a ∈ [1, B]ⁿ`, `B = ⌊2^{n/d}⌋`, at most a fraction `η` admit some
> `e ∈ {0,1}ⁿ` with `∑ eᵢ ≥ (1/2 − δ)n` for which the planted vector `(e, 0)` is a shortest nonzero
> vector of the lattice `L(a, ∑ eᵢ aᵢ)`.

```lean
theorem almost_no_above_critical_density (d : ℝ) (hd : 1 / c₀ < d) :
    ∃ δ > 0, ∀ η > 0, ∀ᶠ n in Filter.atTop,
      (((sampleBox n ⌊(2 : ℝ) ^ ((n : ℝ) / d)⌋₊).filter fun a =>
          ∃ e : Fin n → ℤ, (∀ i, e i = 0 ∨ e i = 1) ∧ (1 / 2 - δ) * (n : ℝ) ≤ ∑ i, (e i : ℝ) ∧
            PlantedIsShortest a e).card : ℝ) ≤
        η * (⌊(2 : ℝ) ^ ((n : ℝ) / d)⌋₊ : ℝ) ^ n
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md), [68 Computer science](../../by-subject/part-02/68-computer-science/README.md). Declared in [FormalConjectures/Paper/LagariasOdlyzko.lean, line 116](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/LagariasOdlyzko.lean#L116).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/LagariasOdlyzko.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/LagariasOdlyzko.lean)
- [doi:10.1145/2455.2461](https://doi.org/10.1145/2455.2461)
