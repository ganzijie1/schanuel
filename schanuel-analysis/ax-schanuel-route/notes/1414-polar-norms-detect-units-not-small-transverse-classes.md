# Polar norms detect units, not small transverse classes

## 1. The proposed scalarization and the verdict

Let `F=K(V)` and let the first surviving joint remainder be a transverse
class

\[
             s_T\in L_T:=I_\Delta^T/I_\Delta^{T+1},     \tag{1.1}
\]

where, on the clean chart, `L_T` is a one-dimensional `F`-space after a
transverse direction has been fixed.  Notes 1409--1411 separate the two
issues correctly: adjugate coordinates make (1.1) algebraic, but a
Philippon input must be a nonzero scalar section with a controlled
archimedean value, degree, and height.

Could a finite polar algebra, its norm, its discriminant, or an elimination
resultant turn (1.1) into such a scalar without paying the
degree-times-order cost?

The answer is **no in general**.  There are two independent obstructions.

1. In a nonreduced local algebra, a nonzero transverse class can be a zero
   divisor or nilpotent.  Norm and resultant detect units, not arbitrary
   nonzero classes, while the discriminant detects etaleness and therefore
   vanishes precisely in many singular cases where local algebra is useful.
2. In the finite etale case, where norms are nonzero, norm, resultant and
   discriminant are positive-weight homogeneous operations.  They multiply
   transverse order and denominator/degree cost by the same weight.  They
   do not improve the arithmetic slope required by Philippon.

There is a limited positive result: after choosing a frame or a residue-dual
functional, one can extract a nonzero `F`-scalar from a specified nonzero
class.  The choice is extra arithmetic data; controlling it requires an
inverse determinant, and normalizing it against the class removes rather
than proves smallness.

## 2. Norm and resultant vanish on nonzero local classes

Let `A` be a finite `F`-algebra of rank `mu`.  For `a in A`,

\[
             \operatorname N_{A/F}(a)=\det(m_a),        \tag{2.1}
\]

where `m_a` is multiplication by `a`.  This is nonzero exactly when `a` is
a unit.  A polar or local-algebra class is only known to be nonzero.

The smallest counterexample is

\[
                         A=F[\epsilon]/(\epsilon^2).     \tag{2.2}
\]

The class `epsilon` is nonzero, but in the basis `(1,epsilon)`

\[
 m_\epsilon=\begin{pmatrix}0&0\\1&0\end{pmatrix},
 \qquad \operatorname{Tr}(m_\epsilon)=0,
 \qquad \operatorname N(\epsilon)=0.                  \tag{2.3}
\]

Equivalently,

\[
                 \operatorname{Res}_x(x^2,x)=0,         \tag{2.4}
\]

although `x` is a nonzero class modulo `(x^2)`.  In general
`Res(f,g) != 0` means that `g` has no zero on the finite scheme `V(f)`,
which is the unit condition in `F[x]/(f)`.  It is much stronger than
`g != 0` in that algebra.

The trace pairing of (2.2) has Gram matrix

\[
                 \begin{pmatrix}2&0\\0&0\end{pmatrix}, \tag{2.5}
\]

so its discriminant is zero.  This is not an accident: the trace
discriminant of a finite algebra is nonzero precisely on its etale locus.
Polar algebras introduced to measure multiple or singular intersections
are generally not etale.  Their discriminant is therefore an exceptional-
locus equation, not a nonzero coordinate of the surviving transverse
class.

Subresultants or Fitting minors can detect finer ranks, but then one must
select a nonzero minor.  That minor is a presentation-dependent Pluecker
coordinate in a determinant line, returning to the normalization problem
of Notes 1373 and 1385.

## 3. Positive homogeneity preserves the bad arithmetic ratio

Suppose optimistically that `A/F` is finite etale of rank `mu` and that a
displaced class has expansion

\[
                         a(t)=t^T u+O(t^{T+1}).          \tag{3.1}
\]

If every conjugate has the same leading order and `N(u) != 0`, then

\[
                   \operatorname N(a(t))
                     =t^{\mu T}\operatorname N(u)+\cdots. \tag{3.2}
\]

But the norm is homogeneous of degree `mu`.  If specialization at
`t=1/Q` requires a denominator `Q^C` for `a(t)`, the norm requires
`Q^(mu C)`.  Both the analytic order and the clearing cost are multiplied
by `mu`; their ratio is unchanged.

If only one conjugate is small while the other conjugates are nonzero at
`t=0`, the norm has order only `T`, while its height still includes all
conjugates.  This is worse.  A small value on the distinguished analytic
branch never gives a small norm without uniform estimates on every branch.

Resultants give exactly the same ledger.  If `f` has degree `mu`, then

\[
            \operatorname{Res}_x(f,cg)
                 =c^{\mu}\operatorname{Res}_x(f,g).     \tag{3.3}
\]

Thus a resultant is degree `mu` in the coefficients of the eliminated
section.  The familiar identity

\[
            \operatorname N_{F[x]/(f)/F}(g)
              =\pm\operatorname{Res}_x(f,g)             \tag{3.4}
\]

shows that norm and elimination are the same operation here.

Likewise, for the elementary branched cover

\[
                         y^\mu-s=0,
\]

its discriminant is, up to sign,

\[
                         \mu^\mu s^{\mu-1}.             \tag{3.5}
\]

Substituting `s=t^T u+...` gives order `(mu-1)T` and the same
`mu-1` multiplication of coefficient denominators.  Discriminants do not
evade the homogeneity ledger.

More abstractly, let `L` be a line and let `Phi` be a polynomial
scalarization satisfying

\[
                         \Phi(\lambda s)=\lambda^w\Phi(s). \tag{3.6}
\]

Every nonconstant polynomial operation has positive weight `w`.  Then

\[
                         \operatorname{ord}_t\Phi(s(t))\ge wT,         \tag{3.7}
\]

while coefficient heights and denominator exponents grow by `w` as well.
A frame-independent weight-zero polynomial function on a line is constant,
so it cannot detect whether `s` is nonzero.  This is the invariant-theoretic
form of the no-go statement.

## 4. Why polar multiplicities do not change the conclusion

Polar varieties and local intersection theory can provide a finite algebra
`A`, its rank `mu`, and exceptional determinants controlling where that
rank jumps.  These are valuable isolation and multiplicity certificates.
They do not supply a distinguished functional

\[
                         \ell:A\longrightarrow F        \tag{4.1}
\]

which is nonzero on a prescribed class and has bounded arithmetic norm.
A fixed linear functional has a kernel whenever `dim_F A>1`.

For a zero-dimensional complete intersection, Grothendieck residue does
give a perfect pairing

\[
                         (a,b)\longmapsto\operatorname{Res}(ab).       \tag{4.2}
\]

Hence for every nonzero `a` there exists some `b` with nonzero residue.
This is a genuine positive algebraic fact, but it does not solve the
arithmetic problem:

* choosing `b` uniformly requires inverting the residue/Bezout matrix;
* its determinant is a resultant/Jacobian discriminant, whose inverse has
  uncontrolled value at the transcendental point;
* choosing the trace-dual element depending on `a` can normalize the answer
  to `1`, which destroys the desired small value;
* after denominator clearing, the selected residue coordinate is again a
  positive-weight minor with the ledger of Section 3.

Thus residue duality proves existence of a detecting covector, not a small
primitive arithmetic covector.

## 5. The adjugate contraction is already the optimal algebraic output

On the chart of Note 1409, the adjugate transverse frame has common factor
`Delta`.  Contracting an order-`T` conormal class with its `T`-th symmetric
power produces an `F`-scalar and clears inverse-Jacobian denominators, but
the scalar contains the common factor

\[
                              \Delta^T.                 \tag{5.1}
\]

This is a strict positive result: the transverse class can be represented
by a polynomial `K(V)`-scalar without separate denominators.  Its degree
and height grow linearly with `T`, and generic nonvanishing of `Delta(p)`
gives no lower bound for `|Delta(p)|`.  Applying a norm or resultant merely
raises (5.1) to another positive power.

Consequently the listed singularity operations cannot produce the desired
object

\[
 \boxed{\text{nonzero primitive Philippon section with improved
 arithmetic smallness and no degree-times-order payment}.}            \tag{5.2}
\]

They can close the geometric rows -- finiteness, multiplicity, transport,
and exceptional-locus detection.  Closing the arithmetic row still needs
one of the genuinely additional inputs already isolated in Note 1411:

1. a balanced exterior construction with provable primitive shared-
   denominator cancellation;
2. a canonical bounded arithmetic trivialization plus a comparison formula
   at the distinguished exponential point;
3. uniform smallness on every conjugate branch strong enough to beat the
   norm's multihomogeneous height.

None is a consequence of local algebra, polar multiplicity, norm,
discriminant, or elimination alone.

## 6. Verification

`tools/check-polar-norm-scalarization-no-go.py` verifies the dual-number
norm, trace, discriminant and resultant failures; the finite-etale norm
weight; resultant and binomial-discriminant homogeneity; and the fact that
taking a rank-`mu` norm multiplies analytic order and denominator cost by
the same factor.
