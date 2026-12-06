# The moment cone retains the resonance as a second Bockstein but overpays the Vandermonde index

Transport the node saddle cone of Note 2360 to the integral interpolation
lattice.  Let `V=V_2 tensor V_3` be the bivariate evaluation matrix and put
`H=DV`.  The symmetric moment cone is
\[
 \mathcal B_{\rm mom}=
 \begin{pmatrix}
 V^tWV&H^t\\H&0
 \end{pmatrix}.                                    \tag{1}
\]
It satisfies the exact congruence
\[
 \mathcal B_{\rm mom}
 =\operatorname{diag}(V^t,I)
  \mathcal B_{\rm node}
  \operatorname{diag}(V,I),                         \tag{2}
\]
and hence
\[
 \det\mathcal B_{\rm mom}
 =(\det V)^2\det\mathcal B_{\rm node}.             \tag{3}
\]

## 1. First exact Bockstein profile

Take `M=3`, so both axes have four power nodes.  At `p=7`, the 2-axis has
the collision `2^1=2^4 mod 7`; at `p=13`, the analogous collision occurs on
the 3-axis.  In either case exact computation gives
\[
 v_p(\det V)=4,qquad
 v_p(\det\mathcal B_{\rm node})=1,qquad
 v_p(\det\mathcal B_{\rm mom})=9.                  \tag{4}
\]
Moreover
\[
 \nullity_p(V)=4,qquad
 \nullity_p(\mathcal B_{\rm mom})=8.               \tag{5}
\]

Eight Smith invariants are therefore divisible by `p`, while their total
valuation is nine.  Necessarily the valuation profile is
\[
 \underbrace{1,\ldots,1}_{7\text{ times}},2.         \tag{6}
\]
The extra node-boundary factor has not created a ninth first-order kernel;
it has lifted one collision invariant from `p` to `p^2`.  This is exactly
the mixed Bockstein behavior predicted by the local jet in Note 2355.

## 2. Scale obstruction of the symmetric model

The favorable local behavior does not make (1) the final auxiliary
determinant.  The tensor evaluation matrix has
\[
 \det V=(\det V_2)^{M+1}(\det V_3)^{M+1},           \tag{7}
\]
whose logarithmic height is of order `M^4`.  The original resonance/Cauchy
ledger is only cubic.  Thus the symmetric moment cone imports two complete
Vandermonde comparison indices and overpays the interpolation height.

After dividing both comparison indices in (3), only the axis-boundary
determinant of Note 2360 remains, which is quadratic and cannot provide the
needed cubic primitive surplus.

## 3. Required derived cancellation

The companion comparison must occur in a genuine complex with evaluation
lattices in adjacent even and odd degrees, so that their determinant-line
contributions cancel except on a Ferrers boundary.  The acceptance condition
for the next complex is:

- retain the promoted `p^2` profile (6);
- cancel the bulk `M^4` Vandermonde exponent;
- leave the cubic resonance-versus-Cauchy ledger of Notes 2348 and 2357.

This is now a precise determinant-line problem.  A Gram/moment determinant
cannot satisfy it; an alternating mapping cone or torsion determinant is
required.

Checker: `tools/check-note2361-moment-cone-bockstein.py`.
