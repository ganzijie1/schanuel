# The endpoint secondary window is only about one

## Status

`THEOREM` for the target theta parameters and the sharp absolute spectral
constants.  `FORMAL LEDGER` for their comparison with the raw Kummer
constant, because the relevant primitive lattices and local comparison
indices have not yet been identified to quadratic precision.

## 1. Exact target parameters

Choose the branch

\[
 \tau_b=1+1.170159377303134\ldots i,
 \qquad \lambda(\tau_b)=-\frac12.
\]

Then

\[
 a_b=\pi\operatorname{Im}\tau_b
 =3.676164103264732877\ldots,
\]

and

\[
 X_b=\theta_3(\tau_b)^4
 =\frac{4K(-1/2)^2}{\pi^2}
 =0.812316993414849825\ldots.
\]

The identity `|X_b| Im(tau_b)=0.950540347...` agrees with the independent
Hodge calculation in Note 390.

## 2. Restored and unrestored spectral densities

For the algebraically reduced Euler-restored spectrum of Note 464,

\[
 A_{\rm rest}=\frac{15}{a_b|X_b|}
 =5.023088506328461357\ldots,
\]

so at `kappa=2`,

\[
 C_{\rm arch,rest}
 =4\log A_{\rm rest}+\frac{11}{2}
 =11.9561799393015493\ldots.
\]

Before Euler restoration, the odd-Moebius spectrum has

\[
 A_{\rm odd}=\frac{3}{a_b|X_b|}
 =1.00461770126569227\ldots,
\]

and

\[
 C_{\rm arch,odd}
 =4\log A_{\rm odd}+\frac{11}{2}
 =5.51842828956514780\ldots.
\]

Restoration multiplies `A` by five and changes the complex quadratic
constant by

\[
 4\log5=6.43775164973640\ldots.
\]

This consists of node dilation together with the change from odd to all
squarefree Moebius support.  It is a global rational change of the
determinant and must be charged at the finite places; it is not a new
adelic gain.

## 3. The narrow formal margin

Note 463 gives

\[
 V_n=4n^2\log n+C_6n^2+o(n^2),
 \qquad C_6\mathrel{\approx}-4.556.
\]

After removing the product-formula-neutral Euler block, the only
potentially meaningful bare comparison is

\[
 C_6+C_{\rm arch,odd}\mathrel{\approx}0.963.
\]

Thus the endpoint is not numerically dead, but its candidate buffer is
less than one times `n^2`.  Comparing `C_6` directly with the restored
constant would falsely count the neutral `4 log 5` as a gain.

## 4. What must fit inside the window

On one common primitive metrized Fitting line the decision would have the
form

\[
 C_6+C_{\rm arch,odd}
 -(C_H+C_B+C_E+C_{\rm irr}+C_{\rm rect})>0,
\]

where the losses respectively measure integral Hasse evaluation,
Bernoulli tropical normalization, local Euler restoration, irregular
branches, and the rectangular source/quotient metric.  None currently has
a proved sharp quadratic constant; the general Bernoulli bound is much
larger by Note 469.

The natural restored spectrum also has outer nodes of modulus greater
than one.  The contraction used in the infinite-column Hardy argument
requires a spectral rescaling; returning to the natural metric cancels
that change for square minors but adds a column-energy comparison for a
rectangular source.  This belongs to `C_rect` and cannot be discarded.

`SECONDARY-WINDOW TEST.`  The sharp complex calculation has reduced the
endpoint question to a concrete but fragile inequality.  Any unresolved
positive loss exceeding approximately `0.963 n^2` closes the current
endpoint route.  Even a favorable inequality must still factor by theta
level to supply the graded `D^3 log D` correction required by Note 401.

