# Checking small subtrees

- [certified](def-certified.md)
- [certified_split](lem-certified-split.md)

Each root box is split four times along every branch, giving 16 pieces that can be processed in parallel. For each piece a floating-point search in Lean finds a tree. To propose a normal the search evaluates the polarized numerator from Chapter [Quadratic forms on a box](../../quadratic-forms-on-a-box/README.md) on each unordered pair of corners. When the polarized denominator $d$ is positive, dividing the numerator by $d$ gives a point whose support comparison is linear in the normal. The search clips a polygon of candidate normals using these inequalities. A nonpositive $d$ leads to further subdivision.

The search is untrusted. The elaborator submits small subtrees of at most four leaves to the Lean kernel. For each such subtree the proposed proof of acceptance is `Eq.refl true`, so the kernel must reduce the integer checker to `true`. Lemma [certified_split](lem-certified-split.md) then combines these results into certificates for the root boxes without repeating the leaf checks.
