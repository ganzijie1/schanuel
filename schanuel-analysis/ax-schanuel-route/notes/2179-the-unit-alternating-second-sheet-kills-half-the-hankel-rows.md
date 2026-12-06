# Note 2179. The unit-alternating second sheet kills half the Hankel rows

## 1. Exact rank decomposition of the toy packet

Use the monomial packet from Note 2167,

\[
 q_r=(\alpha_rq_*+Ix^r,Ia_r),\qquad
 r_k=(Ib_k,\beta_kq_*+Ix^k),
\]

and take the second-sheet correction to be
(gamma_r I^2x^{r+k}).  Put

\[
 h_{r+k}=\Phi(I^2x^{r+k}),\quad
 f_k=\Phi(q_*Ix^k),\quad g_r=\Phi(q_*Ix^r),\quad
 c_*=\Phi(q_*^2)-(e+\pi).
\]

The rational constant block of the affine determinant is exactly

\[
 C_{rk}=c_*\alpha_r\beta_k+\alpha_rf_k+g_r\beta_k
          +(1+\gamma_r)h_{r+k}.                       \tag{1.1}
\]

The first three terms have rank at most three.  All large-order rank must
therefore come from the row-weighted explicit Hankel block

\[
 \operatorname {diag}(1+\gamma_r)(h_{r+k}).           \tag{1.2}
\]

## 2. Why the original illustrative sign is not scalable

For the illustrative choice in Note 2167,

\[
 \gamma_r=(-1)^r,
\]

the Hankel multiplier is zero on every odd row.  Hence

\[
 \operatorname {rank}C_m\le \lceil m/2\rceil+3.       \tag{2.1}
\]

In particular (C_m) is necessarily singular for every (m\ge8),
independently of the boundary vectors (alpha,eta).  For the four
elementary boundary choices scanned here, degeneration occurs even earlier:
the one-hot family is identically singular from order four and every tested
family is singular by order six.

Thus the unit-alternating packet in the original checker proves only that a
second sheet can change the determinant.  It cannot be the infinite-order
irrationality packet.

## 3. The minimal rank repair and its numerical verdict

Two equally explicit repairs keep the second sheet signed while preserving
all Hankel rows:

\[
 \gamma_r=-2(-1)^r
 \quad\Longrightarrow\quad1+\gamma_r\in\{-1,3\},      \tag{3.1}
\]

or the uniformly negative choice

\[
 \gamma_r=-2
 \quad\Longrightarrow\quad1+\gamma_r=-1.             \tag{3.2}
\]

The exact scan through order six finds nonzero affine coefficients for all
four elementary boundary families under both repairs.  Hence the rank-one
period border of Note 2178 is genuinely scalable after this correction.

However, these raw monomial flags are not small.  After clearing all
rational denominators and primitive gcd, write the determinant as

\[
 A_m(e+\pi)+B_m
\]

and define

\[
 E_m={\log|A_m(e+\pi)+B_m|\over
          \log\max(|A_m|,|B_m|)}.                     \tag{3.3}
\]

Every nondegenerate repaired packet through order six has (E_m>0); the
best observed value is about (0.982592), still on the growing rather than
decaying side.  The rank-one content theorem removes the denominator wall,
but it does not by itself create analytic cancellation.

## 4. Correct next packet

The next search must therefore retain (3.1) or another nowhere-zero signed
row weight, while replacing the raw monomials by the high-contact
Catalan/Chebyshev Ferrers flags of Notes 2075 and 2143.  The objective is
not merely nonvanishing.  It is to make

\[
 -B_m/A_m\longrightarrow e+\pi
\]

fast enough that the primitive affine form tends to zero.  Note 2178
ensures that this optimization is no longer contaminated by an artificial
(Q^m) rational-approximation charge.

Run

    python tools/scan-note2178-two-sheet-cofactors.py

