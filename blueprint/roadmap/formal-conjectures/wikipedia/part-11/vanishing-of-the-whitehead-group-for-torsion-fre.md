---
declaration: theorem
origin: cited
lean: WhiteheadGroup.hasTrivialWhiteheadGroup_of_subsingleton, WhiteheadGroup.bass_heller_swan_free_abelian, WhiteheadGroup.hasTrivialWhiteheadGroup_cyclic_iff, WhiteheadGroup.whitehead_group_vanishing_conjecture
statement: formalized
---

# Vanishing of the Whitehead group for torsion-free groups

> For a group $G$, Whitehead [Wh50] defined the *Whitehead group*
> $\operatorname{Wh}(G) = K_1(\mathbb{Z}[G]) / \{\pm g : g \in G\}$ by dividing the stabilized
> general linear group $\operatorname{GL}(\mathbb{Z}[G])$ by elementary transvection matrices and
> trivial units $\pm g$ ($g \in G$); see also Milnor's survey [Mi66].
>
> Bass, Heller, and Swan [BHS64] proved $\operatorname{Wh}(\mathbb{Z}^d) = 0$ for finitely generated
> free abelian groups, while for a finite cyclic group $C_n$ ($n \ge 1$) combining Higman's unit
> theorem [Hi40] with $SK_1(\mathbb{Z}[C_n]) = 0$ [BMS67] gives $\operatorname{Wh}(C_n) = 0$
> precisely when $n \in \{1, 2, 3, 4, 6\}$ (see [Co73, §11]). It is conjectured that
> $\operatorname{Wh}(G) = 0$ for every torsion-free group $G$.
>
> *References:*
> - [Wikipedia: Whitehead torsion](https://en.wikipedia.org/wiki/Whitehead_torsion)
> - [Hi40] G. Higman, *The units of group-rings*, Proc. London Math. Soc. (2) **46** (1940),
>   231–248, https://doi.org/10.1112/plms/s2-46.1.231.
> - [Wh50] J. H. C. Whitehead, *Simple homotopy types*, Amer. J. Math. **72** (1950), no. 1, 1–57,
>   https://doi.org/10.2307/2372133.
> - [BHS64] H. Bass, A. Heller, R. G. Swan, *The Whitehead group of a polynomial extension*, Publ.
>   Math. Inst. Hautes Études Sci. **22** (1964), 61–79, https://doi.org/10.1007/BF02684690.
> - [Mi66] J. Milnor, *Whitehead torsion*, Bull. Amer. Math. Soc. **72** (1966), no. 3, 358–426,
>   https://doi.org/10.1090/S0002-9904-1966-11484-2.
> - [BMS67] H. Bass, J. Milnor, J.-P. Serre, *Solution of the congruence subgroup problem for
>   $\operatorname{SL}_n$ ($n \ge 3$) and $\operatorname{Sp}_{2n}$ ($n \ge 2$)*, Publ. Math. Inst.
>   Hautes Études Sci. **33** (1967), 59–137, https://doi.org/10.1007/BF02684586.
> - [Co73] M. M. Cohen, *A Course in Simple-Homotopy Theory*, Graduate Texts in Mathematics **10**,
>   Springer, 1973.

*Quoted from [FormalConjectures/Wikipedia/WhiteheadGroup.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/WhiteheadGroup.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 1 open, 2 solved and 1 textbook result. It also has 2 test statements and 2 API statements, counted here but not shown.

## `WhiteheadGroup.hasTrivialWhiteheadGroup_of_subsingleton`

Textbook result, stated without proof.

> **Trivial group case**: $\operatorname{Wh}(G) = 0$ when $G$ is trivial, via Euclidean row and
> column reduction over $\mathbb{Z}$.

```lean
theorem hasTrivialWhiteheadGroup_of_subsingleton (G : Type*) [Group G] [Subsingleton G] :
    HasTrivialWhiteheadGroup G
```

Category `textbook`; AMS [19 K-theory](../../by-subject/part-01/19-k-theory/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/WhiteheadGroup.lean, line 150](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/WhiteheadGroup.lean#L150).

## `WhiteheadGroup.bass_heller_swan_free_abelian`

Solved: stated here without proof.

> **Bass–Heller–Swan theorem** [BHS64]: the Whitehead group of every finitely generated free abelian
> group $\mathbb{Z}^d$ vanishes.

```lean
theorem bass_heller_swan_free_abelian (d : ℕ) :
    HasTrivialWhiteheadGroup (Multiplicative (Fin d → ℤ))
```

Category `research solved`; AMS [19 K-theory](../../by-subject/part-01/19-k-theory/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/WhiteheadGroup.lean, line 159](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/WhiteheadGroup.lean#L159).

## `WhiteheadGroup.hasTrivialWhiteheadGroup_cyclic_iff`

Solved: stated here without proof.

> **Finite cyclic groups** [Hi40, BMS67, Co73]: for $n \ge 1$, the cyclic group $C_n$ of order $n$
> satisfies $\operatorname{Wh}(C_n) = 0$ precisely for $n \in \{1, 2, 3, 4, 6\}$, combining Higman's
> characterization of trivial units in $\mathbb{Z}[C_n]$ [Hi40] with $SK_1(\mathbb{Z}[C_n]) = 0$
> [BMS67] (see [Co73, §11]). The guard $1 \le n$ excludes `ZMod 0`, which is isomorphic to
> $\mathbb{Z}$ rather than a finite cyclic group.

```lean
theorem hasTrivialWhiteheadGroup_cyclic_iff {n : ℕ} (hn : 1 ≤ n) :
    HasTrivialWhiteheadGroup (Multiplicative (ZMod n)) ↔ n ∈ ({1, 2, 3, 4, 6} : Set ℕ)
```

Category `research solved`; AMS [19 K-theory](../../by-subject/part-01/19-k-theory/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/WhiteheadGroup.lean, line 171](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/WhiteheadGroup.lean#L171).

## `WhiteheadGroup.whitehead_group_vanishing_conjecture`

Open: stated without proof.

> **Whitehead group vanishing conjecture** [Mi66]: for every torsion-free group $G$, the Whitehead
> group $\operatorname{Wh}(G)$ vanishes.

```lean
theorem whitehead_group_vanishing_conjecture (G : Type*) [Group G]
    (hG : Monoid.IsTorsionFree G) :
    HasTrivialWhiteheadGroup G
```

Category `research open`; AMS [19 K-theory](../../by-subject/part-01/19-k-theory/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/WhiteheadGroup.lean, line 180](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/WhiteheadGroup.lean#L180).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/WhiteheadGroup.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/WhiteheadGroup.lean)
- [Wikipedia: Whitehead torsion](https://en.wikipedia.org/wiki/Whitehead_torsion)
