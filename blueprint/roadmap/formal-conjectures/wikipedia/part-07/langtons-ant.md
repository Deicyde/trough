---
declaration: theorem
origin: cited
lean: LangtonsAnt.trajectory_unbounded, LangtonsAnt.highway_conjecture
statement: formalized
---

# Langton's Ant

> **Langton's ant** is a two-dimensional universal Turing machine on the square lattice $\mathbb{Z}^2$
> whose cells are colored white (`false`) or black (`true`). At each step:
> * on a white cell, the ant turns $90^\circ$ clockwise, flips the cell to black, and moves forward
>   one unit;
> * on a black cell, the ant turns $90^\circ$ counter-clockwise, flips the cell to white, and moves
>   forward one unit.
>
> From an initially blank grid, the ant behaves chaotically for roughly $10{,}000$ steps before
> settling at step $9{,}977$ into a recurrent $104$-step diagonal "highway" translating by
> $(-2, -2)$ (or $(\pm 2, \pm 2)$ under rotation) every $104$ steps. While Bunimovich and Troubetzkoy
> [BuTr92] proved that every trajectory is unbounded (from any initial coloring, finite or infinite),
> the **highway conjecture** — that every *finitely* supported initial coloring eventually follows the
> same $104$-step highway up to translation, $90^\circ$ rotation, and phase [Ga02, Ji26] — remains
> open.
>
> *References:*
> - [Wikipedia: Langton's ant](https://en.wikipedia.org/wiki/Langton%27s_ant).
> - [BuTr92] L. A. Bunimovich and S. E. Troubetzkoy, *Recurrence properties of Lorentz lattice gas
>   cellular automata*, J. Stat. Phys. 67 (1992), 289–302.
> - [Ga02] A. Gajardo, A. Moreira, E. Goles, *Complexity of Langton's ant*,
>   Discrete Applied Mathematics 117 (2002), 41–50,
>   [arXiv:nlin/0306022](https://arxiv.org/abs/nlin/0306022).
> - [Ji26] A. Jillhewar, *Finite-Support Periodic Highways of Langton's Ant: Necessary Conditions,
>   Transverse Exclusions, and Exact Search*, Research Square preprint (2026),
>   [doi:10.21203/rs.3.rs-10516269/v1](https://doi.org/10.21203/rs.3.rs-10516269/v1).

*Quoted from [FormalConjectures/Wikipedia/LangtonsAnt.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LangtonsAnt.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 1 open and 1 textbook result. It also has 1 test statement and 5 API statements, counted here but not shown.

## `LangtonsAnt.trajectory_unbounded`

Textbook result, stated without proof.

> **Unboundedness (Bunimovich–Troubetzkoy).** From any initial configuration (finite or
> infinite), Langton's ant visits cells arbitrarily far from the origin ([BuTr92]).

```lean
theorem trajectory_unbounded (init : State) (B : ℕ) :
    ∃ t : ℕ, B < (run init t).pos.1.natAbs + (run init t).pos.2.natAbs
```

Category `textbook`; AMS [37 Dynamical systems and ergodic theory](../../by-subject/part-02/37-dynamical-systems-and-ergodic-theory/README.md), [68 Computer science](../../by-subject/part-03/68-computer-science/README.md). Declared in [FormalConjectures/Wikipedia/LangtonsAnt.lean, line 173](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LangtonsAnt.lean#L173).

## `LangtonsAnt.highway_conjecture`

Open: stated without proof.

> **Highway conjecture.** From any initial configuration with finitely many black cells,
> Langton's ant eventually follows the same $104$-step periodic highway pattern as from `blankInit`
> (which enters the periodic highway at step $9{,}977$, so step $10{,}400$ lies well inside it), up
> to translation, $90^\circ$ rotation, and phase along the cycle. Note that successive positions
> determine the headings and turns along the path
> ([Gajardo, Moreira, and Goles, §1.2](https://arxiv.org/abs/nlin/0306022);
> [Jillhewar, Conjecture 1.1 and Appendix A](https://doi.org/10.21203/rs.3.rs-10516269/v1)).

```lean
theorem highway_conjecture (init : State) (hfin : {p | init.grid p = true}.Finite) :
    ∃ t₀ : ℕ, ∃ k : Fin 4, ∃ phase : Fin 104, ∃ shift : ℤ × ℤ,
      ∀ n : ℕ,
        (run init (t₀ + n)).pos =
          shift + rot90^[k.val] (run blankInit (10400 + phase.val + n)).pos
```

Category `research open`; AMS [37 Dynamical systems and ergodic theory](../../by-subject/part-02/37-dynamical-systems-and-ergodic-theory/README.md), [68 Computer science](../../by-subject/part-03/68-computer-science/README.md). Declared in [FormalConjectures/Wikipedia/LangtonsAnt.lean, line 185](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LangtonsAnt.lean#L185).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/LangtonsAnt.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LangtonsAnt.lean)
- [Wikipedia: Langton's ant](https://en.wikipedia.org/wiki/Langton%27s_ant)
