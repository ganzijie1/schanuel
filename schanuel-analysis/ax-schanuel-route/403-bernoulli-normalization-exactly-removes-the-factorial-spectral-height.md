# Bernoulli normalization exactly removes the factorial spectral height

> **Update (Note 436).**  The equality-scale asymptotic below would require
> signed noncancellation, but interpolation needs only the corresponding
> upper bound.  Absolute Cauchy--Binet and checkerboard node counting prove
> that upper bound unconditionally.  Exact nonvanishing remains separate.

## The primitive content has a closed formula

For even (k\ge6), put

\[
 R_k=\frac{(2^k-1)B_k}{2k}.
\]

Let (N_k) be the primitive odd boundary content of the global level-four
Eisenstein polynomial (G_k), and let (e_k) be the power of two used to
pass from the local theta generator to the global integral polynomial.
The tower formulas give, for every even (k\ge6),

\[
 \boxed{
 N_k=|\operatorname{num}R_k|,
 \qquad
 \operatorname{den}R_k=2^{v_2(k)+2},
 \qquad
 e_k=v_2(k)+3.}
\]

In particular,

\[
 2^{e_k}=2\operatorname{den}R_k.
\]

The denominator statement follows from von Staudt--Clausen: the
Bernoulli denominator has exactly one factor two and its numerator is
odd.  The exponent formula is the global theta-lattice calculation of
Note 374.  The identities are checked through weight 80 in
`check-eisenstein-spectral-normalization.py`.

Euler's Bernoulli formula gives the exact absolute value

\[
 N_k
 =2^{v_2(k)+2}\,
   \frac{(2^k-1)(k-1)!\zeta(k)}{(2\pi)^k}.
\]

Thus

\[
 \log N_k=k\log k-(1+\log\pi)k+O(\log k).
\]

This is precisely the factorial-scale Eisenstein height seen in the
primitive polynomial coordinates.

## Exact cancellation against the target spectrum

Let (q_b=-e^{-a_b}) be the negative nome corresponding to
(\lambda=-1/2), and put

\[
 a_b=3.676164103264732877\ldots.
\]

Let (X_b) be the nonzero theta period used to pass to the affine chart
(X=1).  Define the rectangular checkerboard sum

\[
 C_k(a)=\pi^k
 \sum_{\substack{m\ge1\\m\text{ odd}}}
 \sum_{\ell\in\mathbf Z}
 \left[
 (am+2\pi i\ell)^{-k}
 -(am+\pi i(2\ell+1))^{-k}
 \right].
\]

Combining the Lipschitz formula of Note 402 with the three boxed content
identities gives

\[
 \boxed{
 \frac{G_k(-1/2)}{N_k}
 =-X_b^{-k/2}
 \frac{C_k(a_b)}{(1-2^{-k})\zeta(k)}.}
\]

This is an exact identity, not an asymptotic comparison.  The checker
script verifies it directly from the theta q-expansion through weight 42.

The remaining denominator has the convergent Moebius expansion

\[
 \frac1{(1-2^{-k})\zeta(k)}
 =\sum_{n\ge1,\ n\text{ odd}}\frac{\mu(n)}{n^k}.
\]

Consequently the Bernoulli-normalized target sequence is, up to the
geometric factor (X_b^{-k/2}), a fixed signed discrete spectral power sum
on the nodes

\[
 \frac{\pi}{n(am+2\pi i\ell)},
 \qquad
 \frac{\pi}{n(am+\pi i(2\ell+1))}.
\]

The factorial growth has disappeared completely.  It is not merely
bounded by a block determinant; it cancels algebraically before the
Hankel determinant is formed.

## Hankel scale

On the subsequence (k=6+6j), the spectral nodes are raised to the (j)-th
power after taking sixth powers.  Their counting function is quadratic,
so the node of rank (r) has modulus (r^{-3+o(1)}).  The
Vandermonde-square scale of an (n\times n) block is therefore

\[
 \log|H_n|=-3n^2\log n+O(n^2),
\]

provided the leading signed spectral minors do not cancel.  Note 402
proves nonvanishing for the unnormalized positive moment block and gives
exact contraction data for the normalized block through size ten.  A
uniform signed noncancellation estimate remains to be proved before the
displayed asymptotic can be promoted to a theorem.

## Arithmetic implication

The exact cancellation explains why adjacent Wronskians were the wrong
block: they divide only by the von Staudt denominator and retain (N_k),
whereas the normalized Hankel block removes the complete factorial-scale
content coherently across weights.

**REDUCTION.** To decide the (m^3\log m) term at the critical wall, it is
enough to determine:

1. the exact denominator/Smith volume of the rational Hankel matrices
   ((G_{6+6(i+j)}(-1/2)/N_{6+6(i+j)})); and
2. a uniform noncancellation bound for the first (n) checkerboard spectral
   nodes.

All larger archimedean Eisenstein heights have already cancelled in the
boxed identity.  This makes the remaining problem genuinely secondary
and arithmetic, rather than another hidden (m^4\log m) height problem.
