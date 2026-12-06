# Note 1713. The CRT Hermite--Popov basis has linear height, but square transfer is open

## 1. Exact monogenic description of the jet scheme

Let

\[
 D=X\partial_X+\alpha Y\partial_Y,
 \qquad p_n=(b^n,\Theta^n),\qquad 0\le n<S,
\tag{1.1}
\]

and let (J_{S,T}\subset K(\Theta)[X,Y]) be the ideal of polynomials
satisfying

\[
 (D^tF)(p_n)=0\qquad(0\le n<S,\ 0\le t<T).
\tag{1.2}
\]

Put

\[
 P(X)=\prod_{n=0}^{S-1}(X-b^n)^T,
 \qquad Z_n=X/b^n-1.
\tag{1.3}
\]

There is a unique polynomial (H(X;\Theta)), of (X)-degree (<ST),
such that

\[
 H\equiv \Theta^n\sum_{k<T}\binom\alpha k Z_n^k
       \pmod{(X-b^n)^T}.
\tag{1.4}
\]

Then

\[
 \boxed{J_{S,T}=(P(X),Y-H(X;\Theta)).}
\tag{1.5}
\]

Indeed, on the (D)-orbit through (p_n), (X=b^ne^z) and
(Y=\Theta^ne^{\alpha z}=\Theta^n(1+Z_n)^\alpha).  Thus the local
jet algebra is (K(\Theta)[Z_n]/(Z_n^T)).  The factors in (1.3) are
pairwise comaximal, so Chinese remaindering gives (1.5).  This is a
theorem, not an extrapolation from the computations below.

## 2. Direct CRT powers remove the apparent repeated-height charge

Let (e_n(X)) be the CRT idempotent which is (1) modulo
((X-b^n)^T) and (0) at all other nodes.  Reduction of a monomial is
given directly by

\[
 \boxed{
 R_{a,j}(X;\Theta)
 =X^aH^j\bmod P
 =\sum_{n=0}^{S-1}\Theta^{nj}e_n(X)b^{na}
   \sum_{k<T}\binom{a+\alpha j}{k}Z_n^k\bmod P.}
\tag{2.1}
\]

In particular, one must not form (H^j) by (j) uncontrolled
coefficient convolutions.  Formula (2.1) charges each column once.  It
also gives the exact Pascal recurrence

\[
 R_{a,j+1}=R_{a,j}R_{0,1}\pmod P,
\tag{2.2}
\]

whose local coefficient identity is Vandermonde's convolution

\[
 \binom{a+\alpha(j+1)}k
 =\sum_{q=0}^k\binom{a+\alpha j}q\binom\alpha{k-q}.
\tag{2.3}
\]

For fixed (S), (a,j=O(T)), and fixed algebraic (alpha,b), the
standard CRT inverse estimates give

\[
 h(R_{a,j})
 =O_S\!\left(T\bigl(h(\alpha)+h(b)+\log(T+2)\bigr)\right),
 \qquad \deg_\Theta R_{a,j}\le(S-1)j.
\tag{2.4}
\]

The point is the linear (T\log T) coefficient ledger, rather than a
(jT\log T) charge from iterated multiplication.

## 3. An exact saturated Popov border basis

Take the order ideal

\[
 {cal O}=\{1,X,\ldots,X^{ST-1}\}
\tag{3.1}
\]

and its thin border packet

\[
 {cal O}\cup\{X^{ST}\}\cup\{X^aY:0\le a<ST\}.
\tag{3.2}
\]

The graph relations

\[
 P(X),\qquad X^aY-R_{a,1}(X;\Theta),\quad0\le a<ST,
\tag{3.3}
\]

have identity free block, and hence form a saturated kernel basis.
There is also an explicit column-reduced version.  Put

\[
 E_{n,k}=e_n(X)(X-b^n)^k\bmod P,qquad 0\le k<T,
\tag{3.4}
\]

and let (B_n=\sum_{q<T}\binom\alpha qZ_n^q).  A constant change among
the (Y)-border columns turns (3.3) into

\[
 P(X),\qquad
 E_{n,k}Y-\Theta^n(E_{n,k}B_n\bmod P).
\tag{3.5}
\]

The leading coefficient vectors lie in the mutually orthogonal CRT
blocks, and multiplication by (B_n) is a unit in the (n)-th local
algebra.  Therefore (3.5) is column reduced and its exact Forney
spectrum is

\[
 \boxed{(0)\ \sqcup\ \bigsqcup_{n=0}^{S-1}\{n\}^{T}.}
\tag{3.6}
\]

All its coefficients have height (O_S(T\log(T+2))) for fixed input
data.  Thus a genuine (O(T\log T)), saturated border basis exists for
this monogenic thin chart.

For the appended edge row ((n,t)=(0,T)), the single relation (P)
has residual

\[
 d_P=T!\prod_{m=1}^{S-1}(1-b^m)^T\ne0.
\tag{3.7}
\]

Hence it alone is a Bézout certificate, with

\[
 h(d_P)=O_S(T\log(T+2)+Th(b)).
\tag{3.8}
\]

More generally the first omitted jet of a monomial border relation is

\[
 \prod_{q=0}^{T-1}(a+\alpha j-q)
 =T!\binom{a+\alpha j}{T},
\tag{3.9}
\]

again of (O(T\log T)) height in the balanced range.

## 4. Exact data

The checker uses the exact specialization
((\alpha,b)=(2/7,3)).  The first table concerns the proved CRT basis;
`bits` is the maximum numerator/denominator bit length.

| (S) | (T) | Popov spectrum | basis bits | edge-Bézout bits |
|---:|---:|:---|---:|---:|
|2|2|(0^3,1^2)|7|4|
|2|4|(0^5,1^4)|24|9|
|2|6|(0^7,1^6)|41|16|
|2|8|(0^9,1^8)|62|24|
|3|2|(0^3,1^2,2^2)|20|10|
|3|4|(0^5,1^4,2^4)|48|21|
|3|6|(0^7,1^6,2^6)|77|34|
|3|8|(0^9,1^8,2^8)|108|48|

For comparison, the next table is the original square packet.  The
Forney indices are invariant.  `basis bits` records one exact primitive
minimal basis obtained by rational row reduction; it is not claimed to
minimize coefficient height.  `Bezout bits` is the best two-residual
certificate found in that basis.

| ((r,S,T)) | Forney indices | basis bits | residual bits | Bézout bits/degree |
|:---:|:---|---:|---:|:---:|
|((3,2,1))|(0,0,0,0,0,1,1)|4|6|2 / 0|
|((3,2,2))|(0,1,1,1,1)|9|13|6 / 0|
|((3,2,3))|(1,2,3)|22|25|12 / 1|
|((4,2,3))|(0,1^9)|18|25|9 / 0|
|((4,2,4))|(1^4,2^4)|33|39|22 / 0|
|((3,3,2))|(3,3,4)|19|21|18 / 2|
|((4,3,2))|(1,1,2^8)|21|23|13 / 0|
|((4,3,3))|(3^5,4,4)|52|55|87 / 2|

The rank-one case ((3,2,4)) has index (3), but its lone edge
residual has degree (3), so there is no unit Bézout certificate.  This
is outside the active-set inequality and is a useful boundary check.

These square computations are exact finite data.  They do not prove an
asymptotic lower or upper height theorem.

## 5. Relation to the full-box Smith theorem

Note 1716 proves unconditionally for (S=2), in its slack range, that
the full-box (Theta)-Smith exponents are

\[
 0^T,\quad
 \left\lfloor{\ell-1\over r}\right\rfloor,quad1\le\ell\le T,
\tag{5.1}
\]

so the largest exponent is (O(T/r)).  This is fully compatible with
the CRT picture: there is no large hidden (Theta)-adic width.

But two logically different quantities must not be conflated:

1. Smith exponents measure powers of (Theta) needed for local
   saturation.
2. A Smith/Popov transformation also has unit factors in (K[\Theta]),
   and their arithmetic coefficient heights are not bounded by the
   exponents.

The CRT formulas give an (O(T\log T)) unit-height construction for the
thin monogenic border (3.2).  Note 1716 gives the small exponent width
for the (S=2) full square box.  What is still missing is a controlled
unimodular transition between the full square box and a CRT-normalized
short kernel basis.  Small Smith exponents alone do not provide it.

## 6. Answer on the balanced-border question

There is now a proved positive answer for a **thin CRT border**: it is
saturated, has exact spectrum (3.6), coefficient height (O(T\log T)),
and a one-column residual certificate of the same height.

This one-column certificate is the pure-\(X\) polynomial \(P(X)\), of
\(X\)-degree \(ST\).  It is therefore a normalization/control example, not
a replacement for the balanced mixed-frequency auxiliary function: it does
not fit the economic \(r\times r\) support with \(r\asymp\sqrt T\), and by
itself carries no \(Y\)-dependence encoding the second logarithmic
direction.

There is not yet a proved (O(T\log T)) saturated Popov basis for the
original balanced (r\times r) frequency box.  The direct formula
(2.1) removes the most obvious repeated-power loss and Note 1716 removes
the large-(Theta)-exponent fear for (S=2); the remaining problem is
the arithmetic height of the global unit transformation.  The finite
square data neither prove nor refute such a bound.

## Reproducibility

Run

```text
python tools/check-crt-hermite-popov-border.py
```

It verifies the CRT idempotents, direct-power and Pascal identities,
all jet equations of the saturated thin border, exact spectra and
heights through (T=8), and the listed exact square minimal bases and
residual certificates.
