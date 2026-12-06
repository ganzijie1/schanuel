# Note 2113. Abelian relative integrals cannot create a second torsor conormal

## 1. Polynomial primitive lemma

Let \(K\) be an algebraically closed field of characteristic zero,
\(F\in K[X_1,\ldots,X_n]\) irreducible, and

\[
 \omega=\sum_{i=1}^n A_i(X)dX_i                         \tag{1.1}
\]

a closed polynomial one-form on \(\mathbf A^n\).  Algebraic de Rham
cohomology of affine space in degree one is zero, so there is a polynomial
\(P\in K[X]\) with

\[
 dP=\omega.                                           \tag{1.2}
\]

Suppose the pullback of \(\omega\) to the smooth locus of the divisor
\(D=V(F)\) is zero.  Then

\[
 d(P|_D)=0.                                           \tag{1.3}
\]

Since \(D\) is irreducible and the characteristic is zero, a regular
function with zero differential is constant.  Hence for some \(c\in K\),

\[
 P-c\in(F).                                          \tag{1.4}

Thus

\[
 \boxed{P-c=FQ\quad\text{for some }Q\in K[X].}       \tag{1.5}

The two equations \(F=0\) and \(P-c=0\) therefore cut only the same
algebraic divisor.  Their common analytic zero is not a codimension-two
period-torsor incidence.

## 2. If the integrand contains the relation, the multiplicity is two

Assume more strongly that

\[
 \omega=F\eta                                        \tag{2.1}

for a polynomial one-form \(\eta\), and that \(\omega\) is closed.  From
(1.5), write \(P-c=FQ\).  Differentiating gives

\[
 F\eta=Q,dF+F,dQ.                                  \tag{2.2}

Reduce modulo \((F)\).  At the generic point of the irreducible divisor,
\(dF\ne0\), so

\[
 Q\equiv0\pmod F.                                    \tag{2.3}

Consequently

\[
 \boxed{P-c=F^2R}                                    \tag{2.4}

for some polynomial \(R\).  An abelian integral of a form carrying the
factor \(F\) vanishes to at least second order along the relation divisor;
it supplies multiplicity, not a new conormal.

## 3. Application to Kummer tensor periods

Let \(B=(B_1,\ldots,B_n)\) be Kummer logarithm periods.  Symmetric powers
realize every polynomial in \(B\) as a linear period coordinate.  Consider
an abelian auxiliary integral

\[
 C=\int \omega(B).                                    \tag{3.1}

If \(C\) is single-valued on the universal cover through a rank-one flat
extension, its connection form must be closed.  If \(C\) is constant on
the analytic divisor \(F(B)=0\), Section 1 gives

\[
 C-c=F(B)Q(B).                                       \tag{3.2}

If the proposed construction uses \(dC=F(B)\eta(B)\), Section 2 sharpens
this to

\[
 C-c=F(B)^2R(B).                                     \tag{3.3}

These are algebraic tensor relations in the period-torsor image.  Hence
inside \(\operatorname {img}\mu\), imposing both \(F(B)=0\) and \(C=c\)
has codimension one.  Bakker--Tsimerman Proposition 5.5 sees no strict
codimension inequality.

This includes every scalar closed-form version of the relative-integral
proposal in Note 2112, independently of the chosen polynomial degree or
number of Kummer variables.

## 4. Exact nonabelian escape

For a genuinely nonabelian flat connection

\[
 d\Omega+\Omega\wedge\Omega=0,                       \tag{4.1}

a central coordinate form need not be closed by itself: its exterior
derivative can be cancelled by wedges of lower-weight connection forms.
Chen iterated integrals then need not be polynomial primitives of one
closed scalar form.  The factorization argument above no longer applies.

Thus the remaining TAGPRE candidate must use a nonzero Maurer--Cartan
quadratic term.  In particular:

* a rank-one normal function or abelian integral cannot work;
* tensoring an abelian integral with a point-pushing variation cannot work;
* the same nonabelian block which carries the quotient commutator must enter
  the differential equation of the second auxiliary coordinate.

This is stronger than merely placing an abelian construction beside a
nonabelian local system, which Note 2107 already excludes by direct-product
additivity.

## 5. Next target

Write a two-step flat connection in a basis whose central coordinate is
\(C\).  The next calculation must determine whether the Maurer--Cartan term
can simultaneously satisfy

\[
 C=0\quad\text{on }F(B)=0                            \tag{5.1}

and retain a nonzero restricted central monodromy direction.  If vanishing
of \(C\) forces that center out of the restricted monodromy group, the
weak-orbit charge again cancels the extra equation.  If a second central
direction survives, it is the first possible TAGPRE model not covered by
Notes 2100--2113.

## 6. Verification

Run

```text
python tools/check-note2113-abelian-primitive-factorization.py
```

