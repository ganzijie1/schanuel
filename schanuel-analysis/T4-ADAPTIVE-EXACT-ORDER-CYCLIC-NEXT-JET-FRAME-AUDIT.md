# T4 adaptive exact-order cyclic next-jet frame audit

## 0. Verdict

The failure of the conservative fixed block

```text
b_(T_cons),...,b_(T_cons+r-1)
```

does not force the clean next-jet rank to remain open.  There is an exact
adaptive replacement.

Let `P` be one actual integral Waldschmidt--Roy-small polynomial with exact
origin order

```text
nu=ord_(z=0) P(z,e^z),
```

and suppose `nu>=2r-1`.  Put

```text
T_ad=nu-2r+1,
Q_h=D^hP,                  0<=h<2r,
D=partial_Z+W partial_W.                              (0.1)
```

Then the `2r` polynomials `Q_h` are independent and belong to
`Lambda_(T_ad)`.  Moreover

```text
K=span(Q_0,...,Q_(r-1))
 =span(Q_0,...,Q_(2r-1)) intersect Lambda_(T_ad+r),  (0.2)
```

while the next-jet block

```text
J_[T_ad,T_ad+r)
```

is an isomorphism on `span(Q_r,...,Q_(2r-1))`.  Its matrix is anti-triangular
with nonzero anti-diagonal.  Thus the adaptive orbit supplies exactly the
clean/deep splitting required by the filtered common-label lemma.

This is not merely existential over a huge-order polynomial.  If the raw
affine-box short family spans a space of dimension at least `n-C_short` in
the `n=(A+1)(B+1)` coefficient box, one may choose `P` among the **original
individually short generators** so that

```text
T_cons <=nu<=C_short.                                (0.3)
```

The lower bound follows from Cauchy integrality and the upper bound from the
full confluent origin-jet flag.  On the active schedule `nu>>r`, so (0.1) is
legal.

After reserving `O(r log(A+B))=o(N)` coefficient-height slack and a fixed
Cauchy-radius collar, every `Q_h` remains an actual integral Roy-small
polynomial in the same degree box.  Therefore the rational next-jet gate is
closed on the canonically enlarged short source

```text
S_orb=span_Q{P,DP,...,D^(2r-1)P}.                    (0.4)
```

At common clean depth `h=r`, ordinary rather than generalized Vandermonde
rows suffice.  Prime clusters above `T_ad+r` give labelled-prime local
units for the variable Vandermonde and all fixed transition factors.

There remains one serious integral-height qualification.  The raw conormal
normalization uses a common factorial such as `(T_ad-1)!`.  If this scalar
is charged independently in all `r` rows, its logarithmic cost is

```text
r T_ad log T_ad=N^(23/10+o(1))                       (0.5)
```

in the worst allowed case `T_ad<=C_short=N^(17/10+o(1))`.  This exceeds the
rank-`r` Roy gain `rU=N^(39/20+o(1))`.  After a same-line primitive/common-
factor cancellation, the residual transition and Vandermonde cost is only
`O(r^2 log(T_ad+p))=N^(6/5+o(1))`, which is subcritical.  Such a cancellation
must be proved on the actual clean/boundary determinant line; rational rank
alone does not prove it.

Accordingly:

```text
ADAPTIVE CYCLIC NEXT-JET RANK r:                    PROVED
DEEP/CLEAN 2r-DIMENSIONAL SPLITTING:                PROVED
SEED MAY BE AN ORIGINAL AFFINE-BOX GENERATOR:       PROVED
T_cons <= nu <= C_short:                            PROVED
DERIVATIVE ORBIT STAYS IN DEGREE BOX:               PROVED
ROY SMALLNESS WITH o(N), o(U) RESERVED MARGINS:     PROVED
ORDINARY PRIME-CLUSTER VANDERMONDE SUFFICES:        PROVED
GENERALIZED NONCONSECUTIVE PIVOTS REQUIRED:         FALSE
REPEATED RAW FACTORIAL CHARGE IS SUBCRITICAL:       FALSE
PRIMITIVE COMMON-FACTOR CANCELLATION:               OPEN
BOUNDARY RANK ON THE CYCLIC DEEP BLOCK:             OPEN
FULL SAME-LABEL PAIRED FRAME:                       OPEN
SCHANUEL ENDPOINT:                                  OPEN
```

## 1. Exact cyclic frame theorem

Write

```text
f(z)=P(z,e^z)=sum_(k>=nu)b_kz^k,       b_nu!=0.      (1.1)
```

Restriction of `D` to the exponential curve is ordinary differentiation:

```text
(D^hP)(z,e^z)=f^(h)(z).                              (1.2)
```

Hence

```text
ord_0(D^hP)(z,e^z)=nu-h,          0<=h<=nu.          (1.3)
```

Distinct exact orders imply that `Q_0,...,Q_(2r-1)` are linearly
independent.  Their smallest order is `nu-(2r-1)=T_ad`, so all belong to
`Lambda_(T_ad)`.  The first `r` have orders

```text
nu,nu-1,...,nu-r+1 >=T_ad+r,                         (1.4)
```

and the last `r` have orders `T_ad,...,T_ad+r-1`.
This proves the inclusion in (0.2).  Conversely, a nonzero combination
involving one of the last `r` vectors has exact order equal to the smallest
order occurring among its nonzero terms, which is below `T_ad+r`.  Thus it
cannot lie in `Lambda_(T_ad+r)`, proving equality in (0.2).

For derivative-normalized origin jets

```text
j_k(R)=(D^kR)(0,1),
```

one has the exact intertwining

```text
j_k(Q_h)=j_(k+h)(P).                                  (1.5)
```

Order the rows by `k=T_ad,...,T_ad+r-1` and the last
columns by `h=2r-1,...,r`.  Entries below the diagonal vanish and every
diagonal entry equals `j_nu(P)!=0`.  Therefore

```text
det J_[T_ad,T_ad+r)(Q_(2r-1),...,Q_r)=j_nu(P)^r.     (1.6)
```

For ordinary Taylor coefficients the diagonal entries are

```text
nu! b_nu/k!,        k=T_ad,...,T_ad+r-1,             (1.7)
```

so the rank conclusion is unchanged.  Formula (1.7) records, rather than
hides, the factorial content that must later be assigned an integral owner.

## 2. Selecting a bounded-order seed from the raw short family

Let `G_short` be the actual finite family of individually Roy-small
affine-box differences and

```text
S_raw=span_Q G_short,       dim S_raw=d>=n-C_short.  (2.1)
```

The first `n` origin derivative rows form a square confluent Vandermonde,
so

```text
dim Lambda_m=n-m,                  0<=m<=n.          (2.2)
```

Define

```text
nu=min_(0!=R in S_raw) ord_0 R(z,e^z).              (2.3)
```

Then `S_raw subset Lambda_nu`, and (2.2) gives

```text
d<=n-nu,       hence nu<=n-d<=C_short.              (2.4)
```

All generators vanish below `nu`.  Since the `nu`-th jet is nonzero on
`S_raw`, it is nonzero on at least one generator in `G_short`.  Choose that
generator as `P`.  It has exact order `nu` and retains the individual
coefficient and disk bounds; no large rational linear combination is used.

The Cauchy-integrality theorem gives `nu>=T_cons`.  In fact the conservative
collar contains `2r` further zeros for large `N`, so `nu>=2r-1` with a large
margin.  This proves (0.3) and the legality of (0.1).

This does not contradict the earlier status `ACTIVE_SHORT_EXACT_ORDER_SEED:
OPEN` in the fixed-cutoff cyclic-splitting audit.  That problem declares
`T` first and then asks for a short vector of the prescribed exact order
`T+r-1`.  Here an already existing short `P` is selected first, its exact
order `nu` is read, and only then is `T_ad=nu-2r+1` declared.  The adaptive
quantifier order is exactly what removes the seed-existence gate; every
downstream object must consequently accept the same adaptive anchor.

This use of ECT/perfectness is optimal from dimension information.  A
subspace `Lambda_C` has dimension `n-C` and first pivot exactly `C`, so the
upper bound in (2.4) cannot be reduced without metric or affine-fibre
structure beyond the current theorem.

## 3. Roy ownership of the derivative orbit

### 3.1 Degree and coefficient height

On a coefficient monomial,

```text
D(Z^iW^j)=iZ^(i-1)W^j+jZ^iW^j.                      (3.1)
```

Thus `D` preserves the box `deg_Z<=A`, `deg_W<=B` and has coefficient
`l1` operator norm at most `A+B`.  Consequently

```text
log ||D^hP||_1<=log ||P||_1+h log(A+B).              (3.2)
```

For `h<2r`, the added logarithmic height is

```text
O(r log(A+B))=N^(3/5+o(1))=o(N).                    (3.3)
```

Run the affine-box theorem with coefficient parameter

```text
Delta'=N-3r log(A+B).                                (3.4)
```

The active volume inequality has power margin

```text
Delta' A B=N^(14/5+o(1)) >> U^2=N^(27/10+o(1)),     (3.5)
```

so the same construction remains valid and (3.2) puts the whole orbit
inside the original `exp(N)` coefficient box.

### 3.2 Disk and grid smallness

Construct `P` on a disk with a fixed positive radius collar around the
disk consumed downstream.  Cauchy's estimate gives, for `h<2r`,

```text
sup |f^(h)| <= h! delta^(-h) sup |f|.                (3.6)

```

The loss `O(r log r)=N^(3/5+o(1))` is `o(U)`.  For the full declared grid
jet halo of depth `K=N^(32/25+o(1))`, the largest derivative used after the
orbit construction is `K+2r`, and

```text
log((K+2r)!)=N^(32/25+o(1))=o(U).                   (3.7)

```

Increasing the initial negative disk exponent by these lower-order terms
preserves every required Roy bound.  The inequalities in (3.5) retain a
strict power margin.  Hence the orbit vectors are genuine same-tuple
Roy-small integral polynomials, not merely formal coefficient vectors.

The original affine-fibre span need not be `D`-stable.  The correct source
is its canonical enlargement by the displayed integral orbit.  This is an
object change, but not a change of tuple or analytic estimates: every new
column is obtained functorially from the same selected `P` and satisfies the
same declared body after the reserved margins.

## 4. Clean rows and prime-local units

Use the literal clean/boundary split at the adaptive anchor `T_ad` and one
common depth `h=r`.  The clean polynomial in the node `x` is an invertible
triangular transform of the next `r` jets.  By (1.6), its coefficient
functionals have rank `r` on `S_orb/K`.  Evaluation at `r` distinct nodes
therefore has determinant

```text
fixed_nonzero_transition
 * det J_[T_ad,T_ad+r)(Q_(2r-1),...,Q_r)
 * product_(i<j)(p_j-p_i).                            (4.1)
```

Take the labels to be distinct primes in `[P_0,2P_0)` with

```text
P_0=N^(3+o(1))>T_ad+r.                               (4.2)
```

There are far more than `r=N^(3/5+o(1))` such primes.  For every labelled
prime `p_k`, each nonzero difference has absolute value `<P_0<=p_k`, so
`p_k` divides no Vandermonde difference.  The fixed transition uses only
factorials and rational factors supported at primes at most `T_ad+r`, hence
is also a `p_k`-adic unit after its common rational scalar is separated.
Thus the clean block has the same labelled-prime unit property as the old
consecutive fixed-`T` construction.

This is why generalized Vandermonde rows are unnecessary.  If one instead
uses arbitrary pivot orders `a_1<...<a_r`, the determinant contains a
Schur factor and, when `a_1>0`, a factor `product p_i^a_1`.  Such a determinant
can be nonzero over `Q` while nonunit at every labelled prime.  ECT alone
does not repair that local defect; the cyclic orbit does.

## 5. Strongest universal noncyclic pivot window

For comparison, let `S subset Lambda_T` have dimension `d>=n-C`.  Let

```text
a_1<...<a_d
```

be its pivot orders in the full origin-jet flag.  The standard flag
dimension argument gives

```text
a_i<=n-d+i-1<=C+i-1.                                (5.1)

```

This is sharp for coordinate Schubert cells in the confluent-jet
coordinates.  Thus the best rank-only statement locates `r` pivots by
order `C+r-1`, not in an `A`-sized window.  On the active schedule,

```text
C=N^(17/10+o(1)) >> A=N^(6/5+o(1)).                 (5.2)

```

The fixed-depth clean polynomial only has `h<=A` available clean
coefficients.  Hence ECT/Wronskian plus codimension cannot by itself feed
the literal clean packet.  Evaluating a hypothetical generalized polynomial
of degree `C` at rank `r` would also have raw logarithmic scale

```text
r C log P_0=N^(23/10+o(1)),                          (5.3)

```

above the rank-`r` analytic gain.  The cyclic construction avoids both the
window and generalized-evaluation losses by translating one exact-order
seed down to a consecutive length-`2r` flag.

## 6. Integral height ledger

The favorable costs are:

| item | logarithmic power |
|---|---:|
| coefficient derivative orbit | `3/5` |
| full grid Cauchy derivative loss | `32/25` |
| ordinary rank-`r` Vandermonde | `2r` exponent `6/5` |
| residual consecutive transition ratios | `6/5` |
| rank-`r` Roy gain `rU` | `39/20` |

All listed costs are strictly below the gain.  The exact row factor
`p^(T_ad-r)` in the derivative conormal is divisible before normalization;
working with the quotient row `Beta=L+R` removes it algebraically.  Its
finite-place ownership must remain attached to the same determinant line.

The unresolved charge is the common truncated-log clearing.  A raw integral
conormal may use `(T_ad-1)!`.  Charging its `r` copies separately gives

```text
log((T_ad-1)!^r)=Theta(r T_ad log T_ad).             (6.1)
```

At the worst bound `T_ad<=C`, (6.1) has power `23/10`, proving (0.5).
Even at `T_ad=N^(27/20+o(1))`, its power is `39/20`, exactly the analytic
gain, so no strict contradiction follows from a raw repeated clearing.

If the common factorial scalar is removed once in a primitive exterior
line, the remaining factorial ratios across the consecutive `r` levels
have logarithm

```text
O(r^2 log(T_ad+r))=N^(6/5+o(1)),                    (6.2)
```

which is harmless.  Formula (1.7) makes this proposed cancellation
auditable.  It cannot be assumed: a based Smith/content identity must show
that the same common factor is removed from both the finite and
Archimedean realizations without changing the boundary labels.

The adaptive cyclic theorem therefore closes the rational clean half of
the same-label gate.  It does not prove the boundary-tail rank on `K`, and
it does not close the integral product formula until (6.1) is replaced by
the primitive residual (6.2).

## 7. Reproducibility

Run

```powershell
python schanuel-analysis/computations/check_t4_adaptive_exact_order_cyclic_next_jet_frame.py
```

The checker uses exact rational arithmetic and small matrices.  It verifies
the anti-triangular `2r` cyclic frame, the exact deep-kernel intersection,
the construction inside a literal bivariate coefficient box, the sharp
Schubert pivot bound, ordinary prime-cluster local units, a generalized
Vandermonde local nonunit, and every active exponent comparison above.
