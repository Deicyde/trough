---
declaration: theorem
origin: cited
lean: Mathoverflow516565.mathoverflow_516565
statement: formalized
---

# Mathoverflow 516565: Four-light generators of even-weight cyclic fields

> Let $p>5$ be prime, and let $C_p$ be the set of binary patterns indexed by
> $\{0,\ldots,p-1\}$ with an even number of nonzero entries. Addition is entrywise modulo $2$,
> and multiplication is cyclic convolution modulo $2$. The multiplicative identity has every entry
> except the zeroth equal to $1$.
>
> Sending a pattern to the corresponding polynomial gives a ring isomorphism between $C_p$ and
> $\mathbb F_2[X]/(1+X+\cdots+X^{p-1})$. This ring is a field precisely when $2$ generates the
> multiplicative group modulo $p$. The question asks whether, in every such case, a pattern with
> exactly four nonzero entries generates all nonzero elements by its positive powers. The asker
> verified this for all relevant primes up to $269$.
>
> *References:*
> - [mathoverflow/516565](https://mathoverflow.net/questions/516565).
> - Asked by [*Philip Weiss*](https://mathoverflow.net/users/477593/philip-weiss).

*Quoted from [FormalConjectures/Mathoverflow/516565.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516565.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow516565.mathoverflow_516565`

Open: stated without proof.

> Whenever $p>5$ is prime and the even-weight patterns form a field, is there a pattern with
> exactly four nonzero entries whose positive powers include every nonzero even-weight pattern?

```lean
theorem mathoverflow_516565 :
    ∀ p : ℕ, p.Prime → 5 < p → IsField (LightRing p) →
      ∃ A : Finset ℕ, A ⊆ Finset.range p ∧ A.card = 4 ∧
        ∀ B : Finset ℕ, B ⊆ Finset.range p → Even B.card → B.Nonempty →
          ∃ k : ℕ, 0 < k ∧ pattern p A ^ k = pattern p B
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md). Declared in [FormalConjectures/Mathoverflow/516565.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516565.lean#L57).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/516565.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516565.lean)
- [mathoverflow/516565](https://mathoverflow.net/questions/516565)
