# Reciprocal Kummer orbits saturate Ax--Schanuel

## Status

- `CONSTRUCTION` turns a hypothetical algebraic value of
  \((\log 2)(\log 3)\) into a one-dimensional family containing densely
  many algebraic exponential values.
- `THEOREM` shows that the family attains the Ax--Schanuel dimension bound
  with equality and is therefore not atypical.
- `BARRIER` proves that exactly one logarithmic sheet from each growing
  Galois orbit remains on the fixed product hypersurface.
- `TARGET` identifies the stronger arithmetic input that would be needed
  to exploit such a reciprocal orbit.

## 1. The reciprocal family

Put

\[
u=\log 2>0,\qquad v=\log 3>0
\]

and assume for contradiction that

\[
\xi=uv\in\overline{\mathbb Q}.
\tag{1.1}
\]

For \(q\in\mathbb C^\times\), define

\[
x_1(q)=qu,\qquad x_2(q)=v/q.
\tag{1.2}
\]

Then

\[
x_1(q)x_2(q)=\xi,qquad
(e^{x_1(q)},e^{x_2(q)})=(2^q,3^{1/q}).
\tag{1.3}
\]

For every positive rational \(q\), both exponential coordinates are
algebraic.  Thus (1.1) appears to have converted one numerical relation
into infinitely many algebraic points on a positive-dimensional
exponential intersection.

## 2. Exact Ax--Schanuel dimension

In

\[
\mathbb A^2_{X_1,X_2}\times\mathbb G_m^2{}_{Y_1,Y_2}
\]

consider the irreducible algebraic hypersurface

\[
V_\xi=\{X_1X_2=\xi\}.
\tag{2.1}
\]

It has dimension three.  Its intersection with the exponential graph
contains the analytic curve

\[
U_\xi=
\{(z,\xi/z,e^z,e^{\xi/z}):z\in\mathbb C^\times\},
\tag{2.2}
\]

of dimension one.

**LEMMA.**  The torus projection of \(U_\xi\) is not contained in a coset
of a proper algebraic subtorus of \(\mathbb G_m^2\).

**Proof.**  Such containment would give integers \((m,n)\ne(0,0)\) and a
constant \(c\) with

\[
\exp(mz+n\xi/z)=c
\]

on an open set.  Differentiation gives

\[
m-n\xi/z^2=0
\]

identically, which forces \(m=n=0\).  \(\square\)

Exponential Ax--Schanuel therefore gives

\[
\dim V_\xi\ge \dim U_\xi+2=3.
\tag{2.3}
\]

Since \(\dim V_\xi=3\), equality holds.  In fact the Zariski closure of
\(U_\xi\) inside the exponential ambient space has dimension at least
three and is contained in the irreducible threefold \(V_\xi\), so it is
all of \(V_\xi\).

**THEOREM.**  The reciprocal family is a normal, expected-dimensional
Ax--Schanuel intersection.  The assumed algebraic product relation has
spent exactly one algebraic equation to create exactly one analytic
parameter; there is no positive-dimensional excess for Ax--Schanuel to
classify.

## 3. Degree and height ledger

Write a positive rational in lowest terms as

\[
q=a/b,qquad (a,b)=1.
\]

Set

\[
\alpha_q=2^{a/b},qquad \beta_q=3^{b/a}.
\]

Bezout gives

\[
\mathbb Q(\alpha_q)=\mathbb Q(2^{1/b}),qquad
\mathbb Q(\beta_q)=\mathbb Q(3^{1/a}).
\]

The polynomials \(T^b-2\) and \(T^a-3\) are Eisenstein, so the two degrees
are \(b\) and \(a\).  Their compositum contains subfields of coprime
degrees \(a\) and \(b\); its degree is divisible by both and at most their
product.  Hence

\[
[\mathbb Q(\alpha_q,\beta_q):\mathbb Q]=ab.
\tag{3.1}
\]

The logarithmic Weil heights are

\[
h(\alpha_q)=q\log2,qquad
h(\beta_q)=q^{-1}\log3.
\tag{3.2}
\]

Consequently, for \(q\in[1,2]\), the heights are uniformly bounded while
the degree \(ab\) is unbounded.  Taking reduced fractions with
\(1\le b\le N\) and \(b\le a\le2b\) gives \(\asymp N^2\) distinct
selected points, all of degree at most \(2N^2\).  Thus the count grows only
linearly in the allowed degree.

## 4. Only one conjugate sheet survives

The degree calculation produces \(ab\) independent conjugate pairs

\[
(\zeta_b^j\alpha_q,\zeta_a^k\beta_q),
\qquad 0\le j<b,\quad0\le k<a.
\tag{4.1}
\]

Every choice of logarithm above such a pair has the form

\[
\begin{aligned}
z_1&=qu+2\pi i(j/b+r),\\
z_2&=v/q+2\pi i(k/a+s),
\end{aligned}
\qquad r,s\in\mathbb Z.
\tag{4.2}
\]

Suppose \(z_1z_2=\xi\).  After subtracting \(uv=\xi\) and dividing by
\(2\pi i\), one obtains an algebraic linear relation among
\(u,v,2\pi i\):

\[
q(k/a+s)u+q^{-1}(j/b+r)v
+2\pi i(j/b+r)(k/a+s)=0.
\tag{4.3}
\]

The numbers \(u,v,2\pi i\) are linearly independent over \(\mathbb Q\):
real and imaginary parts reduce this to the multiplicative independence
of 2 and 3.  Baker's theorem upgrades this to linear independence over
\(\overline{\mathbb Q}\).  Therefore every coefficient in (4.3) vanishes.
Using \(q=a/b\) and the chosen residue ranges gives

\[
k+as=0,\qquad j+br=0,
\]

so

\[
j=k=r=s=0.
\tag{4.4}
\]

**THEOREM (single-sheet absolute orbit).**  Of the \(ab\) conjugates over
\(\mathbb Q\) of \((\alpha_q,\beta_q)\), exactly the selected positive-real
conjugate has a logarithmic lift on the fixed complex hypersurface
\(X_1X_2=\xi\).

For the product-formula ledger one must instead fix the coefficient field
\(K=\mathbb Q(\xi)\), say \([K:\mathbb Q]=d\).  The relative degree obeys

\[
[K(\alpha_q,\beta_q):K]
\ge \frac{ab}{d},
\tag{4.5}
\]

because adjoining a degree-\(d\) field can reduce the absolute degree by at
most \(d\).  Every \(K\)-embedding is among the absolute conjugate pairs
already tested, so again only the identity sheet can preserve the fixed
product.  Hence the matched relative-orbit proportion is at most

\[
\frac{d}{ab},
\tag{4.6}
\]

and tends to zero.  It equals \(1/(ab)\) when the radical field is linearly
disjoint from \(K\).

This is a sharper version of the conjugate-matching obstruction in notes
298 and 322: increasing the algebraic degree creates more conjugates, while
the number of sheets preserving the fixed product remains one.

## 5. Why Pila counting does not contradict the family

Pila--Wilkie and its algebraic-point variants give subpolynomial height
counts after the algebraic degree is fixed.  Here the absolute heights in
(3.2) stay bounded while the degree grows with the counting parameter.
The constants in fixed-degree counting are not uniform enough in that
degree to contradict an \(O(D)\) supply of points of degree at most \(D\).

This is not merely a weakness of the known estimates.  The elementary
definable curve

\[
q\longmapsto(q,2^q)
\]

already contains \((q,2^q)\) algebraic for every rational \(q\), with
bounded output height on a compact \(q\)-interval and unbounded algebraic
degree.  Any general o-minimal counting theorem must allow this behavior.
The second reciprocal coordinate and the hypothesis (1.1) do not change
the degree ledger.

Moreover, the logarithmic lift \((qu,v/q)\), where the equation
\(X_1X_2=\xi\) is visible, has transcendental coordinates.  Thus ordinary
algebraic-point counting on the lifted definable curve cannot see the
assumed algebraic constant as an algebraic point condition.

## 6. Consequence for the proof programme

The reciprocal construction achieves two things that the original
isolated point did not:

1. it creates a genuine positive-dimensional exponential intersection;
2. it supplies a dense rational parameter set whose exponential images
   are algebraic.

But it pays for both exactly:

1. the intersection saturates, rather than violates, Ax--Schanuel;
2. algebraic degree grows at the same rate as the point count;
3. over the fixed coefficient field, the proportion of Galois conjugates
   on the selected logarithmic sheet is at most \(d/(ab)\).

**BARRIER.**  Functional transcendence plus ordinary algebraic-point
counting cannot turn (1.1) into a contradiction.  Any successful argument
must use arithmetic information that distinguishes the fixed product
\(uv=\xi\) from the unconditional algebraicity of rational powers.

**TARGET (sheet-propagating specialization).**  Find an arithmetic
construction attached to the tensor Kummer relation that either

- propagates the equation \(X_1X_2=\xi\) to a positive proportion of the
  \(ab\) conjugate logarithmic sheets; or
- produces, after taking all conjugates, a branch-independent algebraic
  relation of codimension at least two on \(V_\xi\).

The first alternative would supply the Galois-orbit input needed by
unlikely-intersection counting.  The second would lower the algebraic
ambient dimension below the Ax--Schanuel threshold three.  Formula (4.3)
proves that neither happens for raw Kummer roots, so a new tensor-period,
norm-compatible, or arithmetic-holonomy construction is essential.

**Later sharpening.**  Note 325 proves that the complete independent
branch orbit is Zariski dense in the additive logarithm plane and that its
polynomial invariant ring remembers only the torus coordinates.  Hence the
second alternative is impossible for every raw branch-invariant
polynomial, not merely for the particular norm suggested here.

## Sources

- James Ax, *On Schanuel's conjectures*, Annals of Mathematics 93 (1971),
  252--268.
- Philipp Habegger and Jonathan Pila, *O-minimality and certain atypical
  intersections*, Annales scientifiques de l'ENS 49 (2016), 813--858.
- Baker's theorem on algebraic linear independence of logarithms of
  algebraic numbers.
