# Folded-Wronskian applicability audit for the Roy packet

## 1. The available condenser theorem

Forbes--Guruswami's formulation of the Guruswami--Kopparty folded
Wronskian theorem gives a strong lossless rank condenser.  For an ambient
dimension `n`, source rank `r`, and output dimension `t>=r`, the total rank
loss over the geometric seeds is bounded by

```text
r(n-r)/(t-r+1).                                      (1)
```

Primary formulations:

- Forbes--Guruswami, *Dimension Expanders via Rank Condensers*,
  https://arxiv.org/abs/1411.7455
- Forbes--Saptharishi--Shpilka, *Pseudorandomness for Multilinear
  Read-Once Algebraic Branching Programs, in any Order*,
  https://www.cs.tau.ac.il/~shpilka/publications/ForbesSS13.pdf

The Roy orbit is genuinely of folded-Wronskian type: consecutive `m` values
apply the commuting shift

```text
(Z,W) -> (Z+U,2W),
```

while the invariant jets apply powers of
`D=partial_Z+W partial_W`.  On each spectral block the resulting entries are
exponential-polynomial sequences `2^(mj)m^a` with confluent lowering.

## 2. Why the unweighted theorem is insufficient

Ignoring flags, the coefficient ambient dimension is

```text
n asymp AB,
```

the exterior rank is `r asymp A`, and one node supplies `t=K` invariant
jets.  Formula (1), divided by `K-r`, permits on the order of

```text
A^2 B / K                                             (2)
```

bad nodes.  In exponent notation this is

```text
2t0+t1-s0.
```

For `(t0,t1,s0,s1)=(1.2,0.6,1.28,0.66)`, the exponent is `1.72`, far larger
than the available node exponent `s1=0.66`.  Therefore the standard
folded-Wronskian theorem cannot guarantee a good Roy node or a strict direct
sum inside the permitted box.

## 3. Operator-space audit

Exact modular ranks further show that replacing the exterior problem by
ordinary operator surjectivity is too strong.  For two nodes:

```text
(A,B,T)   jets       actual operator rank / parabolic Hom dimension
(2,2,4)    6                         24/26
(2,2,4)    9                         26/26
(3,2,7)    8                         32/36
(3,2,7)   12                         36/36
```

Yet the maximal-minor spaces already reach their complete flag targets with
6 and 8 jets, respectively.  Thus the desired theorem is intrinsically an
exterior condenser statement; full Hom interpolation recovers only at the
supercritical complete-jet scale.

## 4. Full-target weighted refinement is also impossible

The Mahler flag and the principal-Borel Hall inequalities do restrict pivot
profiles.  A natural proposed replacement for (1) was a Schubert-weighted
loss bound small enough that

```text
weighted_loss/(K-r+1) = O(A/(B+1))                  (3)
```

or better.  The origin-filtered principal-root theorem now shows that this
cannot hold coefficient-completely: one allowed flag monomial has an actual
node requirement `A-floor(T/(B+1))+1`.

A proof must also be coefficient-complete: preserving rank for one
specialization is insufficient.  It must triangularize the determinant
coefficients with respect to the principal-Borel standard monomials, or
equivalently produce a strict map from the factorial-path exterior complex
to the principal-Borel cellular resolution.

The standard folded-Wronskian theorem remains useful as the unflagged local
model.  A weighted version can only be sought after projecting to the
rank-one certificate quotient and proving that the inaccessible root
coordinate is killed there.  See
`ORIGIN-FILTERED-PRINCIPAL-ROOT-NODE-LOWER-BOUND.md`.
