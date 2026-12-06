# An explicit integral lift puts the boundary Padé residual in the Airy quotient

## Status

- **THEOREM:** every polynomial boundary coefficient (P(x)\) has an explicit
  denominator-free lift to the marked relative Airy module whose connection
  defect lies in a single Airy quotient row.
- **THEOREM:** the quotient coordinates are (q',q\), where (q=P-P'\), and
  the sole defect is
  (-P'''+P''+xP'-xP\).
- **CONSEQUENCE:** the same algebraic Padé residual can simultaneously be the
  complex-small boundary coefficient and an input to the original
  positive-slope Airy return map. This repairs the direction obstruction of
  Notes 831--832 without duality.
- **OPEN:** choose a Hermite/Padé family for which the quotient vector is
  primitive at the good finite fibre and the single defect row has the
  required high-order complex vanishing.

## 1. Marked connection

Remove the common scalar (d\log y\). In the basis (e_0,e_1,e_2\), Note 799
gives

\[
D e_0=-e_0,
\qquad
D e_1=-e_2,
\qquad
D e_2=e_0-xe_1.                                    \tag{1.1}
\]

Let (P\in A[x]\) and put

\[
 q=P-P'.                                             \tag{1.2}
\]

Define the integral lift

\[
 \boxed{s(P)=P e_0+q'e_1+q e_2.}                    \tag{1.3}
\]

## 2. Exact defect calculation

Using (1.1),

\[
\begin{aligned}
D s(P)
 &= (P'-P+q)e_0
  +(q''-xq)e_1
  +(q'-q')e_2\\
 &= (q''-xq)e_1.
\end{aligned}
\]

Since (q=P-P'\),

\[
 \boxed{
 D s(P)=\mathcal A(P)e_1,
 \qquad
 \mathcal A(P)=-P'''+P''+xP'-xP.}                 \tag{2.1}
\]

No division occurs. Derivatives are integral in the ordinary monomial basis
and are even better behaved in the Hasse basis.

## 3. Same coefficient at both realizations

Take (P\) to be an algebraic Padé/Hermite residual polynomial whose selected
complex value represents (y\exp(-x)-1\) up to a controlled unit. Equation
(1.3) places that exact same polynomial in the boundary coordinate of the
marked module, while its Airy quotient coordinate is the algebraic pair

\[
 (q',q)=\bigl(P'-P'',P-P'\bigr).                    \tag{3.1}
\]

The original Frobenius return row can therefore act on (3.1) in its legal
positive-slope direction and return to the boundary line. There is no generic
horizontal theta-to-Airy morphism and no dual/Tate slope reversal.

## 4. Remaining finite and complex conditions

For a family (P_N\), it remains to prove simultaneously:

1. ((P_N'-P_N'',P_N-P_N')\) has primitive projection to the selected Airy
   slope line at the pinned finite disk;
2. (\mathcal A(P_N)\) has the required Hermite vanishing order at the
   selected complex circuit point; and
3. the coefficient height of (P_N\) and (\mathcal A(P_N)\) stays within the
   linear Padé ledger.

These are now ordinary polynomial/Hermite conditions on the explicit operator
\(\mathcal A=-\partial^3+\partial^2+x\partial-x\).

