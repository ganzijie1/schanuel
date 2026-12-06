# A shifted-positivity target for exact packet lifting

The parameterized minor experiment suggests a stronger way to prove exact
packet lifting at the actual specialization (t=2).

For the canonical cumulative packet rows selected at (t=2), write the exact
minor as Δ_N(t).  In the computed cases it has the form

\[
 \Delta_N(t)=\pm t^{e_N}P_N(t),
\]

and the coefficient list of (P_N(t+2)) has one sign.  Therefore

\[
 \Delta_N(t)\ne0\qquad(t\ge2).
\]

Examples from the exact symbolic computation are:

\[
\begin{aligned}
\Delta_{\mathrm{transition},s=2}(t)&=
 \frac{t^{29}(2t-1)(6t-1)}{1728},\\
P_{\mathrm{square}_2,s=3}(t)&=
540t^4-1008t^3+501t^2-62t+1,
\end{aligned}
\]

and (P_{\mathrm{square}_2,s=3}(t+2)) has coefficients
\((540,3312,7413,7126,2457)), all positive.  The full (s=2) cumulative
packet list also has one-sign shifted coefficients (with the expected overall
determinant signs).

This motivates the following exact lifting lemma:

> **Shifted-positivity lemma.** For every cumulative packet (N), the
> canonical exact Toeplitz/Ferrers minor factors as
> (\pm t^{e_N}P_N(t)), where (P_N(t+2)) has nonnegative coefficients and
> at least one positive coefficient.

The lemma would immediately imply all packet borders are nonzero at (t=2),
and hence close the local relative-shear induction.  It is not yet proved:
the current evidence covers the first packet levels through (s=3), while
larger exact determinants require a structural total-positivity or
nonintersecting-path argument.  In particular, a finite numerical rank check
must not be mistaken for this polynomial statement.

