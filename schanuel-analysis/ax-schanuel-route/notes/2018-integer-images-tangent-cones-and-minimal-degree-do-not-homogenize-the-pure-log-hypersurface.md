# Note 2018. Integer images, tangent cones, and minimal degree do not homogenize the pure-log hypersurface

## 1. Question and verdict

Let

\[
 a=(a_1,\ldots,a_n),\qquad
 B=\operatorname {Zcl}_{\overline{\mathbf Q}}(a)=Z(F)
 \subset\mathbf A^n                                      \tag{1.1}
\]

be the irreducible additive hypersurface in the pure-log residue, with
\(a\) its \(\overline{\mathbf Q}\)-generic point.  Could minimality,
integer multiplication, the tangent cone, projective closure, or a
minimal-degree choice of \(F\) force \(F\) to be homogeneous?

No.  The statement

\[
             a\in B\quad\Longrightarrow\quad ma\in mB       \tag{1.2}
\]

is tautological for every affine variety.  It gives a sequence of moving
hypersurfaces, not recurrence in one hypersurface.  Constant degree,
isomorphic smooth projective closures, equal tangent cones, and uniqueness
of the minimal-degree relation still do not identify those moving images.

There is an exact sharp upgrade.  Because \(a\) is generic on \(B\), one
same-locus return

\[
                         ma\in B\qquad(|m|\geq2)              \tag{1.3}
\]

already implies \(mB=B\), hence homogeneity of \(F\).  Equivalently, it is
enough that the radial Euler field be tangent to \(B\) at the generic
point.  Neither property follows from (1.2).

## 2. A smooth irreducible minimal-degree countermodel

For every \(n\geq2\), set

\[
 F(X)=X_n-\sum_{j=1}^{n-1}X_j^2,
 \qquad B=Z(F).                                             \tag{2.1}
\]

This hypersurface has all the benign geometry one could ask for:

1. it is irreducible, since its coordinate ring is
   \(\overline{\mathbf Q}[X_1,\ldots,X_{n-1}]\);
2. it is smooth, since \(\partial F/\partial X_n=1\);
3. it contains the origin;
4. it has degree two but is not homogeneous;
5. its projective closure

\[
 \overline B:
 X_nZ-\sum_{j=1}^{n-1}X_j^2=0\subset\mathbf P^n             \tag{2.2}
\]

   is smooth: simultaneous vanishing of all its first derivatives would
   force every projective coordinate to vanish.

Choose \(t_1,\ldots,t_{n-1}\) algebraically independent over
\(\overline{\mathbf Q}\), put \(S=\sum t_j^2\), and take

\[
                         a=(t_1,\ldots,t_{n-1},S).             \tag{2.3}
\]

Then \(a\) is the \(\overline{\mathbf Q}\)-generic point of \(B\), and
its coordinates are \(\mathbf Q\)-linearly independent.  The full ideal
of algebraic relations of \(a\) is the principal ideal \((F)\).  Hence
\(F\) is not merely a degree-two relation: it is, up to a scalar, the
unique relation of minimum degree.  Minimal arity and minimal polynomial
degree therefore do not imply homogeneity.

The usual coordinate-deletion ledger is also maximal.  Deleting the last
coordinate leaves the algebraically independent tuple
\((t_1,\ldots,t_{n-1})\).  If \(t_k\) is deleted instead, the retained
coordinates include all other \(t_j\) and \(S\), while

\[
                 t_k^2=S-\sum_{j\ne k}t_j^2.                 \tag{2.4}
\]

Thus the retained field still has transcendence degree \(n-1\), and the
full field is a finite extension of degree at most two.  Consequently the
countermodel also survives the finite coordinate-deletion consequences of
minimal arity.

This is a geometric countermodel, not a claimed tuple of actual logarithms
of algebraic numbers.  Its purpose is exact: every proposed deduction in
this note uses only the listed algebraic geometry, so an extra arithmetic
or recurrence input is indispensable in the classical pure-log problem.

## 3. The integer images move instead of stabilizing

Write \(Y=mX\), with \(m\ne0\).  The image \(mB\) has equation

\[
 F_m(Y)=mY_n-\sum_{j=1}^{n-1}Y_j^2=0.                        \tag{3.1}
\]

Thus every \(mB\) is again a smooth irreducible quadric, every projective
closure

\[
 mY_nZ-\sum_{j<n}Y_j^2=0                                    \tag{3.2}
\]

is smooth, and all have the same Hilbert polynomial and degree.  They also
have the same tangent cone at the common origin:

\[
                        C_0(mB)=Z(Y_n).                       \tag{3.3}
\]

Nevertheless \(mB\ne rB\) when \(m\ne r\): the irreducible equations
\(F_m,F_r\) are not scalar associates.  In particular,

\[
 ma\in mB,
 \qquad
 F(ma)=m(1-m)S\ne0quad(m\ne0,1).                            \tag{3.4}
\]

So the selected point returns only to the moving image, never to the
original hypersurface.  Even the whole package

\[
 \text{same degree} + \text{same tangent cone}
 + \text{smooth projective closure} + \text{generic marked point} \tag{3.5}
\]

does not produce conicality.

The tangent cone loses exactly the information at issue.  For (2.1), its
lowest homogeneous part is \(X_n\); the quadratic part is discarded.  At
the selected point, centred coordinates \(U_j=X_j-t_j\) give

\[
 F(a+U)=U_n-2\sum_{j<n}t_jU_j-\sum_{j<n}U_j^2,               \tag{3.6}
\]

whose tangent cone is only the tangent hyperplane.  Neither local cone
determines the global affine equation.

## 4. Exact conicality theorem

Let \(k\) be an algebraically closed field of characteristic zero, let
\(B=Z(F)\subset\mathbf A_k^n\) be an irreducible hypersurface, and let
\(a\) be its \(k\)-generic point.  The following are equivalent:

1. \(F\) is homogeneous up to multiplication by a nonzero scalar;
2. \(\lambda B=B\) for every \(\lambda\in k^*\);
3. \(mB=B\) for one integer \(m\) with \(|m|\geq2\);
4. \(ma\in B\) for one integer \(m\) with \(|m|\geq2\).

The only nonformal implications are short.

If \(mB=B\), primality and principality of the hypersurface ideal give

\[
                         F(mX)=cF(X)                           \tag{4.1}
\]

for some \(c\in k^*\).  Decompose \(F=\sum_dF_d\) into homogeneous
pieces.  Comparison in (4.1) gives

\[
                         m^dF_d=cF_d.                         \tag{4.2}
\]

The numbers \(m^d\) are distinct as \(d\) varies when \(|m|\geq2\), so
only one \(F_d\) is nonzero.  Hence \(F\) is homogeneous.

If merely \(ma\in B\), then \(ma\) is the generic point of \(mB\), since
scalar multiplication is a \(k\)-automorphism.  The closed set \(B\)
contains that generic point, so \(mB\subseteq B\).  Both are irreducible
hypersurfaces, hence equality.  This proves (4) implies (3).

This identifies the exact gap in (1.2): replacing

\[
                         ma\in mB
 \quad\hbox{by}\quad
                         ma\in B                              \tag{4.3}
\]

is already the entire homogeneity theorem.

## 5. Differential and projective forms of the same hypothesis

Let

\[
                         E=\sum_iX_i\partial_{X_i}             \tag{5.1}
\]

be the radial Euler vector field.  The following is another equivalent
conicality criterion:

\[
                   E(F)\in(F).                               \tag{5.2}
\]

Indeed, degree comparison makes \(E(F)=cF\) for a constant \(c\), and
homogeneous decomposition then forces all nonzero pieces to have degree
\(c\).  Geometrically, (5.2) says that the radial vector field is tangent
to \(B\) at every smooth point.  Because \(a\) is generic, even the one
algebraic equality

\[
                         dF_a(a)=0                             \tag{5.3}
\]

would imply (5.2).  In the countermodel,

\[
 E(F)=X_n-2\sum_{j<n}X_j^2,
 \qquad E(F)|_B=-\sum_{j<n}X_j^2,                             \tag{5.4}
\]

which is nonzero at the generic point.  Integer images provide no reason
for (5.3).

Projectively, homogeneity is equivalent to invariance of \(\overline B\)
under

\[
 [X_1:\cdots:X_n:Z]\longmapsto
 [\lambda X_1:\cdots:\lambda X_n:Z].                         \tag{5.5}
\]

The existence, smoothness, degree, or boundary intersection of a
projective closure does not imply this invariance.  Equation (2.2) is a
smooth explicit witness.

Likewise, knowing \(C_0(B)\) is not enough.  The sufficient assertion
\(B=C_0(B)\) is simply conicality restated; it cannot be replaced by
equality of the tangent cones of the moving images, as (3.3) shows.

## 6. Genericity matters for pointwise recurrence

Without genericity, even infinitely many returns of one point do not make
a hypersurface conical when \(n\geq3\).  For example,

\[
                  H=X_n-X_1X_2=0                              \tag{6.1}
\]

is smooth, irreducible, and nonhomogeneous, yet it contains the full radial
line

\[
                  \{(t,0,\ldots,0):t\in\mathbf C\}.           \tag{6.2}
\]

Thus \(mp\in H\) for every integer \(m\) and every \(p\) on that line.
The generic-point assumption in the implication (4) to (3) is essential.

## 7. Consequence for the pure-log route

The minimal-counterexample geometry gives a generic selected point and a
moving collection \(mB\).  It does not give any of the equivalent
conicality conditions of Sections 4 and 5.  Minimal degree cannot repair
this: linear automorphisms preserve degree, so every \(mB\) has a relation
of exactly the same minimum degree.

The viable missing lemma can therefore be stated with no ambiguity:

> prove one same-locus integer return \(ma\in B\), for some \(|m|\geq2\),
> or prove radial tangency \(dF_a(a)=0\) at the generic selected point.

Either statement immediately homogenizes \(F\).  Both are substantially
stronger than the automatic membership \(ma\in mB\), and neither follows
from tangent cones, projective closure, or degree minimality.

The checker tools/check-note2018-conicality.py verifies the smooth
irreducible quadric model, its integer images, common tangent cones, smooth
projective closures, failure of same-locus return, the Euler obstruction,
and the discrete-scaling eigenvalue test.
