# Baker, G-functions, and algebraic approximation do not close the two-center gap

## Status

`EXACT HEIGHT--DISTANCE AUDIT / BAKER SCALE BARRIER / ZERO NET THETA GAIN`.

Note 567 puts the ternary wedge residual in a genuine Kummer G-connection,
but leaves its arithmetic germ centered at an algebraic point `z` and its
simple zero at the transcendental selected point `b_0`.  This note tests the
three standard ways of joining those centers:

1. Baker--Matveev lower bounds for logarithmic forms;
2. G-function zero and small-value estimates; and
3. algebraic approximation of `b_0`.

All three see the correct objects, but none gives the strict height--distance
margin required by Target KG-2C.  Standard multilevel theta multiplication
does not change that conclusion: in characteristic zero it preserves the
simple zero and contributes only its comparison factor, while its higher
special-fibre multiplicity is not a congruence on the selected residual.

## 1. The exact local quantity to be bounded

Use the ruled model of Notes 564--567,

\[
 x=A(b)+tV(b),\qquad y=Y(b),\qquad
 R(b)=V(b)\wedge(\log Y(b)-A(b)).                         \tag{1.1}
\]

Choose an algebraic rational function `r` on the normalized base curve `B`
which is unramified at `b_0`, and put `theta=r(b_0)`.  One Pluecker coordinate
`R_ij` has nonzero derivative at `b_0`.  On the selected analytic sheet there
are constants `c_1,c_2>0` such that

\[
 c_1|r(z)-\theta|
 \le |R_{ij}(z)|
 \le c_2|r(z)-\theta|                                  \tag{1.2}
\]

for all nearby `z`.  Thus, with

\[
 \lambda(z)=-\log|r(z)-\theta|,
\]

the exact selected-sheet contraction is

\[
                         -\log|R_{ij}(z)|=\lambda(z)+O(1). \tag{1.3}
\]

There is no hidden multiplicity in (1.3): Note 564 proves that the primitive
wedge zero is simple.

At an algebraic point `z`, the same coordinate has the form

\[
 R_{ij}(z)
 =V_i(z)\log Y_j(z)-V_j(z)\log Y_i(z)+C_{ij}(z),          \tag{1.4}
\]

where `V_i(z),V_j(z),C_ij(z),Y_i(z),Y_j(z)` are algebraic.  This is the
precise Baker object.  It is an *inhomogeneous form with moving algebraic
coefficients*, not the homogeneous integer-coefficient form in the usual
statement of Matveev's theorem.

## 2. Fixed-degree algebraic centers give only linear contraction

Take Gaussian-rational approximants `q_N` to the complex number `theta`,
with denominator size `H_N`, satisfying

\[
 |q_N-\theta|\ll H_N^{-2},\qquad h(q_N)=\log H_N+O(1).    \tag{2.1}
\]

Lift `q_N` to the selected local sheet of the finite map `r:B->P^1`; call
the lift `z_N`.  After enlarging one fixed number field,

\[
 [K(z_N):K]\le \deg r,
 \qquad h_r(z_N):=h(r(z_N))=\log H_N+O(1).               \tag{2.2}
\]

Equations (1.2) and (2.1) give

\[
 -\log|R_{ij}(z_N)|\ge 2h_r(z_N)+O(1).                  \tag{2.3}
\]

Hence a Baker route would close the gap only with a curve-sensitive estimate

\[
 -\log|R_{ij}(z)|\le \kappa h_r(z)+o(h_r(z)),
 \qquad \kappa<2.                                      \tag{2.4}
\]

The numerical constant matters.  An unspecified `O(h_r(z))` estimate is not
enough.

## 3. Baker--Matveev is far above the required scale

Put `X_N=1+h_r(z_N)`.  Height functoriality on the fixed curve gives

\[
 h(Y_k(z_N))+h(V_k(z_N))+h(C_{ij}(z_N))=O(X_N).          \tag{3.1}
\]

Even the more favorable homogeneous rational Matveev model with two
logarithms has, up to constants depending only on the number of logarithms,
the scale

\[
 d_N^2(1+\log d_N)A_1A_2(1+\log B),
 \quad
 A_k\gg\max\{d_Nh(Y_k(z_N)),|\log Y_k(z_N)|,1\}.       \tag{3.2}
\]

Here `B` is the maximum integer coefficient size.  With `d_N` bounded and
the favorable surrogate `log B=O(X_N)`, substitution in (3.2) gives

\[
 -\log|\Lambda_N|\ll X_N^3.                             \tag{3.3}
\]

Depending on the chosen general algebraic-coefficient theorem, extra degree
and coefficient-height factors can occur.  They only weaken (3.3).  More
importantly, Matveev's homogeneous theorem cannot itself be quoted for
(1.4): the algebraic constant `C_ij(z_N)` is not the logarithm of an
algebraic number, and the two logarithmic coefficients are moving algebraic
numbers rather than rational integers.  The local geometry already proves
nonvanishing for `z_N != b_0`.  Quantitative extensions of Baker's method to
general algebraic coefficients address related small-value problems, but do
not supply the linear estimate (2.4).

The comparison is therefore

\[
 \underbrace{2X_N+O(1)}_{\text{analytic contraction}}
 \quad\hbox{versus}\quad
 \underbrace{O(X_N^3)}_{\text{optimistic Baker cost}}.               \tag{3.4}
\]

There is no contradiction.  Improving constants in Matveev's theorem does
not change the missing power of `X_N`; one needs a theorem exploiting that
all coefficients and arguments in (1.4) lie on one fixed algebraic curve.

## 4. Growing-degree approximation is height-critical before Baker is used

One can instead use algebraic points of growing degree.  The standard
dimension-one approximation scale may be written schematically as

\[
 d_N=[K(z_N):K]\ll D,\qquad h_r(z_N)\ll D,\qquad
 \lambda(z_N)\gg D^2.                                  \tag{4.1}
\]

The total arithmetic norm cost is already

\[
                         d_Nh_r(z_N)=O(D^2),             \tag{4.2}
\]

the same quadratic scale as the selected-sheet contraction.  Thus algebraic
approximation alone is an endpoint statement: its constants and the
uncontrolled conjugate sheets decide the sign.

Generic logarithmic lower bounds are much weaker.  In the favorable
homogeneous rational-coefficient surrogate, assume also `log B=O(D)`.  Then
(3.2) and (4.1) give

\[
 d_N^2(1+\log d_N)A_1A_2(1+\log B)
                         =O(D^7\log D),                 \tag{4.3}
\]

because `A_1,A_2=O(D^2)`.  This is already five powers above the critical
`D^2` scale.  The actual algebraic-coefficient inhomogeneous form is not
covered by this favorable surrogate and receives no better estimate from a
standard theorem.

This also explains why exceptionally good approximants do not by themselves
solve the problem.  The selected point `b_0` is transcendental and is not
known to be non-Liouville.  A very small selected distance has no algebraic
norm until one constructs a common arithmetic determinant, and any algebraic
replacement of both centers is governed by the exact Green-height identity
of Note 448.

## 5. Why the G-function structure does not improve the exponent

At every algebraic ordinary center `z_N`, the normalized increments

\[
 L_{k,z_N}(u)=\log\frac{Y_k(u)}{Y_k(z_N)}                \tag{5.1}
\]

are genuine G-functions.  This gives arithmetic Taylor coefficients and
exponential denominator control.  It does not make the selected solution
vector arithmetic.  Rewriting `R` at `z_N` still introduces

\[
               (\log Y_1(z_N),\log Y_2(z_N),\log Y_3(z_N)),          \tag{5.2}
\]

and the target zero remains at the transcendental argument `b_0`.

Standard G-operator zero estimates bound multiplicity of an auxiliary
combination at an algebraic center.  They do not give a lower bound for its
value at an unspecified transcendental zero.  Conversely, evaluating at
`z_N` returns exactly the moving logarithmic form (1.4), so its small-value
problem is again the Baker problem of Section 3.

The determinant scale also shows the typing dilemma.  If one keeps the
transcendental center `b_0` and raises the local contact to order `m`, then

\[
 S_{N,m}=m\lambda(z_N)+O(m),                             \tag{5.3}
\]

but this expression has no number-field norm.  If one replaces the selected
center by an algebraic point `w_N` so that the determinant becomes
arithmetic, the complete transported jet block exposes the exact factor
`(r(w_N)-r(z_N))^m`.  Notes 448 and 568 then give

\[
 -\sum_v n_v\log\delta_v(r(z_N),r(w_N))^m
 =m[F_N:\mathbb Q]\bigl(h_2(r(z_N))+h_2(r(w_N))\bigr). \tag{5.4}
\]

Thus the algebraic two-center replacement pays for the `m`-fold distance at
exactly the same scale.  A more selective G-function determinant could in
principle cancel part of (5.4), but no standard zero estimate provides such
a cancellation or matches it to the selected residual.  Merely multiplying
the order multiplies both sides of the same critical ledger.  A zero estimate
prevents excessive multiplicity; it does not create a strict adelic surplus.

## 6. Multilevel theta gives no residual improvement

Suppose an ordinary elliptic formal group and a typed level `L` coordinate
were available.  In characteristic zero,

\[
 [p^L]_F(T)=p^LT+O(T^2).                                \tag{6.1}
\]

Consequently the selected zero remains simple.  For the two-row wedge minor
the level map gives

\[
                         \Delta_{L,ij}=p^{2L}u_{L,ij}M_{ij}.          \tag{6.2}
\]

At the distinguished finite place, the visible `2L` valuation in (6.2) is
exactly the valuation of the comparison factor.  After normalizing back to
the same residual minor, the effective theta term is

\[
                         T_L^{\rm net}=0.               \tag{6.3}
\]

At the selected complex place, in the linear regime where `z_N` is close
enough relative to the chosen level, (6.1) gives, up to bounded units,

\[
 -\log|[p^L]_F(T(R(z_N)))|
 =\lambda(z_N)-L\log p+O(1),                            \tag{6.4}
\]

so level multiplication does not amplify the simple complex contraction.

Modulo `p`, an integral height-one coordinate may instead begin with
`T^(p^L)`.  Note 563 shows why this does not help here.  The coordinate
centered at `b_0` has no integral arithmetic realization; after granting one
formally, `T^(p^L)` is a vertical inseparable thickening, whereas the
characteristic-zero derivative needed for `M_ij` is still (6.2).  Confluent
interpolation may select the first derivative or the `p^L`-th Hasse
coefficient, but not identify both with the same residual minor.

Finally, replacing theta multiplication by the literal power `R^m` gives
`m\lambda(z_N)` analytically and multiplies the divisor, coefficient height,
and conjugate cost by the same `m`.  This is the exact comparison-factor
phenomenon, not positive theta density.

## 7. Unified ledger and exact remaining target

Let `m_N` denote any contact multiplicity retained by a proposed
G-function/theta determinant and let `T_N^net` be finite-place divisibility
after removing its comparison factor.  Once the transcendental center has
been replaced by a common arithmetic determinant, the schematic
two-center forcing inequality is

\[
 T_N^{\rm net}+m_N\lambda(z_N)
 >m_Nd_Nh_r(z_N)+C_N^{\rm coeff}+B_N^{\rm conj}.         \tag{7.1}
\]

The present inputs give:

\[
\begin{array}{c|c|c}
\text{mechanism}&\text{gain}&\text{cost or obstruction}\\ \hline
\text{fixed-degree approximation}&2m_Nh_r+O(m_N)&
             \text{needs a lower-bound slope }<2\\
\text{growing-degree approximation}&\asymp m_ND^2&
             d_Nh_r\asymp D^2\text{ plus conjugates}\\
\text{Baker--Matveev}&\text{effective lower bound}&
             \text{superlinear height power}\\
\text{G-function jets}&m_N\lambda&
             \text{same }m_N\text{-fold transport cost}\\
\text{standard theta levels}&T_N^{\rm net}=0&
             \text{full gain is comparison/vertical content}.
\end{array}                                                     \tag{7.2}
\]

Therefore Target KG-2C can be closed by this route only after adding at
least one genuinely new theorem:

1. a curve-sensitive inhomogeneous logarithmic measure of the form (2.4);
2. an orbit-matched algebraic approximation for which the contraction occurs
   at enough conjugate sheets to beat (4.2); or
3. a typed theta/Kummer coefficient correspondence with positive *net*
   residual density after (6.2) is removed.

## 8. Verdict

`PROVED`: the selected simple wedge zero converts algebraic approximation of
`b_0` into the exact distance estimate (1.3).  Fixed-degree Dirichlet
approximation supplies contraction of slope two in the natural curve height;
growing-degree approximation has the same quadratic scale as degree times
height.

`EXCLUDED WITH CURRENT THEOREMS`: Baker--Matveev, standard G-function zero
estimates, or algebraic approximation alone closing the two-center gap.
Their bounds are respectively superlinear, centered at the wrong arithmetic
solution, or height-critical.

`EXCLUDED FOR THE STANDARD TOWER`: multilevel theta multiplication improving
this ledger.  Its characteristic-zero contribution is the comparison factor
`p^(2L)`, and its higher special-fibre power is vertical and not a congruence
on the same wedge residual.

`OPEN`: a fixed-curve linear logarithmic measure with explicit slope below
two, conjugate matching, or a positive-density residual theta bridge.
