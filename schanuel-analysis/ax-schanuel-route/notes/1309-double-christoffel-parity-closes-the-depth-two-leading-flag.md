# Double Christoffel parity closes the depth-two leading flag

## 1. The remaining center value

Note 1308 reduced the leading depth-two terminal determinant to

\[
 D_d=\det\left({2H_{i+j+2}\over i+j+3}\right)_{0\le i,j<d}.
 \tag{1.1}
\]

With

\[
 q(t)={\log(t/(1-t))\over 2t-1},\qquad
 d\rho(t)=4t^2q(t)\,dt,
\]

this is the Hankel determinant of the Christoffel transform
`(t-1/2) rho`.  Thus

\[
 D_d=(-1)^d p_d^{(\rho)}(1/2)\,\Delta_d(\rho),
 \tag{1.2}
\]

where `p_d^(rho)` is monic and `Delta_d(rho)>0`.  It remains to prove

\[
                         p_d^{(\rho)}(1/2)\ne0.       \tag{1.3}
\]

## 2. Move the symmetry center to zero

Put `x=2t-1`.  Since

\[
 q(t)={2\operatorname{artanh}x\over x},
\]

the measure `rho`, up to an irrelevant positive constant, becomes

\[
 d\rho(x)=(1+x)^2d\nu(x),\qquad
 d\nu(x)={\operatorname{artanh}x\over x}\,dx,
 \quad -1<x<1.                                  \tag{2.1}
\]

The measure `nu` is positive and even.  Let `P_n` be its monic
orthogonal polynomials.  Then

\[
 P_{n+1}(x)=xP_n(x)-\beta_nP_{n-1}(x),
 \qquad \beta_n>0,                              \tag{2.2}
\]

and `P_n` has parity `n`.  Every zero lies strictly in `(-1,1)`.

The measure `rho` is therefore the double Christoffel transform of
`nu` at the left endpoint `-1`.  The confluent Christoffel formula says
that its degree-`d` monic orthogonal polynomial is a nonzero scalar
multiple of

\[
 {1\over(1+x)^2}
 \det\begin{pmatrix}
 P_d(-1)&P_{d+1}(-1)&P_{d+2}(-1)\\
 P_d'(-1)&P_{d+1}'(-1)&P_{d+2}'(-1)\\
 P_d(x)&P_{d+1}(x)&P_{d+2}(x)
 \end{pmatrix}.                                  \tag{2.3}
\]

The normalizing scalar is nonzero because

\[
 W(P_d,P_{d+1})(-1)>0,                           \tag{2.4}
\]

by the diagonal Christoffel--Darboux identity.  Hence it is enough to
show that the numerator in (2.3) does not vanish at `x=0`.

Here and below `W(F,G)=FG'-F'G`.

## 3. Even degrees collapse to an endpoint square

Let `d=2m` and abbreviate

\[
 A=P_d,\qquad B=P_{d+1},\qquad C=P_{d+2}.
\]

Parity gives `B(0)=0`, while `A(0)\ne0`.  From (2.2), with
`beta=beta_(d+1)`,

\[
 C=xB-\beta A,qquad C(0)=-\beta A(0).           \tag{3.1}
\]

Expanding the numerator `N_d(0)` of (2.3) along its last row gives

\[
 N_d(0)=A(0)W(B,C)(-1)+C(0)W(A,B)(-1).           \tag{3.2}
\]

But (3.1) gives the exact Wronskian identity

\[
 W(B,C)=B^2+\beta W(A,B).                        \tag{3.3}
\]

Substitution into (3.2) cancels the two Wronskian terms:

\[
 \boxed{N_{2m}(0)=P_{2m}(0)P_{2m+1}(-1)^2\ne0.} \tag{3.4}
\]

## 4. Odd degrees have a strict endpoint sign

Let `d=2m+1` and again put `A=P_d`, `B=P_{d+1}`, `C=P_{d+2}`.
Now `A(0)=C(0)=0` and `B(0)\ne0`, so

\[
 N_d(0)=-B(0)W(A,C)(-1).                         \tag{4.1}
\]

The recurrence `C=xB-beta_(d+1)A` yields

\[
 W(A,C)=AB+xW(A,B).                              \tag{4.2}
\]

At `x=-1`, all zeros of the monic polynomials are to the right, hence

\[
 A(-1)<0,qquad B(-1)>0.                         \tag{4.3}
\]

Moreover Christoffel--Darboux gives `W(A,B)(-1)>0`.  Therefore

\[
 W(A,C)(-1)=A(-1)B(-1)-W(A,B)(-1)<0,             \tag{4.4}
\]

and consequently

\[
 \boxed{N_{2m+1}(0)\ne0.}                       \tag{4.5}
\]

## 5. Consequence for FACE-2

Equations (3.4) and (4.5) prove (1.3) for every `d`.  Hence

\[
 \boxed{
 \det\left({2H_{i+j+2}\over i+j+3}\right)_{0\le i,j<d}\ne0
 \quad(d\ge1).}                                 \tag{5.1}
\]

Together with the unit Toeplitz factorization of Note 1308, every
leading depth-two terminal flag is nonzero.  This closes scalar
depth-two normality uniformly.  It does **not** assert that arbitrary
selected-column flags are nonzero; the remaining FACE-2 task is to show
that the actual Ferrers prefix decomposes only through these leading
flags and the two already-controlled boundary exchanges.

The purely algebraic Wronskian cancellation (3.2)--(3.4) and the strict
endpoint sign implication in Section 4 are independently checked in
`lean_checks/Face2ChristoffelCheck.lean`.
