---
declaration: theorem
origin: cited
lean: WeierstrassCurve.Affine.NumberField.weakBSD, WeierstrassCurve.Affine.NumberField.strongBSD, WeierstrassCurve.Affine.Rat.weakBSD, WeierstrassCurve.Affine.Rat.strongBSD, WeierstrassCurve.Affine.Rat.bsd_euler_product_asymptotic, WeierstrassCurve.Affine.Rat.bsd_euler_product_asymptotic.variants.goldfeld
statement: formalized
---

# The Birch and Swinnerton-Dyer (BSD) Conjecture

> ## References
>
> - [The Clay Institute](https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/),
>   official problem description by Andrew Wiles:
>   [claymath.org](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf)
> - [BSD1965] B. J. Birch and H. P. F. Swinnerton-Dyer. "Notes on elliptic curves. II."
>   Journal fur die reine und angewandte Mathematik 218 (1965), 79-108,
>   [doi](https://doi.org/10.1515/crll.1965.218.79)
> - [Tate1966] John Tate. "On the conjectures of Birch and Swinnerton-Dyer and a geometric analog."
>   Seminaire Bourbaki, Vol. 9, Exp. No. 306 (1966), 415-440,
>   [numdam](https://www.numdam.org/item/SB_1964-1966__9__415_0/)
> - [Gross2011] Benedict H. Gross. "Lectures on the conjecture of Birch and Swinnerton-Dyer."
>   Arithmetic of L-functions, IAS/Park City Math. Ser. 18, AMS (2011), 169-209,
>   [math.harvard.edu](https://people.math.harvard.edu/~gross/preprints/lectures-pcmi.pdf)
> - [Ang2025] David Kurniadi Angdinata. "L-functions of Dirichlet twists of elliptic curves:
>   computations and congruences." PhD thesis, University College London (2025),
>   [discovery.ucl.ac.uk](https://discovery.ucl.ac.uk/10223687/1/main-pages.pdf)
> - [Ada] Tom Adamczewski. "Autoformalized conjectures",
>   [Birch and Swinnerton-Dyer](https://tadamcz.com/autoformalization-results/#/p/wp-birch-and-swinnerton-dyer-conjecture)
> - [Gol1982] Dorian Goldfeld. "Sur les produits partiels eulériens attachés aux courbes elliptiques."
>   C. R. Acad. Sci. Paris Sér. I Math. 294 (1982), no. 14, 471-474,
>   [zbMATH](https://zbmath.org/0494.14007)
> - [Con2005] Keith Conrad. "Partial Euler products on the critical line." Canad. J. Math. 57 (2005),
>   no. 2, 267-297, Theorem 1.1,
>   [doi](https://doi.org/10.4153/CJM-2005-012-6)
> - [She2023] Arshay Sheth. "Euler product asymptotics for $L$-functions of elliptic curves",
>   Conjecture 1.1 and Theorem 1.3, [arXiv:2312.05236](https://arxiv.org/abs/2312.05236)
> - [DD2010] Tim Dokchitser and Vladimir Dokchitser. "On the Birch-Swinnerton-Dyer quotients
>   modulo squares." Annals of Mathematics 172 (2010), 567-596, Conjecture 2.1,
>   [annals](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf)

*Quoted from [FormalConjectures/Millennium/BSD.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Millennium/BSD.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 6 research or textbook statements: 5 open and 1 solved. It also has 5 API statements, counted here but not shown.

## `WeierstrassCurve.Affine.NumberField.weakBSD`

Open: stated without proof.

> The **weak Birch and Swinnerton-Dyer conjecture** ([DD2010], Conjecture 2.1 (1); the order
> statement on its own is [Tate1966], Conjecture (A)).

```lean
theorem weakBSD [E.IsElliptic] : WeakBSD E
```

Category `research open`; AMS [11 Number theory](../by-subject/part-01/11-number-theory/README.md), [14 Algebraic geometry](../by-subject/part-01/14-algebraic-geometry/README.md). Declared in [FormalConjectures/Millennium/BSD.lean, line 166](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Millennium/BSD.lean#L166).

## `WeierstrassCurve.Affine.NumberField.strongBSD`

Open: stated without proof.

> The **strong Birch and Swinnerton-Dyer conjecture** ([DD2010], Conjecture 2.1).

```lean
theorem strongBSD [E.IsElliptic] [Module.Finite ℤ E.Point] : StrongBSD E
```

Category `research open`; AMS [11 Number theory](../by-subject/part-01/11-number-theory/README.md), [14 Algebraic geometry](../by-subject/part-01/14-algebraic-geometry/README.md). Declared in [FormalConjectures/Millennium/BSD.lean, line 171](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Millennium/BSD.lean#L171).

## `WeierstrassCurve.Affine.Rat.weakBSD`

Open: stated without proof.

> The **weak Birch and Swinnerton-Dyer conjecture** over `ℚ`, a Clay Millennium Prize Problem.

```lean
theorem weakBSD : NumberField.WeakBSD E
```

Category `research open`; AMS [11 Number theory](../by-subject/part-01/11-number-theory/README.md), [14 Algebraic geometry](../by-subject/part-01/14-algebraic-geometry/README.md). Declared in [FormalConjectures/Millennium/BSD.lean, line 189](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Millennium/BSD.lean#L189).

## `WeierstrassCurve.Affine.Rat.strongBSD`

Open: stated without proof.

> The **strong Birch and Swinnerton-Dyer conjecture** over `ℚ`.

```lean
theorem strongBSD [Module.Finite ℤ E.Point] : NumberField.StrongBSD E
```

Category `research open`; AMS [11 Number theory](../by-subject/part-01/11-number-theory/README.md), [14 Algebraic geometry](../by-subject/part-01/14-algebraic-geometry/README.md). Declared in [FormalConjectures/Millennium/BSD.lean, line 194](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Millennium/BSD.lean#L194).

## `WeierstrassCurve.Affine.Rat.bsd_euler_product_asymptotic`

Open: stated without proof.

> The **original Birch and Swinnerton-Dyer conjecture** ([BSD1965], in the form stated in
> [She2023, Conjecture 1.1]; see also [Con2005, §1]): for an elliptic curve `E` over `ℚ`, the
> partial Euler products `∏_{p ≤ x} N_p / p` grow like `C (log x) ^ r`, where `r = rk E(ℚ)` and
> `C > 0` is a constant depending on `E`, that is,
>
> $$\prod_{p \le x} \frac{N_p}{p} \sim C (\log x)^{\operatorname{rk} E(\mathbb{Q})}
>   \quad (x \to \infty).$$
>
> Here `N_p` counts the nonsingular points of the reduction of a minimal model at `p`
> (see `localFactor`). The choice of factors at the finitely many bad primes only changes `C`.
> This is the form of the conjecture that [Gol1982] used (see
> `bsd_euler_product_asymptotic.variants.goldfeld`).

```lean
theorem bsd_euler_product_asymptotic (E : Affine ℚ) [E.IsElliptic] :
    ∃ C : ℝ, 0 < C ∧ Tendsto
      (fun x : ℝ => partialEulerProduct E x / (C * log x ^ Module.finrank ℤ E.Point))
      atTop (𝓝 1)
```

Category `research open`; AMS [11 Number theory](../by-subject/part-01/11-number-theory/README.md), [14 Algebraic geometry](../by-subject/part-01/14-algebraic-geometry/README.md). Declared in [FormalConjectures/Millennium/BSD.lean, line 246](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Millennium/BSD.lean#L246).

## `WeierstrassCurve.Affine.Rat.bsd_euler_product_asymptotic.variants.goldfeld`

Solved: stated here without proof.

> **Goldfeld's theorem** ([Gol1982]; in the form of [Con2005], Theorem 1.1). Let `E` be an
> elliptic curve over `ℚ` and suppose that `∏_{p ≤ x} N_p / p ∼ C (log x) ^ r` as `x → ∞`, with
> `C > 0` and `r ∈ ℝ`. Then the (analytically continued) `L`-series `L(E, s)` has no zeros for
> $\operatorname{Re} s > 1$, that is, it satisfies the Riemann hypothesis, `r` is the order of vanishing
> of `L(E, s)` at `s = 1`, and
>
> $$C = \frac{r!}{L^{(r)}(E, 1)} \sqrt{2} e^{r \gamma},$$
>
> where `γ` is Euler's constant. The leading Taylor coefficient `L⁽ʳ⁾(E, 1) / r!` is
> `meromorphicTrailingCoeffAt L 1`. The continuation exists by the modularity theorem
> (`HasseWeil.exists_hasAnalyticContinuation_rat`). The theorem does not identify `r` with the rank
> of `E(ℚ)`.

```lean
theorem bsd_euler_product_asymptotic.variants.goldfeld (E : Affine ℚ) [E.IsElliptic]
    (C r : ℝ) (hC : 0 < C)
    (h : Tendsto (fun x : ℝ => partialEulerProduct E x / (C * log x ^ r)) atTop (𝓝 1))
    (L : ℂ → ℂ) (hL : HasseWeil.HasAnalyticContinuation E L) :
    (∀ s : ℂ, 1 < s.re → L s ≠ 0) ∧ ∃ n : ℕ, r = n ∧ meromorphicOrderAt L 1 = n ∧
      (C : ℂ) = (√2 * exp (n * eulerMascheroniConstant) : ℝ) / meromorphicTrailingCoeffAt L 1
```

Category `research solved`; AMS [11 Number theory](../by-subject/part-01/11-number-theory/README.md), [14 Algebraic geometry](../by-subject/part-01/14-algebraic-geometry/README.md). Declared in [FormalConjectures/Millennium/BSD.lean, line 263](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Millennium/BSD.lean#L263).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Millennium/BSD.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Millennium/BSD.lean)
- [The Clay Institute](https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/)
