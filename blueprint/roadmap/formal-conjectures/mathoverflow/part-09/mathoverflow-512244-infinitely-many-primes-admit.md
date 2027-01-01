---
declaration: theorem
origin: cited
lean: Mathoverflow512244.mathoverflow_512244
statement: formalized
---

# Mathoverflow 512244: Infinitely many primes admitting certain quadratic orthomorphisms

> For an odd prime $p$ and $a,b\in\mathbb F_p$, define
>
> $$\left[a,b\right](x)=\frac{a-b}{2}x^{(p+1)/2}+\frac{a+b}{2}x.$$
>
> The question asks whether there are infinitely many primes $p$ for which some non-affine map
> $[a,b]$ is such that $[a,b]$, $[a,b]+1$, and $[b,a]+1$ are all permutations of cycle type
> $(1,p-1)$. Since $[a,b](0)=0$, the map is affine if and only if $a=b$.
>
> *References:*
> - [mathoverflow/512244](https://mathoverflow.net/questions/512244).
> - Asked by [*Anurag*](https://mathoverflow.net/users/34180/anurag).

*Quoted from [FormalConjectures/Mathoverflow/512244.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/512244.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow512244.mathoverflow_512244`

Open: stated without proof.

> Are there infinitely many odd primes $p$ for which there exist $a\ne b$ in $\mathbb F_p$
> such that $[a,b]$, $[a,b]+1$, and $[b,a]+1$ are all permutations of cycle type $(1,p-1)$?

```lean
theorem mathoverflow_512244 :
    {p : ℕ | p.Prime ∧ p ≠ 2 ∧ ∃ _ : Fact p.Prime, ∃ a b : ZMod p, a ≠ b ∧
      HasCycleTypeOneAnd p (quadMap p a b) ∧
      HasCycleTypeOneAnd p (fun x => quadMap p a b x + 1) ∧
      HasCycleTypeOneAnd p (fun x => quadMap p b a x + 1)}.Infinite
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/512244.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/512244.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/512244.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/512244.lean)
- [mathoverflow/512244](https://mathoverflow.net/questions/512244)
