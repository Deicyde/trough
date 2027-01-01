---
declaration: theorem
origin: cited
lean: Mathoverflow278747.mathoverflow_278747
statement: formalized
---

# Mathoverflow 278747: Is the set of integers $a/(b+c)+b/(a+c)+c/(a+b)$ computable?

> Let
>
> $$C = \left\{n \in \mathbb{N} \setminus \{0\} : \exists a, b, c \in \mathbb{N} \setminus \{0\},\;
>   \frac{a}{b+c} + \frac{b}{a+c} + \frac{c}{a+b} = n\right\}.$$
>
> The smallest positive integers $a, b, c$ with
> $\frac{a}{b+c} + \frac{b}{a+c} + \frac{c}{a+b} = 4$ have about $80$ digits.
>
> Is the set $C$ computable?
>
> No odd positive integer belongs to $C$. For each $n$, membership of $n$ in $C$ is equivalent
> to the existence of a positive rational point on a certain elliptic curve, and deciding this
> is not known to be algorithmic without hypotheses such as the finiteness of the
> Tate--Shafarevich group.
>
> *References:*
> - [mathoverflow/278747](https://mathoverflow.net/questions/278747).
> - A. Bremner and A. Macleod, *An unusual cubic representation problem*,
>   Ann. Math. Inform. 43 (2014), 29--41.

*Quoted from [FormalConjectures/Mathoverflow/278747.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/278747.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow278747.mathoverflow_278747`

Open: stated without proof.

> Is the set $C$ computable?

```lean
theorem mathoverflow_278747 : ComputablePred IsRepresentable
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/278747.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/278747.lean#L57).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/278747.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/278747.lean)
- [mathoverflow/278747](https://mathoverflow.net/questions/278747)
