# T4 Rivoal/multiple-orthogonal boundary transfer audit

Date: 2026-11-27

## 0. Verdict

Rivoal's simultaneous Pade constructions do not directly prove the
`BoundaryRoyAnalyticEstimate` for the actual derivative-conormal boundary
packet.  The obstruction occurs before asymptotic optimization.

For the selected labelled minor, the adelic object that owns the exact
finite factors is

```text
theta_I=Z_I Beta_I=Z_I R_I,
R_I(P)=(p^h E_h(P;p))_(p,h),
||Z_I v||_quot^2=(Z_I v)^T(Z_I Z_I^T)^(-1)(Z_I v).       (0.1)
```

Rivoal's small object for the logarithm is instead a Cauchy remainder

```text
calR_E(z)=E(z) log(1-1/z)-Q_E(z)
          =-int_0^1 E(t)/(z-t) dt.                       (0.2)
```

It is (0.2), not `E(z)`, that gains powers of `z^(-1)` from moment
orthogonality.  Replacing the rows `p^h E_h(p)` in (0.1) by
`p^h calR_(E_h)(p)` introduces `log(1-1/p)` and a new rational polynomial
part.  It therefore changes the rational section, its common clearing, and
its finite local lattices.  The exact tropical local exponent of (0.1)
cannot be reused for the new linear forms.

The negative result does not come from changing or weakening the infinite
metric.  The metric in (0.1) is kept fixed, and the quotient projection is
contractive.  If Rivoal supplied an ambient Euclidean bound for the actual
`R_I(P)`, it would immediately give a quotient bound.  It does not supply
such a bound.

Perfectness does not repair the mismatch.  At a fixed multi-index, a
perfect type-II system makes the common denominator unique up to scale:
the denominator space is one-dimensional.  The required exterior packet
has

```text
d=dim Y_I^bd>=r-A
```

independent directions.  Using different multi-indices changes the common
denominator and still does not identify those special denominators with
the actual Roy-short `E_h(P_j)`.  Rivoal's paper proves the displayed
orthogonalities and remainders; it does not prove a rank-`d` determinant
theorem on (0.1), nor does it identify its systems as a Nikishin system in
a way that transports the adelic lattice.

```text
RIVOAL_2015_BOUNDARY_ANALYTIC_ESTIMATE:          DIRECT_TRANSFER_FALSE
RIVOAL_SMALL_OBJECT_EQUALS_ACTUAL_THETA:         FALSE
FIXED_QUOTIENT_METRIC_CHANGED:                   FALSE
FIXED_QUOTIENT_PROJECTION_CONTRACTIVE:           TRUE
ORDINARY_LOG_REMAINDER_INTEGRAL:                 EXACT
H0_NORMALIZED_TAYLOR_REMAINDER_LIMIT:            NONZERO
ACTUAL_E0_CONSTANT_FUNCTIONAL:                   NONZERO_IN_SAMPLES
RIVOAL_FIXED_MULTIINDEX_DENOMINATOR_RANK:        ONE_IF_PERFECT
PERFECTNESS_SUPPLIES_D_EXTERIOR_DIRECTIONS:      FALSE
ACTUAL_BOUNDARY_RANK_REQUIRED:                   AT_LEAST_R_MINUS_A
ORDINARY_LOG_COMMON_CLEARING:                    LCM_1_TO_B_MINUS_1
EXACT_LOCAL_EXPONENT_RETAINED_ONLY_FOR_ORIGINAL_THETA: TRUE
STRICT_BUDGET_FROM_RIVOAL:                       NOT_AVAILABLE
BOUNDARY_ROY_ANALYTIC_ESTIMATE:                  OPEN
SCHANUEL_PROVED:                                 FALSE
```

## 1. The exact target is not a scalar Pade remainder

Write the selected normalized packet as

```text
Beta_I=L_I+R_I,
C_I=im L_I,
ker Z_I=C_I,
theta_I=Z_I R_I.                                    (1.1)
```

At a labelled prime `p`, the local unit lattice is

```text
L_(I,p)^1=Z_I M_(I,p)^(-1) Z_p^r,
M_(I,p)=diag(p^a_j),
a_j=T-h_j for a row labelled (p,h_j).                (1.2)
```

For `d=rank Z_I`, its exact length relative to `Z_I Z_p^r` is

```text
e_(I,p)=min_J v_p(Delta_J(Z_I))
       -min_J(v_p(Delta_J(Z_I))-a_(p,J)).             (1.3)
```

The desired theorem must bound the infinite exterior norm of the same
`wedge^d theta_I` that lies in the local lattices (1.2).  A small real
linear form built from `log(1-1/p)` is not a rational vector in this bundle,
so (1.3) is not its finite-place valuation.

This is a same-object failure, not merely a missing estimate.  Let

```text
E(t)=sum_(j=0)^(B-1) c_j t^j.
```

The ordinary logarithmic Pade polynomial is

```text
Q_E(z)=-int_0^1 (E(z)-E(t))/(z-t) dt
      =-sum_(j>=1)c_j sum_(ell=0)^(j-1) z^(j-1-ell)/(ell+1).  (1.4)
```

Thus the replacement row is

```text
p^h E_h(p) log(1-1/p)-p^h Q_(E_h)(p),               (1.5)
```

not `p^h E_h(p)`.  In exact selected samples, the coefficient of at least
one formal `log(1-1/p)` survives multiplication by the same `Z_I`.  Hence
even after passing to the essential boundary quotient, (1.5) is a
different section.

## 2. What Rivoal 2015 actually supplies

Rivoal's Theorem 5 constructs one polynomial of degree `m+2n` and three
simultaneous Cauchy remainders.  Their orders at infinity are `m+1`,
`n+1`, and `n+1`.  The paper explains this as multiple orthogonality for
the three weights

```text
1_[0,1],       exp(-t)1_[0,1],       exp(-t)1_[0,infinity).
```

Theorem 8 constructs a degree-`sn` polynomial satisfying `n` moment
conditions for each of `s` weights

```text
t^alpha_j (1-t)^(-alpha_j) log(t)^rho,
0<=rho<ell_j,       sum_j ell_j=s,                  (2.1)
```

and obtains type-II remainders `O(z^(-n-1))`.  These are genuine and useful
simultaneous Pade formulas.  They have two features that prevent a direct
use here:

1. The small quantities are the Cauchy transforms after subtraction of
   their polynomial parts, not values of the common denominator.
2. The common denominator is a specially constructed polynomial.  The
   actual polynomials `E_h(P_j)` are fixed linear images of the Roy-short
   source vectors and do not acquire (2.1) from the origin-vanishing
   conditions.

The relevant primary source is T. Rivoal, *Simultaneous Pade approximants
to the Euler, exponential and logarithmic functions*, JTNB 27 (2015),
565-589:

https://www.numdam.org/articles/10.5802/jtnb.914/

## 3. The ordinary logarithmic moment dichotomy

Formula (0.2) expands at infinity as

```text
calR_E(z)=-sum_(k>=0) z^(-k-1) int_0^1 t^k E(t) dt. (3.1)
```

For `deg E<B`, the first `n` moments are represented by the `n x B`
Hilbert block

```text
H_(k,j)=1/(k+j+1),       0<=k<n, 0<=j<B.             (3.2)
```

Two exact facts show why (3.1) does not control `E(p)`:

- If `n<B`, the kernel of (3.2) is nonzero and contains a polynomial that
  does not vanish at any prescribed `p>1`.  Moment cancellation can make
  the Cauchy remainder start later while `E(p)` remains nonzero and may be
  large.
- If `n>=B`, the square `B x B` Hilbert matrix is invertible.  Vanishing of
  the first `B` moments forces `E=0`; applying this to all boundary
  directions removes the boundary packet, leaving total clean rank at most
  `A`, below the required rank `r`.

Thus ordinary log moments have a sharp dichotomy: fewer than `B` do not
bound the evaluation functional in (1.1), while `B` independent conditions
kill that polynomial direction.  This is consistent with Pade theory: the
orthogonal polynomial itself is not small outside the support; its Cauchy
remainder is small.

## 4. The h=0 block has no automatic gain

The elementary Taylor remainder is exactly

```text
log(1+X)-sum_(k=1)^(T-1)(-1)^(k+1)X^k/k
 =(-1)^(T-1) int_0^X t^(T-1)/(1+t) dt.              (4.1)
```

After the normalization used in the derivative-conormal packet,

```text
lim_(X->0) X^(-T) times the left side
 =(-1)^(T-1)/T,                                      (4.2)
```

which is nonzero.  Therefore a Taylor integral representation alone gives
an `O(1)` normalized boundary, not an extra small factor.

There are two related `h=0` quantities and both must be kept distinct:

```text
E_0^bd=Q_0                    in Q_0=X^0 E_0^bd,
epsilon_0=Q_0-A_0             truncation defect.     (4.3)
```

On the actual saturated origin kernels, the coefficient map
`P -> E_0^bd(P)` has rank `B` in every checked packet, and both
`E_0^bd(0)` and `epsilon_0(0)` are nonzero for some source vector.  Hence
the `h=0` part cannot be made small by the factor `X^h`; any repair must add
new moment conditions and pay for their lost source dimension.

Representative exact ranks are:

| `(A,B,T)` | `r` | ranks of individual `E_h` coefficient maps | combined boundary rank |
|---|---:|---|---:|
| `(1,2,3)` | 3 | `2,2` | 2 |
| `(2,2,4)` | 5 | `2,2,2` | 4 |
| `(2,3,6)` | 6 | `3,3,3` | 6 |
| `(3,3,7)` | 9 | `3,3,3,3` | 9 |
| `(3,4,8)` | 12 | `4,4,4,4` | 12 |

These computations are regression evidence.  The uniform rank requirement
remains the proved inequality `d>=r-A` from the intrinsic quotient bundle.

## 5. Perfectness and Nikishin theory do not supply the missing exterior

For a type-II multi-index with total degree `N`, there are `N` homogeneous
moment conditions on `N+1` denominator coefficients.  Normality, and hence
perfectness for every multi-index, makes the condition matrix rank `N`.
The solution space is therefore exactly one-dimensional.

For the `alpha=0` specialization of Rivoal's Theorem 8, the exact confluent
moment matrix is

```text
M_((rho,k),j)=int_0^1 t^(k+j) log(1/t)^rho dt
             =rho!/(k+j+1)^(rho+1).                 (5.1)
```

The checker verifies rank `sn` for `s,n<=4`, hence a one-dimensional
denominator line.  Perfectness guarantees existence and uniqueness; it
does not turn that line into the required `d` independent actual sections.

The general theorem that Nikishin systems are perfect is real, but using it
here would still require a proof that Rivoal's concrete weights and the
actual `E_h` packet form the required Nikishin system and that its type-II
denominator map intertwines (1.1)-(1.3).  No such identification appears in
Rivoal's construction.  More importantly, even granting perfectness leaves
the one-line versus rank-`d` mismatch.

References for the distinction between multiple orthogonality, Nikishin
systems, and perfectness:

- U. Fidalgo Prieto and G. Lopez Lagomasino, *Nikishin systems are
  perfect*: https://arxiv.org/abs/1001.0554
- W. Van Assche, *Pade and Hermite-Pade approximation and orthogonality*:
  https://arxiv.org/abs/math/0609094

## 6. Common denominators and the strict budget

Equation (1.4) has an exact universal denominator statement.  For every
integer polynomial `E` of degree `<B`, the smallest common integer that
clears all coefficients of `Q_E` for all such `E` is

```text
D_(B-1)=lcm(1,2,...,B-1).                            (6.1)
```

Likewise the first `n` moments in (3.2) have universal clearing

```text
D_(B+n-1)=lcm(1,2,...,B+n-1).                        (6.2)
```

These are exact universal clearings for arbitrary integral coefficient
vectors.  A special `E_h` subspace can have cancellations and use a divisor
of them, but that smaller clearing must be computed after the existing
factorial/primitive packet clearing.  It is not supplied by (1.3).  For an
exterior packet, the actual residual clearing must be charged before a
strict inequality is asserted; one may not silently insert the universal
LCM or silently set it to one.

The same selected minors used by the intrinsic quotient audit give the
following exact ledger.  `s_E` clears all displayed `E_h` coefficient maps;
`D_res` is the remaining clearing of the polynomial parts (1.4) after
multiplication by `s_E`.

| `(A,B,T)` | `d` | nonzero exact `e_(I,p)` | `s_E` | `D_res` |
|---|---:|---|---:|---:|
| `(1,2,3)` | 2 | `e_7=e_11=3` | 2 | 1 |
| `(2,2,4)` | 4 | `e_5=3,e_7=e_11=7` | 6 | 1 |
| `(2,3,6)` | 5 | `e_11=e_13=e_17=11` | 60 | 1 |
| `(3,3,7)` | 7 | `e_11=6,e_13=13,e_17=e_19=18` | 360 | 2 |
| `(3,4,8)` | 10 | `e_11=7,e_13=15,e_17=e_19=e_23=21` | 2520 | 2 |

This table explicitly rules out a false denominator-only no-go: in these
samples `D_res` is small.  It also shows why it cannot be used as a positive
closure result.  The local lengths belong to the rational section (0.1),
whereas the analytic decay belongs to (1.5).

The required budget is

```text
log ||wedge^d theta_I(P_1,...,P_d)||_quot
 + packet clearing + Pade clearing + transition losses
 < sum_p e_(I,p) log p.                              (6.3)
```

Rivoal supplies no upper bound for the first term of (6.3), because its
remainder bound is for the different section (1.5).  Consequently there is
no strict budget to optimize.  This conclusion does not assert that
`D_(B+n-1)` alone always exceeds the finite gain; in the small exact samples
it need not.  The decisive failure is that the archimedean gain and the
finite exponent do not belong to the same object.

## 7. What a successful use of multiple orthogonality would still require

A nontrivial transfer would need a new theorem of the following form:

```text
BoundaryPadeIntertwiner(N,I):
  construct a rational based map K_(N,I) on the actual boundary packet;
  prove K_(N,I) theta_I is a rank-d family of Rivoal/Nikishin remainders;
  prove K_(N,I) preserves the local lattices (1.2), with exact changes to
      every e_(I,p) explicitly charged;
  compare its real norm to the fixed quotient metric in (0.1);
  retain d independent Roy-short source vectors;
  prove the strict budget (6.3).
```

No such intertwiner is supplied by the simultaneous Pade formulas.  An
alternative is to impose multiple-orthogonality conditions when the source
body is built, then reprove the Roy-short rank theorem and all local
indices for that new body.  That is a new Hermite-Pade construction, not a
direct estimate of the current `theta_I`.

## 8. Reproduction

Run:

```powershell
python computations/check_t4_rivoal_multiple_orthogonal_boundary_nogo.py
```

The checker verifies the Taylor integral endpoint, both exact universal
LCM clearings, the Hilbert moment dichotomy, the confluent Rivoal rank-one
denominator count, the actual `E_h` ranks and `h=0` constants, contraction
of the unchanged quotient metric, the exact tropical local lengths, and
survival of the logarithmic coefficient after the same quotient `Z_I`.
