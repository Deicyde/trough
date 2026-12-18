---
declaration: theorem
origin: cited
lean: Arxiv.«2111.05256».reduced_fekete_galois_group
statement: formalized
---

# Fekete polynomials, quadratic residues, and arithmetic

> *Reference:* [arXiv:2111.05256](https://arxiv.org/abs/2111.05256)
> **Fekete polynomials, quadratic residues, and arithmetic**
> by *Ján Mináč, Tung T. Nguyen, Nguyen Duy Tân*

*Quoted from [FormalConjectures/Arxiv/2111.05256/ReducedFeketeGalois.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2111.05256/ReducedFeketeGalois.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2111.05256».reduced_fekete_galois_group`

Open: stated without proof.

> **Conjecture 4.9** (Mináč, Nguyen, Tân). Let $p$ be an odd prime, let $f_p = F_p / (x(1-x))$ or
> $F_p / (x(1-x)^2(1+x))$ according as $p \equiv 3$ or $1 \pmod 4$, and let $g_p$ be the reduced
> Fekete polynomial, so that $f_p(x) = x^{h} g_p(x + 1/x)$ with $h = \deg g_p$. Then the Galois group
> of $g_p$ over $\mathbb{Q}$ is the full symmetric group $S_h$. The authors prove this for
> $p \le 43$.

```lean
theorem reduced_fekete_galois_group (p : ℕ) [Fact p.Prime] (hp : Odd p) (f g : ℤ[X]) (h : ℕ)
    (hf : feketePoly p = f * feketeTrivialFactor p) (hg : IsReduction f g h) :
    Nonempty ((g.map (Int.castRingHom ℚ)).Gal ≃* Equiv.Perm (Fin h))
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md). Declared in [FormalConjectures/Arxiv/2111.05256/ReducedFeketeGalois.lean, line 62](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2111.05256/ReducedFeketeGalois.lean#L62).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2111.05256/ReducedFeketeGalois.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2111.05256/ReducedFeketeGalois.lean)
- [arXiv:2111.05256](https://arxiv.org/abs/2111.05256)
