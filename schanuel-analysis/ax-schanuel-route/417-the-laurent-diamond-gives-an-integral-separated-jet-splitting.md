# The Laurent diamond gives an integral separated-jet splitting

## 1. Integral coordinates and commuting fields

Assume hypothetically that

\[
 q=\log2\log3=\frac ad,
 \qquad (a,d)=1,
\]

and put

\[
 C=2A-B,
 \qquad
 \mathscr H=dAC-a.
\]

At the target, (\mathscr H=0), so (AC=a/d\ne0).  In the polynomial ring
(\mathbb Z[\lambda,A,B]), consider

\[
 L=\lambda\partial_\lambda,
 \qquad
 \delta=A\partial_A+(4A-B)\partial_B,
 \qquad
 \eta=A\partial_A+B\partial_B.                          \tag{1.1}
\]

These three vector fields commute.  Moreover,

\[
 \delta A=A,\quad \delta C=-C,\quad \delta\mathscr H=0,
 \qquad
 \eta\mathscr H=2(\mathscr H+a).                        \tag{1.2}
\]

Thus (\delta) is tangent to the relation divisor and (\eta) is a normal
Euler field with nonzero normal derivative (2a).  Unlike an abstract local
coordinate frame, all three fields preserve the integral polynomial ring.

## 2. The quotient diamond

For (d_0\ge0), define

\[
 \mathcal D_{d_0}
 =\{(i,r)\in\mathbb Z^2:0\le i\le d_0, |r|\le d_0-i\}.
\]

Its cardinality is

\[
 |\mathcal D_{d_0}|
 =\sum_{i=0}^{d_0}(2(d_0-i)+1)=(d_0+1)^2.               \tag{2.1}
\]

For ((i,r)\in\mathcal D_{d_0}), take the integral polynomial

\[
 U_{i,r}=
 \begin{cases}
 \lambda^iA^r,&r\ge0,\\
 \lambda^iC^{-r},&r<0.
 \end{cases}                                            \tag{2.2}
\]

It has degree (i+|r|\le d_0).  Modulo (\mathscr H), the classes
(U_{i,r}) form a basis of the image of the degree-(d_0) polynomial
filtration.

### Proof

Over (\mathbb Q), the quotient is

\[
 \mathbb Q[\lambda,A,B]/(dAC-a)
 \simeq\mathbb Q[\lambda,A,A^{-1}],
 \qquad C=(a/d)A^{-1}.                                  \tag{2.3}
\]

Hence the displayed classes are nonzero scalar multiples of the distinct
Laurent monomials (\lambda^iA^r), so they are independent.  Their number is
the exact Hilbert quotient dimension ((d_0+1)^2), proving spanning.
\(\square\)

On the quotient divisor,

\[
 LU_{i,r}=iU_{i,r},\qquad \delta U_{i,r}=rU_{i,r}.       \tag{2.4}
\]

## 3. The weighted tangential interpolation set

Let

\[
 \mathcal P_{d_0}
 =\{(u,v)\in\mathbb Z_{\ge0}^2:0\le u\le d_0,
       0\le v\le2(d_0-u)\}.                             \tag{3.1}
\]

It also has ((d_0+1)^2) elements.  The evaluation matrix

\[
 \big(i^u r^v\big)_{(u,v)\in\mathcal P_{d_0},
                    (i,r)\in\mathcal D_{d_0}}            \tag{3.2}
\]

is nonsingular over (\mathbb Q).

### LEMMA 3.1

The matrix (3.2) is nonsingular.

### Proof

Let

\[
 Q(I,R)=\sum_{u=0}^{d_0}\sum_{v=0}^{2(d_0-u)}c_{u,v}I^uR^v
\]

vanish on (\mathcal D_{d_0}).  At (I=0), the polynomial (Q(0,R)) has
degree at most (2d_0) and vanishes at all (2d_0+1) integers
(-d_0,\ldots,d_0), so it is zero.  Thus (Q=I Q_1).  Replace (I) by
(I+1).  The polynomial (Q_1(I+1,R)) belongs to the analogous space with
(d_0) replaced by (d_0-1), and it vanishes on
(\mathcal D_{d_0-1}).  Induction proves (Q=0). \(\square\)

This is the exact separated-weight triangle

\[
 u+\frac v2\le d_0.                                     \tag{3.3}
\]

## 4. The full carrier jet matrix

For (0\le s\le\lfloor m/2\rfloor), put (d_s=m-2s).  Let (w_s(\lambda))
be the primitive balanced carrier, with (w_0=1), and define integral columns

\[
 F_{s,i,r}=\mathscr H^sU_{i,r}w_s(\lambda),
 \qquad (i,r)\in\mathcal D_{d_s}.                       \tag{4.1}
\]

Use the rows

\[
 \mathcal J_{s,u,v}
 =\left.(\eta^sL^u\delta^v)\right|_b,
 \qquad (u,v)\in\mathcal P_{d_s}.                       \tag{4.2}
\]

### THEOREM 4.1 (integral separated-jet rank)

The square matrix

\[
 \big(\mathcal J_{s,u,v}(F_{t,i,r})\big)
\]

is nonsingular.  Its size is

\[
 \sum_s(d_s+1)^2=\binom{m+3}{3}.                        \tag{4.3}
\]

### Proof

Since (L\mathscr H=\delta\mathscr H=0), and
(\eta\mathscr H=2(\mathscr H+a)), evaluation on (\mathscr H=0) gives

\[
 \left.\eta^s\mathscr H^t\right|_b=0\quad(s<t),
 \qquad
 \left.\eta^s\mathscr H^s\right|_b=s!(2a)^s.           \tag{4.4}
\]

Ordering the blocks by (s) makes the full matrix block triangular.  In its
(s)-th diagonal block, (2.4) reduces the entries, up to the nonzero common
factor in (4.4), to

\[
 r^vU_{i,r}(b)L^u(\lambda^iw_s)(b)/\lambda(b)^i.
\]

As a polynomial in (i),

\[
 \lambda(b)^{-i}L^u(\lambda^iw_s)(b)
 =w_s(\lambda(b))i^u+\text{terms of degree }<u.          \tag{4.5}
\]

The row set (3.1) is closed under replacing (u) by a smaller integer.
Therefore (4.5) is an invertible triangular row change from (3.2), because
Note 416 proves (w_s(-1/2)>0).  The factors (U_{i,r}(b)) are nonzero.
Lemma 3.1 now makes every diagonal block nonsingular. \(\square\)

## 5. Exact cancellation of the transcendental target coordinate

The product of the column-evaluation factors in one diagonal block is

\[
 \prod_{(i,r)\in\mathcal D_{d_s}}U_{i,r}(b).
\]

The diamond is symmetric under (r\mapsto-r).  If

\[
 I_s=\sum_{(i,r)\in\mathcal D_{d_s}}i,
 \qquad
 R_s=\sum_{(i,r)\in\mathcal D_{d_s}}\max(r,0),
\]

then

\[
 \prod U_{i,r}(b)
 =\lambda(b)^{I_s}A(b)^{R_s}C(b)^{R_s}
 =\left(-\frac12\right)^{I_s}\left(\frac ad\right)^{R_s}.
                                                                    \tag{5.1}
\]

Thus the transcendental values (A(b)) and (C(b)) cancel **exactly** in
the determinant.  The remaining diagonal factors are rational: (4.4), the
integer determinant (3.2), the rational values (w_s(-1/2)), and (5.1).

### COROLLARY 5.1

Under the hypothetical rational relation, this explicit full separated-jet
determinant belongs to (\mathbb Q^\times).  No trace over an unknown finite
exponential sheet is needed merely to place this determinant in a
product-formula field.

## 6. Remaining metric audit

Theorem 4.1 replaces the abstract simultaneous splitting in Note 414 by
integral columns and integral polynomial vector fields.  It closes the rank
and field-of-definition parts of Target 4.1.

It does not yet close the metrized determinant estimate.  The exact integer
in (3.2), the factorials in (4.4), and the rational powers in (5.1) must be
entered into the same normalized arithmetic/analytic ledger as the
separated-weight determinant of Note 401.  In particular, one must prove that
after the standard Hasse-jet factorial normalization these explicit factors
cost at most the available theta surplus

\[
 \frac16m^3\log m+O(m^3).
\]

This is now a concrete finite-product asymptotic, not an existence problem
for a transcendental local change of basis.
