---
declaration: theorem
origin: cited
lean: BrauerKBConjecture.brauer_kB_conjecture, BrauerKBConjecture.brauer_feit_quadratic_bound, BrauerKBConjecture.k_gv_theorem
statement: formalized
---

# Brauer's $k(B)$ Conjecture

> Given a prime $p$ and a finite group $G$, the complex irreducible characters
> $\operatorname{Irr}(G)$ partition into $p$-blocks. Each $p$-block $B$ determines a conjugacy class
> of defect $p$-subgroups $D \le G$. Setting $k(B) = |\operatorname{Irr}(B)|$, Brauer (1946, 1956)
> conjectured the upper bound $k(B) \le |D|$.
>
> Brauer and Feit (1959) proved the general quadratic bound $k(B) \le \frac{1}{4}|D|^2 + 1$. For
> $p$-solvable groups, Nagao (1962) reduced the conjecture to the $k(GV)$ problem—bounding the
> conjugacy class count of $V \rtimes G$ by $|V|$ when $G$ is a $p'$-group acting faithfully on a
> finite elementary abelian $p$-group $V$—which was completed by Gluck, Magaard, Riese, and Schmid
> (2004) building on Robinson and Thompson (1996). We formalize $p$-blocks via Osima's idempotent
> criterion and defect groups via Brauer's defect-class characterization (Isaacs 1976, Chapter 15).
>
> *References:*
> - [Wikipedia: Brauer's k(B)](https://en.wikipedia.org/wiki/Brauer%27s_k%28B%29_conjecture)
> - R. Brauer, *On blocks of characters of groups of finite order. II*, Proc. Natl. Acad. Sci.
>   U.S.A. **32** (1946), 215–219.
> - R. Brauer, *Zur Darstellungstheorie der Gruppen endlicher Ordnung*, Math. Z. **63** (1956),
>   406–444.
> - R. Brauer and W. Feit, *On the number of irreducible characters of finite groups in a given
>   block*, Proc. Natl. Acad. Sci. U.S.A. **45** (1959), 361–365.
> - H. Nagao, *On a conjecture of Brauer for $p$-solvable groups*, J. Math. Osaka City Univ. **13**
>   (1962), 35–38.
> - G. R. Robinson and J. G. Thompson, *On Brauer's $k(B)$-problem*, J. Algebra **184** (1996),
>   1143–1160.
> - D. Gluck, K. Magaard, U. Riese, and P. Schmid, *The solution of the $k(GV)$-problem*,
>   J. Algebra **279** (2004), 694–719.
> - I. M. Isaacs, *Character Theory of Finite Groups*, Academic Press, 1976, Ch. 15.

*Quoted from [FormalConjectures/Wikipedia/BrauerKBConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/BrauerKBConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 1 open and 2 solved. It also has 6 test statements and 1 API statement, counted here but not shown.

## `BrauerKBConjecture.brauer_kB_conjecture`

Open: stated without proof.

> **Brauer's $k(B)$ Conjecture** (1946): For any finite group $G$, prime $p$, $p$-block $B$ of
> $G$, and defect subgroup $D$ of $B$, the cardinality $|B|$ of ordinary characters in $B$ satisfies
> $|B| \le |D|$.

```lean
theorem brauer_kB_conjecture {G : Type} [Group G] [Fintype G]
    (p : ℕ) (P : Ideal AlgIntRing) (B : Finset (G → ℂ)) (D : Subgroup G)
    (hB : IsPBlock p P B) (hD : IsDefectGroup p P B D) :
    B.card ≤ Nat.card D
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/BrauerKBConjecture.lean, line 186](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/BrauerKBConjecture.lean#L186).

## `BrauerKBConjecture.brauer_feit_quadratic_bound`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000081&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000081&version=1).

> **Brauer–Feit Bound** (1959): For any finite group $G$, prime $p$, $p$-block $B$ of $G$, and
> defect subgroup $D$ of $B$, $|B| \le \frac{1}{4}|D|^2 + 1$. Stated from Brauer and Feit (1959).

```lean
theorem brauer_feit_quadratic_bound {G : Type} [Group G] [Fintype G]
    (p : ℕ) (P : Ideal AlgIntRing) (B : Finset (G → ℂ)) (D : Subgroup G)
    (hB : IsPBlock p P B) (hD : IsDefectGroup p P B D) :
    (B.card : ℚ) ≤ (1 / 4 : ℚ) * (Nat.card D : ℚ) ^ 2 + 1
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/BrauerKBConjecture.lean, line 196](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/BrauerKBConjecture.lean#L196).

## `BrauerKBConjecture.k_gv_theorem`

Solved: stated here without proof.

> **Solution of the $k(GV)$ Problem** (Gluck–Magaard–Riese–Schmid 2004): If $p$ is prime, $V$ is a
> finite elementary abelian $p$-group, and $G$ is a finite group with $p \nmid |G|$ acting faithfully
> on $V$ via $\varphi : G \to \operatorname{Aut}(V)$, then the number of conjugacy classes of the
> semidirect product $V \rtimes_\varphi G$ is at most $|V|$.

```lean
theorem k_gv_theorem (p : ℕ) (hp : p.Prime)
    (V : Type) [CommGroup V] [Finite V] (hV : ∀ v : V, v ^ p = 1)
    (G : Type) [Group G] [Finite G] (hcop : ¬ p ∣ Nat.card G)
    (φ : G →* MulAut V) (hfaith : Function.Injective φ) :
    Nat.card (ConjClasses (V ⋊[φ] G)) ≤ Nat.card V
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/BrauerKBConjecture.lean, line 207](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/BrauerKBConjecture.lean#L207).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/BrauerKBConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/BrauerKBConjecture.lean)
- [Wikipedia: Brauer's k(B)](https://en.wikipedia.org/wiki/Brauer%27s_k%28B%29_conjecture)
