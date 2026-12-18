---
declaration: theorem
origin: cited
lean: Mills.exists', Mills.exists_least, Mills.irrational, Mills.lower_bound_of_RH, Mills.mem_Ioo
statement: formalized
---

# Mills' Theorem

> There exists a real $A > 1$ such that
> $\lfloor A^{3^n}\rfloor$ is prime for every positive integer $n$, where $\lfloor\cdot\rfloor$
> denotes the floor function.
>
> The least such $A$ is known as *Mills' constant*. It is irrational. Caldwell and
> Cheng showed that it is $1.3063778838\ldots$ assuming the Riemann hypothesis, which is proved
> [Al26].
>
> *References:*
> - [Wikipedia, Mills' constant](https://en.wikipedia.org/wiki/Mills%27_constant)
> - [A prime-representing function](https://www.ams.org/journals/bull/1947-53-06/S0002-9904-1947-08849-2/)
>   by *W. H. Mills*, Bull. Amer. Math. Soc. **53** (1947), 604.
> - [Mills' constant](https://mathworld.wolfram.com/MillsConstant.html) on Wolfram MathWorld.
> - [Mills' constant is irrational](https://doi.org/10.1112/mtk.70027) by *Kota Saito*,
>   Mathematika **71** (2025), no. 3, e70027, [arXiv:2404.19461](https://arxiv.org/abs/2404.19461).
> - [Determining Mills' Constant ..](https://cs.uwaterloo.ca/journals/JIS/VOL8/Caldwell/caldwell78.pdf)
>   by *Chris K. Caldwell and Yuanyou Cheng*, J. Integer Seq. **8** (2005), Article 05.4.1.
> - [OEIS A051021](https://oeis.org/A051021) (decimal expansion of Mills' constant)
> - [Al26] Alpöge, L., [Note on the Riemann Hypothesis](https://alpo.ge/remark.pdf) (2026).

*Quoted from [FormalConjectures/Wikipedia/Mills.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/Mills.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 5 research or textbook statements: 5 solved.

## `Mills.exists'`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000032](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000032).

> **Mills' theorem** (Mills, 1947).
> There is a real number $A > 1$ such that $\lfloor A^{3^n}\rfloor$ is prime.

```lean
theorem exists' : ∃ A > 1, IsMills A
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/Mills.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/Mills.lean#L59).

## `Mills.exists_least`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000032](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000032).

> **Mills' constant.**
> There is a *least* Mills number.

```lean
theorem exists_least : ∃ A, IsMinMills A
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/Mills.lean, line 73](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/Mills.lean#L73).

## `Mills.irrational`

Solved: stated here without proof.

> **Mills' constant is irrational** (Saito, 2024).

```lean
theorem irrational {A} (hA : IsMinMills A) :
    Irrational A
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/Mills.lean, line 80](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/Mills.lean#L80).

## `Mills.lower_bound_of_RH`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000045](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000045).

> **Mills' constant lower bound** (Caldwell–Cheng, 2005): assuming the Riemann hypothesis,
> Mills' constant begins at $1.3063778838\ldots$.

```lean
theorem lower_bound_of_RH (hRH : RiemannHypothesis) {A} (hA : IsMinMills A) :
    A ∈ Set.Ioo (1.3063778838 : ℝ) 1.3063778839
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/Mills.lean, line 90](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/Mills.lean#L90).

## `Mills.mem_Ioo`

Solved: stated here without proof.

> Mills' constant begins at $1.3063778838\ldots$ unconditionally, since the Riemann hypothesis is
> proved [Al26].

```lean
theorem mem_Ioo {A} (hA : IsMinMills A) :
    A ∈ Set.Ioo (1.3063778838 : ℝ) 1.3063778839
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/Mills.lean, line 99](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/Mills.lean#L99).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/Mills.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/Mills.lean)
- [Wikipedia, Mills' constant](https://en.wikipedia.org/wiki/Mills%27_constant)
