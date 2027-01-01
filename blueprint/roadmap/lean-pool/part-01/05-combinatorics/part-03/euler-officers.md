---
declaration: theorem
origin: cited
lean: EulerOfficers.exists_isOfficerSquare_iff, EulerOfficers.not_exists_isOfficerSquare_six, EulerOfficers.exists_isOfficerSquare_four_mul_add_two, EulerOfficers.LatinSquare.exists_orthogonal_iff
statement: formalized
proof: formalized
---

# Euler's thirty-six officers: orthogonal Latin squares of every order

> Euler asks for a square of n² officers, of n ranks and from n regiments, in which each row and each column has every rank and every regiment. Such a square is a pair of orthogonal Latin squares. It exists exactly when n is neither 2 nor 6. So Euler was right that the thirty-six officers cannot be arranged (Tarry's theorem), and wrong for n = 10, 14, 18 and every greater n = 4k + 2 (the theorem of Bose, Shrikhande and Parker). The case n = 6 reduces every Latin square to one of 22 by isotopy and searches the transversals of each. The squares of the other orders come from finite fields, products, cyclic starters and truncated transversal designs.

*Quoted from the card [LeanPool/projects/euler-officers.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/euler-officers.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`EulerOfficers.exists_isOfficerSquare_iff`](https://leanpool.github.io/lean-pool/LeanPool/EulerOfficers/Officers.html#EulerOfficers.exists_isOfficerSquare_iff) (theorem; a main declaration), declared in [LeanPool/EulerOfficers/Officers.lean, line 63](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/EulerOfficers/Officers.lean#L63): “A square of n² officers, of n ranks and from n regiments, with every rank and every regiment once in each row and each column and no two officers alike, exists exactly when n is neither 2 nor 6.” Its source, as the card gives it: “Euler, E530, § 1 for the question. The answer is due to Tarry (1900) and to Bose, Shrikhande and Parker (1959–1960).”
- [`EulerOfficers.not_exists_isOfficerSquare_six`](https://leanpool.github.io/lean-pool/LeanPool/EulerOfficers/Officers.html#EulerOfficers.not_exists_isOfficerSquare_six) (theorem; a main declaration), declared in [LeanPool/EulerOfficers/Officers.lean, line 68](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/EulerOfficers/Officers.lean#L68): “Thirty-six officers, of six ranks and from six regiments, cannot be arranged so.” Its source, as the card gives it: “Euler, E530, § 144, without a proof; G. Tarry (1900).”
- [`EulerOfficers.exists_isOfficerSquare_four_mul_add_two`](https://leanpool.github.io/lean-pool/LeanPool/EulerOfficers/Officers.html#EulerOfficers.exists_isOfficerSquare_four_mul_add_two) (theorem; a main declaration), declared in [LeanPool/EulerOfficers/Officers.lean, line 74](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/EulerOfficers/Officers.lean#L74): “For every k at least 2 the officers can be arranged for n = 4k + 2.” Its source, as the card gives it: “Contrary to Euler, E530, § 144; Bose, Shrikhande and Parker (1960).”
- [`EulerOfficers.LatinSquare.exists_orthogonal_iff`](https://leanpool.github.io/lean-pool/LeanPool/EulerOfficers/Classification.html#EulerOfficers.LatinSquare.exists_orthogonal_iff) (theorem; a main declaration), declared in [LeanPool/EulerOfficers/Classification.lean, line 292](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/EulerOfficers/Classification.lean#L292): “On a finite set there are two orthogonal Latin squares exactly when its number of elements is neither 2 nor 6.” Its source, as the card gives it: “R. C. Bose, S. S. Shrikhande and E. T. Parker, Canad. J. Math. 12 (1960), 189–203.”

## Project

- Authors: Google DeepMind, Michel Hua.
- Source: *Recherches sur une nouvelle espèce de quarrés magiques (L. Euler, E530)*, [https://scholarlycommons.pacific.edu/euler-works/530/](https://scholarlycommons.pacific.edu/euler-works/530/).
- The card's note on its source: “The definitions and proofs on Latin squares are Google DeepMind's, copied from PaperLib, release v4.36.0 of formal-papers (Apache-2.0): seven files of Combinatorics/LatinSquare and Combinatorics/Configuration/MOLS.lean. Only the declarations used are kept. Euler's statement on the officers, in Officers.lean, comes from Commutator-IO/EulerArchivesProofs, commit 73e942c157ab54373ce59cff384fbc0974a4eab0 (Apache-2.0).”
- Project repository: [google-deepmind/formal-papers](https://github.com/google-deepmind/formal-papers), at commit [73c76b4b](https://github.com/google-deepmind/formal-papers/tree/73c76b4ba5589d4214cc55baeacc7d3984d29c86).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05B15, 01A50.
- In Lean Pool: [LeanPool/EulerOfficers](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/EulerOfficers), from the card [LeanPool/projects/euler-officers.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/euler-officers.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/euler-officers.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/euler-officers.yaml)
- [Lean Pool at e17b2049: LeanPool/EulerOfficers](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/EulerOfficers)
