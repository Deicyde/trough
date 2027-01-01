---
declaration: theorem
origin: cited
lean: Arxiv.«2504.10927».nip_localRing_henselian
statement: formalized
---

# NIP local rings are henselian

> Johnson gives reformulations of the conjecture that NIP local rings are henselian.
>
> A commutative local ring is a structure in the language of rings. A partitioned formula
> $\varphi(x; y)$ has the independence property in $R$ if for every $n$ there are
> $a_0, \dots, a_{n-1}$ and, for every $S \subseteq \{0, \dots, n-1\}$, a tuple $b_S$ with
> $R \models \varphi(a_i; b_S)$ if and only if $i \in S$. The ring is NIP if no formula has the
> independence property. By compactness this is the same as the complete theory of $R$ being NIP.
>
> *References:*
> - [Translating between NIP integral domains and topological fields](https://arxiv.org/abs/2504.10927)
>   by *Will Johnson*, arXiv:2504.10927 (2025)

*Quoted from [FormalConjectures/Arxiv/2504.10927/NIPLocalRingsHenselian.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2504.10927/NIPLocalRingsHenselian.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2504.10927».nip_localRing_henselian`

Open: stated without proof.

> Every NIP commutative local ring is henselian. NIP refers to the pure ring structure.

```lean
theorem nip_localRing_henselian (R : Type) [CommRing R] [IsLocalRing R]
    (h : letI := FirstOrder.Ring.compatibleRingOfRing R; IsNIP Language.ring R) :
    HenselianLocalRing R
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [13 Commutative algebra](../../by-subject/part-01/13-commutative-algebra/README.md). Declared in [FormalConjectures/Arxiv/2504.10927/NIPLocalRingsHenselian.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2504.10927/NIPLocalRingsHenselian.lean#L56).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2504.10927/NIPLocalRingsHenselian.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2504.10927/NIPLocalRingsHenselian.lean)
- [Translating between NIP integral domains and topological fields](https://arxiv.org/abs/2504.10927)
