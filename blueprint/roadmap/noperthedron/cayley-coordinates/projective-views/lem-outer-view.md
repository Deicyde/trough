---
declaration: lemma
origin: cited
lean: Cayley.Projective.view_square
statement: formalized
proof: formalized
---

# outer_view

Every unit vector $(x,y,z)$ with $x,z\ge 0$ and $0\le y\le 57x/128$ is a positive multiple of $n(u,v)$ for some $(u,v)\in [0,1]^2$.

## Depends on

- [view](def-view.md)

## Proof

If $x+z=0$ then all three coordinates vanish. Thus $x+z>0$. Intersect the ray with the plane $x+z=1$ by setting $u=x/(x+z)$. For $x>0$ take $v=128y/(57x)$. At the pole $x=0$ any $v$ works. Then $(x,y,z)=(x+z)n(u,v)$.

## Lean

Formalized as [`Cayley.Projective.view_square`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Projective.view_square).

## Sources

- [Noperthedron blueprint: chapters/cayley.tex, line 114](https://github.com/jcreedcmu/Noperthedron/blob/2a9baf700dd7f84176d40400c431b7ff6ba09545/blueprint/src/chapters/cayley.tex#L114)
