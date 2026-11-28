# T4: actual Roy directions and the projective cover

## 1. Primary-source definition

Roy's 2001 criterion uses one polynomial `P(X_0,X_1)` and the invariant
derivation

```text
D=partial_(X_0)+X_1 partial_(X_1).                    (1)
```

For `ell` pairs `(y_j,alpha_j)`, its complete node box is

```text
m=(m_1,...,m_ell),       0<=m_j<=N^s1,
Z_m=sum_j m_j y_j,       W_m=product_j alpha_j^(m_j), (2)
```

and the small values are `(D^kP)(Z_m,W_m)` for
`0<=k<=N^s0`.  This is Conjecture 2 on pages 183--184 of the original paper,
and the displayed derivative identity is used again on page 194:

Damien Roy, *An arithmetic criterion for the values of the exponential
function*, Acta Arith. 97 (2001), 183--194; local source
`literature/roy-2001-arithmetic-criterion.pdf`.

Consequently the actual resources are:

```text
node symbols:       L_m=sum_j m_j Y_j,
torus characters:  A^m=product_j A_j^(m_j),
jet direction:      D only.                           (3)
```

There are no independently small `partial_(Y_j)` jets in Roy's statement.
On the other hand, the nonnegative box already contains `m=e_j` for every
coordinate `j`; negative nodes are not needed for the cover below.

## 2. Coordinate multipliers alone: no

The Macaulay source permits arbitrary multipliers in `R_E^sat`, including
all homogeneous coordinate variables.  Their standard Koszul/Čech complex
covers `Proj(gr R)`, but this alone does not contract the orbit--jet
Macaulay cokernel.

Indeed, on a coordinate chart `Y_j!=0`, multiplication by `Y_j` is invertible
but the orbit generators `q_(m,k)` may still vanish simultaneously.  Adding
all coordinate multiples changes neither the sheafified ideal

```text
I_q=(q_(m,k))                                         (4)
```

nor its projective base locus.  A coordinate Koszul contraction becomes a
common bulk contraction for `A=[B;c]` and `B` only after one proves that a
power of the irrelevant ideal lies in the radical of `I_q`, with controlled
Rees saturation.  Thus the answer to the multiplier-only proposal is **no**.

## 3. What the axis nodes actually supply

Work in the full relation ring

```text
R=Q[Y_1,...,Y_ell,A_1,A_1^(-1),...,A_ell,A_ell^(-1)]/p, (5)
```

localized at the torus coordinates because every `alpha_j` is nonzero.
Filter by additive `Y`-degree and take relative `Proj` over the Laurent
`A`-base.

Write the auxiliary polynomial by actual additive degree as

```text
P(Z,W)=sum_(i=0)^a p_i(W)Z^i,       p_a!=0,
deg p_a=b<=B.                                         (6)
```

Since `partial_Z` lowers `Z`-degree while `J=W partial_W` preserves it, the
top additive symbol at the Roy axis node `m=e_j` is

```text
sigma_(j,k)=(J^k p_a)(A_j) Y_j^a,   0<=k<=b.          (7)
```

For every nonzero scalar `w`, the matrix

```text
(r^k w^r)_(0<=k,r<=b)                               (8)
```

has determinant

```text
w^(b(b+1)/2) product_(0<=r<s<=b)(s-r),               (9)
```

which is nonzero.  Therefore the Laurent polynomials

```text
p_a, Jp_a,...,J^b p_a                               (10)
```

More precisely, integral falling-factorial row operations give Smith
diagonal `0!,1!,...,b!` for (8).  Thus its cokernel exponent is only `b!`,
although its determinant is `product_(k=0)^b k!`.

have no common torus zero.  Over the coefficient field they generate the
unit ideal.  It follows from (7) that

```text
Y_j^a belongs to radical((sigma_(j,0),...,sigma_(j,b)))
```

for every `j`, and hence

```text
V_+(in(p), all sigma_(j,k))=empty                    (11)
```

on the relative additive `Proj`, for every relation prime `p`.  This is the
required set-theoretic multidirection cover.  It uses only the `ell` existing
axis nodes and at most `B+1` of Roy's existing `D`-jets.

More precisely, on a coefficient chart `a_r!=0`, the inverse of (8) isolates
`a_r A_j^r` from the jets (7).  The Laurent multiplier `A_j^(-r)` then gives
`a_r Y_j^a`.  Hence the torus multiplier width is at most `B`; no general
resultant or `B^2`-degree Bezout identity is needed.  The only rational
denominator exponent is `b!`, while division
by `a_r` belongs to the coefficient-chart transition discussed below.

The statement is relative to additive degree.  If one instead homogenizes
all `Y` and torus variables in one ordinary projective space, (7) need not
cover the pure toric boundary.  Such a compactification is not adapted to
the bidegree and creates a spurious extra target.

## 4. Exact role of the coordinate Koszul complex

After (11), the Koszul/Čech complex on

```text
Y_1^a,...,Y_ell^a                                    (12)
```

is exact on the relative projective bulk.  The axis orbit jets provide the
maps from the actual Macaulay source to (12); coordinate multipliers provide
the higher Koszul terms and overlaps.  Thus:

```text
axis orbit jets  +  coordinate multipliers
```

can produce a common `A/B` bulk resolution, whereas either ingredient alone
cannot.

The complex has length `ell`, at most `2^ell` chart terms, and degree shifts
at most `ell*a`.  It is sheaf-exact on relative `Proj`; algebraic Koszul
homology may remain at the irrelevant ideal.  To obtain a finite Macaulay
contraction, take the multiplier cutoff beyond

```text
reg(Koszul homology over gr R)+ell*a.                 (12a)
```

For a fixed relation prime the first term is structural.  For fixed `ell`,
the cutoff in (12a) still has power exponent `t_0`; it does not introduce the
Hilbert rank of the relation variety.  Uniformity in a varying prime would
require a separate regularity bound and is not asserted here.

## 5. Rees-strictness update

Equation (11) by itself proves radical support only.  The four
integral/filtered issues have since been resolved at the following levels.

1. **Coefficient chart.**  This is resolved at determinant-line level in
   `T4-GLOBAL-COEFFICIENT-CECH-REES.md`: divide the top coefficient row by
   its content, use its global unimodular Koszul complex, and retain the
   content as at most one rank-one endpoint exponent.
2. **Euler--Vandermonde content.**  The exact Smith exponent is `b!`; direct
   sums over axes retain this exponent.  The full determinant is not paid.
3. **Relation Rees defect.**  The Rees-degree excess is `beta_p=O_p(1)`.
   Integral lower-filtered extensions cost `D_p^L` with
   `L=O(ell*A)+O_p(1)` in general; one copy of `D_p` is false without a
   splitting hypothesis.
4. **Finite windows.**  The mixed-jet Spencer lift gives an exact truncation
   commutator supported on the four multiplier/jet faces.

Thus the updated exact answer is:

```text
projective cover:                         yes, already in Roy;
coefficient-chart determinant gluing:     yes, one global Koszul row;
one-copy Euler Smith bookkeeping:         yes, exponent b!;
common rational bulk contraction:         yes, degree-stratumwise;
general integral adjacent presentation:    yes, D_p^O(ell*A) endpoint;
archimedean endpoint metric bound:          still open.                (13)
```

## 6. Parameter cost

Use only `m=e_j`, `1<=j<=ell`, and `0<=k<=b<=B`.  No new analytic small-value
hypothesis is required because these indices lie in Roy's original box.
For the standard power notation

```text
A=N^(t_0+o(1)),     B=N^(t_1+o(1)),
K_Roy=N^(s_0+o(1)), E=N^(e+o(1)),                    (14)
```

Roy's inequalities give `s_0>t_0` and `s_0>2t_1`, so all `B+1` spectral
jets and the `O(A+B)` filtered conversions fit inside the available jet
window.  The additional costs are

```text
axis node count:             ell,
Koszul length/chart count:   ell / at most 2^ell,
multiplier degree shift:     <=ell A+O_p(1),
torus Laurent width:          <=B,
log Euler selector exponent: O(B log(B+2)),
jet conversion height:       O((A+B)log(A+B+2)),
multiplier evaluation:       O(E).                    (15)
```

For fixed `ell` and `e<u`, every term in (15) has power at most
`max(t_0,t_1,e)<u`.  The original auxiliary height `log H(P)<=N` also remains
subcritical because `u>1`.  Importantly, one should use the axis nodes
`e_j`, not a growing radius `r e_j`; the latter would add an unnecessary
torus-character degree `rB` and evaluation cost.

These are boundary costs in the integral common-quotient presentation of
`T4-PRIMITIVE-ADJACENT-MASTER-AUDIT.md`.  Estimating a separate Koszul
determinant for every transverse monomial would reintroduce the forbidden
Hilbert-rank multiplier and is not part of that presentation.

## 7. Minimal packet and remaining metric theorem

No new multidirection auxiliary polynomial is needed.  The minimal packet is
the existing Roy subpacket

```text
Omega_axis={(e_j,k):1<=j<=ell, 0<=k<=B}.             (16)
```

Column monotonicity then transfers any upper bound from this packet to the
full Roy box.  The chain-level integral presentation is now assembled in
`T4-PRIMITIVE-ADJACENT-MASTER-AUDIT.md`.  What remains for the Schanuel
application is the metric theorem:

> bound the archimedean norm of the residual four-face/constant-row
> determinant line directly by the Roy small-value budget, without taking a
> determinant power proportional to the boundary or Hilbert rank.

The integral theorem uses the actual Roy directions, does not alter the
small-value budget, and does not use curve cutting.  The remaining metric
estimate is not yet proved and no Schanuel conclusion is asserted.
