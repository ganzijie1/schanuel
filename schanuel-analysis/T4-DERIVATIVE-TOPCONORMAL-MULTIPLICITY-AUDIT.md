# T4 derivative top-conormal multiplicity audit

Date: 2026-11-27

## 0. Verdict

There is a concrete theta-style enlargement of the stable top-conormal
family which preserves the large finite modulus.  It is obtained from
successive invariant derivatives of the **same** polynomial, not by
repeating the same scalar endpoint.

Put

```text
D=partial_Z+W partial_W,
Lambda_T=ker_Z((D^rP)(0,1))_(0<=r<T),
L_T=lcm(1,...,T-1),       M_T=L_T^A.
```

For `c!=1`, let `d=c-1` and let `a_(c,T)` be the primitive cleared
truncated-log conormal of order `T`.  For every `P in Lambda_T` and
`0<=h<T`, define

```text
gamma_(c,h)(P)=a_(c,T) dot R_c(D^hP).                 (0.1)
```

Then the following divisibility is unconditional:

```text
m_(c,h) | gamma_(c,h)(P),
m_(c,h)>=|d|^(T-h)/gcd(|d|^(T-h),M_T).                (0.2)
```

For `c=3` and `h<=A`, this gives

```text
log m_(3,h)
 >=(T-h-A floor(log_2(T-1)))log 2
 =T log 2-o(T)                                        (0.3)
```

at the active scales `A=N^(6/5+o(1))` and
`T=N^(27/20+o(1))`.  Thus derivative multiplicity through depth `A` does
not spend the large Smith order.  This is the first audited rank-enlargement
candidate in which every new scalar row retains a top-order finite factor.

For levels `c_n=3^n`, form the row stack

```text
Gamma_(K,H)=(gamma_(c_n,h))_(1<=n<=K,0<=h<H).         (0.4)
```

Exact computations over `Q` and independently modulo two large primes give
full row rank, up to the source-dimension cap, in every audited rectangle
through `(A,B,T,K,H)=(5,5,8,3,6)`.  In particular the square ambient
stacks with `K=B+1`, `H=A+1` have full rank for all `1<=A,B<=3` tested.

The rational-rank statement can in fact be proved uniformly after allowing
the return levels to be selected inside the Roy disk.  The determinant with
the actual truncated-log rows is a nonzero polynomial in its level
variables.  A finite-grid nonvanishing argument selects `K=B+1` distinct
levels

```text
c_n=p_n+1,       N^3<p_n<2N^3,
```

with `p_n` prime, for which the square stack is invertible.  The active
choice

```text
K=B+1,       H=A+1
```

has `KH=(A+1)(B+1)`, so restriction to `Lambda_T` is injective and every
nonzero actual Roy-short polynomial has a nonzero large-order conormal read.
Because `p_n>T`, the retained modulus is exactly `p_n^(T-h)`.  This repairs
the `17/10` survival gap at the scalar Smith level, not merely at the
complete-return level.

The theorem does not prove survival for the original fixed level `c=3`, and
it does not yet authorize multiplying the scalar divisors in one exterior
product formula.  Integral exterior content and once-paid row/metric height
remain open.  In particular the raw clearing factor has
`log M_T=Theta(A T)`.  A balanced lift can be forced nonzero by adding a
modulus to one coordinate, but that modification no longer comes from the
same Roy-analytic polynomial and therefore loses analytic ownership.  Thus
selected-level rank/survival is proved, but product-formula closure is not.

```text
DERIVATIVE_CONORMAL_DIVISIBILITY:                   PROVED
C3_DEPTH_A_ROWS_RETAIN_T_MINUS_O_T_ORDER:           PROVED
NEW_ROWS_ARE_LITERAL_SAME_OBJECT_DERIVATIVES:       TRUE
FINITE_RECTANGLE_CONFLUENT_RANK_TESTS:              PASS
UNIFORM_DERIVATIVE_CONORMAL_KRYLOV_RANK:            PROVED_FOR_SELECTED_LEVELS
DERIVATIVE_TOPCONORMAL_SHORTBODY_SURVIVAL:           PROVED
FIXED_C3_TOPCONORMAL_SHORTBODY_SURVIVAL:             OPEN
EXTERIOR_SMITH_CONTENT_ON_DERIVATIVE_STACK:         OPEN
LARGE_ORDER_CONORMAL_MULTIPLICITY:                  PROVED_FOR_SELECTED_LEVELS
STABLE_TOP_CONORMAL_SHORTBODY_SURVIVAL:             OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Proof of the retained modulus

Write `X=W-1` and

```text
P(Z,1+X)=sum_(i=0)^A Z^i p_i(X).
```

Let `ell_T(X)` be the logarithm truncated modulo `X^T`, and let

```text
u_i(X)=ell_T(X)^i mod X^T,
b_i=M_T u_i(d),       g=gcd(b_0,...,b_A),
a_(c,T)=(b_0/g,...,b_A/g).                            (1.1)
```

Since `P in Lambda_T`, the first `T-h` origin jets of `D^hP` vanish.  In
the truncated `X` coordinate this says

```text
sum_i u_i(X) q_(h,i)(X) ==0 mod X^(T-h),              (1.2)
```

where `q_(h,i)` are the `Z`-coefficient polynomials of `D^hP(Z,1+X)`.
The order-`T` and order-`T-h` truncated logarithms agree modulo
`X^(T-h)`, so the same `u_i` from (1.1) may be used in (1.2).  Clear
denominators by `M_T` and evaluate at `X=d`:

```text
d^(T-h) | sum_i b_i q_(h,i)(d)=g gamma_(c,h)(P).      (1.3)
```

The elementary implication

```text
n|gx  =>  n/gcd(n,g)|x
```

gives the first part of (0.2).  Since `g|b_0=M_T`, its denominator is at
most `gcd(|d|^(T-h),M_T)`, proving the displayed lower bound.

For `d=2`,

```text
v_2(M_T)=A floor(log_2(T-1)).                          (1.4)
```

Equation (0.3) follows.  At the active tuple both `h<=A=o(T)` and
`A log T=o(T)`, so the derivative depth and denominator loss are genuinely
subcritical relative to the retained order.

## 2. Why these rows are genuine multiplicity

The row `gamma_(c,h)` is not a copy of `gamma_(c,0)`.  On a monomial,

```text
D^h(Z^iW^j)
 =sum_(r=0)^min(h,i) binom(h,r)(i)_r j^(h-r) Z^(i-r)W^j.
                                                                  (2.1)
```

Thus varying `h` produces a confluent Krylov family for the block-Jordan
operator `D`: the `W`-mode `j` is an eigenvalue and `partial_Z` is its
nilpotent part.  Varying `c` simultaneously contributes the geometric
weights `c^j`.  This is exactly the algebraic pattern expected from a
multilevel theta lift: distinct associated-graded symbols, not repeated
copies of one functional.

For comparison, replacing `a_(c,T)` by the order-zero row `e_0` gives the
standard jet matrix

```text
P |-> ((D^hP)(0,c_n))_(n,h).
```

Its square `K=B+1`, `H=A+1` matrix is block triangular in the `Z` degree;
the diagonal blocks are ordinary Vandermonde evaluation matrices, hence it
is invertible.  The actual conormal stack is a rational truncated-log
deformation of this exact matrix.  Finite calculations show that the
deformation remains invertible, but a uniform determinant identity or
valuation argument is still required.

### 2.1 Exact theta derivative plus one boundary layer

The relation with `theta=(1+X)d/dX` is especially rigid.  For `i>=1` put

```text
delta_(i,T)=[X^(T-1)]((1+X)u_i'(X)-i u_(i-1)(X)).    (2.2)
```

Because `ell_T` is the inverse logarithmic coordinate modulo `X^T`, one has
the exact polynomial identity

```text
(1+X)u_i'(X)-i u_(i-1)(X)
 =delta_(i,T) X^(T-1).                                (2.3)
```

There are no lower-degree defect terms.  Using the signed Stirling numbers
of the first kind,

```text
[X^r]u_i(X)=i! s(r,i)/r!,
delta_(i,T)=-i! s(T,i)/(T-1)!.                       (2.3a)
```

In particular `delta_(i,T)!=0` for every `1<=i<T`, and its sign is
`(-1)^(T-i+1)`.  Thus every available `Z` layer really couples to the top
truncation boundary; the proposed rank growth is not being driven by a
formally zero correction.

If

```text
F_(i,j,h)(X)
 =sum_(r=0)^min(h,i) binom(h,r)(i)_r j^(h-r)
    u_(i-r)(X)(1+X)^j,                                (2.4)
```

then `F_(i,j,h)(c-1)` is exactly the unscaled matrix entry of
`gamma_(c,h)` on `Z^iW^j`, and

```text
theta F_(i,j,h)
 =F_(i,j,h+1)
  +(1+X)^j X^(T-1)
    sum_r binom(h,r)(i)_r j^(h-r)delta_(i-r,T).        (2.5)
```

Thus the candidate matrix is a usual confluent theta-evaluation matrix plus
a completely explicit correction supported on the single top truncation
layer.  A proof may work either by showing that this boundary update cannot
kill the confluent determinant, or by using it as a rank-one-at-each-step
recursion.  Treating the truncation as an uncontrolled error is unnecessary.

### 2.2 A provably nonzero determinant coefficient

Set `K=B+1`, `H=A+1` and temporarily regard the conormal coordinates

```text
y_(n,0),...,y_(n,A),       1<=n<=K
```

as independent variables.  Let `Delta(y;c)` be the determinant of the
square block-Krylov matrix

```text
( y_n R_(c_n) D^h )_(n,h),       0<=h<=A.             (2.6)
```

It is homogeneous of degree `A+1` in each row-block variable `y_n`.  The
coefficient of the monomial

```text
product_(n=1)^K y_(n,0)^(A+1)                         (2.7)
```

is obtained by replacing every conormal by `e_0`.  Ordering rows by `h`
and columns by the `Z` degree makes that matrix block triangular.  Its
diagonal blocks are `h!` times the ordinary evaluation Vandermonde.
Therefore the coefficient in (2.7) is exactly, up to sign,

```text
[product_(h=0)^A (h!)^K]
[product_(1<=r<s<=K)(c_s-c_r)]^(A+1),                (2.8)
```

which is nonzero for distinct levels.

Consequently the uniform determinant is not the zero polynomial in the
conormal data: bad rank is a proper algebraic hypersurface.  This is a
rigorous generic-rank theorem, but it does not yet prove that the special
tuple

```text
y_(n,i)=u_i(3^n-1)
```

avoids that hypersurface.  Equations (2.3)--(2.5) and the explicit
nonvanishing coefficient (2.8) reduce the uniform problem to this special
noncancellation statement.

### 2.3 The actual truncated-log determinant is a nonzero polynomial

The special noncancellation can be proved without estimating any
determinant.  Put `q=A+1`, `K=B+1`, and let

```text
M_(A,B)(c_0,...,c_B)
```

be the square matrix with row blocks `(c_n,h)`, column blocks `j`, and

```text
M_(n,j)(h,i)
 =c_n^j [ y(c_n)(jI+N)^h ]_i,
y(c)=(u_0(c-1),...,u_A(c-1)),                         (2.9)
```

where `N Z^i=i Z^(i-1)`.  This is the unscaled derivative-conormal matrix;
clearing and primitively dividing a conormal only rescales all `q` rows at
one level by a nonzero rational number.

Set the last variable formally to zero.  Its row block vanishes on every
`j>0` column block.  On `j=0` it is the observability matrix

```text
O(y(0))=(y(0)N^h)_(0<=h<=A).
```

Since `u_0=1`, this is triangular with

```text
det O(y(0))=product_(i=0)^A i! !=0.                  (2.10)
```

Expand along those rows and the `j=0` columns.  In the complementary minor
the modes are `j=1,...,B`.  At each remaining node apply the determinant-one
binomial row change which replaces powers of `jI+N` by powers of
`(j-1)I+N`.  Every row at node `c_n` then has a common factor `c_n`; after
factoring it from all `q` rows and relabelling `j-1`, the complementary
minor is exactly `M_(A,B-1)`.  Hence

```text
det M_(A,B)(c_0,...,c_(B-1),0)
 =+-[product_(i=0)^A i!]
    [product_(n=0)^(B-1)c_n^q]
    det M_(A,B-1)(c_0,...,c_(B-1)).                  (2.11)
```

The base `B=0` is (2.10).  Induction proves that the determinant after the
**actual substitution** `y_i(c)=u_i(c-1)` is a nonzero polynomial over
`Q`.  This closes the special-locus issue left open after (2.8).

## 3. Exact selected-level rank theorem

The rational statement is

```text
DerivativeConormalKrylovRank(A,B,T;C,H):
  rank_Q (a_(c,T) R_c D^h)_(c in C,0<=h<H)
  =min(|C|H,(A+1)(B+1))                               (3.1)
```

for a selected set of levels, with `H=A+1` and `|C|=B+1`.

A square version is

```text
Delta((u_i(3^n-1))_(n,i);(3^n)_n) !=0.               (3.1a)
```

Equation (2.11) proves the determinant polynomial is nonzero, but a
particular fixed tuple such as `(3,9,...,3^(B+1))` could still be a zero.
Selection inside the analytic window removes that issue.

Each entry in one node block has degree at most `T+B-1` in its level, so

```text
deg_(c_n) det M_(A,B) <=q(T+B-1)=:D_level.            (3.2)
```

At the active powers, (3.2) has size

```text
D_level=N^(51/20+o(1)).                               (3.3)
```

It is therefore enough to take the polynomial-size candidate set

```text
S_N={p+1: p prime, N^3<p<2N^3}.                       (3.4)
```

The prime number theorem gives `|S_N|=N^(3+o(1))>D_level+B`.

for large `N`.  Multiply the nonzero determinant by the Vandermonde in its
level variables.  Its degree in each variable is at most
`D_level+B`.  The elementary grid nonvanishing lemma says that a nonzero
polynomial of individual degrees below `|S_N|` cannot vanish on all of
`S_N^(B+1)`.  Therefore there are **distinct** levels in (3.4) for which
the square conormal stack is invertible.

All these levels are legitimate analytic returns, with much less height
than the earlier exponential candidate set:

```text
log c_n=O(log N)=o(R).                                (3.5)
```

Moreover `p_n>T` for large `N`, and every prime factor of `L_T` is at most
`T-1`.
Consequently (0.2) sharpens to

```text
p_n^(T-h) | gamma_(p_n+1,h)(P),       0<=h<=A.        (3.6)
```

The rows require `A<T`, and retained order relative to `T log p_n` follows
from `A=o(T)`.  The fixed-level lcm estimate additionally used the stronger
condition

```text
A+A log T=o(T).                                       (3.1b)
```

The active tuple satisfies all these conditions.  Notice that the selected
prime levels eliminate the lcm loss altogether.

For the selected levels the ambient rank is the full coefficient dimension.
Hence restriction to the origin kernel is injective.  More generally, if
the ambient rank is `R`, restriction loses at most
`T` rows:

```text
rank(Gamma_(K,H)|Lambda_T)>=R-T.                      (3.2)
```

Restriction further to the Roy-short span loses at most the known
`C_short=N^(17/10+o(1))`:

```text
dim Gamma_(K,H)(S_short)>=R-T-C_short.                (3.3)
```

For the square selected rectangle, every nonzero element of `Lambda_T`, and
therefore every nonzero actual Roy-short vector, has at least one nonzero
coordinate in the stack.  Together with (3.6), this proves

```text
DerivativeTopConormalShortBodySurvival(N):
  exists P_N in the actual Roy short body and selected (p_n,h)
  such that gamma_(p_n+1,h)(P_N)!=0 and
  p_n^(T-h)|gamma_(p_n+1,h)(P_N).                     (3.7)
```

The fixed-level statement at `c=3` is still not a consequence: invertibility
uses the freedom to select `B+1` levels.

## 4. Exterior ownership and height still matter

Equations (0.2)--(0.3) give a large divisor for every scalar output.  They
do not authorize multiplying all those divisors in the final product
formula.  Rows at one level arise from the same return lattice, and rows at
different levels share the same source.  Crediting an exterior product
requires a second statement:

```text
DerivativeConormalExteriorContent:
  identify a primitive nonzero minor of the same selected Roy columns;
  compute its finite valuation after saturation;
  show which level/derivative factors remain independent;
  charge derivative factorials, level transitions and Gram angles once;
  return the resulting integer to the same CommonRoy endpoint.
```

This is distinct from rational rank.  It is also narrower than the former
open-ended `AffineConormalRoySelection`: the affine unit slice is no longer
needed for survival, because homogeneous injectivity forces a nonzero scalar
output directly.  What remains is ownership of a simultaneous exterior gain
and the archimedean height of the selected rows.

There is a concrete reason not to promote (3.6) directly to a
product-formula gain.  Before primitive reduction the truncated logarithm
is cleared by

```text
M_T=L_T^A,       log M_T=Theta(A T).                  (4.1)
```

This is on the same active power scale as the coefficient height that the
finite divisor must defeat.  Choosing `p_n` coprime to `M_T` proves exact
divisibility and avoids a finite valuation loss, but it does not make the
raw conormal coefficients small.  A balanced representative can be made
nonzero by adding `p_n^(T-h)` in one coordinate, but the modified vector is
then no longer the image of the same Roy-analytic polynomial.  That destroys
the analytic ownership needed by the product formula.  Any closure must
instead exploit primitive/exterior cancellation on the same nonzero minor
and charge the clearing height only once; scalar survival alone does not do
so.

## 5. Reproduction

Run:

```powershell
python computations/check_t4_derivative_topconormal_multiplicity.py
```

The checker proves (0.2) on exact saturated origin lattices, checks the
`c=3` lower bound and active exponents, verifies that the derivative rows
are not repetitions, and performs exact/modular confluent-rank tests.
