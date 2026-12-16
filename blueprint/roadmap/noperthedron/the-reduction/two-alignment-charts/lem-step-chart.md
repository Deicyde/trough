---
declaration: lemma
origin: cited
lean: Cayley.Projective.phase, Cayley.Projective.planar, Cayley.Projective.Wins.bounds
statement: formalized
proof: formalized
---

# step_chart

Set $R_0=17/16$ and $R_1=1$. The winning chart satisfies $\max(|r_0|,|r_1|,2|r_2|)\le R_j$.

## Depends on

- [quat_score](lem-quat-score.md)
- [theta1](../../irrational-data/lem-theta1.md)

## Proof

Right multiplication by $G_k$ rotates the plane of the scalar and last coordinates and the plane of the two middle coordinates. For a planar vector choose the phase maximizing its absolute first coordinate. Write $(p,t)$ for the components there. The two adjacent phases give $|p\cos\theta_1\pm t\sin\theta_1|\le |p|$. Thus $|t|\le (1-\cos\theta_1)|p|/\sin\theta_1\le 11|p|/50$. Write $L=1+(11/50)^2$. The squared length is at most $Lp^2$.

Apply this estimate to the comparisons of Lemma [quat_score](lem-quat-score.md) with $e=0$. The two components are the scalar products of $q_j(r)$ and $q_j(r)(0,0,0,1)$ with $A_a$. For $a=j$ their squared sum is $\|A_j\|^4(1+r_2^2)$, so $|r_2|\le 11/50$. For $a\ne j$ it is $\kappa(r_0^2+r_1^2)$. Consequently $r_0^2+r_1^2$ is at most $L/\kappa$ in chart zero and $L\kappa$ in chart one. Substitution of $x,y$ gives the stated bounds.

## Lean

Formalized as [`Cayley.Projective.phase`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.phase), [`Cayley.Projective.planar`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.planar), [`Cayley.Projective.Wins.bounds`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.Wins.bounds).

## Sources

- [Noperthedron blueprint: chapters/reduction.tex, line 234](https://github.com/jcreedcmu/Noperthedron/blob/2a9baf700dd7f84176d40400c431b7ff6ba09545/blueprint/src/chapters/reduction.tex#L234)
