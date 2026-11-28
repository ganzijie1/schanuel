# Valuative curve-Bezout cancellation

## 1. Unit ideal over a coefficient DVR

Let `V` be a DVR of characteristic zero with fraction field `K`, residue
field `k` of characteristic zero, and uniformizer `pi`. Let `C_V` be a flat
affine integral model of the fixed relation curve, and let

```text
q_1(P),...,q_s(P) in C_V                               (1)
```

be the orbit-jet generators associated with a coefficient vector
`P in V^n` having at least one unit coordinate.

Assume the qualitative product theorem over every characteristic-zero field:
for every nonzero coefficient vector, the corresponding generators have no
common point on the affine curve. Then the ideal `I=(q_1,...,q_s)` equals
`C_V`.

Indeed, if `I` were proper it would be contained in a prime ideal `p` of
`C_V`. Its contraction to the DVR is either `(0)` or `(pi)`. In the first
case, `p` gives a common zero after passage to the generic fibre (and then an
algebraic closure of `K`). In the second case it gives a common zero of the
reduced packet on the special fibre. The generic coefficient vector is
nonzero, and the reduced coefficient vector is nonzero because one coordinate
of `P` is a unit. Both cases contradict the product theorem.

Thus there is an exact integral Bezout relation

```text
sum_i b_i q_i=1,       b_i in C_V.                       (2)
```

## 2. Adjacent valuation identity

Choose a multiplier cutoff large enough to contain (2), and form the
Macaulay matrix `M=[B;c]`. Relation (2) is an integral kernel certificate
with unit constant value. Hence the adjacent Smith index is a unit and

```text
v(Delta_top(M))=v(Delta_top(B)).                         (3)
```

For an arbitrary nonzero coefficient vector over `K`, factor

```text
P=pi^e P_0,       min_j v((P_0)_j)=0.
```

Every matrix entry is linear in `P`. If the generic ranks of `M,B` are
`R,R-1`, homogeneity and (3) give

```text
v(I_R(M(P)))=v(I_(R-1)(B(P)))+e.                        (4)
```

Since `e=v(m)`, equation (4) is precisely the valuative identity for

```text
integral_closure(I_R(M))
 = integral_closure(m I_(R-1)(B))                       (5)
```

over the characteristic-zero coefficient ring, provided one common bounded
Macaulay presentation is used.

## 3. Finite-cutoff obstruction

The prime-ideal argument proves (2) but does not bound multiplier degrees.
Such a bound is false for general DVR polynomials: the unit ideal generated
by `1+pi t^D` and `pi^n` requires multiplier degree `(n-1)D`. See
`DVR-BEZOUT-CUTOFF-BARRIER.md`.

Consequently (5) is first an infinite-cutoff/normalized-blow-up identity. At
finite cutoff, coefficient-dependent finite content must be combined with
the matching archimedean height by the product formula. A special linear
cutoff may still hold for the orbit-jet Krylov family, but it requires
additional structure beyond fibrewise basepoint-freeness.

The exact degree-filtration computations in
`DEGREE-FILTRATION-RANK-STRATA.md` and
`ADJACENT-INTEGRAL-CLOSURE-TARGET.md` verify this bounded-presentation
cancellation in the quadratic model for the tested arcs; they do not imply a
general DVR cutoff theorem.

## 4. What remains arithmetic

Equation (5) identifies the limiting coefficient-projective cancellation at
horizontal characteristic-zero valuations. At finite cutoff it does not
separately remove coefficient-height contributions; the DVR cutoff barrier
shows that they can migrate between finite content and the archimedean norm.
It also does not handle residue characteristics where the product theorem may
fail. These defects must be absorbed by one global metrized anomaly with
logarithm

```text
O_G(K log K+B^2 log(B+2)+L^2+h_orbit).                  (6)
```

This separates the proof cleanly: coefficient-projective cancellation is a
valuative unit-ideal theorem; the remaining Schanuel budget is an effective
integral/metric bound for a fixed structured presentation.
