# Note 1632. Subresultants, Bezoutians, and Fitting determinants do not lower the effective theta degree

## 1. The elimination problem

Retain Note 1620's notation

\[
 P(X,Y)\in K[X,Y],\qquad
 d=\deg_XP,quad e=\deg_YP,                              \tag{1.1}
\]

and let

\[
 A(X,Y)={\cal D}^rQ(X,Y),\qquad
 a=\deg_XA,quad b=\deg_YA,qquad
 {\cal D}=\partial_X+\alpha Y\partial_Y.                 \tag{1.2}
\]

At the selected point $(\lambda,\theta)$,

\[
 P(\lambda,\theta)=0,qquad A(\lambda,\theta)\ne0.       \tag{1.3}
\]

Since $P$ is primitive and irreducible over $K(Y)$, (1.3) implies

\[
                         \gcd_{K(Y)[X]}(P,A)=1.           \tag{1.4}
\]

The ordinary scalar eliminant is

\[
 R_A(Y)=\operatorname {Res}_X(P,A),qquad
 \deg_YR_A\le db+ae.                                    \tag{1.5}
\]

The question is whether a tangent ideal, a higher subresultant, a
Bezoutian, or a Fitting presentation can replace (1.5) by an eliminant of
one lower effective degree and thereby reduce the cubic degree cost in
Waldschmidt's measure.

## 2. General subresultant degree and height ledgers

For $0\le k<\min(d,a)$, the $k$-th subresultant
$\operatorname {Sres}_k(P,A)$ is a polynomial in $X$ of degree at most
$k$.  Each of its coefficients is a determinant of order
$d+a-2k$ and is bihomogeneous of degree

\[
                         a-k\quad\hbox{in the coefficients of }P,
 \qquad d-k\quad\hbox{in those of }A.                    \tag{2.1}
\]

Consequently every coefficient has $Y$-degree at most

\[
 \boxed{\deg_Y\operatorname {Sres}_k(P,A)
       \le(a-k)e+(d-k)b.}                                \tag{2.2}
\]

For coefficient $L^1$ height, a safe determinant bound is

\[
 \boxed{
 h_1(\operatorname {Sres}_k(P,A))
 \le(a-k)h_1(P)+(d-k)h_1(A)
       +\log((d+a-2k)!)+\log(k+1).}                      \tag{2.3}
\]

At $k=0$, (2.2)--(2.3) are precisely the resultant bounds

\[
 \deg_YR_A\le ae+db,qquad
 h_1(R_A)\le ah_1(P)+dh_1(A)+\log((d+a)!).              \tag{2.4}
\]

The apparent saving for $k>0$ is not available under (1.4).  The
subresultant theorem says that a gcd of degree $s$ is characterized by

\[
 \operatorname {Sres}_0=\cdots=\operatorname {Sres}_{s-1}=0,
 \qquad \operatorname {Sres}_s\ne0.                     \tag{2.5}
\]

Thus when the gcd is one, the first nonzero scalar subresultant is
$\operatorname {Sres}_0=R_A$.  A higher subresultant remains a polynomial
in $X$; evaluating it retains $\lambda$, and eliminating that $X$ again
recovers a resultant/norm cost.  Its smaller determinant has not produced
a scalar polynomial at $\theta$ carrying the selected factor
$A(\lambda,\theta)$.

There is no positive lower bound for resultant degree in terms of the four
bidegrees alone.  For example, $A=1+BP$ gives
$\operatorname {Res}_X(P,A)=1$ whenever the displayed bidegrees allow such
a presentation.  Conversely, dense generic coefficient families attain

\[
                         \deg_YR_A=db+ae.                 \tag{2.6}
\]

So (1.5) is the exact worst-case answer, not merely a loose Sylvester
estimate.

## 3. Sparse examples and the BKK interpretation

For binomials

\[
 P=X^d-Y^e,qquad A=X^a-cY^b,qquad
 g=\gcd(d,a),                                            \tag{3.1}
\]

one has, up to a nonzero scalar and sign,

\[
 \operatorname {Res}_X(P,A)
 =\left(c^{d/g}Y^{bd/g}-Y^{ea/g}\right)^g.             \tag{3.2}
\]

Hence

\[
 \deg_YR_A=\max(db,ea)                                  \tag{3.3}
\]

unless the two leading monomials cancel identically.  This is smaller than
$db+ae$, but only because the Newton polygons are segments rather than full
rectangles.

For rectangular supports

\[
 [0,d]\times[0,e],qquad[0,a]\times[0,b],               \tag{3.4}
\]

the normalized mixed-area cross term is

\[
                         db+ae.                           \tag{3.5}
\]

That is exactly the generic elimination degree.  Replacing dense
Sylvester bounds by sparse resultants can lower (1.5) only when the actual
Newton mixed volume is lower.  This is a genuine useful optimization for a
specific support, but it is precisely the BKK/toric complexity already
present in the equations; it is not an additional height compression
created by subresultants.

The same applies to height.  Sparse determinant formulas may replace the
factorial in (2.4) by a support-dependent combinatorial determinant bound,
but the coefficient contribution remains linear with multiplicities
$a$ and $d$.  They do not remove the $d,h_1(A)$ term containing the
auxiliary and derivative height.

## 4. The tangent ideal does not come for free

Write

\[
                         P(X,Y)=\sum_{i=0}^dp_i(Y)X^i.
\]

Then

\[
 {\cal D}P=sum_i\left(i p_i(Y)X^{i-1}
                  +\alpha Yp_i'(Y)X^i\right),           \tag{4.1}
\]

so

\[
 \deg_Y{\cal D}P\le e,qquad
 \deg_X{\cal D}P\le d.                                 \tag{4.2}
\]

The second bound improves to $d-1$ if the leading coefficient $p_d$ is
constant.  Therefore

\[
 \deg_Y\operatorname {Res}_X(P,{\cal D}P)
 \le2de,                                                 \tag{4.3}
\]

or at most $(2d-1)e$ in the monic-in-$X$ case.  A safe height bound follows
from

\[
 h_1({\cal D}P)le h_1(P)+h(\alpha)+log(2(d+e+1))       \tag{4.4}
\]

and the same Sylvester formula.

But the dependence hypothesis gives only $P(\lambda,\theta)=0$ at one
point.  It does **not** say

\[
                         ({\cal D}P)(\lambda,\theta)=0.   \tag{4.5}
\]

Indeed, if (4.5) held and $P\nmid{\cal D}P$, the nonzero polynomial
$\operatorname {Res}_X(P,{\cal D}P)$ would vanish at the transcendental
number $\theta$, an impossibility.  Thus there is an exact dichotomy:

1. $P\nmid{\cal D}P$, in which case the selected point is automatically
   transverse and the tangent ideal supplies no vanishing or small factor;
2. $P\mid{\cal D}P$, in which case $P$ is a Darboux/invariant polynomial
   for the exponential vector field, a separate structural exceptional
   case rather than a generic degree reduction.

For the sparse example $P=X^d-Y^e$,

\[
 {\cal D}P=dX^{d-1}-\alpha eY^e,qquad
 \deg_Y\operatorname {Res}_X(P,{\cal D}P)=de,           \tag{4.6}
\]

again reflecting its segment support.  The lower degree does not help
Note 1620 because its value is nonzero at $\theta$ and it contains no
anchored small auxiliary factor.

## 5. Bezoutians are the same determinant

After padding degrees in the standard way, the Bezoutian matrix is defined
by the coefficients of

\[
 {P(X,Y)A(T,Y)-P(T,Y)A(X,Y)\over X-T}.                   \tag{5.1}
\]

Its determinant equals the resultant up to a sign and, for unequal
degrees, an explicit power of a leading coefficient caused by padding.
Consequently it has the same scalar elimination ideal, the same generic
$Y$-degree $db+ae$, and the same determinant-height scale.  Low displacement
rank or fast algorithms for evaluating a Bezout matrix reduce computational
time; they do not reduce the arithmetic degree or height of its determinant.

## 6. The Fitting determinant is the norm already used

Assume first that $P$ is monic in $X$ and put

\[
                         M=K[Y][X]/(P).                    \tag{6.1}
\]

This is a free $K[Y]$-module of rank $d$.  Multiplication by $A$ gives an
endomorphism $\mu_A$ and

\[
 \det(\mu_A)=\operatorname {Res}_X(P,A)                  \tag{6.2}
\]

Moreover

\[
 \operatorname {Fitt}_0(\operatorname {coker}\mu_A)
 =\bigl(\det\mu_A\bigr)=\bigl(R_A(Y)\bigr).             \tag{6.3}
\]

Fitting ideals are invariant under a change of presentation.  Hence no
smaller presentation matrix, block decomposition, or companion-matrix
implementation changes the zeroth Fitting generator.  If $P$ is not monic,
one first localizes at its leading coefficient; clearing the resulting
denominators restores the factor $p_d(Y)^a$ in the resultant factorization
of Note 1620.  This is the same leading-coefficient loss, not a compression.

Higher Fitting ideals are generated by minors and encode rank-drop strata,
equivalently positive-degree gcd/subresultant conditions.  Under (1.4) the
generic map $\mu_A$ is invertible, so the scalar obstruction relevant to
the selected nonzero norm remains (6.2).

## 7. Consequence for the cubic transcendence-measure bill

The four proposed computational-algebra replacements have the following
status:

| construction | scalar eliminant at $\theta$ | effective degree | selected small factor |
|---|---:|---:|---:|
| resultant | $R_A$ | generically $db+ae$ | yes, through the norm product |
| $k>0$ subresultant | still depends on $X$ | bound (2.2) | no scalar factor until re-elimination |
| Bezoutian determinant | $\pm R_A$ | same | same |
| $\operatorname {Fitt}_0$ | $(R_A)$ | same | same |
| tangent eliminant | $\operatorname {Res}(P,{\cal D}P)$ | at most $2de$ | no, unless a new tangency hypothesis is proved |

Thus none lowers the degree inserted into Waldschmidt's cubic measure while
retaining the anchored smallness from $A(\lambda,\theta)$.  Sparse support
can lower the degree from $db+ae$ to the appropriate mixed volume, but that
is exactly a BKK complexity reduction and must be proved for the actual
support.  In the dense/general bidegree setting the bound is sharp.

A genuine improvement would require one of two new structural statements:
a proved positive-degree gcd/tangency along the selected packet that does
not make the auxiliary vanish identically, or a special support theorem
forcing mixed volume $o(db+ae)$ while preserving enough interpolation
freedom.  Standard subresultant, Bezoutian, and Fitting identities alone
provide neither.

The checker `tools/check-subresultant-bezoutian-fitting-ledger.py` verifies
generic sharpness, subresultant degree bounds, the sparse binomial formula,
tangent degrees, Bezout determinants, and multiplication/Fitting norms on
exact examples.
