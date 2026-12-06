# The target Hodge normalization does not rescue the Rankin--Cohen chain

## Restoring the theta period

The affine calculations in Notes 388--389 set (X=1).  At an actual
modular point this suppresses the Hodge norm contributed by the weight-two
theta generator

\[
X=\theta_3(s)^4.
\]

For a modular form of weight (2r), the pointwise Petersson/Hodge factor
is (\operatorname{Im}(s)^r).  A single transition from weight (2r) to
(2r+2) therefore contributes the invariant scalar

\[
\rho(s)=|\theta_3(s)^4|\operatorname{Im}(s).
\]

At the exact target (\lambda(s)=-1/2), choose

\[
s=i\frac{K(1-\lambda)}{K(\lambda)}
=1+1.170159377303134\ldots i.
\]

The theta inversion formula verifies (\lambda(s)=-1/2), and

\[
\boxed{
\rho(s)=0.95054034718707468868\ldots<1.
}
\]

Thus restoring the Hodge line gives a real contraction, but only about
five percent per weight step.

## The exact target trajectory

Start with

\[
\widetilde G_6=YE_4,
\qquad p_3(\lambda)=\lambda(\lambda^2-\lambda+1).
\]

At every stage apply the primitive operator (\mathcal R_r) and divide
the resulting integer polynomial by its full coefficient content:

\[
\mathcal R_rp_r=c_rp_{r+1},
\qquad p_{r+1}\ \text{primitive}.
\]

The Hodge-normalized endpoint ratio after (N) stages is exactly

\[
\mathcal H_N=
\rho(s)^N
\frac{|p_{3+N}(-1/2)|}{|p_3(-1/2)|}.
\]

All polynomial iterations and endpoint evaluations are performed over the
integers; only the fixed elliptic factor (\rho) is numerical.  The
computed logarithms are

\[
\begin{array}{c|c|c}
N&\log\mathcal H_N&(\log\mathcal H_N)/N\\ \hline
100&211.466\ldots&2.11466\ldots\\
200&495.056\ldots&2.47528\ldots\\
500&1456.935\ldots&2.91387\ldots
\end{array}
\]

They are checked in `check-target-hodge-trajectory.py`.

The derivative coefficients in (\mathcal R_r) grow linearly with (r).
After the finite contents are removed, their accumulated growth is much
larger than the fixed contraction (\rho^N).  The target endpoint
trajectory is therefore strongly expanding throughout the tested range.

**FINITE-RANGE THEOREM.** For the first 500 primitive Rankin--Cohen
stages starting at (\widetilde G_6), the exact target trajectory remains
nonzero and its Hodge-normalized absolute value grows by the amounts above.

**BARRIER.** The slight Hodge contraction at (\lambda=-1/2) cannot
compensate for the factorial-scale derivative growth of this natural
trajectory.  The first Rankin--Cohen candidate fails both in the bare
coefficient metric and in the direct target-point Hodge normalization.

**REVISED LIVE TARGET.** Any viable theta/Gauss--Manin construction must
cancel the linear-in-weight principal symbol before iteration.  This
points to a balanced higher Rankin--Cohen determinant or a Wronskian of
several adjacent weights, where the common derivative growth can cancel
between columns while the 2-primary Smith content remains.
