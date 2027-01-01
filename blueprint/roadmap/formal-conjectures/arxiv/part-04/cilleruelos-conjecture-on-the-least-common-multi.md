---
declaration: theorem
origin: cited
lean: Arxiv.«2310.04164».cilleruelo_lcm_conjecture, Arxiv.«2310.04164».cilleruelo_lcm_quadratic
statement: formalized
---

# Cilleruelo's conjecture on the least common multiple of polynomial values

> For an irreducible polynomial $f \in \mathbb{Z}[X]$ of degree $d \ge 2$, Cilleruelo conjectured that
> $\log \operatorname{lcm}(f(1), \dots, f(N)) \sim (d - 1) N \log N$ as $N \to \infty$. He proved this
> for $d = 2$. The upper bound holds for every $d$ by his argument, but the asymptotic is open for
> every $d > 2$. The paper studies the analogue for polynomials over $\mathbb{F}_q[T]$.
>
> *Reference:* [The Least Common Multiple of Polynomial Values over Function Fields](https://arxiv.org/abs/2310.04164)
>
> **The Least Common Multiple of Polynomial Values over Function Fields**
> by *Alexei Entin and Sean Landsberg*

*Quoted from [FormalConjectures/Arxiv/2310.04164/CilleruelosLcmConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2310.04164/CilleruelosLcmConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 1 open and 1 solved.

## `Arxiv.«2310.04164».cilleruelo_lcm_conjecture`

Open: stated without proof.

> **Cilleruelo's conjecture.** For an irreducible polynomial $f \in \mathbb{Z}[X]$ of degree
> $d > 2$, $\log \operatorname{lcm}(f(1), \dots, f(N)) \sim (d - 1) N \log N$.

```lean
theorem cilleruelo_lcm_conjecture (f : ℤ[X]) (hf : Irreducible f) (hd : 2 < f.natDegree) :
    (fun N : ℕ => Real.log (lcmValues f N)) ~[atTop]
      fun N : ℕ => ((f.natDegree : ℝ) - 1) * N * Real.log N
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2310.04164/CilleruelosLcmConjecture.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2310.04164/CilleruelosLcmConjecture.lean#L48).

## `Arxiv.«2310.04164».cilleruelo_lcm_quadratic`

Solved: stated here without proof.

> Cilleruelo proved this for irreducible quadratic polynomials
> ([Theorem 1.1](https://arxiv.org/abs/1001.3438)):
> $\log \operatorname{lcm}(f(1), \dots, f(N)) = N \log N + BN + o(N)$.
> That estimate implies the stated asymptotic.

```lean
theorem cilleruelo_lcm_quadratic (f : ℤ[X]) (hf : Irreducible f) (hd : f.natDegree = 2) :
    (fun N : ℕ => Real.log (lcmValues f N)) ~[atTop]
      fun N : ℕ => ((f.natDegree : ℝ) - 1) * N * Real.log N
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2310.04164/CilleruelosLcmConjecture.lean, line 58](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2310.04164/CilleruelosLcmConjecture.lean#L58).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2310.04164/CilleruelosLcmConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2310.04164/CilleruelosLcmConjecture.lean)
- [The Least Common Multiple of Polynomial Values over Function Fields](https://arxiv.org/abs/2310.04164)
