# Note 2182. Polynomial--exponential multiplicity needs confluent Cayley borders

## 1. A universal rank-one cancellation is impossible

For the theta chain of Note 2173 write

\[
 a_j=\Theta_jP(L),\qquad a_0=P(L)=0.                 \tag{1.1}
\]

The (K\times K) chain matrix has entries

\[
 M_{j,\ell}=a_{j-\ell},
 \qquad1\le j\le K, 0\le\ell<K,                    \tag{1.2}
\]

with (a_s=0) for (s<0).  Its first omitted row is

\[
 b_K=(a_{K+1},a_K,\ldots,a_2).                       \tag{1.3}
\]

Already for (P(z)=\sum_{j=1}^{K+1}a_jz^j), with no (y)-dependence,
the Hasse values in (1.1) are arbitrary.  Hence (b_K) fills the whole
(K)-dimensional row space.

It follows that no fixed column transformation and no single fixed
rank-one Cayley border (uv^t) can cancel the theta boundary for every
relation (P).  Aligning the boundary *row position* with (u=e_K) is
insufficient; its column covector (v) must also match (1.3).  For a
generic relation this imposes (K-1) independent osculation conditions.

## 2. Polynomial--exponential rows have low confluent rank

The actual conjugate-tuple rows have the form

\[
 f(t)=p(t)e^{\lambda t},\qquad\deg p\le r.            \tag{2.1}
\]

They satisfy

\[
 (D-\lambda)^{r+1}f=0.                               \tag{2.2}
\]

Leibniz gives, for every jet order (j),

\[
 f^{(j)}(0)=
 \sum_{h=0}^{\min(r,j)}{j\choose h}\lambda^{j-h}p^{(h)}(0). \tag{2.3}
\]

Therefore the whole jet sequence lies in the span of the (r+1)
confluent geometric sequences

\[
 v_h(j)={j\choose h}\lambda^{j-h},qquad0\le h\le r. \tag{2.4}
\]

For (lambda\ne0) these sequences are linearly independent on any
(r+1) consecutive orders: after removing powers of (lambda), their
evaluation matrix is triangular Pascal.  Thus the generic boundary rank
is **exactly** (r+1), not merely at most (r+1).

This is the correct multilevel meaning of “theta lifting through
multiplicity”: a degree-(r) generalized eigenvector requires (r+1)
confluent Cayley borders.

## 3. Determinant content with a rank-(d) period border

Let

\[
 M(S)=C+S U V^t,qquad U,V\in M_{m,d}(\mathbf Z).      \tag{3.1}
\]

Every term in the determinant of

\[
 QC+pUV^t                                             \tag{3.2}
\]

uses at most (d) columns from the period update.  Hence

\[
 \boxed{Q^{m-d}\mid\det(QC+pUV^t).}                  \tag{3.3}
\]

Equivalently, the whole (m\)-row **Cayley period block** pays at most (d)
residual copies of its own rational/clearing denominator.  This denominator
must not be confused with the independent tangent-slope denominator
(Q_\tau), as corrected in Note 2185.  For a polynomial--exponential
thickness (r), the sharp generic Cayley value is

\[
 d=r+1.                                               \tag{3.4}
\]

Note 2178 is the special case (r=0,d=1).

## 4. Consequence for the conjugate-tuple construction

The primary-source audit in Notes 2147--2148 found polynomial thickness
(r) in the labelled rows.  The present calculation explains both sides
of that obstruction.

* Treating a complete degree-(r) generalized eigenspace as one rank-one
  border is impossible by Section 1.
* Paying (r+1) confluent borders is exact and sufficient at the linear
  algebra level.
* If (r\asymp K), the border cost has the same scale as the whole theta
  packet and no gain remains.
* If an anisotropic Ferrers slice has (r=o(K)), the Cayley border rank is
  sublinear in the theta packet size.  This is structurally favorable, but
  it does not by itself create a theta--Smith surplus because the two
  denominator parameters are distinct (Note 2185).

Thus the thin-Ferrers condition suggested in Note 2147 is not optional;
it is exactly the condition under which confluent Cayley cancellation is
sublinear in the theta height.

## 5. Revised RBC target

Replace the false universal rank-one RBC of Note 2181 by:

> **CRBC (confluent rank-(r+1) boundary cancellation).**  On a Ferrers
> slice of polynomial thickness (r=o(K)), build (r+1) Cayley borders
> whose column covectors are the confluent geometric vectors (2.4), and
> whose row images all land in the final theta boundary row.  After their
> cancellation, the combined matrix satisfies the horizontal-kernel
> identity of Note 2180; its primitive Cayley determinant pays only
> (D_N^{r+1}), by (3.3), where (D_N) is its own clearing denominator.

CRBC has two remaining checks:

1. the actual labelled centre rates must yield the same (lambda) and its
   confluent derivatives before column clearing;
2. the beta/Cauchy determinantal divisor must clear the (r+1) borders
   collectively with transition height (o(K\log Q)).

Both are explicit matrix statements.  Neither requires a universal
rank-one match for arbitrary relations.

Run

    python tools/check-note2182-confluent-cayley-borders.py
