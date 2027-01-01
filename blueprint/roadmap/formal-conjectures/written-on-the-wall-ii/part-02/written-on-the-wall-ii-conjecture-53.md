---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture53.conjecture53
statement: formalized
---

# Written on the Wall II - Conjecture 53

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 13 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture53.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture53.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture53.conjecture53`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000245&version=1).

> WOWII [Conjecture 53](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$f(G) \ge 2 \left\lceil \frac{\mathrm{mode}_{\min}(\overline{G})}{\deg_{\mathrm{avg}}(G)}
> \right\rceil,$$
>
> where $f(G)$ is the order of a largest induced forest, $\mathrm{mode}_{\min}(\overline{G})$ is the
> smallest most frequent degree of the complement $\overline{G}$, and $\deg_{\mathrm{avg}}(G)$ is the
> average degree. The right side grows with the mode, so the claim says that some most frequent
> degree of $\overline{G}$ satisfies the bound. The statement assumes at least two vertices, so that
> $\deg_{\mathrm{avg}}(G) > 0$.
>
> The claim is false. Take the vertices $0, \dots, 9$ and the edges $05, 07, 08, 09, 16,
> 18, 28, 39, 49, 57, 59, 68, 79$. Here $f = 7$ and $\deg_{\mathrm{avg}}(G) = 13/5$. The only most
> frequent degree of $\overline{G}$ is $8$, so the right side is $2 \lceil 40/13 \rceil = 8$.

```lean
theorem conjecture53 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] [Nontrivial α]
      (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      let cnt := fun d => (Finset.univ.filter fun v => Gᶜ.degree v = d).card
      let avg := (∑ v, (G.degree v : ℝ)) / Fintype.card α
      ∃ d, (∀ e, cnt e ≤ cnt d) ∧ 2 * ⌈(d : ℝ) / avg⌉ ≤ (G.largestInducedForestSize : ℤ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture53.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture53.lean#L53).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture53.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/WrittenOnTheWallII/GraphConjecture53.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
