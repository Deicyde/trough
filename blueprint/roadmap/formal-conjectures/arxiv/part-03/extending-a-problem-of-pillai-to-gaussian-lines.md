---
declaration: theorem
origin: cited
lean: Arxiv.«2207.00045».gL_unbounded, Arxiv.«2207.00045».GL_unbounded
statement: formalized
---

# Extending a problem of Pillai to Gaussian lines

> *Reference:* [arXiv:2207.00045](https://arxiv.org/abs/2207.00045)
> **Extending a problem of Pillai to Gaussian lines**
> by *Elsa Magness, Brian Nugent, Leanne Robertson*

*Quoted from [FormalConjectures/Arxiv/2207.00045/PillaiGaussianLines.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2207.00045/PillaiGaussianLines.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Arxiv.«2207.00045».gL_unbounded`

Open: stated without proof.

> For a primitive Gaussian line $L$, let $g_L$ be the smallest $n$ such that $L$ contains $n$
> consecutive Gaussian integers none of which is coprime to all the others. On the real line this is
> Pillai's problem, where $g = G = 17$.
>
> **Conjecture.** $g_L$ can be arbitrarily large: for every $N$ there is a primitive Gaussian line on
> which no run of fewer than $N$ consecutive Gaussian integers has the property. The paper proves that
> $g_L \ge 7$ for every line and that $g_L \ge 260000$ for infinitely many lines.

```lean
theorem gL_unbounded (N : ℕ) :
    ∃ α δ : GaussianInt, IsPrimitiveLine α δ ∧ ∀ n < N, ∀ k : ℤ, ¬ IsPillaiRun α δ n k
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2207.00045/PillaiGaussianLines.lean, line 66](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2207.00045/PillaiGaussianLines.lean#L66).

## `Arxiv.«2207.00045».GL_unbounded`

Open: stated without proof.

> For a primitive Gaussian line $L$, let $G_L$ be the smallest $m$ such that for every $n \ge m$ the
> line $L$ contains $n$ consecutive Gaussian integers none of which is coprime to all the others.
>
> **Conjecture.** $G_L$ can be arbitrarily large: for every $N$ there is a primitive Gaussian line
> and some $n \ge N$ for which no run of $n$ consecutive Gaussian integers has the property.
> Since $g_L \le G_L$, this follows from `gL_unbounded`.

```lean
theorem GL_unbounded (N : ℕ) :
    ∃ α δ : GaussianInt, IsPrimitiveLine α δ ∧ ∃ n ≥ N, ∀ k : ℤ, ¬ IsPillaiRun α δ n k
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2207.00045/PillaiGaussianLines.lean, line 79](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2207.00045/PillaiGaussianLines.lean#L79).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2207.00045/PillaiGaussianLines.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2207.00045/PillaiGaussianLines.lean)
- [arXiv:2207.00045](https://arxiv.org/abs/2207.00045)
