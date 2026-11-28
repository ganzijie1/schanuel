# High-precision orbit to repeated T2 lines: literal attachment audit

Date: 2026-11-28

## 0. Verdict

There is a literal finite attachment on the complete coefficient fibre, but
it is not the previously claimed based identification with the consecutive
`2r`-level Hasse translation `U_p`.

For every derivative-orbit packet for which the single-prime paired-rank
theorem applies, split the precision-`L` quotient linearly as

```text
Beta_L(Q)=C_L(Q)+X^r E_L(Q),       deg C_L<r.        (0.1)
```

Apply Hasse orders `0,...,r-1` at the selected prime `p` separately to
`C_L` and `E_L`.  On the ordered orbit
`Q_h=D^hP`, `0<=h<2r`, this gives a rational square matrix

```text
A_orb(p)=[ J_p(E_L(Q_h)) ; J_p(C_L(Q_h)) ].          (0.2)
```

The lower-left block is zero, and the two diagonal `r` by `r` blocks are
invertible after the established prime selection.  Hence `A_orb(p)` is
invertible.  Multiplication by `F_L=(L-1)!` gives an integer matrix
`A_Z(p)`.

If one sends its `i`-th output coordinate to the primitive line in the
`i`-th copy of the actual `B=5` T2 exterior chain, the square

```text
        3 A_Z, written in the ad coordinates
  Z^(2r) --------------------------------------> direct_sum Gamma^2
    | 3I                                                   | direct_sum L_*^sat
    v                                                      v
  Z^(2r) -------- A_Z, written in p_* coordinates --> direct_sum Lambda^2
                                                               (0.3)
```

commutes integrally.  This is an honest finite orbit-to-repeated-line map.

It does not close the requested theorem.  The actual row labels in (0.2)
are

```text
(channel=clean,k), (channel=boundary,k),  0<=k<r,    (0.4)
```

whereas the old repeated-line audit used one channel with consecutive Hasse
levels `0,...,2r-1`.  After an arbitrary enumeration one has the algebraic
factorization

```text
A_Z(p)=U_p (U_(-p) A_Z(p)),                          (0.5)
```

but the second factor is generally non-unimodular.  It is a finite-index
lattice change, not a based relabelling.  Therefore the old conclusion that
the normalized projected halo determinant is exactly `q_*^r` cannot be
transferred to the actual orbit without paying the index and its metric.

```text
FINITE FULL-COEFFICIENT-FIBRE ATTACHMENT:          CONSTRUCTED
GENERAL TWO-CHANNEL RATIONAL MATRIX:               CONSTRUCTED
FACTORIAL-CLEARED INTEGER COMMUTING SQUARE:        CONSTRUCTED
IDENTIFICATION WITH U_p AS A BASED LATTICE MAP:    FALSE IN SAMPLES
ACTUAL ORBIT SCHUR METRIC:                          EXPLICIT AS A_Z^t A_Z
OLD q_*^r SCHUR FORMULA FOR THE ACTUAL ORBIT:       NOT PROVED
SELECTED-PRIME FINITE OWNER ON REPEATED LINES:     CONSTRUCTED
ROY-SMALL ANALYTIC OWNER FOR THAT SAME MATRIX:     OPEN
LITERAL OLD T4 CONORMAL CHAIN LIFT:                OPEN
RELATION/CONORMAL/FOUR-FACE LABEL COMPATIBILITY:   OPEN
ROWWISE FACTORIAL/ADELIC LEDGER:                   OPEN
SCHANUEL PROVED:                                   FALSE
```

## 1. General coefficient-fibre construction

All `Q_h` lie in `Lambda_T`, so the precision quotient `Beta_L(Q_h)` is a
polynomial.  Euclidean division by `X^r` gives (0.1) functorially for every
column, including the clean half of the orbit.  For `h<r`, deeper contact
puts `Q_h` in `Lambda_(T+r)`, hence `C_L(Q_h)=0`.  Thus, with columns ordered
as deep then clean, (0.2) has block form

```text
A_orb=[ B  X ; 0  C ].                               (1.1)
```

The high-tail Hasse-Wronskian theorem makes `B` invertible at the selected
prime.  The adjacent clean-jet theorem makes `C` invertible; applying Hasse
translation on `Poly_(<r)` is unimodular and preserves that rank.  Therefore

```text
det A_orb=det B det C !=0.                           (1.2)
```

The signed-Stirling formula shows that `F_L` clears every coefficient of
the precision table.  Hasse differentiation introduces only integral
binomial coefficients, so `A_Z=F_L A_orb` is integral.  This proves (0.3)
for the general algebraic packet, conditional only on the already-proved
prime selection.

This construction distinguishes a theorem from the checker: (1.1)--(1.2)
are symbolic consequences of the contact flag and two rank theorems.  The
checker verifies two finite packets and the actual `B=5` divided-square
map; those samples are evidence for the implementation, not the proof of
the general rank statements.

## 2. Exact metric after literal attachment

Give the repeated primitive lines their actual orthogonal metric, each of
squared length `q_*`.  The pullback along (0.3) is

```text
G_orb=q_* A_Z^t A_Z.                                 (2.1)
```

For the column split into the first and last `r` orbit elements, write
`G_orb/q_*=[G_00 G_01;G_10 G_11]`.  Its halo Schur determinant is exactly

```text
det Schur(G_orb)
 =q_*^r det(A_Z)^2/det(G_00).                        (2.2)
```

This is a complete finite formula, including the actual cross Gram.  Unlike
the formula for `U_p`, (2.2) contains the orbit index and the old-column
energy.  Neither factor is presently bounded on the required determinant
line.  Calling (0.5) a coordinate change would hide precisely this missing
arithmetic cost.

### 2.1 Restoring the selected-prime depth

The endpoint translation `U_p` is unimodular and therefore owns no growing
`p`-adic determinant.  The required depth is nevertheless present on the
actual two-channel coefficient fibre.  Multiplication by `X^a` on the
length-`r` Hasse jet at `p` has lower-triangular matrix

```text
M_a(p)[k,j]=binom(a,k-j) p^(a-k+j),  j<=k,
det M_a(p)=p^(ar).                                  (2.3)
```

The deep channel owns `X^T E` and the clean channel owns `X^(T-r) C`.
Consequently, after choosing `p` away from `det A_Z`, the integral matrix

```text
A_fin=diag(M_T(p),M_(T-r)(p)) A_Z                  (2.4)
```

attaches to the same `2r` actual T2 lines and satisfies exactly

```text
v_p(det A_fin)=rT+r(T-r)=2rT-r^2.                 (2.5)
```

Thus the selected-prime finite owner is no longer missing or supplied by a
formal diagonal.  What remains is to prove that this same full-rank matrix,
with these row labels, owns a nonzero Roy-small complex top exterior and to
lift it through the ambient T4 chain.

## 3. Why the old T4 complex still does not attach

Equation (0.2) is owned by the complete coefficient-specialization fibre.
The emitted old T4 endpoint owns only the contracted precision-`T` conormal
rows.  In the exact sample

```text
(A,B,T,L,p,r)=(3,1,3,5,7,1),                        (3.1)
```

the old same-node derivative-conormal block has rank four and adjoining the
precision-`L` row raises the rank to five.  Consequently no based row
operation in that old block emits the new row.  The relation/conormal and
four-face differentials cannot be transported merely by composing their
degree-zero evaluation with (0.3).

The minimal missing data are now:

1. a labelled degree-zero inclusion `J_0` from every selected precision-`L`
   coefficient row into an enlarged T4 endpoint;
2. lifts `J_1,J_2,J_3` on the relation, conormal-syzygy and signed four-face
   degrees satisfying `d J_i=J_(i-1)d` in the same `(p,k,channel)` labels;
3. integral bases and Smith indices for those lifts, including the index
   `|det A_Z|` rather than silently replacing it by one;
4. the old `F_T^r` owner and the relative `F_L/F_T` charge on those exact
   rows;
5. a Roy-small analytic top-exterior owner for the same `A_fin`.  The
   full-`2r` repeated-line product-formula consumer now exists and retains
   every bottom coordinate; it does not itself manufacture analytic
   smallness.

The current finite four-face checker instead uses labels
`(t,colour,ordinary_jet)` and `(s,mode,euler_order)` at fixed small windows.
No map in the repository identifies those bases with (0.4) for growing
`A,B,r,nu,p`.  This is the first missing literal field, rather than an
unspecified need for more rank.

## 4. Reproduction

Run

```powershell
python computations/check_t4_high_precision_orbit_to_repeated_t2_lines.py
```

The low-memory checker constructs the full two-channel matrices, clears
them integrally, verifies the actual repeated `B=5` T2 commuting square,
checks the exact Schur identity, and confirms both the non-unimodular
`U_p` transition and the old same-node T4 conormal-span obstruction.
