# Note 1631. The tangency divisor is linear in Newton complexity

## 1. Relation curve and the tangency differential

Let \(K\) be a number field containing \(\alpha\), and let

\[
 C:\ P(x,y)=0\subset\mathbf A^1_x\times\mathbf G_{m,y}       \tag{1.1}
\]

be an irreducible relation curve over \(K\).  Write \((a,b)\) for the
bidegree of its closure in
\(\mathbf P^1_x\times\mathbf P^1_y\).  On the normalization
\(\nu:\widetilde C\to C\), consider

\[
                    \omega=d\log y-\alpha\,dx.               \tag{1.2}
\]

At a smooth affine point, the tangent direction of \(C\) is annihilated
by \(\omega\) exactly when

\[
 {\cal D}P=P_x+\alpha yP_y=0,\qquad
 {\cal D}=\partial_x+\alpha y\partial_y.                     \tag{1.3}
\]

Thus the algebraic tangencies with the radial exponential foliation are
the zeros of \(\nu^*\omega\).  We retain the isolated case
\(P\nmid{\cal D}P\), so \(\omega\) is not identically zero.

## 2. Riemann--Roch gives one \(2ab\) budget

Assume first that the projective \((a,b)\)-curve is smooth.  Its genus is

\[
                              g=(a-1)(b-1).                   \tag{2.1}
\]

The map \(x:\widetilde C\to\mathbf P^1\) has degree \(b\).  If a pole of
\(x\) has ramification index \(e\), then \(dx\) has pole order \(e+1\).
Consequently

\[
 \deg(\operatorname {pole}(dx))
 =b+\#x^{-1}(\infty)\le2b.                                  \tag{2.2}
\]

The logarithmic differential \(dy/y\) has a simple pole at each distinct
zero or pole of \(y\), so

\[
 \deg(\operatorname {pole}(dy/y))\le2a.                      \tag{2.3}
\]

Cancellation can only reduce poles.  Since every nonzero meromorphic
differential has divisor degree \(2g-2\),

\[
\begin{aligned}
 \deg(\operatorname {zero}(\omega))
 &=2g-2+\deg(\operatorname {pole}(\omega))\\
 &\le2(a-1)(b-1)-2+2a+2b\\
 &=2ab.                                                       \tag{2.4}
\end{aligned}
\]

This sum already includes every local zero multiplicity:

\[
             \sum_{p\in\widetilde C}\operatorname {ord}_p(\omega)
             \le2ab.                                         \tag{2.5}
\]

One may count distinct points, or count local multiplicities, but not
multiply the two counts.  If \(N_t\) tangencies have orders
\(m_1,\ldots,m_{N_t}\), the usable budget is
\(\sum m_i\le2ab\), not \(N_t\max m_i\) and not
\((\sum1)(\sum m_i)\).

For a singular projective curve, let
\(\delta=\sum_p\delta_p\).  Its normalization has

\[
 g=(a-1)(b-1)-\delta.                                        \tag{2.6}
\]

The same pole bounds give

\[
 \deg(\operatorname {zero}(\nu^*\omega))
 \le2ab-2\delta.                                             \tag{2.7}
\]

Singular branches may create local vanishing, but the genus loss pays for
it.  Singular points also appear automatically in \(P={\cal D}P=0\)
because \(P_x=P_y=0\); those intersection multiplicities are already
inside the Bezout budget and may be spurious for smooth foliation
tangency.  Singularity theory therefore subtracts usable capacity rather
than adding a second source of it.

## 3. Bezout and resultant are the same count

Both \(P\) and its bihomogenized radial derivative \({\cal D}P\) have
bidegree at most \((a,b)\).  Their intersection number in
\(\mathbf P^1\times\mathbf P^1\) is

\[
                         (a,b)\cdot(a,b)=2ab.                 \tag{3.1}
\]

This equals the upper bound (2.4).  Boundary intersections, singular
base points, and affine tangencies divide this one intersection cycle
among themselves.

Eliminating \(x\) gives the tangency resultant

\[
 T_P(Y)=\operatorname {Res}_x(P,{\cal D}P).                  \tag{3.2}
\]

With \(\deg_xP=a,\deg_yP=b\), one has the exact safe degree ledger

\[
                         \deg_YT_P\le2ab.                    \tag{3.3}
\]

The factorization of \(T_P\) counts the \(y\)-coordinates with their
elimination multiplicities.  Recounting the roots of each factor and
then multiplying by the same local intersection multiplicities would
double count (3.1).

## 4. Different and discriminant ledger

For comparison, projection to the \(y\)-line has degree \(a\).
Riemann--Hurwitz gives the intrinsic different degree

\[
 \deg\operatorname {Diff}(\widetilde C/\mathbf P^1_y)
 =2g-2+2a
 =2b(a-1)                                                     \tag{4.1}
\]

in the smooth case.  The raw discriminant resultant

\[
 \Delta_P(Y)=\operatorname {Res}_x(P,P_x)                    \tag{4.2}
\]

has the safe polynomial degree bound

\[
 \deg_Y\Delta_P\le(2a-1)b.                                  \tag{4.3}
\]

The difference between (4.1) and (4.3) consists of leading-coefficient
and boundary artifacts; after passing to the intrinsic finite map, the
different is the correct ramification count.  The radial tangency divisor
is not a second different.  It is the zero divisor of the different
meromorphic form (1.2), with total budget (2.4).

## 5. Exact coefficient-height bounds

Use the adelic coefficient \(L^1\)-height \(h_1\).  The radial derivative
satisfies

\[
 h_1({\cal D}P)
 \le h_1(P)+h(\alpha)+\log(2(a+b+1)).                         \tag{5.1}
\]

The Sylvester determinant has size at most \(2a\), hence

\[
\boxed{
 h_1(T_P)
 \le2a\,h_1(P)+a\,h(\alpha)
 +a\log(2(a+b+1))+\log((2a)!).}                              \tag{5.2}
\]

Similarly,

\[
 h_1(P_x)\le h_1(P)+\log(a+1),                               \tag{5.3}
\]

and the \((2a-1)\)-row Sylvester determinant gives

\[
\boxed{
 h_1(\Delta_P)
 \le(2a-1)h_1(P)+a\log(a+1)+\log((2a-1)!).}                  \tag{5.4}
\]

These bounds expose the price of forming the global product.  The
tangency polynomial has degree at most \(2ab\), while its coefficient
height pays \(2a\) copies of the curve height plus
\(O(a\log(a+b)+a\log a)\).  Taking a number-field norm multiplies these
costs by the field degree; it does not divide them by the number of
tangencies.

If

\[
 T_P(Y)=c\prod_i(Y-y_i)^{m_i},                               \tag{5.5}
\]

then

\[
                            \sum_i m_i\le2ab.                 \tag{5.6}
\]

Mahler's root-height inequality bounds the weighted sum
\(\sum_i m_i h(y_i)\) by the height of \(T_P\), its leading coefficient,
and \(O(ab)\).  Again the weights \(m_i\) are precisely the local
multiplicities already used in (5.6).

## 6. Why there is no \(D/\log D\) gain

If one writes \(D=a+b\), the number \(2ab\) can be quadratic in \(D\).
That is not a superlinear gain relative to the actual curve complexity:

\[
 \#\{\text{coefficients of a bidegree }(a,b)\text{ equation}\}
 =(a+1)(b+1),                                                \tag{6.1}
\]

and the Newton area, genus, intersection number, and tangency budget are
all \(\Theta(ab)\) in the balanced range.  Calling only \(a+b\) the
complexity hides the genus-sized coefficient space.

Suppose a local argument assigns multiplicity \(r_i\) at each tangency.
Riemann--Roch and Bezout constrain the total

\[
                              \sum_i r_i\le2ab,               \tag{6.2}
\]

unless an additional line bundle of correspondingly larger degree is
introduced.  Forming a global product gives an analytic gain proportional
to this same weighted sum, while (5.2) and the product formula charge the
resultant degree and height at the same scale.  There is no second factor
equal to the number of support points.

Consequently the full tangency divisor can at best supply a constant
multiple of the Newton/Chow complexity.  It cannot by itself provide a
missing factor \(D/\log D\).  To obtain that factor one would need a
structure not represented by the divisor of one differential, for
example:

1. several arithmetically independent differentials whose zero divisors
   do not belong to the same intersection cycle;
2. a height cancellation in the resultant stronger than (5.2); or
3. a recurrence transporting one local small value to many points without
   paying their total divisor degree.

Riemann--Roch, the different, the discriminant, and singularity
multiplicities alone provide none of these.

## 7. Conclusion

All three proposed globalizations are the same finite resource:

\[
\boxed{
 \text{zero divisor of }\omega
 =\text{ radial tangency cycle}
 \le\text{ the }2ab\text{ Bezout/resultant budget}.}
                                                               \tag{7.1}
\]

The checker tools/check-relation-curve-tangency-discriminant-ledger.py
verifies the genus, pole, different, resultant-degree, Sylvester-height,
singularity, and no-double-counting ledgers.
