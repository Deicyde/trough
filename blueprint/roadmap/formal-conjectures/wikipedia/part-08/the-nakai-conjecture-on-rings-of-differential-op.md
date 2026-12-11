---
declaration: theorem
origin: cited
lean: NakaiConjecture.grothendieck_regular_diffOps_generated, NakaiConjecture.mount_villamayor_curve_theorem, NakaiConjecture.nakai_conjecture
statement: formalized
---

# The Nakai conjecture on rings of differential operators

> Let $R$ be a finitely generated commutative integral domain over $\mathbb{C}$, representing the
> coordinate ring of an irreducible complex affine algebraic variety $V$. Inside
> $\operatorname{End}_{\mathbb{C}}(R)$, Grothendieck's filtration
> $\mathcal{D}^k_{\mathbb{C}}(R)$ of algebraic linear differential operators is defined by taking
> $\mathcal{D}^0_{\mathbb{C}}(R)$ to be the left $R$-multiplications $x \mapsto r x$ and
> $\mathcal{D}^{k+1}_{\mathbb{C}}(R)$ to be the $\mathbb{C}$-linear maps $P : R \to R$ with
> $[P, L_r] \in \mathcal{D}^k_{\mathbb{C}}(R)$ for all $r \in R$.
>
> Grothendieck [Gr67, §16.11.2] proved that when $R$ is regular ($V$ is smooth), the differential
> operator ring $\mathcal{D}_{\mathbb{C}}(R) = \bigcup_{k \ge 0} \mathcal{D}^k_{\mathbb{C}}(R)$ is
> generated over $R$ by the $\mathbb{C}$-derivations $\operatorname{Der}_{\mathbb{C}}(R, R)$.
> Nakai [Na61] conjectured the converse: if $\mathcal{D}_{\mathbb{C}}(R)$ is generated over $R$ by
> $\operatorname{Der}_{\mathbb{C}}(R, R)$, then $R$ is regular. Mount and Villamayor [MV73] proved
> Nakai's conjecture for curves ($\dim R = 1$).
>
> *References:*
> - [Wikipedia: Nakai conjecture](https://en.wikipedia.org/wiki/Nakai_conjecture)
> - [Na61] Y. Nakai, *On the theory of differentials in commutative rings*, J. Math. Soc. Japan
>   **13** (1961), 63–84.
> - [Gr67] A. Grothendieck, *Éléments de géométrie algébrique. IV. Étude locale des schémas et des
>   morphismes de schémas (Quatrième partie)*, Publ. Math. IHÉS **32** (1967), §16.11.2.
> - [MV73] K. R. Mount and O. E. Villamayor, *On a conjecture of Y. Nakai*, Osaka J. Math. **10**
>   (1973), 325–327.

*Quoted from [FormalConjectures/Wikipedia/NakaiConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/NakaiConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 1 open, 1 solved and 1 textbook result. It also has 3 test statements and 1 API statement, counted here but not shown.

## `NakaiConjecture.grothendieck_regular_diffOps_generated`

Textbook result, stated without proof.

> **Grothendieck's theorem** [Gr67, §16.11.2]: for a regular finitely generated commutative
> $\mathbb{C}$-domain $R$ (smooth irreducible complex affine variety), the ring of differential
> operators $\mathcal{D}_{\mathbb{C}}(R)$ is generated over $R$ by
> $\operatorname{Der}_{\mathbb{C}}(R, R)$.

```lean
theorem grothendieck_regular_diffOps_generated
    (R : Type*) [CommRing R] [IsDomain R] [Algebra ℂ R] [Algebra.FiniteType ℂ R]
    [IsRegularRing R] :
    IsDiffOpsGeneratedByDerivations R
```

Category `textbook`; AMS [13 Commutative algebra](../../by-subject/part-01/13-commutative-algebra/README.md), [14 Algebraic geometry](../../by-subject/part-01/14-algebraic-geometry/README.md). Declared in [FormalConjectures/Wikipedia/NakaiConjecture.lean, line 127](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/NakaiConjecture.lean#L127).

## `NakaiConjecture.mount_villamayor_curve_theorem`

Solved: stated here without proof.

> **Mount–Villamayor curve theorem** [MV73]: Nakai's conjecture holds for irreducible complex
> affine algebraic curves ($\dim R = 1$).

```lean
theorem mount_villamayor_curve_theorem
    (R : Type*) [CommRing R] [IsDomain R] [Algebra ℂ R] [Algebra.FiniteType ℂ R]
    (hdim : ringKrullDim R = 1)
    (hgen : IsDiffOpsGeneratedByDerivations R) :
    IsRegularRing R
```

Category `research solved`; AMS [13 Commutative algebra](../../by-subject/part-01/13-commutative-algebra/README.md), [14 Algebraic geometry](../../by-subject/part-01/14-algebraic-geometry/README.md). Declared in [FormalConjectures/Wikipedia/NakaiConjecture.lean, line 136](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/NakaiConjecture.lean#L136).

## `NakaiConjecture.nakai_conjecture`

Open: stated without proof.

> **Nakai's conjecture** [Na61]: let $R$ be a finitely generated commutative integral domain
> over $\mathbb{C}$. If $\mathcal{D}_{\mathbb{C}}(R)$ is generated over $R$ by
> $\operatorname{Der}_{\mathbb{C}}(R, R)$, then $R$ is a regular ring. Because smoothness over
> $\mathbb{C}$ (`IsRegularRing R`) and generation of $\mathcal{D}_{\mathbb{C}}$ by derivations are
> Zariski-local on finite-type $\mathbb{C}$-schemes, Wikipedia's geometric formulation for complex
> algebraic varieties reduces to this irreducible affine coordinate-ring statement.

```lean
theorem nakai_conjecture
    (R : Type*) [CommRing R] [IsDomain R] [Algebra ℂ R] [Algebra.FiniteType ℂ R]
    (hgen : IsDiffOpsGeneratedByDerivations R) :
    IsRegularRing R
```

Category `research open`; AMS [13 Commutative algebra](../../by-subject/part-01/13-commutative-algebra/README.md), [14 Algebraic geometry](../../by-subject/part-01/14-algebraic-geometry/README.md). Declared in [FormalConjectures/Wikipedia/NakaiConjecture.lean, line 150](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/NakaiConjecture.lean#L150).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/NakaiConjecture.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/NakaiConjecture.lean)
- [Wikipedia: Nakai conjecture](https://en.wikipedia.org/wiki/Nakai_conjecture)
