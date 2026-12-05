# CompPoly: computable polynomials in Lean

[Verified-zkEVM/CompPoly](https://github.com/Verified-zkEVM/CompPoly) says in its README:

> A formally verified library for computable polynomial operations over finite fields and general rings, supporting univariate, multivariate, multilinear, and bivariate polynomials.

This chapter maps CompPoly at commit [46a6c395](https://github.com/Verified-zkEVM/CompPoly/tree/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3) (2026-12-01), with Lean toolchain v4.36.0 and Mathlib fc4f59e5. It has an article for each of the 378 modules under `CompPoly/` that declare something public by name, in a part per folder of `CompPoly/` and a page per folder below. They hold 6,798 public declarations, 4,452 theorems, 2,140 definitions and 206 instances and aliases, 4,243 of them with a docstring. The other 39 modules declare nothing public by name; they are listed on their folders' pages.

An article is titled by its module docstring, or by its file name when the docstring has no title; where modules share a title, each adds the shortest end of its path that tells them apart. It gives the module's authors as its header names them, its docstrings, and a block per public declaration in file order with its Lean statement: the text up to the `:=` or `where` that starts its value, or the whole text of a structure, class or inductive type. These are read from the source text, without Lean. Unnamed instances and the names an `alias ⟨…⟩` command gives are left out, and so are TODO notes and text about plans or inviting future work; an ellipsis marks each cut. No declaration's value holds `sorry`.

Edges come from Lean: a GitHub Actions run builds CompPoly at this commit and reads, for each module, which other modules' declarations its own use. “Depends on” lists the modules its statements use, the types of its declarations and the values of its definitions, and “Proof depends on” those only its proofs use; a dependency reached through another is left out. That gives 518 statement edges and 189 proof edges. The same run checks the names read from the source, and Lean has each as a public declaration.

The docstrings, Lean statements and README text are quoted from [Verified-zkEVM/CompPoly](https://github.com/Verified-zkEVM/CompPoly) at commit [46a6c395](https://github.com/Verified-zkEVM/CompPoly/tree/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3), under its Apache-2.0 license.

- [Bivariate](bivariate/README.md)
- [Data](data/README.md)
- [Fields](fields/README.md)
- [LinearAlgebra](linearalgebra/README.md)
- [Multilinear](multilinear/README.md)
- [Multivariate](multivariate/README.md)
- [ToMathlib](tomathlib/README.md)
- [Univariate](univariate/README.md)
