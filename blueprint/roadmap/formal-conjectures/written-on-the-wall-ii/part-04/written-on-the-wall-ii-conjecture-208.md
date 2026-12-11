---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture208.conjecture208
statement: formalized
---

# Written on the Wall II - Conjecture 208

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 9 December 2026) lists this conjecture as open, with a proof submitted on 20
> November 2026 that has not been reviewed. Ehud Tamir's formal proof is registered on Palomar
> (PALOMAR-2026-11-28-000056).

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture208.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture208.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture208.conjecture208`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000056](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000056).

> WOWII [Conjecture 208](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html):
>
> Let $G$ be a simple connected graph on $n > 1$ vertices. If
>
> $$\frac{1}{2} \left(1 + \frac{2}{3} |E(\overline{G})|\right) \le \mu(G),$$
>
> then $G$ has a Hamiltonian path. Here $\overline{G}$ is the complement of $G$ and $\mu(G)$ is the
> matching number.

```lean
theorem conjecture208 [Nontrivial α] (G : SimpleGraph α) [DecidableRel G.Adj] (h : G.Connected)
    (hG : (1 + 2 / 3 * (Gᶜ.edgeFinset.card : ℝ)) / 2 ≤ G.matchingNumber) :
    ∃ a b : α, ∃ p : G.Walk a b, p.IsHamiltonian
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture208.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture208.lean#L49).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture208.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture208.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
