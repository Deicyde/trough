---
declaration: theorem
origin: cited
lean: SelfAvoidingWalk.self_avoiding_walk_closed_form, SelfAvoidingWalk.tendsto_connectiveConstant_integerLattice, SelfAvoidingWalk.connectiveConstant_integerLattice, SelfAvoidingWalk.connectiveConstant_hexagonalLattice, SelfAvoidingWalk.saw_critical_exponent, SelfAvoidingWalk.saw_critical_exponent_dim_four, SelfAvoidingWalk.saw_universality, SelfAvoidingWalk.cN_two_eighty
statement: formalized
---

# Enumeration of Self-Avoiding Walks on Lattices

> A *self-avoiding walk* (SAW) of length $n$ on a graph $G$ is a sequence of vertices
> $v_0, v_1, \ldots, v_n$ where consecutive vertices are adjacent and all vertices are distinct
> (the walk does not visit any vertex twice).  Let $c_n(G)$ denote the number of self-avoiding
> walks of length $n$ on $G$ starting at a fixed origin.
>
> **Open Problem.**  Does there exist a closed-form formula or a general computable algorithm
> that yields $c_n(L)$ for arbitrary lattices $L$ and arbitrary path lengths $n$?  No such
> formula is currently known.  Computational enumeration has extended explicit values to large
> $n$ on specific lattices (e.g. length 79 on the square lattice $\mathbb{Z}^2$, due to
> Iwan Jensen).
>
> The *connective constant* $\mu(L) = \lim_{n \to \infty} c_n(L)^{1/n}$ controls the exponential
> growth rate of $c_n(L)$.  Apart from the trivial lattices $\mathbb{Z}^0$ and $\mathbb{Z}$ (where
> $\mu = 0$ and $\mu = 1$), it is explicitly known only for the hexagonal lattice, where
> Duminil-Copin and Smirnov (2012) proved $\mu = \sqrt{2 + \sqrt{2}}$.
>
> *References:*
>
> - [Self-avoiding walk (Wikipedia)](https://en.wikipedia.org/wiki/Self-avoiding_walk)
> - [Self-Avoiding Walk (MathWorld)](https://mathworld.wolfram.com/Self-AvoidingWalk.html)
> - [Lectures on Self-Avoiding Walks, Bauerschmidt-Duminil-Copin-Goodman-Slade](https://www.ihes.fr/~duminil/publi/saw_lecture_notes.pdf)
> - [The Self-Avoiding Walk, Madras and Slade (1993)](https://doi.org/10.1007/978-1-4614-6025-1)
> - [Exact critical point and critical exponents of O(n) models in two dimensions, Nienhuis (1982)](https://doi.org/10.1103/PhysRevLett.49.1062)
> - [The connective constant of the honeycomb lattice equals √(2 + √2), Duminil-Copin and Smirnov (2012)](https://arxiv.org/abs/1007.0575)
> - [Logarithmic correction for the susceptibility of the four-dimensional weakly self-avoiding walk, Bauerschmidt, Brydges and Slade (2015)](https://arxiv.org/abs/1403.7422)
> - [OEIS A001411](https://oeis.org/A001411) — SAWs on the square lattice $\mathbb{Z}^2$
> - [OEIS A001412](https://oeis.org/A001412) — SAWs on the simple cubic lattice $\mathbb{Z}^3$
> - [OEIS A001413](https://oeis.org/A001413) — SAWs on the four-dimensional hypercubic lattice $\mathbb{Z}^4$

*Quoted from [FormalConjectures/Wikipedia/SelfAvoidingWalk.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/SelfAvoidingWalk.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 8 research or textbook statements: 6 open and 2 solved. It also has 3 test statements and 4 API statements, counted here but not shown.

## `SelfAvoidingWalk.self_avoiding_walk_closed_form`

Open: stated without proof.

> **Enumeration of self-avoiding walks (open).**  No closed-form formula is currently known
> that yields $c_n(\mathbb{Z}^d)$ for arbitrary $d$ and $n$.  We formalise the question as
> asking for the value of the function $c_n$ itself.

```lean
theorem self_avoiding_walk_closed_form : cN = self_avoiding_walk_closed_form.answer
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [68 Computer science](../../by-subject/part-02/68-computer-science/README.md). Declared in [FormalConjectures/Wikipedia/SelfAvoidingWalk.lean, line 146](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/SelfAvoidingWalk.lean#L146).

## `SelfAvoidingWalk.tendsto_connectiveConstant_integerLattice`

Solved: stated here without proof.

> The connective constant of the integer lattice $\mathbb{Z}^d$ exists: the normalised
> self-avoiding-walk counts $c_n(\mathbb{Z}^d)^{1/n}$ converge to `connectiveConstant`.  This is the
> classical consequence of the submultiplicativity $c_{m+n} \le c_m c_n$ via Fekete's subadditive
> lemma (Hammersley and Morton, 1954).

```lean
theorem tendsto_connectiveConstant_integerLattice (d : ℕ) :
    Tendsto (fun n => (cN d n : ℝ) ^ (1 / (n : ℝ))) atTop
      (𝓝 (connectiveConstant (integerLattice d) (0 : Fin d → ℤ)))
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [82 Statistical mechanics, structure of matter](../../by-subject/part-03/82-statistical-mechanics-structure-of-matter/README.md). Declared in [FormalConjectures/Wikipedia/SelfAvoidingWalk.lean, line 156](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/SelfAvoidingWalk.lean#L156).

## `SelfAvoidingWalk.connectiveConstant_integerLattice`

Open: stated without proof.

> **Connective constant of the integer lattice (open).**  The exact value of the connective constant
> $\mu(\mathbb{Z}^d)$ is not known in closed form in any dimension $d \ge 2$; on the square lattice
> $\mathbb{Z}^2$ it is known only numerically, $\mu \approx 2.638$.  The cases $d \le 1$ are trivial:
> $\mathbb{Z}^0$ is a single vertex, so $c_n = 0$ for $n \ge 1$ and $\mu = 0$; on $\mathbb{Z}$,
> $c_n = 2$ for $n \ge 1$, so $\mu = 1$ (see §1.6.1 of the lecture notes by
> Bauerschmidt, Duminil-Copin, Goodman and Slade).  (Choosing a dimension $d \ge 2$ picks out a
> different open problem for each lattice $\mathbb{Z}^d$.)

```lean
theorem connectiveConstant_integerLattice (d : ℕ) :
    connectiveConstant (integerLattice d) (0 : Fin d → ℤ) =
      connectiveConstant_integerLattice.answer d
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [82 Statistical mechanics, structure of matter](../../by-subject/part-03/82-statistical-mechanics-structure-of-matter/README.md). Declared in [FormalConjectures/Wikipedia/SelfAvoidingWalk.lean, line 173](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/SelfAvoidingWalk.lean#L173).

## `SelfAvoidingWalk.connectiveConstant_hexagonalLattice`

Solved: stated here without proof.

> **Connective constant of the hexagonal lattice (Duminil-Copin and Smirnov, 2012).**  The
> connective constant of the hexagonal (honeycomb) lattice equals $\sqrt{2 + \sqrt 2}$, confirming a
> prediction of Nienhuis (1982).  Apart from the trivial lattices $\mathbb{Z}^0$ and $\mathbb{Z}$,
> this is the only lattice whose connective constant is known in closed form.

```lean
theorem connectiveConstant_hexagonalLattice :
    connectiveConstant hexagonalLattice (0, 0) = Real.sqrt (2 + Real.sqrt 2)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [82 Statistical mechanics, structure of matter](../../by-subject/part-03/82-statistical-mechanics-structure-of-matter/README.md). Declared in [FormalConjectures/Wikipedia/SelfAvoidingWalk.lean, line 185](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/SelfAvoidingWalk.lean#L185).

## `SelfAvoidingWalk.saw_critical_exponent`

Open: stated without proof.

> **Self-avoiding-walk critical exponent (open).**  In each dimension $d \ge 1$, $d \ne 4$, the
> number of self-avoiding walks on $\mathbb{Z}^d$ is expected to grow as $c_n \sim A \mu^n n^{\gamma - 1}$,
> where $\mu$ is the connective constant and $\gamma$ is the *critical exponent*.  The exponent is
> believed to exist for every such $d$, but its value is *dimension-dependent*: $\gamma = 43/32$ in
> $d = 2$ (Nienhuis, 1982), $\gamma \approx 1.16$ in $d = 3$, and the mean-field value $\gamma = 1$
> for $d \ge 5$.  The upper critical dimension $d = 4$ is excluded: there the predicted asymptotics
> carries a logarithmic correction, $c_n \sim A \mu^n (\log n)^{1/4}$, so the ratio below can never
> tend to $1$ (it diverges for $\gamma \le 1$ and vanishes for $\gamma > 1$); the $d = 4$ statement
> is `saw_critical_exponent_dim_four`.

```lean
theorem saw_critical_exponent :
    ∀ d : ℕ, 0 < d → d ≠ 4 → ∃ γ A : ℝ, 0 < A ∧
      Tendsto (fun n => (cN d n : ℝ) /
          (A * connectiveConstant (integerLattice d) (0 : Fin d → ℤ) ^ n * (n : ℝ) ^ (γ - 1)))
        atTop (𝓝 1)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [82 Statistical mechanics, structure of matter](../../by-subject/part-03/82-statistical-mechanics-structure-of-matter/README.md). Declared in [FormalConjectures/Wikipedia/SelfAvoidingWalk.lean, line 201](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/SelfAvoidingWalk.lean#L201).

## `SelfAvoidingWalk.saw_critical_exponent_dim_four`

Open: stated without proof.

> **Logarithmic correction at the upper critical dimension (open).**  In the upper critical
> dimension $d = 4$ the pure power law $c_n \sim A \mu^n n^{\gamma - 1}$ is expected to fail:
> renormalisation-group analysis predicts a logarithmic correction
> $c_n \sim A \mu^n (\log n)^{1/4}$.  The analogous logarithmic correction (with the same
> exponent $1/4$) for the susceptibility of the *weakly* self-avoiding walk in $d = 4$ was
> proved by Bauerschmidt, Brydges and Slade (2015); for the strict self-avoiding walk the
> question is open.

```lean
theorem saw_critical_exponent_dim_four :
    ∃ A : ℝ, 0 < A ∧
      Tendsto (fun n => (cN 4 n : ℝ) /
          (A * connectiveConstant (integerLattice 4) (0 : Fin 4 → ℤ) ^ n *
            Real.log (n : ℝ) ^ ((1 : ℝ) / 4)))
        atTop (𝓝 1)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [82 Statistical mechanics, structure of matter](../../by-subject/part-03/82-statistical-mechanics-structure-of-matter/README.md). Declared in [FormalConjectures/Wikipedia/SelfAvoidingWalk.lean, line 218](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/SelfAvoidingWalk.lean#L218).

## `SelfAvoidingWalk.saw_universality`

Open: stated without proof.

> **Universality of the critical exponent in two dimensions (open).**  Universality asserts that the
> critical exponent $\gamma$ is the *same* for every two-dimensional lattice, depending only on the
> dimension and not on the local structure: the square lattice $\mathbb{Z}^2$ and the hexagonal
> lattice should share one exponent $\gamma$, predicted by Nienhuis (1982) to equal $43/32$.  Note
> that $\gamma$ is universal whereas the connective constant $\mu$ is *not* ($\sqrt{2 + \sqrt 2}$ for
> the honeycomb but $\approx 2.638$ for $\mathbb{Z}^2$).  The comparison here is intrinsically
> two-dimensional, since the honeycomb lattice is two-dimensional; the dimension-general statement is
> `saw_critical_exponent`.

```lean
theorem saw_universality :
    ∃ γ : ℝ,
      (∃ A : ℝ, 0 < A ∧
        Tendsto (fun n => (cN 2 n : ℝ) /
            (A * connectiveConstant (integerLattice 2) (0 : Fin 2 → ℤ) ^ n * (n : ℝ) ^ (γ - 1)))
          atTop (𝓝 1)) ∧
      -- the honeycomb lattice realises the *same* exponent `γ` (this is the universality claim);
      -- its connective constant differs, `√(2 + √2)`, since `μ` is lattice-specific but `γ` is not.
      (∃ A : ℝ, 0 < A ∧
        Tendsto (fun n => (cHex n : ℝ) /
            (A * connectiveConstant hexagonalLattice (0, 0) ^ n * (n : ℝ) ^ (γ - 1)))
          atTop (𝓝 1))
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [82 Statistical mechanics, structure of matter](../../by-subject/part-03/82-statistical-mechanics-structure-of-matter/README.md). Declared in [FormalConjectures/Wikipedia/SelfAvoidingWalk.lean, line 237](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/SelfAvoidingWalk.lean#L237).

## `SelfAvoidingWalk.cN_two_eighty`

Open: stated without proof.

> **Smallest unknown value on the square lattice (open).**  The number of self-avoiding
> walks of length $80$ on $\mathbb{Z}^2$ is the smallest value of $c_n(\mathbb{Z}^2)$ that is
> not yet known: as of the most recent enumerations of Iwan Jensen, the sequence
> [OEIS A001411](https://oeis.org/A001411) is known up to $n = 79$.

```lean
theorem cN_two_eighty : cN 2 80 = cN_two_eighty.answer
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [68 Computer science](../../by-subject/part-02/68-computer-science/README.md). Declared in [FormalConjectures/Wikipedia/SelfAvoidingWalk.lean, line 364](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/SelfAvoidingWalk.lean#L364).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/SelfAvoidingWalk.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/SelfAvoidingWalk.lean)
- [Self-avoiding walk (Wikipedia)](https://en.wikipedia.org/wiki/Self-avoiding_walk)
