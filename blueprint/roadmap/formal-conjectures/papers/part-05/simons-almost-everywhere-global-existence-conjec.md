---
declaration: theorem
origin: cited
lean: SimonsGlobalExistence.almost_everywhere_global
statement: formalized
---

# Simon's almost-everywhere global existence conjecture for Newtonian gravity

> Problem 1A in Simon's list asks whether the initial conditions for which Newtonian
> gravitating particles fail to have a global solution form a Lebesgue null set.
> The gravitational constant is normalized to $1$.
>
> The conjecture is known for at most four bodies. A recent preprint reports a formal proof for
> five bodies; the general problem remains open.
>
> ## References
> * B. Simon, *Fifteen problems in mathematical physics*, Perspectives in Mathematics (1984),
>   pp. 423–454, [Problem 1A](https://math.caltech.edu/SimonPapers/R27.pdf#page=2).
> * M. Quaschner, *A general improbability result for non-collision singularities as subsystems
>   with at most four particles*, [arXiv:2609.00876](https://arxiv.org/abs/2609.00876).
> * T. Tanaka, *Almost-everywhere global classical motion for five Newtonian bodies*,
>   [Hexagon:2612.03496v1](https://hexagonmath.org/2612.03496v1).

*Quoted from [FormalConjectures/Paper/SimonsGlobalExistence.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/SimonsGlobalExistence.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `SimonsGlobalExistence.almost_everywhere_global`

Open: stated without proof.

> For any positive masses, Lebesgue almost every initial position and velocity admits a
> collision-free classical solution of Newton's gravitational equations for all real times.

```lean
theorem almost_everywhere_global (n : ℕ) (hn : 0 < n) (m : Fin n → ℝ)
    (hm : ∀ i, 0 < m i) :
    ∀ᵐ z : Configuration (Fin n) × Configuration (Fin n),
      ∃ q v : ℝ → Configuration (Fin n),
        q 0 = z.1 ∧ v 0 = z.2 ∧ IsGlobalSolution m q v
```

Category `research open`; AMS [34 Ordinary differential equations](../../by-subject/part-02/34-ordinary-differential-equations/README.md), [37 Dynamical systems and ergodic theory](../../by-subject/part-02/37-dynamical-systems-and-ergodic-theory/README.md), [70 Mechanics of particles and systems](../../by-subject/part-03/70-mechanics-of-particles-and-systems/README.md). Declared in [FormalConjectures/Paper/SimonsGlobalExistence.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/SimonsGlobalExistence.lean#L48).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/SimonsGlobalExistence.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/SimonsGlobalExistence.lean)
- [Problem 1A](https://math.caltech.edu/SimonPapers/R27.pdf#page=2)
