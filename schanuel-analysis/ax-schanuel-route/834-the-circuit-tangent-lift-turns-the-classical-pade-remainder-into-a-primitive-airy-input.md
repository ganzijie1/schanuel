# The circuit-tangent lift turns the classical Padé remainder into a primitive Airy input

## Status

- **THEOREM:** along the exponential circuit tangent
  (\delta=partial_x+y\partial_y\), every polynomial (P(x)\) has an explicit
  integral marked lift whose Airy quotient is
  ((-(P''+P'),-P')\).
- **THEOREM:** pairing its boundary coordinate with the trivial line gives
  exactly the classical Padé remainder for (e^x\).
- **THEOREM:** consecutive Padé levels give a generically full-rank Airy input
  block with leading determinant coefficient (n(n-1)\); it is primitive for
  (n\not\equiv0,1\pmod p\).
- **CONSEQUENCE:** the same algebraic Padé object now supplies both the
  complex-small boundary value and a primitive input to the original
  positive-slope Airy return.
- **OPEN:** establish the full adelic norm inequality after Frobenius
  iteration and account for the single connection-defect row.

## 1. Connection along the circuit tangent

Restore the common (d\log y\) term in Note 799 and evaluate along

\[
 \delta x=1,
 \qquad
 \delta y=y.
\]

Then

\[
D_\delta e_0=0,
\qquad
D_\delta e_1=e_1-e_2,
\qquad
D_\delta e_2=e_0-xe_1+e_2.                       \tag{1.1}
\]

For (P\in A[x]\), define

\[
 \boxed{
 s_\delta(P)=P e_0-(P''+P')e_1-P'e_2.}           \tag{1.2}
\]

Direct calculation gives

\[
 D_\delta s_\delta(P)
 =\bigl(-P'''-2P''+(x-1)P'\bigr)e_1.             \tag{1.3}
\]

Thus the lift is integral, has no boundary or (e_2\) defect, and its sole
nonhorizontal row lies in the Airy quotient.

## 2. Exact Padé boundary value

Let (P_n\) be the integral diagonal Padé polynomial of Notes 781--782. Work
in the framed direct sum of the marked module with a trivial line and form

\[
 \Sigma_n=s_\delta(P_n(x))-yP_n(-x)\,\mathbf1.     \tag{2.1}
\]

The framed boundary coefficient of (e_0\) has period (y e^{-x}\). Hence

\[
 \operatorname{per}_{\rm bd}(\Sigma_n)
 =y\bigl(e^{-x}P_n(x)-P_n(-x)\bigr)
 =y e^{-x}\bigl(P_n(x)-e^xP_n(-x)\bigr).          \tag{2.2}
\]

By the Padé remainder formula this vanishes to order (2n+1\) at (x=0\)
and has the standard factorially small selected complex value after scaling.

The Airy quotient coordinate of the *same* section is

\[
 v_n=\binom{-(P_n''+P_n')}{-P_n'}.                \tag{2.3}
\]

This is the required same-coefficient lift into the legal positive
transmission direction.

## 3. Consecutive levels are primitive

The determinant of (v_n,v_{n-1}\) is

\[
\begin{aligned}
 \det(v_n,v_{n-1})
 &=P_n''P_{n-1}'-P_n'P_{n-1}''.                  \tag{3.1}
\end{aligned}
\]

Since (P_n\) and (P_{n-1}\) are monic of degrees (n,n-1\), the leading
term of (3.1) is

\[
 n(n-1)x^{2n-4}.                                  \tag{3.2}
\]

Therefore the determinant is not identically zero. At a fixed prime (p\),
choose infinitely many levels (n\not\equiv0,1\pmod p\); then its leading
coefficient is a (p\)-adic unit. Tensoring with the Hermite carrier of Note
817 preserves this primitive two-channel input away from its explicit node
divisor.

## 4. Remaining ledger

The direction, algebraic coefficient, complex smallness, and generic finite
primitivity now belong to one explicit section (\Sigma_n\). The remaining
work is quantitative:

1. compare Frobenius iterates of (v_n\) with the (1/3,2/3\) Smith layers;
2. bound the contribution of the defect (1.3); and
3. prove that the resulting finite divisor plus Padé smallness strictly
   exceeds all conjugate heights and the neutral Tate/Dwork factors.

