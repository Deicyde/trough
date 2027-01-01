---
declaration: theorem
origin: cited
lean: MLC.mandelbrot_locallyConnected, MLC.mandelbrot_locallyConnected_metric
statement: formalized
proof: formalized
---

# Local connectivity of the Mandelbrot set

> The Mandelbrot set of the quadratic family is locally connected. The proof develops parameter rays, tuning, renormalization and quasiconformal geometry, and gives both topological and metric formulations of the theorem.

*Quoted from the card [LeanPool/projects/mandelbrot-local-connectivity.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/mandelbrot-local-connectivity.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`MLC.mandelbrot_locallyConnected`](https://leanpool.github.io/lean-pool/LeanPool/MandelbrotLocalConnectivity/LocalConnectivity.html#MLC.mandelbrot_locallyConnected) (theorem; a main declaration), declared in [LeanPool/MandelbrotLocalConnectivity/LocalConnectivity.lean, line 21](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MandelbrotLocalConnectivity/LocalConnectivity.lean#L21): “In its subspace topology from the complex plane, the set of parameters for which the critical orbit of the quadratic polynomial is bounded is locally connected.” Its source, as the card gives it: “https://github.com/KaarelKurik/mandelbrot-mlc/blob/1927e00ddc59c199d6968d699b3ab8f20c5e8296/lean/Challenge.lean\#L14-L16”
- [`MLC.mandelbrot_locallyConnected_metric`](https://leanpool.github.io/lean-pool/LeanPool/MandelbrotLocalConnectivity/LocalConnectivity.html#MLC.mandelbrot_locallyConnected_metric) (theorem; a main declaration), declared in [LeanPool/MandelbrotLocalConnectivity/LocalConnectivity.lean, line 30](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MandelbrotLocalConnectivity/LocalConnectivity.lean#L30): “Each point of the Mandelbrot set has a connected subset of the set in every disk around it that contains all points of the set sufficiently close to the center.” Its source, as the card gives it: “https://github.com/KaarelKurik/mandelbrot-mlc/blob/1927e00ddc59c199d6968d699b3ab8f20c5e8296/lean/Challenge.lean\#L18-L21”

## Project

- Authors: Kaarel Kurik.
- Source: *The Mandelbrot set is locally connected, in Lean 4*.
- Project repository: [KaarelKurik/mandelbrot-mlc](https://github.com/KaarelKurik/mandelbrot-mlc), at commit [1927e00d](https://github.com/KaarelKurik/mandelbrot-mlc/tree/1927e00ddc59c199d6968d699b3ab8f20c5e8296).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 37F46, 37F25, 37F31, 30C62.
- In Lean Pool: [LeanPool/MandelbrotLocalConnectivity](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MandelbrotLocalConnectivity), from the card [LeanPool/projects/mandelbrot-local-connectivity.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/mandelbrot-local-connectivity.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/mandelbrot-local-connectivity.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/mandelbrot-local-connectivity.yaml)
- [Lean Pool at e17b2049: LeanPool/MandelbrotLocalConnectivity](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MandelbrotLocalConnectivity)
