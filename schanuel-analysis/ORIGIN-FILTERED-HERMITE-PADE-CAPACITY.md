# Origin-filtered Hermite--Pade capacity

## 1. Exact identification

Write

```text
P(Z,W)=sum_(j=0)^B P_j(Z)W^j,
f_P(z)=P(z,exp z)=sum_(j=0)^B P_j(z)exp(jz).
```

The Waldschmidt origin filtration

```text
(D^kP)(0,1)=0,       0<=k<T,
D=partial_Z+W partial_W,
```

is exactly the type-I Hermite--Pade condition

```text
sum_j P_j(z)exp(jz)=O(z^T).                       (1)
```

Its integer constraint matrix is the first `T` rows of the confluent
Vandermonde/Wronskian matrix

```text
O[k,(i,j)]=(k)_i j^(k-i).                         (2)
```

Thus the primitive kernel used by the Roy auxiliary construction is not a
generic lattice: it is a truncated exponential perfect-system module.

Mahler's theory proves that distinct exponential functions form a perfect
system.  For a complete degree profile, the type-I and type-II approximation
matrices are reciprocal after normalization, their determinants are the
prescribed zero polynomial, and adjacent profile changes are polynomial
transfer matrices.  These are the correct algebraic tools for an adapted
basis of `(1)`.

Primary source: K. Mahler, *Perfect systems*, Compositio Math. 19 (1968),
95--166:
https://www.numdam.org/article/CM_1968__19_2_95_0.pdf

## 2. Full inversion is forbidden, but unnecessary

For the complete coefficient box of dimension

```text
R=(A+1)(B+1),
```

the square Wronskian determinant contains

```text
product_(0<=j<l<=B) (l-j)^((A+1)^2)
```

and additive factorial factors.  Its largest Smith invariant has logarithm
at least order `AB log B`.  At Roy scale this has exponent `t0+t1`, larger
than `u`.  Therefore Mahler duality cannot be used by inverting the complete
fixed-node matrix coefficient by coefficient.  It must be applied after the
origin kernel, spectral blocks, and curve quotient have removed most of the
directions.

There is now an exact replacement.  If `b=B+1` and
`q=ceil(T/b)`, the boundary box `0<=deg_Z<q` has `qb>=T` coefficients,
and its first `T` origin jets are the first rows of the block matrix
`binom(k,i)j^(k-i)`.  A single explicit integral right inverse has
logarithmic denominator and norm `O((T+B)log(T+B))`, which is subcritical
because `s0<u`.  It simultaneously corrects every higher additive layer.
See `ORIGIN-JET-BLOCK-SPLITTING-THEOREM.md`.  Thus complete-box inversion
remains forbidden, but the origin Mahler flag itself now has a controlled
integral splitting.

## 3. Exact finite pilot

`computations/origin_filtered_minor_span.py` builds an integral basis of
`ker O`, substitutes the actual nodes

```text
(Z,W)=(mU+tV,2^m3^t),       U=V^2-1,
```

and computes the coefficient span of all maximal minors.

For `(A,B,T)=(1,2,2)`, the filtered coefficient space has dimension four
and its fourth symmetric power has dimension 35:

```text
nodes                         minor-span rank
(1,1)                               19
(1,1),(1,2)                         30
(1,1),(2,1)                         31
up to four distinct m values        31
2 x 2 box                           31
```

Thus 31 is the observed intrinsic determinantal space; one extra `m`
direction completes it, while further nodes do not enlarge it.

For `(A,B,T)=(2,2,4)`, the filtered coefficient space has dimension five
and the sixth symmetric power has dimension 210:

```text
nodes                         minor-span rank
(1,1)                              105   (complete)
(1,1),(1,2)                        171   (complete)
(1,1),(2,1)                        185   (complete)
2 x 2 box                          185   (150,000 sampled charts)
three distinct m values            185   (150,000 sampled charts)
```

The data show that the origin/spectral coupling genuinely lowers the
directional capacity requirement from the raw binary principal-root model.
They do not yet establish an all-rank formula for the plateau.

The rank 185 is now identified exactly by the Mahler flag theorem.  Here
`dim E=5` and `dim F_1=2`; all lower conditions are automatic.  The target
is therefore `I(F_1)^2` in degree six, of dimension

```text
210-[7+3*6]=185.
```

The complete two-distinct-`m` computation reaches this upper bound modulo
`1000003`, proving equality over characteristic zero.  This is the first
actual-node strictness certificate beyond additive degree one.

For fixed `A=1,T=2`, increasing spectral width gives the sampled pattern

```text
B=1: same-m two-layer rank 5/5,
B=2: same-m plateau 30, two-m plateau 31,
B=3: same-m plateau 100, two-m plateau 105.
```

This confirms that spectral modes and horizontal layers interact, but not
as a naive multiplicative factor `B+1`.

## 4. New target theorem

The first nontrivial layer of the target is now proved for every spectral
degree: `ORIGIN-FILTERED-A1-MAHLER-FLAG-THEOREM.md` identifies the complete
minor module at additive degree one with the square of the ideal of
`H_B=(W-1)^2 Q(W)`.  Its spectral straightening costs only `O(B log B)` and
uses `2B+2` invariant jets, both subcritical at Roy scale.

The formerly proposed remaining statement was the higher additive-degree
version:

Its target ideal is no longer conjectural.  The additive-degree flag
`F_h=K_(A,B,T) intersect {deg_Z<=h}` has exact dimensions
`max(0,(h+1)(B+1)-T)`, and every maximal minor lies in
`intersection_h I(F_h)^(2(A-h))`.  See
`ORIGIN-FILTERED-FLAG-VANISHING-THEOREM.md`.  The reverse inclusion for all
coefficients is now known to be false in the Roy asymptotic range: one
explicit principal-root coefficient needs
`A-floor(T/(B+1))+1` distinct `m` values.  See
`ORIGIN-FILTERED-PRINCIPAL-ROOT-NODE-LOWER-BOUND.md`.  The valid replacement
must use only the exterior quotient seen by the rank-one certificate line.

The following **block Mahler--Pluecker compression theorem** was the full
target; its coefficient-complete form is obstructed by the node lower bound.
For a consecutive spectral block `I`, let `F_(T,I)` be the primitive
origin-filtered short lattice and let `Phi_G` be the translated-jet Macaulay
map reduced modulo the hypothetical curve `G`.  One must prove:

1. Mahler's adjacent-profile transfer matrices give an integral exterior
   resolution of `Phi_G(F_(T,I))` without inverting the full Wronskian;
2. the number of pole-leading node values needed by each resolved block is
   bounded at the exponent level by `N^(t0-t1+o(1))`, or better;
3. transfer determinants, factorials, and spectral collisions cancel in the
   primitive Pluecker ratio, leaving logarithmic cost `o(N^u)`;
4. images of the disjoint Waldschmidt spectral blocks retain enough
   transverse position after reduction modulo `G` to shorten the rank-one
   certificate quotient, not merely the homogeneous kernel.

The second item has a feasible Roy region.  For example

```text
(t0,t1,s0,s1,u)=(1.2,0.6,1.28,0.66,1.35)
```

is admissible and has

```text
s1+t1-t0=0.06>0.                                (3)
```

An `A/(B+1)`-scale node law fits numerically, and the associated-graded block
does have that threshold.  It does **not** lift to all actual coefficients:
the forced root above still needs order `A` nodes.  The block theorem remains
usable only after finding a rank-one certificate quotient that excludes
those inaccessible directions.

## 5. Arithmetic warning

Canonical one-dimensional Hermite--Pade approximants can have coefficient
height of order `T log B`, much larger than Waldschmidt's allowed `N`.
The useful object is therefore the large primitive short lattice inside
`F_T`, together with determinant/Smith cancellation.  Replacing it by one
canonical approximant loses the decisive Siegel-lemma height advantage.
