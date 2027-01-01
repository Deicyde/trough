---
declaration: theorem
origin: cited
lean: Mathoverflow518315.mathoverflow_518315
statement: formalized
---

# Mathoverflow 518315: A discriminant criterion for polynomial irreducibility

> Let $f\in\mathbb Z[x]$ have degree at least $2$ and $f(0)\ne0$. Define
> $g(x)=f(|f(0)|x)/f(0)$. The conjecture characterizes irreducibility of $f$ over $\mathbb Q$
> by the existence of an integer $a$ for which $|g(a)|$ is prime and
> $1<|\Delta(g)|<|g(a)|/|a_n|$, where $\Delta(g)$ is the discriminant and $a_n$ the leading
> coefficient of $g$.
>
> *References:*
> - [mathoverflow/518315](https://mathoverflow.net/questions/518315).
> - Asked by [*MaximkaRpeka123*](https://mathoverflow.net/users/561042/maximkarpeka123).

*Quoted from [FormalConjectures/Mathoverflow/518315.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518315.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow518315.mathoverflow_518315`

Open: stated without proof.

> For every $f\in\mathbb Z[x]$ of degree at least $2$ with $f(0)\ne0$, $f$ is irreducible
> over $\mathbb Q$ if and only if some integer $a$ makes $|g(a)|$ prime and satisfies
> $1<|\Delta(g)|<|g(a)|/|a_n|$.

```lean
theorem mathoverflow_518315 :
    ∀ f : ℤ[X], 2 ≤ f.natDegree → f.coeff 0 ≠ 0 →
      (Irreducible (f.map (Int.castRingHom ℚ)) ↔
        ∃ a : ℤ,
          (∃ p : ℕ, p.Prime ∧ |(normalized f).eval (a : ℚ)| = (p : ℚ)) ∧
          1 < |(normalized f).discr| ∧
          |(normalized f).discr| <
            |(normalized f).eval (a : ℚ)| / |(normalized f).leadingCoeff|)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md). Declared in [FormalConjectures/Mathoverflow/518315.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518315.lean#L48).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/518315.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518315.lean)
- [mathoverflow/518315](https://mathoverflow.net/questions/518315)
