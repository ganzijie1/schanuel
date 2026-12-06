# Note 2140. No finite algebraic shift packet can exactly realize the Weyl derivative

## 1. Finite shift operators have algebraic eigenvalues

Let (\beta\in\overline{\mathbf Q}^{\times}), (\beta\ne1), choose a
logarithm (L=\log\beta\), and fix (s\in\mathbf Z\setminus\{0\}).  Put

\[
 \Phi_s(h)=\beta^{sh}=e^{shL}.                               \tag{1.1}
\]

Let (E\) be the integral shift (E f(h)=f(h+1)).  Every finite algebraic
shift operator

\[
 T=\sum_{j=-J}^{J}a_jE^j,qquad a_j\in\overline{\mathbf Q},  \tag{1.2}
\]

satisfies

\[
 T\Phi_s
 =\left(\sum_{j=-J}^{J}a_j\beta^{sj}\right)\Phi_s.         \tag{1.3}
\]

Its eigenvalue is algebraic.  The same is true for a rational function of
commuting shifts whenever its denominator does not vanish.

## 2. The derivative eigenvalue is transcendental

On the other hand,

\[
 \partial_h\Phi_s=sL\Phi_s.                                 \tag{2.1}
\]

The number (L\) is transcendental: if it were nonzero algebraic, the
Lindemann--Weierstrass theorem would make (e^L=\beta\) transcendental,
contrary to the choice of (\beta\).

Therefore

\[
 \boxed{T\Phi_s\ne\partial_h\Phi_s}                         \tag{2.2}
\]

for every finite algebraic shift operator (T).  In several variables,
the same argument applies coordinatewise to every finite Laurent polynomial
in the shifts (E_1,\ldots,E_n).

## 3. Consequence for Note 2139

The Weyl identity

\[
 \mathscr P_s\Phi_s=0                                      \tag{3.1}
\]

is exact as an analytic differential equation in the continuous exponent
variables.  It cannot be converted into an exact finite algebraic column
identity by replacing each derivative with a finite difference.

Truncated logarithms of shifts can approximate the derivative.  For
example, if (E^{-1}\) has eigenvalue (\beta^{-s}), then

\[
 \sum_{k=1}^{R}{(1-E^{-1})^k\over k}\,\Phi_s
 \longrightarrow sL\Phi_s.                                 \tag{3.2}
\]

But every finite stage has an algebraic eigenvalue and a nonzero analytic
remainder.  Its denominator and remainder must both be included in the
product-formula ledger; treating (3.2) as exact would repeat the error of
rationalizing the logarithmic center in Note 2138.

## 4. Revised WPR target

WPR must leave the arithmetic determinant unchanged--its entries remain
(s^j\beta^{sh}\)--and use the Weyl PDE only inside an infinite Taylor,
Newton, or Cauchy--Binet expansion of that determinant.  The proof must
show that:

1. assignments violating the rational PDE cancel exactly in the infinite
   analytic expansion;
2. the first surviving assignments form Note 2134's Ferrers block;
3. the tail is bounded below the continued-fraction surplus;
4. no truncation denominator is charged as though the derivative were an
   arithmetic column operation.

This is now the sole analytic realization problem.  The finite-difference
shortcut is rigorously closed.

Run: `python tools/check-note2140-shift-eigenvalues.py`

