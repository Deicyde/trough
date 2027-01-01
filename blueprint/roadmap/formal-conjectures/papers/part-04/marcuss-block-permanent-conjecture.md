---
declaration: theorem
origin: cited
lean: MarcusBlockPermanent.marcus_block_permanent, MarcusBlockPermanent.marcus_block_permanent.variants.entrywise_nonneg
statement: formalized
---

# Marcus's block permanent conjecture

> Partition a Hermitian positive semidefinite matrix $A$ into $m$ block rows and columns,
> with each block of order $k$. Marcus conjectured that replacing each block by its permanent
> can only decrease the permanent. Tubbenhauer's Theorem 1A.1 gives the inequality for
> $m \le 4$, for $m = 5$ and $k \ge 3$, and for sufficiently large $k$ for each fixed $m$.
>
> *References:*
> * [M. Marcus and H. Minc, *Permanents*, Conjecture 9 (1965)](https://doi.org/10.1080/00029890.1965.11970575)
> * [D. Tubbenhauer, *Positivity in symmetric webs and block permanents*, §1A](https://arxiv.org/html/2611.22058v1#S1.SS1)
> * [Open Problems in Numerical Linear Algebra, MI-12](https://github.com/ajt60gaibb/OpenProblemsInNLA/tree/main/matrix-inequalities-and-norms/MI-12)

*Quoted from [FormalConjectures/Paper/MarcusBlockPermanent.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/MarcusBlockPermanent.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 1 open and 1 textbook result.

## `MarcusBlockPermanent.marcus_block_permanent`

Open: stated without proof.

> The permanent of the matrix of block permanents is at most the permanent of $A$.

```lean
theorem marcus_block_permanent (hm : 2 ≤ m) (hk : 2 ≤ k) (hA : A.PosSemidef) :
    (Matrix.of fun i j : Fin m ↦ (A.submatrix (Prod.mk i) (Prod.mk j)).permanent).permanent ≤
      A.permanent
```

Category `research open`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Paper/MarcusBlockPermanent.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/MarcusBlockPermanent.lean#L44).

## `MarcusBlockPermanent.marcus_block_permanent.variants.entrywise_nonneg`

Textbook result, proved here.

> For entrywise nonnegative matrices, the block permanent sums exactly those terms
> of the full permanent for which each block is sent to a single block.

```lean
theorem marcus_block_permanent.variants.entrywise_nonneg (hk : 0 < k) (hA : ∀ i j, 0 ≤ A i j) :
    (Matrix.of fun i j : Fin m ↦ (A.submatrix (Prod.mk i) (Prod.mk j)).permanent).permanent ≤
      A.permanent
```

Category `textbook`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Paper/MarcusBlockPermanent.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/MarcusBlockPermanent.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/MarcusBlockPermanent.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/MarcusBlockPermanent.lean)
- [M. Marcus and H. Minc, *Permanents*, Conjecture 9 (1965)](https://doi.org/10.1080/00029890.1965.11970575)
