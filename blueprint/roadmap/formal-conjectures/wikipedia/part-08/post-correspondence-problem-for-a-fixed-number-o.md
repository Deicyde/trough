---
declaration: theorem
origin: cited
lean: PostCorrespondenceProblem.pcp_one_decidable, PostCorrespondenceProblem.pcp_undecidable, PostCorrespondenceProblem.pcp_two_decidable, PostCorrespondenceProblem.pcp_ge_five_undecidable, PostCorrespondenceProblem.pcp_three_decidable, PostCorrespondenceProblem.pcp_four_decidable
statement: formalized
---

# Post correspondence problem for a fixed number of word pairs

> Given two lists $(u_0, \dots, u_{n-1})$ and $(v_0, \dots, v_{n-1})$ of finite words over an
> alphabet of cardinality $\ge 2$, the **Post correspondence problem** asks if some nonempty index
> sequence $(i_1, \dots, i_m)$ satisfies $u_{i_1} \cdots u_{i_m} = v_{i_1} \cdots v_{i_m}$.
> Any finite alphabet of size $\ge 2$ embeds into `{false, true}^*` via an injective monoid
> morphism without changing the pair count $n$, so formalising over `List Bool` is equivalent to the
> general multi-letter formulation.
>
> Emil Post (1946) proved that the unrestricted problem is undecidable. Fixing the number $n$ of
> word pairs, Ehrenfeucht, Karhumäki, and Rozenberg (1982) proved decidability for $n \le 2$, while
> Turlough Neary (2015) proved undecidability for every $n \ge 5$. Decidability for $n = 3$ and for
> $n = 4$ remains open.
>
> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/Post_correspondence_problem)
> - E. L. Post, *A variant of a recursively unsolvable problem*, Bull. Amer. Math. Soc. **52**
>   (1946), 264–268.
> - A. Ehrenfeucht, J. Karhumäki, and G. Rozenberg, *The (generalized) Post correspondence problem
>   with lists consisting of two words is decidable*, Theoret. Comput. Sci. **21** (1982), 119–144.
> - T. Neary, *Undecidability in binary tag systems and the Post correspondence problem for five
>   pairs of words*, in *STACS 2015*, LIPIcs **30** (2015), 649–661.

*Quoted from [FormalConjectures/Wikipedia/PostCorrespondenceProblem.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/PostCorrespondenceProblem.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 6 research or textbook statements: 2 open, 3 solved and 1 textbook result. It also has 3 test statements and 1 API statement, counted here but not shown.

## `PostCorrespondenceProblem.pcp_one_decidable`

Textbook result, proved here.

> The $1$-pair Post correspondence problem is algorithmically decidable.

```lean
theorem pcp_one_decidable : ComputablePred (HasFixedSizePCPSolution 1)
```

Category `textbook`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [68 Computer science](../../by-subject/part-02/68-computer-science/README.md). Declared in [FormalConjectures/Wikipedia/PostCorrespondenceProblem.lean, line 125](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/PostCorrespondenceProblem.lean#L125).

## `PostCorrespondenceProblem.pcp_undecidable`

Solved: stated here without proof.

> **Post's theorem (1946).** The general Post correspondence problem is undecidable.

```lean
theorem pcp_undecidable : ¬ ComputablePred HasPCPSolution
```

Category `research solved`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [68 Computer science](../../by-subject/part-02/68-computer-science/README.md). Declared in [FormalConjectures/Wikipedia/PostCorrespondenceProblem.lean, line 143](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/PostCorrespondenceProblem.lean#L143).

## `PostCorrespondenceProblem.pcp_two_decidable`

Solved: stated here without proof.

> **Ehrenfeucht–Karhumäki–Rozenberg theorem (1982).** The Post correspondence problem for $2$
> pairs of words is decidable.

```lean
theorem pcp_two_decidable : ComputablePred (HasFixedSizePCPSolution 2)
```

Category `research solved`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [68 Computer science](../../by-subject/part-02/68-computer-science/README.md). Declared in [FormalConjectures/Wikipedia/PostCorrespondenceProblem.lean, line 149](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/PostCorrespondenceProblem.lean#L149).

## `PostCorrespondenceProblem.pcp_ge_five_undecidable`

Solved: stated here without proof.

> **Neary's theorem (2015).** For every $n \ge 5$, the Post correspondence problem for $n$ pairs
> of words is undecidable.

```lean
theorem pcp_ge_five_undecidable (n : ℕ) (hn : 5 ≤ n) :
    ¬ ComputablePred (HasFixedSizePCPSolution n)
```

Category `research solved`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [68 Computer science](../../by-subject/part-02/68-computer-science/README.md). Declared in [FormalConjectures/Wikipedia/PostCorrespondenceProblem.lean, line 155](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/PostCorrespondenceProblem.lean#L155).

## `PostCorrespondenceProblem.pcp_three_decidable`

Open: stated without proof.

> Is the Post correspondence problem for $3$ pairs of words decidable?

```lean
theorem pcp_three_decidable : ComputablePred (HasFixedSizePCPSolution 3)
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [68 Computer science](../../by-subject/part-02/68-computer-science/README.md). Declared in [FormalConjectures/Wikipedia/PostCorrespondenceProblem.lean, line 161](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/PostCorrespondenceProblem.lean#L161).

## `PostCorrespondenceProblem.pcp_four_decidable`

Open: stated without proof.

> Is the Post correspondence problem for $4$ pairs of words decidable?

```lean
theorem pcp_four_decidable : ComputablePred (HasFixedSizePCPSolution 4)
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [68 Computer science](../../by-subject/part-02/68-computer-science/README.md). Declared in [FormalConjectures/Wikipedia/PostCorrespondenceProblem.lean, line 166](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/PostCorrespondenceProblem.lean#L166).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/PostCorrespondenceProblem.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/PostCorrespondenceProblem.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Post_correspondence_problem)
