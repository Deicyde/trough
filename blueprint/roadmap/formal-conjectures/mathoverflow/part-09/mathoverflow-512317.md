---
declaration: theorem
origin: cited
lean: Mathoverflow512317.mathoverflow_512317
statement: formalized
---

# Mathoverflow 512317

> Let $\mathcal{F}$ be a finite union-closed family of finite sets, and let
> $U(\mathcal{F})$ be the union of all members of $\mathcal{F}$. For $x\in U(\mathcal{F})$, let
> $f_x$ be the number of members of $\mathcal{F}$ containing $x$. The family is separating if for
> every two distinct elements of $U(\mathcal{F})$ there is a member containing exactly one of them.
>
> Does there exist such a family satisfying
>
> $$\sum_{x\in U(\mathcal{F})}2^{f_x}<|U(\mathcal{F})|\,2^{|\mathcal{F}|/2}?$$
>
> *References:*
> - [mathoverflow/512317](https://mathoverflow.net/questions/512317), asked by user
>   [*Fabius Wiesner*](https://mathoverflow.net/users/136218/fabius-wiesner).
> - [BrSc15] Henning Bruhn and Oliver Schaudt, *The journey of the union-closed sets conjecture*,
>   [arXiv:1309.3297](https://arxiv.org/abs/1309.3297), Section 6.3.

*Quoted from [FormalConjectures/Mathoverflow/512317.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/512317.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow512317.mathoverflow_512317`

Open: stated without proof.

> Is there a finite separating union-closed family with
> $\sum_{x\in U(\mathcal{F})}2^{f_x}<|U(\mathcal{F})|\,2^{|\mathcal{F}|/2}$?

```lean
theorem mathoverflow_512317 :
    ∃ F : Finset (Finset ℕ), UnionClosed.IsUnionClosed F ∧ IsSeparating F ∧
      (∑ x ∈ groundSet F, (2 : ℝ) ^ frequency F x) <
        ((groundSet F).card : ℝ) * (2 : ℝ) ^ ((F.card : ℝ) / 2)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Mathoverflow/512317.lean, line 60](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/512317.lean#L60).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/512317.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/512317.lean)
- [mathoverflow/512317](https://mathoverflow.net/questions/512317)
