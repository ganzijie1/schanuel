# Note 1660. The orbit Hermite matrix has full rank, but no free multicentre saving

## 1. Exact derivative rows

Keep the notation of Note 1658:

\[
 b=e^\lambda\in\overline{\mathbf Q}^{\times}\setminus\{1\},\qquad
 \theta=e^{\alpha\lambda},\qquad
 \alpha\in\overline{\mathbf Q}\setminus\mathbf Q.
\]

For

\[
 M_{aij}(z)=z^a e^{iz}e^{j\alpha z}=z^a e^{\beta_{ij}z},
 \qquad \beta_{ij}=i+j\alpha,
\]

Leibniz gives, for every integer centre \(n\) and derivative order \(t\),

\[
 M_{aij}^{(t)}(n\lambda)
 =b^{in}\theta^{jn}
 \sum_{s=0}^{\min(a,t)}
 \binom ts(a)_s(n\lambda)^{a-s}\beta_{ij}^{\,t-s},               \tag{1.1}
\]

where \((a)_s=a!/(a-s)!\). Equivalently, for Hasse-normalized
derivatives,

\[
 \frac{M_{aij}^{(t)}(n\lambda)}{t!}
 =b^{in}\theta^{jn}
 \sum_{s=0}^{\min(a,t)}
 \binom as(n\lambda)^{a-s}
 \frac{\beta_{ij}^{\,t-s}}{(t-s)!}.                              \tag{1.2}
\]

Thus the three-function packet is an exact exponential-polynomial Hermite
matrix. No unspecified analytic remainder occurs in its entries.

## 2. Two exact full-rank certificates

Let \(\mathcal S\) be a finite set of pairs \((i,j)\), put
\(R=|\mathcal S|\), and take \(0\leq a\leq A\). The number of columns is

\[
 L=R(A+1).                                                       \tag{2.1}
\]

The frequencies \(\beta_{ij}\) are pairwise distinct, since \(\alpha\)
is irrational. Therefore

\[
 z^a e^{\beta_{ij}z}\qquad
 ((i,j)\in\mathcal S,\ 0\leq a\leq A)
\]

are the standard fundamental family for

\[
 \prod_{(i,j)\in\mathcal S}(D-\beta_{ij})^{A+1}.
\]

Their Wronskian never vanishes. Consequently the one-centre jet matrix
with rows \(0\leq t<L\) has full column rank at every centre \(n\lambda\).
Up to nonzero factorial and exponential factors, its determinant is

\[
 \prod_{\substack{u,v\in\mathcal S\\u<v}}
 (\beta_v-\beta_u)^{(A+1)^2}.                                  \tag{2.2}
\]

There is also a centre-only certificate. Write

\[
 q_{ij}=e^{\beta_{ij}\lambda}=b^i\theta^j.
\]

If the \(q_{ij}\) are pairwise distinct, then the \(t=0\) submatrix at
the \(L\) centres \(n=0,\ldots,L-1\) is

\[
 \lambda^a n^a q_{ij}^{\,n}.                                   \tag{2.3}
\]

It is a confluent Vandermonde matrix and has full column rank. Its
determinant is, up to a nonzero monomial and factorial factor,

\[
 \lambda^{R A(A+1)/2}
 \prod_{u<v}(q_v-q_u)^{(A+1)^2}.                               \tag{2.4}
\]

For non-torsion \(b\), the \(q_{ij}\) are distinct: if the \(j\)'s
differ, equality makes a nonzero integral power of the transcendental
\(\theta\) algebraic; if the \(j\)'s agree, it gives a torsion relation
for \(b\). If \(b\) is torsion, (2.2) still gives full rank, but (2.4)
cannot be used before repeated \(q\)'s are merged.

For a general rectangle of centres and jet orders, its kernel is exactly
the space of exponential polynomials with the prescribed multiple zeros.
The two extreme minors prove saturation for “one centre, \(L\) jets” and
“\(L\) centres, value rows”. They do **not** imply that every mixed
Birkhoff pattern has rank \(\min(\#\mathrm{rows},L)\); special mixed
minors can vanish.

The sign is important: extra centres make the conditions independent until
the column space is exhausted. Full rank is not itself an arithmetic
surplus.

## 3. The anisotropic degree and height ledger

Use the box

\[
 0\leq a\leq A,\qquad 0\leq i\leq I,\qquad 0\leq j\leq J,
\]

with

\[
 M=(A+1)(I+1)(J+1)                                              \tag{3.1}
\]

columns, centres \(0\leq n\leq S\), and derivatives \(0\leq t<T\).
Formula (1.1) has the exact coarse profile

\[
 \deg_\lambda\leq A,\qquad \deg_\theta\leq SJ,\qquad
 |\beta_{ij}|\ll_\alpha I+J.                                   \tag{3.2}
\]

Its number-field coefficient height is bounded, up to constants depending
on the fixed data, by

\[
 O\!\left(
 T\bigl(h(\alpha)+\log(I+J+T+2)\bigr)
 +A\log(A+S+2)+IS\,h(b)
 \right).                                                       \tag{3.3}
\]

The power \(\theta^{jn}\) is a function-field degree, not a number-field
coefficient of height zero. This distinction is where a false multicentre
saving can enter.

Let \(P(\lambda,\theta)=0\) be the alleged irreducible relation, of
bidegree \((d_\lambda,d_\theta)\). After localizing at its leading
coefficient and reducing powers of \(\theta\), the companion-matrix
calculation represents an entry in
\(1,\theta,\ldots,\theta^{d_\theta-1}\), with rational functions in
\(\lambda\) having numerator and denominator degrees

\[
 O_P(A+SJ).                                                      \tag{3.4}
\]

Equivalently, a norm to \(K_0(\theta)\) produces an algebraic-power
polynomial for which the standard guaranteed degree budget is

\[
 E=O_P(A+SJ),                                                    \tag{3.5}
\]

and its coefficient-height budget gains the same linear \(A+SJ\) term
in addition to (3.3). A norm in the other direction exchanges the two
coordinates; it does not make both degrees disappear.

Crucially, (3.5) is an **upper bound used by the available general
measure**, not a lower bound for every auxiliary value. A special
combination may cancel its leading terms and have smaller actual norm
degree. This possible special kernel cancellation is not ruled out here.

There is nevertheless a useful whole-space check. If \(D_\infty\) contains
the poles of \(\lambda\) and \(\theta\) on the normalized relation curve,
then

\[
 \lambda^a\theta^j\in L\bigl((a+j)D_\infty\bigr).                \tag{3.6}
\]

The \(A+1\) functions \(1,\lambda,\ldots,\lambda^A\) are linearly
independent over \(K_0\), whereas
\(\dim L(D)\leq\deg D+1\). Thus the whole \(A+1\)-dimensional polynomial
resource cannot be represented in one uniformly bounded pole-degree
space. This does not exclude one specially cancelling determinant.

Summing the raw degree budgets over the centres also gives

\[
 \sum_{n\leq S}O_P(A+nJ)=O_P(SA+JS^2).                           \tag{3.7}
\]

Orbit propagation therefore replaces one relation-field value by moving
powers of its parameter. It does not put the values in a fixed number
field.

## 4. The thin \(j=0,1\) test and the Schwarz quotient

The exponential type of this box is

\[
 F\asymp_\alpha I+J.
\]

A local Schwarz extrapolation from a zero of order \(T\) becomes useful
through a term of the form

\[
 T\log\frac{T}{I+J};                                             \tag{4.1}
\]

if \(T/(I+J)\) stays bounded, there is no growing logarithmic gain.
Independent Hermite conditions cannot exceed the available columns, so
for \(S\) comparable packets the dimension ledger requires

\[
 ST\lesssim M.                                                   \tag{4.2}
\]

The tempting thin choice \(j=0,1\) means \(J=1\).

* If \(A=O(1)\), then \(M\asymp I\), and (4.2) gives
  \(T/(I+J)=O(1/S)\). The Schwarz logarithm cannot grow.
* If \(A\to\infty\), then \(T/I\) can grow, but the only currently
  guaranteed norm estimate is the budget \(E=O_P(A+S)\) from (3.5).
  Feeding that guarantee into the available cubic algebraic-power measure
  charges the cubic benchmark in \(A+S\), so the present estimates do not
  close.
* If \(S\to\infty\), (3.5) similarly guarantees only
  \(E=O_P(A+S)\), while (3.3) also contains \(IS\,h(b)\).

This blocks the **naive** low-\(J\) argument: one cannot declare the
\(\theta\)-degree small, use the \(A\)-direction for extra columns, and
then omit \(A\) from the norm ledger. It does not prove that every
anisotropic construction fails. A special kernel combination with actual
norm degree \(o(A+S)\), together with controlled height and a nonzero
minor, remains a precise unexcluded possibility.

## 5. Power scaling preserves contact

For \(n\geq1\), the local scaling must be normalized carefully:

\[
 H_n(x,y)=y^n-e^{\alpha nx}
 =e^{\alpha nx}\left((ye^{-\alpha x})^n-1\right).                \tag{5.1}
\]

The equality without the unit \(e^{\alpha nx}\) is false, although it has
the same zero divisor. Put \(u=ye^{-\alpha x}-1\). In characteristic
zero,

\[
 (1+u)^n-1=nu+\binom n2u^2+\cdots=u\,(n+O(u)).                  \tag{5.2}
\]

Both \(e^{\alpha nx}\) and \(n+O(u)\) are analytic units. Hence, for every
analytic arc not contained in the graph,

\[
 \operatorname{ord}H_n
 =\operatorname{ord}(ye^{-\alpha x}-1)
 =\operatorname{ord}(y-e^{\alpha x}).                            \tag{5.3}
\]

Passing to the \(n\)-th power multiplies the leading coefficient by \(n\);
it does not multiply the contact order by \(n\). This scaling cannot
supply the missing multiplicity amplification.

## 6. Exact remaining gap

The matrix entries and two full-rank minors are explicit. The unresolved
input is arithmetic. One needs either

1. a lower bound at the selected transcendental place that charges less
   than the standard \(E=O_P(A+SJ)\) budget by exploiting the orbit; or
2. a special cancelling kernel whose actual norm degree and height beat
   that budget, plus a proof that the relevant Hermite minor stays nonzero.

Without one of these, multiple centres merely trade derivative order for
moving function-field degree and height. The rank calculation does not
turn the conditional Schneider--Lang packet of Note 1658 into a proof.

\`tools/check-orbit-hermite-interpolation.py\` verifies (1.1)--(1.2), small
instances of the two full-rank determinants, the anisotropic degree ledger,
and the unit-contact calculation.
