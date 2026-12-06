# The even Legendre penalty survives symmetrization at double rate

## The parity question left by note 329

The Calegari--Dimitrov--Tang realization of the target uses the Legendre
parameters (a=3) and (b=2).  Their general integrality statement only
places the even-parameter series in (mathbb Z[1/2][[x]]).  It was still
possible that exact two-adic cancellation, especially after the
(Y_0(2)) symmetrization, reduced the exponential penalty.

It does not.

## Exact denominator of the even Legendre coefficients

Write

\[
A(2,x)=\frac1{\sqrt{1-4x+x^2}}
=\sum_{n\ge0}P_n(2)x^n,
\]

where (P_n) is the Legendre polynomial, and let (s_2(n)) denote the
number of ones in the binary expansion of (n).

**THEOREM.**  For (n\ge2), in lowest terms,

\[
v_2\bigl(\operatorname{den}P_n(2)\bigr)
=n-s_2(n)-\mathbf1_{n\text{ odd}}.
\]

In particular the exponential denominator rate is exactly (2^n), up to
a subexponential binary-digit factor.

To prove this, use

\[
2^nP_n(2)=
\sum_{k=0}^{\lfloor n/2\rfloor}
(-1)^k2^{n-2k}
\frac{(2n-2k)!}{k!(n-k)!(n-2k)!}.
\]

For (n=2r), put (k=r-j).  The two-adic valuation of the (j)-th
term is

\[
2j+s_2(r-j)+s_2(j).
\]

The (j=0) term has valuation (s_2(r)=s_2(n)), and every (j>0)
term has strictly larger valuation because
(s_2(r)\le s_2(r-j)+s_2(j)).

For (n=2r+1), the corresponding valuation is

\[
2j+2+s_2(r-j)+s_2(j).
\]

Again the unique minimum is at (j=0), now equal to
(s_2(r)+2=s_2(n)+1).  Subtracting these numerator valuations from the
initial factor (2^n) gives the formula.

## Symmetrization doubles the rate per y-degree

Let

\[
P_A(x)=A(3,x)\star A(2,x)
=\sum_{m\ge0}P_m(3)P_m(2)x^m
\]

and use the paper's invariant coordinate

\[
y=x+\frac{x}{x-1}=\frac{x^2}{x-1}.
\]

The symmetrized homogeneous solution is

\[
G_A(y)=P_A(x)+P_A\left(\frac{x}{x-1}\right).
\]

If (w=x/(x-1)), then (x+w=xw=y).  Hence the power sums
(S_m=x^m+w^m) satisfy

\[
S_0=2,\qquad S_1=y,\qquad
S_m=yS_{m-1}-yS_{m-2}.
\]

Their exact coefficient formula is

\[
[y^n]S_{n+j}
=(-1)^j\frac{n+j}{n}\binom nj,
\qquad 0\le j\le n.
\]

Also (P_m(3)) is odd for every (m).  One convenient identity is

\[
P_m(3)=\sum_{k=0}^m\binom mk\binom{m+k}{k};
\]

the (k=0) term is one, while every (k>0) term contains the even
central binomial coefficient (inom{2k}{k}).

Combining the preceding coefficient formula with the exact denominator of
(P_{n+j}(2)) gives the binary-carry inequality

\[
\begin{aligned}
&v_2\bigl(\operatorname{den}P_{n+j}(2)\bigr)
-v_2\left(\frac{n+j}{n}\binom nj\right)\\
&\hspace{35mm}\le 2n-s_2(n)-2,
\qquad 0\le j<n.
\end{aligned}
\]

This follows directly after substituting
(v_2(q!)=q-s_2(q)); each carry in (j+(n-j)=n) decreases the digit sum
by one, and the trailing-zero contribution of (n+j) accounts for the
remaining parity term.

For (j=n), the coefficient is (2(-1)^n) and its denominator exponent
is exactly

\[
2n-s_2(n)-1.
\]

It is therefore the unique lowest-valuation contribution to
([y^n]G_A), so it cannot cancel with the earlier terms.

**THEOREM.**  For every (n\ge2),

\[
\boxed{
v_2\bigl(\operatorname{den}[y^n]G_A(y)\bigr)
=2n-s_2(n)-1.}
\]

The script `check-cdt-target-denominators.py` independently generates the
Legendre recurrence and the power-sum symmetrization over exact rational
numbers.  It is a finite verification aid; the binary-valuation argument
above proves the formula for all (n).

## Consequence for the holonomy route

The even parameter contributes an asymptotically sharp factor (4^n) in
the symmetrized (y)-coordinate.  Equivalently, clearing the parity
denominators by rescaling consumes a factor four in conformal radius.
This is in addition to the two least-common-multiple layers already
present in the logarithm product.

Moreover, specializing the hypothetical relation to the product alone
does not change the homogeneous monodromy difference used in the
functional-independence proof:

\[
\Delta=\widehat G-G
\]

still reduces to the same fourth-order solution (G_A).  The ten
derivative/integral functions built from (G), together with the seven
universal functions, therefore do not automatically collapse to a smaller
packet.  A smaller packet would in any event make a dimension
contradiction harder unless it carried a substantially lower denominator
rate.

**BARRIER.**  Neither exact two-adic cancellation nor the product-only
specialization removes the target deficit.  Any continuation of this
route must instead improve the analytic covering/holonomy inequality for
the actual nonseparated puncture set, or construct a different arithmetic
model of (log3) that avoids an even Legendre parameter.
