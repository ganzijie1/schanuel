# Note 1639. Full-dimensional relation polygons bound sparse columns quadratically, but segment relations remain open

## 1. The sparse escape question

Let

\[
 P,A\in K[X^{\pm1},Y^{\pm1}],
 \qquad \Delta_P,\Delta_A\subset\mathbf R^2
\]

be their Newton polygons.  The relation polynomial \(P\) is fixed, while
the auxiliary support \(\Delta_A\) may grow and become very anisotropic.
Write

\[
 M=\operatorname{MV}(\Delta_P,\Delta_A)
   :=\operatorname{area}(\Delta_P+\Delta_A)
     -\operatorname{area}(\Delta_P)
     -\operatorname{area}(\Delta_A),                    \tag{1.1}
\]

where area is ordinary Euclidean area.  With this convention \(M\) is the
two-dimensional BKK mixed volume and is an integer for lattice polygons.

If \(\Delta_P\) has positive area, then every auxiliary polygon satisfies

\[
 \boxed{
 \#(\Delta_A\cap\mathbf Z^2)
 \le C_{\Delta_P}(M+1)^2.}                              \tag{1.2}
\]

For every non-monomial auxiliary support, \(M\ge1\), so this is
\(O_P(M^2)\).  Consequently sparse anisotropy cannot retain more than a
quadratic number of coefficients relative to the BKK intersection
complexity of a fixed genuinely two-dimensional relation polygon.

There is one real exception.  If \(\Delta_P\) is a segment, mixed area sees
only the transverse width of \(\Delta_A\); the auxiliary support may grow
arbitrarily far parallel to \(\Delta_P\) at fixed \(M\).  Over
\(\overline{\mathbf Q}\), an irreducible segment relation is binomial.
Coordinate binomials are classically impossible here, but a mixed binomial
\(\lambda^m\theta^n=c\), \(mn\ne0\), is not presently excluded by
Lindemann--Weierstrass, Gel'fond--Schneider, or Baker's theorem.  It is a
special open subcase of the same relative algebraic-independence boundary.

## 2. Minkowski controls the area

Assume first that \(q:=\operatorname{area}(\Delta_P)>0\) and that
\(\Delta_A\) is two-dimensional.  If \(V(K,L)\) denotes the classical
mixed area, then

\[
 \operatorname{area}(K+tL)
 =\operatorname{area}(K)+2tV(K,L)+t^2\operatorname{area}(L),
\]

so the BKK convention (1.1) is

\[
 M=2V(\Delta_P,\Delta_A).                                \tag{2.1}
\]

Minkowski's first inequality in dimension two gives

\[
 V(\Delta_P,\Delta_A)^2
 \ge q\operatorname{area}(\Delta_A).
\]

Therefore

\[
 \operatorname{area}(\Delta_A)
 \le {M^2\over4q}.                                      \tag{2.2}
\]

Equality is possible for homothetic polygons, so the quadratic exponent in
(2.2) cannot be improved for arbitrary auxiliary supports.

## 3. Boundary lattice points cost no extra exponent

Let \(I_A\) and \(B_A\) be the numbers of interior and boundary lattice
points of the two-dimensional lattice polygon \(\Delta_A\).  Pick's theorem
says

\[
 \operatorname{area}(\Delta_A)=I_A+{B_A\over2}-1.       \tag{3.1}
\]

Since \(I_A\ge0\),

\[
 B_A\le2\operatorname{area}(\Delta_A)+2.                \tag{3.2}
\]

It follows that

\[
\begin{aligned}
 \#(\Delta_A\cap\mathbf Z^2)
 &=I_A+B_A\\
 &=\operatorname{area}(\Delta_A)+{B_A\over2}+1\\
 &\le2\operatorname{area}(\Delta_A)+2\\
 &\le {M^2\over2q}+2.                                  \tag{3.3}
\end{aligned}
\]

Because \(M\) is a positive integer for two positive-dimensional lattice
polygons with \(\Delta_P\) two-dimensional, (3.3) proves (1.2), for example
with

\[
 C_{\Delta_P}=2+{1\over2q}.                              \tag{3.4}
\]

This boundary estimate is important: a long thin lattice polygon can have
many boundary points relative to its area, but Pick's theorem shows that it
still cannot add a new exponent.

## 4. Degenerate auxiliary supports when \(\Delta_P\) is two-dimensional

If \(\Delta_A\) is a lattice segment of lattice length \(\ell\) in a
primitive direction \(v\), then

\[
 M=\ell\,w_{v^\perp}(\Delta_P),                          \tag{4.1}
\]

where \(w_{v^\perp}\) is the integral lattice width of \(\Delta_P\) in
the primitive normal direction.  Full dimensionality of \(\Delta_P\)
implies

\[
 w_{v^\perp}(\Delta_P)\ge1.
\]

Hence

\[
 \#(\Delta_A\cap\mathbf Z^2)=\ell+1\le M+1.            \tag{4.2}
\]

A point support contains one lattice point and has \(M=0\).  Thus the
uniform statement for all auxiliary supports is naturally
\(O_P((M+1)^2)\), and it becomes \(O_P(M^2)\) as soon as the auxiliary is
non-monomial.

The same proof applies when the actual support of \(A\) is a proper subset
of its convex hull, since its number of coefficients is at most
\(\#(\Delta_A\cap\mathbf Z^2)\).

## 5. What BKK mixed area does and does not say about an eliminant

The inequality (1.2) is a convex-geometric statement.  Turning \(M\) into
the degree of a one-variable polynomial requires additional hypotheses.

For coefficients nondegenerate with respect to all faces, Bernstein's
theorem says that

\[
 Z=V(P,A)\cap(\mathbf G_m)^2
\]

is a zero-dimensional torus scheme of length \(M\), counted with
intersection multiplicity.  More generally, \(M\) is an upper bound for
the isolated torus intersection contribution, while common components or
solutions on a toric boundary require separate treatment.

Choose a primitive character

\[
 \chi^u=X^{u_1}Y^{u_2}.
\]

If the intersection is BKK-nondegenerate, reduced, and \(u\) is generic
enough that \(\chi^u\) separates its geometric points, the squarefree
eliminant in a new variable \(T\),

\[
 E_u(T)=\prod_{z\in Z}(T-\chi^u(z)),                    \tag{5.1}
\]

has degree exactly \(M\).  Without separation, the minimal squarefree
eliminant has smaller degree.  The characteristic or norm polynomial of
multiplication by \(\chi^u\) on the length-\(M\) coordinate algebra still
has degree \(M\), but repeated projected values occur with multiplicity.

An ordinary coordinate resultant such as
\(\operatorname{Res}_X(P,A)\in K[Y^{\pm1}]\) must not be identified with
\(M\) without qualification.  Equality of its relevant Laurent exponent
width with the torus intersection length requires, in particular:

1. no common component;
2. BKK nondegeneracy, or an independently verified full torus length;
3. no lost or extra contribution at \(X=0,\infty\) or another boundary of
   the chosen compactification;
4. removal of leading-coefficient and monomial factors; and
5. for equality with the *minimal squarefree* eliminant, separation by the
   chosen projection.

For a generic monomial projection these conditions can be arranged for a
generic pair.  The required transcendence measure, however, is for the
fixed coordinate \(Y=\theta\).  Replacing it by a generic character usually
introduces \(\lambda) and loses that measure.  Thus (1.2) proves a
quadratic column bound in terms of BKK complexity, but it does **not** by
itself rule out a special collapse of the actual \(Y\)-eliminant degree.
Such a collapse, with matching height and nonzero-value control, is exactly
the structural escape condition (C) of Note 1634.

## 6. Segment relation polygons genuinely evade the inequality

Suppose now that \(\Delta_P\) is a lattice segment.  After a unimodular
change of exponent coordinates, take

\[
 \Delta_P=[(0,0),(1,0)].
\]

For

\[
 \Delta_{A,N}=[0,N]\times[0,1],
\]

one has

\[
 \operatorname{MV}(\Delta_P,\Delta_{A,N})=1             \tag{6.1}
\]

for every \(N\), whereas

\[
 \#(\Delta_{A,N}\cap\mathbf Z^2)=2(N+1).                \tag{6.2}
\]

Hence no estimate of the form
\(\#\Delta_A(\mathbf Z)\le C_P(M+1)^k\), for any fixed \(k\), can hold
when the fixed polygon is a segment.  Mixed area controls transverse width
but is blind to parallel length.

## 7. Algebraic meaning of the segment case

Work over \(\overline{\mathbf Q}\), and recall that
\(\lambda\ne0\) and \(\theta\ne0\).  A Laurent polynomial with
one-dimensional Newton polygon has the form

\[
 P(X,Y)=X^rY^sF(X^mY^n),                                \tag{7.1}
\]

where \((m,n)\) is primitive.  If the relation component is absolutely
irreducible, then the one-variable polynomial \(F\) is linear.  Up to a
Laurent monomial, the relation is therefore

\[
 X^mY^n-c=0,
 \qquad c\in\overline{\mathbf Q}^{\times}.               \tag{7.2}
\]

At the selected point this becomes

\[
 \lambda^m\theta^n=c.                                   \tag{7.3}
\]

There are three cases.

1. If \(n=0\), then \(\lambda\) is algebraic.  Since
   \(e^\lambda=\beta\) is algebraic and \(\lambda\ne0\), this contradicts
   Lindemann--Weierstrass.
2. If \(m=0\), then \(\theta\) is algebraic, contradicting
   Gel'fond--Schneider.
3. If \(mn\ne0\), neither theorem applies.  Writing

   \[
   z={n\alpha\over m}\lambda,
   \qquad \kappa={m\over n\alpha},                       \tag{7.4}
   \]

   relation (7.3) gives

   \[
   z e^z\in\overline{\mathbf Q}^{\times},
   \qquad e^{\kappa z}=\beta\in\overline{\mathbf Q}^{\times},
   \qquad \kappa\in\overline{\mathbf Q}\setminus\mathbf Q. \tag{7.5}
   \]

   Indeed \((ze^z)^m=(n\alpha/m)^m c\), with the same conclusion for
   negative \(m\) because all quantities are nonzero.

No cited classical theorem excludes (7.5).  Lindemann--Weierstrass would
exclude algebraic nonzero \(z\), but \(z\) is already transcendental;
Gel'fond--Schneider proves the transcendence of the relevant algebraic
power but not its multiplicative independence from the logarithm; Baker's
theorem requires logarithms of algebraic numbers in an algebraic linear
form and does not cover \(\log z\).  Claiming that (7.3) is impossible
would therefore already prove a genuine new special case of Gel'fond's
relative algebraic-independence problem.

The segment case is consequently not a combinatorial artefact to discard.
It is a sharply isolated arithmetic branch.  Its large parallel auxiliary
supports are real, but exploiting them still requires a nonzero small-value
construction and height control adapted to the binomial relation.

## 8. Consequence for the current route

For every surviving relation whose Newton polygon has positive area, sparse
supports do not improve the column exponent beyond two relative to BKK
complexity:

\[
 \#\operatorname{supp}(A)=O_P(M^2).                     \tag{8.1}
\]

Thus they cannot supply the missing \(D/\log D\) factor in Note 1634 merely
by anisotropic lattice-point packing, provided the relevant one-variable
eliminant degree is genuinely comparable with \(M\) under the projection
conditions of Section 5.

What remains is now precise:

1. a projection-specific collapse for the fixed \(Y\)-coordinate, not just
   a small mixed volume;
2. or the mixed-binomial branch (7.3), for which the convex-geometric bound
   fails and the arithmetic exclusion is itself open.

The checker `tools/check-newton-mixed-area-column-bound.py` verifies the
mixed-area normalization, Minkowski and Pick inequalities on an exhaustive
family of small lattice polygons, the segment auxiliary bound for
full-dimensional \(\Delta_P\), and the fixed-mixed-area rectangle
counterexample when \(\Delta_P\) is a segment.

## 9. References

- D. Bernstein, [*The number of roots of a system of equations*](https://doi.org/10.1007/BF01075595), Functional Analysis and Its Applications 9 (1975), 183--185.
- R. Schneider, *Convex Bodies: The Brunn--Minkowski Theory*, second edition, Sections 5.1--5.2, for mixed volumes and Minkowski's first inequality.
- G. Pick, *Geometrisches zur Zahlenlehre*, Sitzungsberichte des deutschen naturwissenschaftlich-medicinischen Vereines für Böhmen “Lotos” in Prag 19 (1899), 311--319.

