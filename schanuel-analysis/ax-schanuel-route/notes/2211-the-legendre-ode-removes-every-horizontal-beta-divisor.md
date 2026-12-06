# Note 2211. The Legendre ODE removes every horizontal beta divisor

## 1. The universal period parameter

Put

\[
 C_n(S)=A_nS+B_n,
 \qquad
 C_S(X)=\sum_{n\ge0}C_n(S)X^n.
\]

The generating identities of Notes 2203 and 2206 give, over
(mathbf Q(S)[[X]]),

\[
 \boxed{R C_S'-(3-X)C_S=-2,\qquad R=1-6X+X^2.}     \tag{1.1}

The right side is independent of (S).  Thus every specialization
(S=s) satisfies the same inhomogeneous first-order equation.

## 2. No specialization can lose double-width rank

Suppose that for some (s) in an algebraic closure of (mathbf Q), the
unscaled (m\times2m) Hankel matrix

\[
 \mathcal H_m(s)=(C_{1+i+j}(s))_{
 0\le i<m,\ 0\le j<2m}                              \tag{2.1}

has row rank below (m).  Choose a nonzero row relation and write its
reversed polynomial as

\[
 \Lambda(X)=X^tD(X),\qquad D(0)\ne0,qquad r=m-t.
\]

Then (deg D\le r-1), and the (2m) column equations say that
(DC_s) has a coefficient gap from degree (r) through degree
(r+2m-1).  If (N) is its part below degree (r),

\[
 C_s-\frac ND=O(X^{r+2m}).                           \tag{2.2}

Applying (1.1) to (N/D) shows that

\[
 W=R(N'D-ND')-(3-X)ND+2D^2                         \tag{2.3}

vanishes to order at least (r+2m-1).  But

\[
 \deg W\le2r-1<r+2m-1,                              \tag{2.4}

so (W=0).  Hence (N/D) would be a rational solution of

\[
 RY'-(3-X)Y=-2.                                     \tag{2.5}

There is no rational solution in characteristic zero.  A pole away from
a root of (R) is impossible.  At a root of (R), a pole of order
(k\ge1) has leading coefficient proportional to (1-2k\ne0).  Thus a
rational solution has no finite poles and is a polynomial.  At infinity,
a polynomial of degree (n) contributes a nonzero leading term with
coefficient (n+1), again impossible.

Therefore

\[
 \boxed{\operatorname{rank}\mathcal H_m(s)=m
 \quad\text{for every }s\in\overline{\mathbf Q}.}   \tag{2.6}

Column lcm scalings are nonzero in characteristic zero and do not alter
this conclusion.

## 3. Polynomial gcd and complete RBS

If all maximal minors of (Z^{(m,2m)}(S)) had a nonconstant common
factor in (mathbf Q[S]), a root of that factor would contradict (2.6).
Consequently

\[
 \boxed{\gcd_{\mathbf Q[S]}\{\text{maximal minors}\}=1.} \tag{3.1}

Note 2210 proves that their common integer coefficient content has no odd
prime divisor, while Note 2204 gives (v_2\le m).  Hence the full
redundant beta saturation statement is

\[
 \boxed{
 \gcd_{\mathbf Z[S]}\{\text{height-one divisors of maximal minors}\}
 \mid2^m.}                                          \tag{3.2}

Equivalently, the determinant-line saturation cost of the width-(2m)
beta module is at most

\[
 m\log2=o(m^2).                                     \tag{3.3}

There are no horizontal period divisors and no odd vertical divisors.
Codimension-two Fitting support, if present, does not contribute to the
determinant line.  An effective global basis completion may still have a
transition-height cost; (3.3) controls the intrinsic divisor, not an
arbitrarily chosen Bezout certificate.

## 4. Consequence for the all-place ledger

The analytic Hankel determinant remains order (m).  The extra (m)
columns are redundancy used only to saturate its image lattice; they do
not double the Andreief/Vandermonde determinant size.  Thus Note 2168's
strict margin

\[
 \mu_0=2\log(1+\sqrt2)-\frac32=0.262747\ldots       \tag{4.1}

loses only (m\log2+o(m^2)=o(m^2)) to beta saturation.

The remaining global issue is now the effective operator height of
embedding these (2m) redundant columns, together with the confluent
theta block, into the weighted simplex.  This is distinct from the
finite-place divisor and must be bounded at every embedding.

## 5. Verification

Run

```text
python tools/check-note2211-horizontal-beta-divisors.py
```

The checker verifies the differential equation symbolically, confirms
the rational-solution obstruction algebraically, and independently
checks double-width rank and constant polynomial gcd in representative
orders.

