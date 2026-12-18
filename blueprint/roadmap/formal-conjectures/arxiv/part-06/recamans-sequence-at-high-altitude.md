---
declaration: theorem
origin: cited
lean: Arxiv.«2612.03291».recaman_little_o, Arxiv.«2612.03291».recaman_subtraction_frequency
statement: formalized
---

# Recamán's sequence at high altitude

> Chardine studies the growth of Recamán's sequence $a(n)$ (OEIS A005132) and the number $S(N)$
> of subtractions among its first $N$ steps. He proves $\limsup a(N)/N^2 \le 1/14$ and
> $3/7 \le \liminf S(N)/N$, $S(N) \le N/2$. The Witness–descent conjecture (Conjecture 7.3), a
> statement about finite words, would imply $a(N) = o(N^2)$ and $S(N)/N \to 1/2$ (Corollary 7.4).
> Those two consequences are stated here directly, in terms of the sequence.
>
> *Reference:* [arxiv/2612.03291](https://arxiv.org/abs/2612.03291)
> **Recamán's sequence at high altitude**
> by *Clément Chardine*

*Quoted from [FormalConjectures/Arxiv/2612.03291/RecamanAtHighAltitude.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2612.03291/RecamanAtHighAltitude.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Arxiv.«2612.03291».recaman_little_o`

Open: stated without proof.

> Recamán's sequence grows subquadratically: $a(N) = o(N^2)$.
> This follows from Conjecture 7.3 (Corollary 7.4).

```lean
theorem recaman_little_o : (fun N : ℕ => (a N : ℝ)) =o[atTop] (fun N : ℕ => (N : ℝ) ^ 2)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2612.03291/RecamanAtHighAltitude.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2612.03291/RecamanAtHighAltitude.lean#L51).

## `Arxiv.«2612.03291».recaman_subtraction_frequency`

Open: stated without proof.

> The sequence subtracts about half of the time: $S(N) / N \to \frac 1 2$.
> This follows from Conjecture 7.3 (Corollary 7.4).

```lean
theorem recaman_subtraction_frequency :
    Tendsto (fun N : ℕ => (subtractions N : ℝ) / N) atTop (nhds (1 / 2))
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2612.03291/RecamanAtHighAltitude.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2612.03291/RecamanAtHighAltitude.lean#L59).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2612.03291/RecamanAtHighAltitude.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2612.03291/RecamanAtHighAltitude.lean)
- [arxiv/2612.03291](https://arxiv.org/abs/2612.03291)
