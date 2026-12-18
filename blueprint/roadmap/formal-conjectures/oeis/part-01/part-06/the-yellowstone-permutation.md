---
declaration: theorem
origin: cited
lean: OeisA98550.below_diagonal_density
statement: formalized
---

# The Yellowstone permutation

> The Yellowstone permutation starts with $1,2,3$. Each subsequent term is the least unused
> positive integer coprime to the preceding term and sharing a factor greater than one with the
> term before that. We use the official indexing from one and extend the sequence by $a(0)=0$.
>
> *References:*
> - [OEIS A098550](https://oeis.org/A098550)
> - D. L. Applegate et al., [The Yellowstone Permutation](https://arxiv.org/abs/1501.01669)
> - [Official initial terms](https://oeis.org/A098550/b098550.txt)

*Quoted from [FormalConjectures/OEIS/98550.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/98550.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 12 test statements and 4 API statements, counted here but not shown.

## `OeisA98550.below_diagonal_density`

Open: stated without proof.

> OEIS Conjecture 6 states:
> "6. The value of |{k=1,..,n: a(k)<=k}|/n tends to 1/2."
> Thus $\#\{1\le k\le n : a(k)\le k\}/n \to 1/2$, including fixed points.

```lean
theorem below_diagonal_density :
    Filter.Tendsto (fun n : ℕ => (belowDiagonalCount n : ℝ) / (n : ℝ))
      Filter.atTop (nhds (1 / 2 : ℝ))
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/98550.lean, line 186](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/98550.lean#L186).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/98550.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/98550.lean)
- [OEIS A098550](https://oeis.org/A098550)
