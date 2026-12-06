# The second CDT boundary cannot be removed by a rational scalar column

Assume for contradiction that
\[
 q=\eta_3\eta_2={1\over4}\log2\log3\in\mathbb Q.     \tag{1}
\]
Then the CDT coefficient sequence
\[
 P_{32,n}=v_n(3)v_n(2)-q,u_n(3)u_n(2)               \tag{2}
\]
is rational.  Note 2339 shows that it crosses the innermost Hadamard
singularity but stops at the second one.  This note identifies the exact
amplitude left there.

## 1. The residual amplitude is `eta_3`

Set
\[
 e_a(n)=v_n(a)-\eta_a u_n(a),
\]
and introduce the two cross branches
\[
 P_{b,n}=u_n(3)e_2(n),\qquad P_{a,n}=e_3(n)u_n(2).   \tag{3}
\]
The exact decomposition is
\[
 P_{32,n}=\eta_3P_{b,n}+\eta_2P_{a,n}+e_3(n)e_2(n). \tag{4}
\]
At the second singularity only `P_b` survives at leading order:
\[
 {P_{32,n}\over P_{b,n}}\longrightarrow\eta_3
 ={1\over2}\log2,                                   \tag{5}
\]
while `P_a/P_b` and the double-error term are exponentially smaller.
The checker verifies (5) to more than thirty decimal places by level 80.

Thus cancellation by a scalar multiple of the normalized second-boundary
branch would require the multiplier `-eta_3`.  It cannot be rational:
`log 2` is transcendental by Lindemann--Weierstrass.  In particular, the
rationality hypothesis (1) makes the **whole** sequence (2) rational but does
not rationalize its surviving local boundary amplitude.

## 2. A constant rational filter cannot select that boundary root

The exponential rate of the residual branch is
\[
 \rho={3+2\sqrt2\over2+\sqrt3}.
\]
Its minimal polynomial over `Q` is
\[
 \boxed{x^4-24x^3+50x^2-24x+1}.                     \tag{6}
\]
The four roots of (6) are exactly the four Hadamard singularity products
\[
 {1\over\alpha_3\alpha_2},quad {\alpha_2\over\alpha_3},quad
 {\alpha_3\over\alpha_2},quad \alpha_3\alpha_2.    \tag{7}
\]
Hence any constant-coefficient filter `R(E)` with `R in Q[x]` and
`R(rho)=0` is divisible by (6).  It acts on all four Galois-conjugate modes;
it cannot remove only the offending middle boundary while retaining the
outer anchor.  This is an exact scalar-filter no-go, not a numerical energy
estimate.

## 3. Required replacement

The next object must carry at least two columns.  One column is the rational
global sequence (2).  A second, geometrically normalized flattening/deck
column must encode the local amplitude `eta_3` through monodromy, so that an
integral **matrix** boundary map can cancel it without inserting `eta_3` as
a scalar coefficient.  Notes 2330--2331 supply exactly the candidate second
column: its mixed four-corner boundary is the rational Tate anchor `T^2`.

What remains is now concrete: construct the two-column comparison map and
compute its Fitting minor in the monomial lattice.  The minor must retain the
Tate-square column after quotienting the second CDT boundary, and its content
must be compared with the `2^n` divided-power cost from the even parameter.

Checker: `tools/check-note2340-second-boundary-scalar-no-go.py`.
