---
declaration: theorem
origin: cited
lean: Green98.green_98, Green98.green_98.variants.order, Green98.green_98.variants.birch, Green98.green_98.variants.wooley, Green98.green_98.variants.heath_brown, Green98.green_98.variants.cubic_ten
statement: formalized
---

# Ben Green's Open Problem 98

> *References:*
> - [Gr24] [Green, Ben. "100 open problems." (2024).](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.98)
> - [Bi57] Birch, B. J., *Homogeneous forms of odd degree in a large number of variables*.
>   Mathematika 4 (1957), 102--105.
> - [Wo98] Wooley, T., *An explicit version of Birch's theorem*. Acta Arith. 85 (1998), 79--96.
> - [HB07] Heath-Brown, D. R., *Cubic forms in 14 variables*. Invent. Math. 170 (2007), 199--230.
> - [LSZ25] Lampert, A., Snowden, A. and Ziegler, T., *Polynomial bounds for Birch's theorem*.
>   [arXiv:2512.00697](https://arxiv.org/abs/2512.00697) (2025).
> - [BBGW26] Bonolis, D., Browning, T., Glas, J. and Wang, V. Y., *The Artin-Davenport conjecture on
>   cubic forms*. [arXiv:2610.08226](https://arxiv.org/abs/2610.08226) (2026).
> - [Palomar] [PALOMAR-2026-12-04-000070](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000070),
>   *Artin Quintic Counterexample ($d = 5$ over $\mathbb{Q}_2$) and Disproof of Ben Green's Open
>   Problem #98* (2026).

*Quoted from [FormalConjectures/GreensOpenProblems/98.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/GreensOpenProblems/98.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 6 research or textbook statements: 1 open and 5 solved.

## `Green98.green_98`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000070](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000070).

> Let $d \ge 3$ be an odd integer. Give bounds on $\nu(d)$ such that if $n > \nu(d)$ the following is
> true: given any homogeneous polynomial $F(x) = F(x_1, \dots, x_n) \in \mathbb{Z}[x_1, \dots, x_n]$
> of degree $d$, there is some $x \in \mathbb{Z}^n \setminus \{0\}$ such that $F(x) = 0$.
>
> Explicit bounds are known: [Gr24] notes that Wooley [Wo98] "gave the first explicit values of
> $\nu(d)$, which have tower-type growth in $d$" (`green_98.variants.wooley`). As the open target we
> take the possibility that [Gr24] mentions: "So far as I am aware it is considered possible that
> $\nu(d) = d^2$, but even the local variant of this (that is, finding solutions in $\mathbb{Q}_p$
> rather than $\mathbb{Q}$) is wide open". [Gr24] does not state this as a conjecture, so we record
> it as a yes-or-no question: is the least threshold `nu d` equal to $d^2$ for every odd $d \ge 3$?
>
> For $d = 3$ the equality $\nu(3) = 9$ follows from the 2026 preprint [BBGW26]
> (`green_98.variants.cubic_ten`) and the lower bound recalled in [LSZ25] ("it is known that at
> least 10 variables are required"). For $d = 5$ the answer is no [Palomar]: an explicit
> $27$-variable homogeneous quintic $F(X, Y, Z) = H(X) + 4 H(Y) + 16 Q(Z)$ (with $H$ an $11$-variable
> $C_3 \wr C_3$-invariant mod-$4$ anisotropic quintic and $Q$ a $5$-variable mod-$2$ anisotropic
> quintic) is anisotropic over $\mathbb{Q}_2$ (hence over $\mathbb{Z}$), refuting `nu d = d ^ 2`
> unconditionally and yielding $\nu(5) \ge 27 > 5^2$ conditional on `green_98.variants.birch`.

```lean
theorem green_98 : ¬ ∀ d : ℕ, Odd d → 3 ≤ d → nu d = d ^ 2
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/98.lean, line 103](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/GreensOpenProblems/98.lean#L103).

## `Green98.green_98.variants.order`

Open: stated without proof.

> The order of growth of the least threshold $\nu(d)$ (`nu`) along the odd degrees $d = 2k + 3$, up
> to constant factors. Although `green_98` fails at $d = 5$ ($\nu(5) \ge 27$), the asymptotic order
> of growth of $\nu(d)$ remains open.

```lean
theorem green_98.variants.order :
    (fun k : ℕ ↦ (nu (2 * k + 3) : ℝ)) =Θ[atTop] green_98.variants.order.answer
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/98.lean, line 114](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/GreensOpenProblems/98.lean#L114).

## `Green98.green_98.variants.birch`

Solved: stated here without proof.

> **Birch's theorem.** For every odd $d$ the number $\nu(d)$ exists: there is $\nu$ such that every
> homogeneous integral form of degree $d$ in more than $\nu$ variables has a nontrivial integer
> zero [Bi57]. (We checked the formulation against the statement of Birch's theorem for number
> fields recalled in the introduction of [LSZ25], here for one form over $K = \mathbb{Q}$.) [Gr24]
> notes that the first explicit values of $\nu(d)$, of tower type, are due to Wooley [Wo98], see
> `green_98.variants.wooley`.

```lean
theorem green_98.variants.birch :
    ∀ d : ℕ, Odd d → ∃ ν : ℕ, ∀ n : ℕ, ν < n → HasNontrivialZero d n
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/98.lean, line 127](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/GreensOpenProblems/98.lean#L127).

## `Green98.green_98.variants.wooley`

Solved: stated here without proof.

> **Wooley's explicit version of Birch's theorem** [Wo98, Theorem 1], for one form and a nontrivial
> zero ($r = 1$, $m = 0$ there): "Let $d$ be an odd integer exceeding $5$ [...] Then
> $v^{(m)}_{d,r}(\mathbb{Q}) < \psi^{((d-5)/2)}(dr(m+1))$." Here $v_{d,1}(\mathbb{Q})$ is the least
> integer such that every rational form of degree $d$ in more than that many variables has a
> nontrivial rational zero, which is $\nu(d)$ after clearing denominators. So every integral form of
> odd degree $d \ge 7$ in $n \ge \psi^{((d-5)/2)}(d)$ variables has a nontrivial integer zero.

```lean
theorem green_98.variants.wooley :
    ∀ d : ℕ, Odd d → 7 ≤ d → ∀ n : ℕ, wooleyBound d ≤ (n : ℝ) → HasNontrivialZero d n
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/98.lean, line 140](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/GreensOpenProblems/98.lean#L140).

## `Green98.green_98.variants.heath_brown`

Solved: stated here without proof.

> **Heath-Brown's theorem on cubic forms** [HB07]: a cubic form over $\mathbb{Q}$ in at least $14$
> variables has a nontrivial zero, with no nonsingularity assumption ([LSZ25] recall that "14
> variables are sufficient"). Clearing denominators, this is the statement that every integral cubic
> form in $n \ge 14$ variables has a nontrivial integer zero, that is, $\nu(3) \le 13$ as in [Gr24].
> It is improved by `green_98.variants.cubic_ten`.

```lean
theorem green_98.variants.heath_brown : ∀ n : ℕ, 14 ≤ n → HasNontrivialZero 3 n
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/98.lean, line 152](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/GreensOpenProblems/98.lean#L152).

## `Green98.green_98.variants.cubic_ten`

Solved: stated here without proof.

> **Bonolis--Browning--Glas--Wang** [BBGW26] (a 2026 preprint): "any integral cubic form in ten or
> more variables has a nontrivial integer zero", that is, $\nu(3) \le 9$. Together with the lower
> bound $\nu(3) \ge 9$ recalled in [LSZ25] ("it is known that at least 10 variables are required"),
> this gives $\nu(3) = 9$, the case $d = 3$ of `green_98`.

```lean
theorem green_98.variants.cubic_ten : ∀ n : ℕ, 10 ≤ n → HasNontrivialZero 3 n
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/98.lean, line 162](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/GreensOpenProblems/98.lean#L162).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/GreensOpenProblems/98.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/GreensOpenProblems/98.lean)
- [Green, Ben. "100 open problems." (2024).](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.98)
