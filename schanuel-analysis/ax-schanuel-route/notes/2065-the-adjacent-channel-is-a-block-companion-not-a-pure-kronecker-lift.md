# Note 2065. The adjacent channel is a block companion, not a pure Kronecker lift

## 1. Correction to the proposed lifting step

The fixed matrix of Note 2064 is genuinely nonsingular, but it is not yet a
literal outer tensor factor of the matrix at `N=p^2`.  Write

\[
 j=sp^2+up+r,
 \qquad 0\le r,u<p,
\]

and let `J_m e_i=e_{i+1}` for `i<m-1`, while

\[
 C_p=e_0e_{p-1}^{,t}.
\]

On the 59 macro blocks the exact one-step successor is

\[
 \Sigma=I_{59}\otimes I_p\otimes J_p
       +I_{59}\otimes J_p\otimes C_p
       +J_{59}\otimes C_p\otimes C_p.                 \tag{1.1}
\]

For the source mask

\[
 H=\mathop{\rm diag}(1^{24},(-1)^{35}),
\]

the adjacent `D` channel therefore contains

\[
 \boxed{\Sigma_H
 =H\otimes K_{p^2}+J_{59}H\otimes C_{p^2}},            \tag{1.2}
\]

where

\[
 K_{p^2}=I_p\otimes J_p+J_p\otimes C_p,
 \qquad C_{p^2}=C_p\otimes C_p.                       \tag{1.3}
\]

Here `rank K_(p^2)=p^2-1` and `rank C_(p^2)=1`.  These
operators are linearly independent and remain so after either Pascal gauge.
Thus (1.2) cannot be replaced by one outer matrix tensored with one inner
matrix.

The jump itself is visible in the exact commutator

\[
 J_{59}H-HJ_{59}=2e_{24}e_{23}^{,t}.                 \tag{1.4}
\]

Consequently the corner carry `24p^2-1 -> 24p^2` hits precisely the sign
interface.  The other terminal transitions `47 -> 48` and `58 -> 59` must
also be retained when the selected 48 macro rows are separated from the full
59-row beta window.

## 2. The row-side normal form is kernel transversality

After reindexing the adjacent channel, the two signs produce

\[
 Q_d^+=tP_d+D_d=tE\,U_d(1/t),
 \qquad
 Q_d^-=tP_d-D_d=-tE\,U_{d-2}(1/t).                   \tag{2.1}
\]

The jump swaps these two highly overlapping `U`-flags.  It does not split the
rows into complementary orthogonal flags.  If the two filtered rectangular
blocks are denoted by `H_+` and `H_-`, the correct full-rank condition is

\[
 \boxed{\ker H_+^t\cap\ker H_-^t=0}.                 \tag{2.2}
\]

Note 2064 proves the fixed outer instance of this transversality; it does not
give a positive Gram proof at all digit levels.

There is a second, independent obstruction to a pure `24+24` splitting.
Partition the `59 x 48` outer beta matrix as

\[
 W=\binom{W_+}{W_-},\qquad W_+\in\mathbf Q^{24\times48},
 \quad W_-\in\mathbf Q^{35\times48}.                 \tag{2.3}
\]

Strict total positivity gives

\[
 \mathop{\rm rank}W_+=24,\qquad \mathop{\rm rank}W_-=35. \tag{2.4}
\]

Choosing the 24-dimensional kernel of `W_+` gives 24 pure negative-segment
columns.  On a complementary 24-space, `W_+` is invertible; the pure negative
columns can eliminate only 24 of the 35 negative directions.  Hence an
unavoidable rank-11 cross correction remains.  At two-digit scale its rank is
at most `11p^2`.  This correction is already included in the exact 48 by 48
certificate and must not be discarded during lifting.

## 3. The precise next theorem

The deepest row-side expression has the schematic form

\[
 P_{\rm out}\otimes I_{p^2}
 +(HD_{\rm out})\otimes K_{p^2}
 +(J_{59}HD_{\rm out})\otimes C_{p^2},               \tag{3.1}
\]

composed with the beta factor `W tensor P_p tensor P_p` and the normalized
derangement/smoothing digit gauges.  The next theorem is therefore an
iterated digit--Schur statement, not a Frobenius tensor identity:

> Eliminate the nilpotent `K_(p^2)` chain while retaining the corner
> `C_(p^2)`, the rank-`11p^2` macro correction, and all three macro
> boundaries.  Prove that the resulting outer closure Schur quotient is,
> up to diagonal units, the fixed matrix `B^(24)` of Note 2064.

An entrywise Frobenius shortcut is false (for example the normalized
`Q_(2p^2)` at a multiple of `p^2` does not equal the corresponding base
`Q_2` entry).  The 48 outer directions have to arise successively as
confluent Schur quotients after the low digits are removed.

Finally, this theorem should first be proved on the common core.  On that
core the factorial endpoint appears only after roughly `57p` normalized
layers, later than the required 48 outer layers.  In the moving tail its
smallest monomial has exponent `19p^2`, so

\[
 v_p((19p^2)!)-v_p((2p^2)!)=17p+17,                 \tag{3.2}
\]

and the factorial endpoint contaminates the outer process from about layer
18.  The tail therefore requires a separate Schur complement and cannot be
covered by the pure derangement certificate.

## 4. Status

This note removes the last ambiguous tensor claim.  The beta transform and
the fixed one-jump certificate remain valid.  What is still open is the
block-companion elimination theorem in Section 3, followed by the tail
Schur complement, negative energy, and paired content estimates.

