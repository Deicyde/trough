---
declaration: theorem
origin: cited
lean: Arxiv.«2602.05192».four, Arxiv.«2602.05192».four_2, Arxiv.«2602.05192».four_3
statement: formalized
---

# First Proof, Theorem 4

> *Reference:* [arxiv/2602.05192v2](https://arxiv.org/abs/2602.05192v2)
> **First Proof**
> by *Mohammed Abouzaid, Andrew J. Blumberg, Martin Hairer, Joe Kileel, Tamara G. Kolda, Paul D. Nelson, Daniel Spielman, Nikhil Srivastava, Rachel Ward, Shmuel Weinberger, Lauren Williams*

*Quoted from [FormalConjectures/Arxiv/2602.05192/FirstProof4.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/2602.05192/FirstProof4.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 solved. It also has 3 test statements, counted here but not shown.

## `Arxiv.«2602.05192».four`

Solved: stated here; a Lean proof is at [https://github.com/frenzymath/Archon-FirstProof-Results/blob/main/FirstProof/FirstProof4/Problem4.lean](https://github.com/frenzymath/Archon-FirstProof-Results/blob/main/FirstProof/FirstProof4/Problem4.lean).

> Is it true that if $p(x)$ and $q(x)$ are monic real-rooted polynomials of
> degree $n$, then
>
> $$\frac{1}{\Phi_n(p\boxplus_n q)} \ge \frac{1}{\Phi_n(p)}+\frac{1}{\Phi_n(q)}?$$
>
> [arxiv/2602.05192v2](https://arxiv.org/abs/2602.05192v2) contains a proof.

```lean
theorem four : ∀ (p q : ℝ[X]) (n : ℕ), FourProp p q n
```

Category `research solved`; AMS [26 Real functions](../../by-subject/part-01/26-real-functions/README.md). Declared in [FormalConjectures/Arxiv/2602.05192/FirstProof4.lean, line 193](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/2602.05192/FirstProof4.lean#L193).

## `Arxiv.«2602.05192».four_2`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000085](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000085).

> Is it true that if $p(x)$ and $q(x)$ are monic real-rooted polynomials of
> degree $2$, then
>
> $$\frac{1}{\Phi_2(p\boxplus_n q)} \ge \frac{1}{\Phi_2(p)}+\frac{1}{\Phi_2(q)}?$$

```lean
theorem four_2 : ∀ (p q : ℝ[X]), FourProp p q 2
```

Category `research solved`; AMS [26 Real functions](../../by-subject/part-01/26-real-functions/README.md). Declared in [FormalConjectures/Arxiv/2602.05192/FirstProof4.lean, line 204](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/2602.05192/FirstProof4.lean#L204).

## `Arxiv.«2602.05192».four_3`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000085](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000085).

> Is it true that if $p(x)$ and $q(x)$ are monic real-rooted polynomials of
> degree $3$, then
>
> $$\frac{1}{\Phi_3(p\boxplus_n q)} \ge \frac{1}{\Phi_3(p)}+\frac{1}{\Phi_3(q)}?$$

```lean
theorem four_3 : ∀ (p q : ℝ[X]), FourProp p q 3
```

Category `research solved`; AMS [26 Real functions](../../by-subject/part-01/26-real-functions/README.md). Declared in [FormalConjectures/Arxiv/2602.05192/FirstProof4.lean, line 215](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/2602.05192/FirstProof4.lean#L215).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2602.05192/FirstProof4.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Arxiv/2602.05192/FirstProof4.lean)
- [arxiv/2602.05192v2](https://arxiv.org/abs/2602.05192v2)
