# T4: higher-dimensional relation varieties and certificate quotients

## 1. Scope and the first distinction

This note develops the next toolchain layer after T3.  It does not start a
Schanuel proof.

Let `p` be a prime relation ideal in `Z[X_1,...,X_ell]`, with generic
relation-variety dimension `d`.  The dimension `d` is not the rank of the
certificate quotient.  If the requested certificate is still a nonzero
constant, the target is the line `Z*1` and the quotient remains rank one for
every `d`.  Higher `d` changes the Hilbert growth of the Macaulay target and
the size of its syzygy lattice, not the final boundary rank.

A genuinely rank-`t` certificate quotient occurs only when one asks
simultaneously for a saturated target lattice `C` of rank `t`, for example a
packet of independent residual or transverse-jet directions.  Both cases
are covered below.

## 2. Saturated coordinate lattices and the orbit--jet Macaulay map

Put

```text
R_Q=Q[X_1,...,X_ell]/p_Q,
R_Z^tf=Z[X_1,...,X_ell]/(p_Q intersect Z[X]),
V_n=span_Q(image(Z[X]_(<=n) -> R_Q)),
R_n^sat=V_n intersect R_Z^tf.                          (1)
```

This is a saturated lattice in the finite-dimensional rational space `V_n`.
The last intersection is essential: the raw image of degree-`<=n` integral
polynomials need not be saturated after high-degree relations are reduced.
Thus torsion and filtration content are removed before any Smith or metric
calculation.  Using an arbitrary unsaturated monomial quotient can insert
coefficient-dependent finite content which is not part of the certificate.

For an auxiliary polynomial `P`, let

```text
q_(gamma,k)(P)=D_gamma^k(P after the orbit substitution gamma) mod p_Q
                                                               (2)
```

be the allowed orbit jets.  Choose a finite packet `Omega`, a multiplier
cutoff `E`, and one target cutoff `T` containing every product.  Multiplication
in `R_Q` gives the integral Macaulay map

```text
Phi_(P,E,Omega): direct_sum_((gamma,k) in Omega) R_E^sat
                  -> R_T^sat,
(b_(gamma,k)) |-> sum b_(gamma,k) q_(gamma,k)(P).       (3)
```

All comparisons must use the same final target lattice `R_T^sat`; otherwise
column monotonicity is not defined.  Evaluation at the selected logarithmic
point turns the columns of (3) into multiplier values times Roy-small orbit
jets, exactly as in the curve case.

Choose a primitive saturated target lattice `C subset R_T^sat` of rank `t`
and a rational direct-sum complement `W^+`.  Define

```text
Lambda=Phi^(-1)(C),        S=ker(Phi),
Q_C=Lambda/S.                                      (4)
```

The definition is independent of the chosen complement.  If the induced
map `Lambda/S -> C` has rational rank `t`, then `Q_C` is a rank-`t` lattice.
For `C=Z*1`, this is the usual rank-one certificate quotient in every
relation dimension.

## 3. Dimension-free Smith--Pluecker lemma

After choosing integral bases, write the matrix of (3), with target rows
adapted to `W^+ plus C`, as

```text
A=[B;C_0],
rank_Q(B)=r-t,        rank_Q(A)=r.                    (5)
```

Let `Delta_s(M)` denote the gcd of the nonzero `s`-minors and let
`L_M=Row_Q(M) intersect Z^n` be the saturated row lattice.  Then

```text
[L_M:Row_Z(M)]=Delta_rank(M)(M),
covol(L_M)=sqrt(det(M M^T))/Delta_rank(M)(M),         (6)
```

where dependent rows are first replaced by any integral basis of their row
module.  Duality between `ker(B)/ker(A)` and `L_A/L_B` now gives the exact
formula

```text
covol(Q_C)
 =covol(L_B)/covol(L_A)
 =[Delta_r(A)/Delta_(r-t)(B)]
    sqrt(det(B B^T)/det(A A^T))
 =||pl_prim(B)||_2/||pl_prim(A)||_2.                 (7)
```

Here `pl_prim(M)` is the maximal-minor vector divided by its content.  This
is finite-dimensional lattice algebra and is independent of `d`.  For
`t=1`, (7) is exactly the adjacent primitive-Pluecker ratio already used in
the curve certificate.  Thus the rank-one formula already extends to an
arbitrary-dimensional relation variety once (1)--(3) are set up.

For general `t`, choose the canonical saturated flag obtained by intersecting
`Z^n` with any rational flag

```text
Row_Q(B)=V_0 subset V_1 subset ... subset V_t=Row_Q(A).
```

Then (7) telescopes as

```text
covol(Q_C)=product_(i=1)^t covol(L_(i-1))/covol(L_i). (8)
```

No determinant-rank factor is created by this identity.  However, (8) is an
identity, not a height estimate: choosing explicit flag generators can have
large coefficients, so a proof must control the full exterior ratio or use
a geometrically supplied bounded flag.

## 4. Minimal monotonicity lemma

Append orbit-jet columns to (3) while keeping `R_T^sat` and `C` fixed.  The
finite image in `C` can only enlarge, and every singular value of the
orthogonal projection of the new target-row packet to `ker(B)` can only
increase.  Equivalently, restriction from the enlarged source to the old
source is a contraction on the certificate quotient.  Therefore

```text
covol(Q_C(new)) <= covol(Q_C(old))                    (9)
```

for `t=1`.  For `t>1`, the same argument gives monotonicity of the product
of quotient singular values, hence (9), provided the rational quotient rank
stays `t`.  This permits all higher-dimensional work to use a convenient
early subpacket after embedding both maps into one final target cutoff.

Equations (7)--(9) are the minimal proved T4 lemmas.  They identify the
correct invariant but do not bound it subcritically.

## 5. The logical obstruction

For fixed `p`, Hilbert growth gives

```text
rank R_T^sat = Theta_p(T^d).                          (10)
```

Hadamard or a generic arithmetic Nullstellensatz applied to (3) therefore
multiplies the structural entry height by `T^d`.  This is exactly the bulk
rank factor which the adjacent primitive-Pluecker quotient is designed to
cancel.  Smith control alone bounds the finite content, and slope additivity
alone rewrites the quotient covolume; neither proves cancellation between
the Macaulay image and its large syzygy lattice.

The needed higher-dimensional statement is a direct determinant-line bound

```text
log ||pl_prim(B)||_2-log ||pl_prim(A)||_2
 <= H_struct(P,Omega,E,p),                            (11)
```

where `H_struct` is subcritical and contains no factor comparable with
`rank R_T^sat`.  At finite places, (11) requires adjacent saturation or an
integral-closure comparison of the two determinantal ideals.  At infinity,
it requires cancellation of the same bulk singular values.  These are two
metrics on one determinant-line quotient and must not be estimated
separately by full determinants.

For rank `t`, the safe target is the full exterior ratio (7).  Iterating a
rank-one bound `t` times is useful only when `t` is fixed or when a bounded
geometric flag proves that the structural budget is shared; otherwise it
can repeat the height `t` times.

## 6. Why curve cutting is not a valid reduction

Cutting a `d`-dimensional relation variety by `d-1` auxiliary hypersurfaces
does not preserve the invariant (7) for free.  It can introduce:

1. coefficient fields and denominators in the residual curve;
2. Bezout degree and height terms proportional to the cutting degrees;
3. new finite contents in the saturated coordinate lattices;
4. loss of compatibility between the orbit substitutions, derivations, and
   the residual ideal;
5. extra base divisors in both Pluecker systems whose cancellation is not
   implied by the curve theorem.

In particular, choosing cuts through the selected point or depending on
`P` can make their heights comparable with the auxiliary coefficient height.
An arithmetic Bezout estimate then restores the forbidden degree-times-height
cost.  A qualitative Bertini or Noether-normalization argument does not
control this loss.

Curve cutting is admissible only after proving a separate metrized base-change
theorem stating that the primitive exterior ratio (7) changes by a bounded
structural term independent of the Macaulay Hilbert rank.  No such theorem is
currently available here.  T4 must therefore work directly in the saturated
filtered coordinate ring (1).

## 7. Smallest next theorem

The next non-formal result should not be a full higher-dimensional
Nullstellensatz.  It is the following filtered adjacent cancellation lemma.

> **T4 filtered adjacent target.**  For a fixed prime relation ideal `p` and
> the early orbit packet allowed by monotonicity, the two saturated row
> lattices `L_B subset L_A` of (5) admit a common degree filtration such that
> every bulk graded piece is identical and strict, while the mapping cone is
> supported on the rank-`t` certificate boundary and on explicitly bounded
> orbit/jet endpoints.

If proved, determinant-line additivity would cancel all identical bulk
pieces before taking norms.  The remaining finite Smith exponent and
archimedean norm would depend only on the boundary packet, giving (11)
without curve cutting.  The first useful case is still `t=1` with arbitrary
`d`; it isolates the dimensional issue while retaining the adjacent
primitive-Pluecker quotient.

## 8. Status

The orbit--jet map (3), saturated quotient (4), arbitrary-rank formula (7),
flag factorization (8), and fixed-target monotonicity (9) are proved linear
algebra.  The filtered adjacent cancellation lemma and its subcritical
metric bound (11) are open.  Consequently T4 is a toolchain research layer,
not a Schanuel proof step.
