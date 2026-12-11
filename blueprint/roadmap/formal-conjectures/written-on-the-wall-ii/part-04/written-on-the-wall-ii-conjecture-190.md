---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture190.conjecture190
statement: formalized
---

# Written on the Wall II - Conjecture 190

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 9 December 2026) lists this conjecture as open. It notes related results of
> Mafuta (2-connected hBcfree graphs with $\delta \ge L_s/2$ are Hamiltonian) and Mukwembi (claw-free
> graphs with $\delta > (L_s + 1)/2$ are Hamiltonian).

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture190.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture190.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `WrittenOnTheWallII.GraphConjecture190.conjecture190`

Open: stated without proof.

> WOWII [Conjecture 190](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html):
>
> Let $G$ be a simple connected graph on $n > 1$ vertices. If
>
> $$\frac{L_s(G) + 1}{2} \le \sigma(G),$$
>
> then $G$ has a Hamiltonian path. Here $L_s(G)$ is the largest number of leaves of a spanning tree
> of $G$ and $\sigma(G)$ is the second smallest degree.

```lean
theorem conjecture190 [Nontrivial α] (G : SimpleGraph α) [DecidableRel G.Adj] (h : G.Connected)
    (hG : (G.Ls + 1) / 2 ≤ G.secondSmallestDegree) :
    ∃ a b : α, ∃ p : G.Walk a b, p.IsHamiltonian
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture190.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture190.lean#L48).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture190.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture190.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
