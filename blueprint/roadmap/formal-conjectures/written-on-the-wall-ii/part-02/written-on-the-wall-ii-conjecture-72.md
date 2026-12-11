---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture72.conjecture72
statement: formalized
---

# Written on the Wall II - Conjecture 72

> **Verbatim statement (WOWII #72, status O):**
> > If G is a simple connected graph, then tree(G) ≥ CEIL[average of ecc(v) + maximum of λ(v) /3]
>
> **Source:** http://cms.uhd.edu/faculty/delavinae/research/wowII/all.html#conj72
>
>
> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/)

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture72.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture72.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture72.conjecture72`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-30-000020](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-30-000020); a Lean proof is at [https://github.com/RhudeJJJJ/formal-conjectures/blob/83fe1c1cd889d6b0635d8ca56e87072db2644bda/Proofs/WOWII72/Full.lean#L55](https://github.com/RhudeJJJJ/formal-conjectures/blob/83fe1c1cd889d6b0635d8ca56e87072db2644bda/Proofs/WOWII72/Full.lean#L55).

> The universal WOWII72 assertion is false. Only the maximum local independence
> number is divided by three; the different reading dividing the whole sum is not used.
> See Gebendorfer, An unbounded deficit in Written on the Wall II Conjecture72 (2026),
> https://github.com/google-deepmind/formal-conjectures/issues/7662.
> A 17-vertex counterexample, with a Lean proof verified by Palomar, is given in
> C. Rolando, A 17-vertex counterexample to Graffiti conjecture 72 (2026),
> https://doi.org/10.5281/zenodo.24662163.

```lean
theorem conjecture72 : ¬ conjecture72Statement
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture72.lean, line 58](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture72.lean#L58).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture72.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture72.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/)
