# OM-3: reduction of the oversampled Common--Roy frame

> **Type and feasibility correction (2026-11-26).**  See
> `OM3-ACTUAL-RELATION-MAP-TYPE-AND-GRAM-AUDIT.md`.  The `Q_N` in Section 6
> is not an actual relation-prime quotient map: the literal Roy coefficient
> lattice is the full `(a,b)` box and its divided-power coordinate map is
> `D_A=diag(a!)`.  The genuine relation-normal-form map has the opposite type
> `E_(p,N):Lambda_Roy,N -> direct_sum_(m,k)L_(p,T)`.  Moreover a sub-`u`
> smallest-singular-value bound at the full production point contradicts the
> Waldschmidt--Roy auxiliary vector.  Therefore `MatrixHermiteMZ` remains a
> useful matrix question off the production locus, but is not a valid
> production endpoint for the full auxiliary lattice.

## 0. Outcome

This note tests the proposed two-stage route for the matrix

```text
A[(m,k),(a,b)]=D^k(z^a exp(bz))|_(z=m y_*).
```

There is an exact, useful reduction.  After divided-power normalization and
one ordinary spectral Vandermonde inversion in the node variable, the only
remaining matrix is

```text
H[(beta,k),(a,h)]
 =1/(a! k!) partial_h^a [h^k ell_beta(exp(h y_*))].       (0.1)
```

Here `ell_beta` is the Lagrange polynomial for the points
`q_h=exp(h y_*)`, `0<=h<=B`.  Formula (0.1) is exact.  It shows that a
plain Fourier/Vandermonde estimate does not finish the argument: derivatives
of the cardinal functions couple all spectral colours as soon as `a>0`.

It also isolates a strictly smaller missing theorem, called
`MatrixHermiteMZ` below.  If that theorem has exponent `kappa_H<u`, and the
relation-basis lower singular value has exponent `rho_Q<u`, then the full
`CertifiedStableSampling` endpoint follows.  For the current tuple, every
already explicit auxiliary cost has exponent at most

```text
max(2 t1, t0, s0, t1+s1)=max(6/5,6/5,32/25,63/50)
                          =32/25 < u=27/20.              (0.2)
```

The row surplus splits exactly as

```text
J/A=N^(s0-t0+o(1))=N^(2/25+o(1)),
M/B=N^(s1-t1+o(1))=N^(3/50+o(1)),
(J/A)(M/B)=N^(7/50+o(1)).                               (0.3)
```

No available Marcinkiewicz--Zygmund theorem found in the literature audit
directly proves (0.1) in the growing-confluence, coefficient-lattice metric.
Thus the full growing-`A,B` frame remains conditional.  No claim of
Schanuel is made.

## 1. Divided-power matrix

Put

```text
psi_(a,b)(z)=z^a exp(bz)/a!,
mu_(m,k)(f)=D^k f(m y_*)/k!.                            (1.1)
```

Let `C` be the corresponding matrix.  Since both normalizations divide rows
or columns by positive factorials in the favourable direction, a lower
bound for `C` is sufficient for the original integral coefficient lattice:
if `f=sum c_(a,b) z^a exp(bz)`, its divided-power coordinates are
`d_(a,b)=a! c_(a,b)`, so `||d||_2>=||c||_2`.

The parameter-derivative identity gives

```text
C[(m,k),(a,b)]
 =1/(a! k!) partial_b^a [b^k exp(b m y_*)].             (1.2)
```

Equivalently,

```text
C[(m,k),(a,b)]
 =exp(b m y_*)
  sum_(r=0)^min(a,k)
    (m y_*)^(a-r)/((a-r)! r!) * b^(k-r)/(k-r)!.        (1.3)
```

These identities are exact and are checked symbolically by the companion
script.

## 2. One ordinary spectral inversion

First use the square node packet `0<=m<=B`, which is available because
`B<=M`.  Set

```text
q_h=exp(h y_*),
U[m,h]=q_h^m,                  0<=m,h<=B.               (2.1)
```

Assume for this route that the `q_h` are distinct.  Thus `q=exp(y_*)` is
not a root of unity of order at most `B`.  Let `L=U^(-1)` and write

```text
ell_beta(T)=sum_(m=0)^B L[beta,m] T^m,
ell_beta(q_h)=delta_(beta,h).                           (2.2)
```

Apply `L` in the `m` index of `C`.  Commutation of `partial_h` with the
finite sum proves

```text
H[(beta,k),(a,h)]
 :=sum_(m=0)^B L[beta,m] C[(m,k),(a,h)]
 =1/(a! k!) partial_h^a
      [h^k ell_beta(exp(h y_*))].                       (2.3)
```

At confluence order zero this is block diagonal:

```text
H[(beta,k),(0,h)]=delta_(beta,h) h^k/k!.                (2.4)
```

For `a>0`, derivatives hit `ell_beta(exp(h y_*))`; these are the exact
cross-colour terms omitted by a naive "first Fourier, then local Hermite"
argument.

The norm comparison is immediate:

```text
||H d||_2 <= ||L||_2 ||C d||_2,
sigma_min(C) >= sigma_min(H)/||L||_2.                   (2.5)
```

Thus the ordinary spectral condition number is paid once, not once per
additive degree.

## 3. Modulus and phase of `y_*`

Define the ordinary spectral cost

```text
Gamma_B(y_*)=log^+ ||U_(0:B,0:B)^(-1)||_2.              (3.1)
```

The exact Lagrange product in (2.2) gives a computable expression in the
differences `q_beta-q_h`.  In particular, for fixed real `y_*!=0`,

```text
Gamma_B(y_*)=O_(y_*)(B^2+B log(B+2)).                   (3.2)
```

The same bound holds whenever the numerator and reciprocal separation
products of the `q_h` have logarithm `O(B^2)`.  At Common--Roy scale its
power is `2t1=6/5<u`.

If `Re(y_*)=0`, distinctness alone is not a quantitative estimate.  The
rectangular matrix `U_(0:M,0:B)` may instead be used.  A discrete Ingham or
Fourier-frame bound requires quantitative circular separation of
`exp(b y_*)`; a sufficient form is

```text
min_(1<=r<=B) |exp(r y_*)-1| >= c_*/M.                  (3.3)
```

Under such a theorem the `M/B=N^(3/50+o(1))` oversampling is active.  If
`exp(y_*)` is a low-order root of unity, this particular spectral-first
factorization is unavailable, even though the full jet matrix can still be
injective through the derivative coordinate.

For entrywise upper control one may use row weights

```text
w_m=exp(-B m |Re(y_*)|),        0<w_m<=1.               (3.4)
```

Then (1.3) has logarithmic size at most

```text
O(B M |Re(y_*)|+M |y_*|+B+log(A+2)),                  (3.5)
```

whose largest Common--Roy power is `t1+s1=63/50<u` for fixed `y_*`.
Hence neither the modulus of the ray nor divided-power normalization is the
remaining supercritical term.  The phase enters only through (3.1) or the
rectangular separation condition (3.3).

## 4. The exact missing matrix-valued MZ theorem

Use all nodes in the first stage, or the square reduction (2.3).  The
minimal new estimate for the square reduction is:

### `MatrixHermiteMZ(y_*)`

For `A=N^(t0+o(1))`, `B=N^(t1+o(1))`, and
`J=N^(s0+o(1))`, the explicit matrix (2.3) satisfies

```text
sigma_min(H_(A,B,J)(y_*))
 >=exp(-C_(y_*) N^(kappa_H+o(1)))                       (4.1)
```

for some

```text
kappa_H<u=27/20.                                       (4.2)
```

This matrix has

```text
rows=(B+1)(J+1)=N^(t1+s0+o(1)),
cols=(B+1)(A+1)=N^(t1+t0+o(1)),                        (4.3)
```

so its derivative oversampling ratio is
`N^(s0-t0)=N^(2/25)`.  The rectangular spectral inversion can additionally
use the factor `N^(s1-t1)=N^(3/50)`.  Together they are precisely the full
row surplus `7/50`.

The condition is narrower than the original stable-sampling assertion:

1. the ordinary spectral Vandermonde and all dependence on its phase have
   already been extracted;
2. the matrix entries are the explicit derivatives (2.3);
3. the favourable divided-power metric is fixed;
4. only the growing cross-colour confluence remains.

Nevertheless, (4.1) is not proved here.  Exact rank, total positivity, or a
zero-count theorem does not imply its quantitative lower bound.

## 5. Why the two standard sequential proofs do not establish (4.1)

### 5.1 Independent Hermite blocks are not present

Equation (2.4) may suggest treating each `h` separately.  Equation (2.3)
shows why that is invalid: for `a>0`, the derivatives of every cardinal
function occur at every colour.  Discarding them changes the matrix rather
than preconditioning it.

### 5.2 Repeating the spectral inverse is supercritical

A degree-by-degree elimination which pays a spectral inverse at each of the
`A+1` confluence levels has logarithmic cost at least on the model scale

```text
A Gamma_B(y_*).
```

Even with (3.2), its power is

```text
t0+2t1=12/5>u.                                         (5.1)
```

Even a hypothetical `Gamma_B=O(B log B)` paid `A` times has power
`t0+t1=9/5>u`.  Therefore a successful proof must obtain a once-paid Gram
or matrix-valued MZ estimate; iterative colour elimination cannot meet the
ledger.

### 5.3 A raw square minor remains the wrong certificate

Choosing only `(A+1)(B+1)` rows returns to the double-confluent determinant.
Its HCIZ/geometric-mean loss has power `t0+t1=9/5`, already above `u`.
The new estimate must genuinely use the rectangular Gram matrix and cannot
be deduced from that canonical determinant.

## 6. Conditional theorem including the relation basis

Let `Q_N` be the predeclared based map from relation-quotient coordinates to
the ambient integral coefficient coordinates.  In divided-power coordinates
it becomes

```text
Q_N^dp=diag_(a,b)(a!) Q_N.                              (6.1)
```

Since the diagonal entries are at least one, an integral isometric or
well-conditioned `Q_N` is not harmed merely by the divided-power change.
The actual required metric hypothesis is

```text
sigma_min(Q_N^dp)
 >=exp(-C_mathcalK N^(rho_Q+o(1))),       rho_Q<u.      (6.2)
```

Combining (2.5), (3.1), (4.1), and (6.2) gives

```text
sigma_min(C Q_N^dp)
 >=exp(-C N^(max(kappa_H,2t1,rho_Q)+o(1)))              (6.3)
```

for fixed real nonzero `y_*`; replace `2t1` by the proved rectangular
Fourier-frame exponent in the unit-modulus case.  Consequently
`CertifiedStableSampling` follows provided

```text
max(kappa_H, rho_Q, spectral_phase_exponent)<u.          (6.4)
```

The row-modulus cost (3.5), fixed-resolution Roy-smallness transfer
`N^s0 log N`, and the divided-power bookkeeping are also subcritical by
(0.2).  Condition (6.2) is indispensable: qualitative full rank of a
relation basis does not control its Euclidean lattice distortion.

## 7. Literature boundary

General MZ theorems for entire functions of exponential type and
Paley--Wiener sampling control function-space norms under density and
separation assumptions.  They do not, as stated, provide a lower frame bound
uniform in both the growing spectral count `B` and the growing confluence
order `A`, measured against the specific divided-power coefficient lattice
in (1.1).  Standard discrete Ingham estimates can supply the ordinary
spectral frame under (3.3), but not the derivative-coupled matrix (2.3).

Thus the smallest honest new analytic supplier is (4.1), together with the
separate relation-basis metric bound (6.2).  Calling the whole original
matrix an MZ frame without proving (2.3) would merely rename the endpoint;
the reduction above removes the already manageable spectral, modulus, and
normalization costs first.

## 8. Status

```text
DIVIDED_POWER_ENTRY_FORMULA                    = PROVED
SPECTRAL_VANDERMONDE_REDUCTION                 = PROVED
SPECTRAL_COST_FOR_FIXED_REAL_NONZERO_y_*       = SUBCRITICAL
ROW_MODULUS_COST_FOR_FIXED_y_*                 = SUBCRITICAL
SURPLUS_SPLIT_2/25_PLUS_3/50                   = EXACT
NAIVE_REPEATED_SPECTRAL_INVERSION              = SUPERCRITICAL
MATRIX_HERMITE_MZ_FOR_GROWING_A_B              = OPEN
RELATION_BASIS_METRIC_BOUND                    = REQUIRED SEPARATELY
OVERSAMPLED_COMMONROY_FRAME                    = CONDITIONAL
RESTRICTED_OM3                                = OPEN
SCHANUEL                                      = NOT CLAIMED
```

## 9. Reproduction

Run

```powershell
python computations/check_om3_oversampled_commonroy_frame_reduction.py
```

The checker verifies (1.2)--(1.3) and (2.3) exactly on nontrivial symbolic
examples, verifies the Lagrange identities, checks all rational exponent
budgets, and confirms that the open and conditional labels remain present.
