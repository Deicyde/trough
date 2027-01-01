---
declaration: theorem
origin: cited
lean: Erdos1088.erdos_1088, Erdos1088.erdos_1088.variants.sqrt_bound
statement: formalized
---

# Erdős Problem 1088

> *References:*
> - [erdosproblems.com/1088](https://www.erdosproblems.com/1088)
> - [HHKK26] W. Howe, G. Huffman, J. Kohlmeyer and L. Kruer, *Subexponential bounds for
>   distinct-distance subsets*. Hexagon preprint 2611.00766 (2026).
> - [Ei26] F. Eibl, *Distinct distances in high dimension: a square-root bound for Erdős problem
>   1088* (2026).
>   https://github.com/friedrich-eibl/math/tree/c2a54916a1a28c0a976295b43a87c046ef9e7064/erdos-1088

*Quoted from [FormalConjectures/ErdosProblems/1088.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1088.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1088](https://www.erdosproblems.com/1088).

The file states 2 research or textbook statements: 2 solved. It also has 1 API statement, counted here but not shown.

## `Erdos1088.erdos_1088`

Solved: stated here without proof.

> Let $f_d(n)$ be the minimal $m$ such that any set of $m$ points in $\mathbb{R}^d$ contains a set of
> $n$ points for which any two determined distances are distinct. Erdős Problem 1088 asks to
> estimate $f_d(n)$. In particular, is it true that, for every fixed $n \geq 3$,
>
> $$
> f_d(n) = 2^{o(d)}
> $$
>
> as $d \to \infty$?
>
> The little-$o$ condition is stated after taking the base-$2$ logarithm.
>
> Yes. Howe, Huffman, Kohlmeyer and Kruer proved $f_d(n) \leq 2^{O_n(\sqrt{d} \log d)}$ [HHKK26].

```lean
theorem erdos_1088 :
    ∀ n ≥ 3,
      (fun d : ℕ ↦ Real.logb 2 (f d n : ℝ)) =o[atTop] (fun d : ℕ ↦ (d : ℝ))
```

Category `research solved`; AMS [51 Geometry](../../../by-subject/part-02/51-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/1088.lean, line 81](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1088.lean#L81).

## `Erdos1088.erdos_1088.variants.sqrt_bound`

Solved: stated here without proof.

> For every fixed $n \geq 3$ there is a constant $C_n$ such that $f_d(n) \leq 2^{C_n \sqrt{d}}$
> for all $d \geq 1$.
>
> This was proved in [Ei26]. It removes the $\log d$ factor from the bound of [HHKK26].

```lean
theorem erdos_1088.variants.sqrt_bound :
    ∀ n ≥ 3, ∃ C : ℝ, ∀ d ≥ 1, (f d n : ℝ) ≤ 2 ^ (C * Real.sqrt d)
```

Category `research solved`; AMS [51 Geometry](../../../by-subject/part-02/51-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/1088.lean, line 93](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1088.lean#L93).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1088.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1088.lean)
- [erdosproblems.com/1088](https://www.erdosproblems.com/1088)
