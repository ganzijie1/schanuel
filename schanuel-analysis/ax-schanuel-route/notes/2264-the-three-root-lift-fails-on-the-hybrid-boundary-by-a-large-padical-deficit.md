# The three-root lift fails on the hybrid boundary by a large p-adic deficit

Take the best low-height operator from Note 2263 in integer form,
\[
 P(E)=(E-1)(2E-1)(3E-1)=6E^3-11E^2+6E-1.
\]
Apply `P(E)^n` to the rows of the hybrid matrix whose diagonal is
`c-R_i`, `c=log(2)log(3)`, and whose off-diagonal part is the rational cross
kernel. The determinant is an exact polynomial `Q_n(c) in Q[c]` of degree
`n`.

Exact symbolic elimination for `n=1,...,6` gives the following common
denominator rates after the polynomial coefficients have already been fully
reduced:
\[
 \frac{\log L_n}{n^2}=
 10.46,11.95,12.38,12.72,12.76,13.10.
\]
The integer contents of `L_n Q_n` are all one. At `n=6`, the main prime
contributions to `log(L_n)/n^2` are approximately
\[
 2.27\quad(p=2),\qquad 6.32\quad(p=3),
\]
with the remaining primes contributing about `4.51`.

On the analytic side, clearing the height six of the monic three-root
operator leaves only the provisional decay
\[
 \frac1{n^2}\log|\det|\simeq-0.093.
\]
Thus this construction misses by roughly thirteen units in the quadratic
exponent. This is not a close constant optimization, and the content-one
calculation rules out recovery by a single omitted common divisor.

The failure is specifically the **hybrid diagonal splice**: it preserves
rationality under the irrationality hypothesis, but it does not preserve the
common digit structure between the target diagonal and the cross-kernel
interior. A viable Catalan-style determinant must derive both from one
integral/confluent kernel before reduction modulo primes. The rank-five
cross-kernel remains useful, but the manually inserted diagonal target is
not the arithmetic completion.
