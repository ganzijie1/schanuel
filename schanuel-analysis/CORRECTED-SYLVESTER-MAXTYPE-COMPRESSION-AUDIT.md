# Corrected Sylvester max-type and complementary-minor audit

Date: 2026-11-26

## 0. Verdict

The fact that several corrected Sylvester resultants arise from the same
primitive polynomial `P_N` does **not** imply an additive/max-type bound for
their complementary minors.  Already for a linear fixed curve, one primitive
one-parameter family has primitive complementary-minor norm at least

```text
H^(r-1).
```

Thus a proof using only common origin, Sylvester multilinearity, primitivity,
and Taylor translation must pay `(r-1) log H`.  The desired once-paid
`log H + r polylog r` estimate requires an additional hypothesis which uses
the hypothetical curve and the Roy grid-smallness essentially.

An exponential Hasse deformation does retain all invariant Roy jets, but it
does not by itself solve this problem: over `Z[U]` all of its components are
small under the same scalar functional `ev_(U=x)`.  Passing to an integer
coefficient determinant repeats the uncontrolled `U`-Taylor complement for
every jet component.

This is a no-go for the proposed formal compression mechanism, not a no-go
for every curve-conditioned maximum-type theorem.

## 1. A strict common-`P` complementary-minor counterexample

Take the fixed linear curve

```text
G(U,V)=V
```

Fix an arbitrary rank `r>=2`, put `q=r-1`, and choose distinct nonzero
integers `m_1,...,m_r`, with `w_i=3*2^m_i`.  Let

```text
K_H = [ I_q+H S_q ]                           (1.1)
      [   H e_1    ],
```

where `S_q` has ones on the superdiagonal.  Lagrange interpolation gives
rational polynomials `g_a(W)`, `1<=a<=q`, of degree below `r` such that

```text
m_i^a g_a(w_i)=(K_H)_(i,a).
```

Their denominators depend only on the fixed nodes and `r`, not on `H`.
Choose a common positive denominator `D_r` and define the primitive integer
polynomial

```text
P_H(Z,W)=1+sum_(a=1)^q D_r g_a(W) Z^a.         (1.2)
```

It is primitive because its constant coefficient is one, and for fixed `r`
its height is `O_r(H)`.  Its literal corrected resultants are

```text
A_i(U)=Res_V(V,P_H(m_i U+V,w_i))
      =P_H(m_i U,w_i)                          (1.3)
```

up to the harmless Sylvester row-order sign.  Let `C_H` be their `r` by `r`
monomial coefficient matrix.  Its nonconstant columns are exactly

```text
(C_H)_[a>=1]=D_r K_H.                          (1.4)
```

The maximal minors of `K_H` are especially transparent.  Deleting its last
row gives `det(I_q+H S_q)=1`.  The other minors are, up to sign, the entries
of

```text
H e_1 (I_q+H S_q)^(-1)
 =(H,-H^2,H^3,...,(-1)^(q-1)H^q).             (1.5)
```

Hence their gcd is one and their primitive Euclidean norm is at least
`H^q=H^(r-1)`.  In particular `C_H` has rank at least `r-1`; adding its
constant column is unnecessary for the complementary-minor obstruction.

Fix any complex number `x` and let `T_x` be the unipotent Taylor-translation
matrix, so

```text
B_H=C_H T_x,
(B_H)_(i,j)=A_i^(j)(x)/j!.                    (1.6)
```

The submatrix consisting of Taylor columns `j=1,...,r-1` factors as

```text
(B_H)_[j>=1] = D_r K_H R_x,                   (1.7)
```

where `R_x` is the `q` by `q` normalized Taylor matrix on positive degrees.
It is upper triangular with diagonal one, so `det R_x=1`.  Right
multiplication by `R_x` leaves every maximal minor unchanged.  After removing
the common content `D_r^q`, the primitive complementary-minor vector is
therefore exactly the primitive maximal-minor vector of `K_H`, and

```text
||pl_prim((B_H)_[j>=1])||_2 >= H^(r-1).        (1.8)
```

These are precisely the complementary minors multiplying the first,
potentially small, Taylor column in the Laplace expansion.  Consequently no
uniform consequence of the formal hypotheses above can replace their
logarithmic cost `(r-1)log H` by

```text
O(log H+r polylog r).                          (1.9)
```

Indeed, the coefficient of `log H` in (1.8) is `r-1`, whereas it is bounded
independently of `r` in a once-paid-height statement.  Choose `r` larger than
that uniform coefficient and then let `log H` dominate `r polylog r`.

The example is intentionally not a Schanuel counterexample: `G=V` does not
pass through `(log 2,log 3)`, and the values in (1.3) are not Roy-small.
Its role is exact and limited.  It proves that shared `P`, primitivity,
Sylvester structure, and unipotent Taylor translation alone cannot establish
the desired compression.  Any surviving theorem must identify and use extra
curve-conditioned Roy structure.

## 2. Why the invariant-jet Hasse deformation is not yet an escape

There is a natural deformation which should not be confused with ordinary
curve differentiation.  In the truncated divided-power algebra define

```text
P_Has(Z,W;t)=P(Z+t,W exp(t)) mod t^(K+1).
```

Its ordinary derivatives at zero are exactly

```text
partial_t^k P_Has|_(t=0)=D^k P,
D=partial_Z+W partial_W.                       (2.1)
```

For a branch `v_s(U)` of `G`, put

```text
F_m(U,t)
 =product_s P(mU+v_s(U)+t,w_m exp(t)),
w_m=3*2^m.                                    (2.2)
```

Every `partial_t^k F_m(U,0)` is a symmetric expression in the branches and
hence a rational polynomial expression obtainable from multiplication
matrices/resultants after fixed denominator clearing.  At `U=x`, Leibniz's
rule shows that every summand contains exactly one selected-branch factor

```text
(D^jP)(mx+y,w_m),  0<=j<=k,                   (2.3)
```

so the first `K+1` coefficients are Roy-small, up to the controlled fixed
conjugate-branch factors.

This is genuine multi-jet retention, but it is not yet a multi-functional
integer lower bound.  Write

```text
F_m(U,t)=sum_(k=0)^K F_(m,k)(U) t^k/k!.
```

The controlled maps are

```text
L_k : (F_(m,0),...,F_(m,K)) |-> F_(m,k)(x).
```

They are distinct component projections followed by the same scalar
functional `ev_x` on `Z[U]`.  If `deg_U F_(m,k)<=R`, the integral coefficient
space has about `(K+1)(R+1)` columns, but only `K+1` zeroth-`U` Taylor columns
are controlled.  The remaining approximately `(K+1)R` columns are ordinary
`U` derivatives.  Controlling them from the `D`-jets would require recovering
`partial_Z` on the full coefficient box, whose exact bandwidth is at least
`A(B+1)+1` by `CURVE-TANGENT-JET-BANDWIDTH-BARRIER.md`, beyond every
Roy-admissible jet range.

Thus the Hasse deformation relocates the obstruction; it does not compress
the complementary minors.  A determinant over `Z[U]` still has one anchored
functional per component, and a determinant over `Z` repeats the entire
uncontrolled `U` complement per component.

## 3. Smallest surviving theorem shape

The broad target

```text
same P_N + Sylvester structure
  => once-paid complementary-minor height
```

is false.  The smallest target not ruled out by the counterexample is the
following curve-conditioned block statement.

> **Roy-grid tangent/block compression.**  For the fixed irreducible curve
> `G` through `(log 2,log 3)`, form the truncated norm-Hasse blocks
> `F_(m,k)(U)` from the same selected Roy polynomial `P_N`.  Use several
> translated grid points `m` to replace the missing ordinary `U`-Taylor
> directions.  Prove either that the resulting labelled block evaluation map
> has enough independent Roy-small columns, or that its complementary
> primitive Plucker vector has logarithmic norm
> 
> ```text
> O_G(log H(P_N)+deg_Z(P_N) polylog N),
> ```
> 
> with no factor equal to the number of uncontrolled `U` directions.

This target must include all three ingredients in its hypotheses:

1. the fixed relation `G(log 2,log 3)=0`;
2. the exact origin filtration and the Roy smallness on the translated grid;
3. the invariant-jet Hasse block before coefficient directions are separated.

Deleting any of them returns either the counterexample in Section 1, the
relation-free contradiction in `STRUCTURED-DIFFERENTIAL-BEZOUT-TARGET.md`, or
the full-spectrum obstruction in `JET-TUPLE-NO-HILBERT-DIMENSION-DROP.md`.

An equivalent scalar target is a curve-conditioned arithmetic mapping-cone
identity whose coefficient bound is measured directly at `(x,y)` and is
additive in generator height and curve degree.  Ordinary Bezout, ordinary
Sylvester cofactors, and a collection of scalar resultants do not supply it.

## 4. Status

```text
LITERAL CORRECTED SYLVESTER ENDPOINT                 PROVED ELSEWHERE
COMMON-P PRIMITIVE COMPLEMENTARY-MINOR COMPRESSION   FALSE
EXACT H^(r-1) COUNTEREXAMPLE                         PROVED HERE
INVARIANT HASSE NORM RETAINS ROY JETS                FORMAL IDENTITY PROVED
HASSE NORM GIVES INTEGER MULTI-FUNCTIONAL BOUND       NO
CURVE-CONDITIONED GRID/BLOCK COMPRESSION              OPEN
TWO-LOGARITHM SCHANUEL CASE                           OPEN
SCHANUEL                                               NOT CLAIMED
```

## 5. Reproduction

Run

```powershell
python computations/check_corrected_sylvester_maxtype_compression.py
```

The checker uses only small exact symbolic matrices.  It verifies the
Sylvester/resultant identity, primitivity, node interpolation, the primitive
`H^(r-1)` complementary-minor lower bound after Taylor translation, the Hasse
`D`-jet identity, and the status anchors above.
