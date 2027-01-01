---
declaration: theorem
origin: cited
lean: Mathoverflow518031.mathoverflow_518031
statement: formalized
---

# Mathoverflow 518031

> Let $P,Q\in\mathbb{Z}[x]$ and let $\|P\|$ be the sum of the absolute values of the coefficients
> of $P$. Suppose that $P(n)$ divides $Q(n)$ for every integer
> $n\in[0,(\deg P+1)\|P\|+(\deg Q+1)\|Q\|]$. Does $P$ divide $Q$ in $\mathbb{Q}[x]$?
>
> It is classical that $P$ divides $Q$ in $\mathbb{Q}[x]$ if $P(n)$ divides $Q(n)$ for infinitely
> many integers $n$. The smaller bound $\|P\|+\|Q\|$ is not sufficient, as shown by $P=x+2$ and
> $Q=x^{14}-x^2$.
>
> *References:*
> - [mathoverflow/518031](https://mathoverflow.net/questions/518031), asked by user
>   [*Dattier*](https://mathoverflow.net/users/110301/dattier).

*Quoted from [FormalConjectures/Mathoverflow/518031.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518031.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow518031.mathoverflow_518031`

Open: stated without proof.

> If $P(n)$ divides $Q(n)$ for all integers $n$ from $0$ to
> $(\deg P+1)\|P\|+(\deg Q+1)\|Q\|$, does $P$ divide $Q$ in $\mathbb{Q}[x]$?
> We take $P$ nonzero, since the degree of the zero polynomial is conventionally $-\infty$.
> In Lean, as in the source, $0$ divides an integer $m$ if and only if $m=0$.

```lean
theorem mathoverflow_518031 :
    ∀ P Q : ℤ[X], P ≠ 0 →
      (∀ n : ℕ,
        n ≤ (P.natDegree + 1) * coeffNorm P + (Q.natDegree + 1) * coeffNorm Q →
        P.eval (n : ℤ) ∣ Q.eval (n : ℤ)) →
      P.map (Int.castRingHom ℚ) ∣ Q.map (Int.castRingHom ℚ)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md). Declared in [FormalConjectures/Mathoverflow/518031.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518031.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/518031.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518031.lean)
- [mathoverflow/518031](https://mathoverflow.net/questions/518031)
