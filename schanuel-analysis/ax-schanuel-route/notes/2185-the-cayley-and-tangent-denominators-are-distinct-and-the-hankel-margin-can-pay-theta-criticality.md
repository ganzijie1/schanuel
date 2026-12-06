# Note 2185. The Cayley and tangent denominators are distinct, and the Hankel margin can pay theta criticality

## 1. Two independent arithmetic parameters

The combined construction contains two denominators with different
origins.

1. A rational approximation (p/Q_\tau) to the tangent slope.  Clearing
   the (K) theta rows costs (Q_\tau^K), while the selected tangent
   determinant gains (Q_\tau^{-2K}), leaving (Q_\tau^{-K}).
2. A Cayley truncation order (N), whose algebraic shift kernels carry
   powers of (E+I) and odd-lcm denominators (D_N).  Hankel/Cauchy
   content recovers powers of (D_N).

There is no general equality (Q_\tau=D_N).  More importantly, a rank-(d)
period update identity such as

\[
 D_N^{m-d}\mid\det(D_NC+A_NUV^t)                    \tag{1.1}
\]

recovers Cayley denominators only.  It does not reduce the saturated
kernel covolume of the primitive theta rows ((Q_\tau,p)).

Thus Notes 2178 and 2182 must not be read as proving a theta--Smith gain.
Such a gain still requires the genuinely asymmetric mod-(Q_\tau) rank
drop of Note 2177.  Note 2176 rules it out for separable convolution.

## 2. The theta block is critical, not fatal

For (K) theta levels, Note 2173 gives after visible row clearing

\[
 \log|\text{theta factor}|\le-K\log Q_\tau+O(K).      \tag{2.1}
\]

Note 2174 gives the exact primitive completion cost

\[
 \log\operatorname {covol}(\ker R_K)
 =K\log Q_\tau+O(K).                                 \tag{2.2}
\]

Hence the two leading terms cancel.  Including basis sorting and a
saturated reduced basis leaves at worst

\[
 O(K\log K)+O(K)                                     \tag{2.3}
\]

provided the theta block is completed once, not independently at every
column.  The theta construction is therefore degree-neutral at the main
scale.  It preserves the fixed relation and its tangent factor but supplies
no strict product-formula surplus by itself.

## 3. The Hankel block has an independent strict surplus

Note 2168 proves for the symmetric product-moment Hankel block

\[
 \log|Q_{m,n}^{(\ell)}(\log2)|
 \le-\ell\mu(\lambda)m^2+o(m^2),\qquad n=\lambda m+O(1), \tag{3.1}
\]

where

\[
 \mu(\lambda)=
 (2\log(1+\sqrt2)-1)\lambda
 +2\log(1+\sqrt2)-\tfrac32                         \tag{3.2}
\]

and

\[
 \boxed{\mu(\lambda)\ge\mu_0
 =2\log(1+\sqrt2)-\tfrac32
 =0.262747\ldots>0.}                                \tag{3.3}
\]

This bound already includes every column lcm.  It is independent of
(Q_\tau).

Combining (2.3) and (3.1), a sufficient scale condition is

\[
 K\log K=o(m^2).                                     \tag{3.4}
\]

In particular the natural positive-density choice

\[
 K=\kappa m+O(1)                                     \tag{3.5}
\]

costs only (O(m\log m)) after the exact theta cancellation, while the
Hankel block retains the strict (-\ell\mu_0m^2) term.

If the confluent Jordan transition of Note 2183 has thickness (r), its
height (O(r^2h(\alpha)+r^2\log r)) is also harmless whenever

\[
 r^2(h(\alpha)+\log r)=o(m^2).                       \tag{3.6}
\]

For fixed algebraic bases, (r=o(m/\sqrt{\log m})) suffices.

## 4. Revised all-place target

The strictness source and the geometric source should no longer be forced
to be the same block.

* The **theta/Ferrers block** carries the fixed relation, exact sign,
  tangent multiplicity and eventual exceptional-intersection meaning.  It
  is allowed to be critical after saturated completion.
* The **Cayley product-Hankel block** supplies the strict quadratic
  all-place surplus after its own lcms are cleared.
* The **labelled complement** retains the Chudnovsky collision estimate and
  contributes no positive quadratic loss beyond its published ledger.

The remaining theorem is therefore exactly HRP from Note 2168, strengthened
by a fixed-kernel requirement:

> **FKHRP.**  In one kernel-adapted conjugate-tuple minor, realize a
> principal/fixed-Ferrers product-Hankel block of order (m), retain a
> (K=O(m)) theta block built from the fixed least relation, and arrange
> the complement with total transition height (o(m^2)).

FKHRP plus (3.1)--(3.5) forces the algebraic determinant to vanish for all
sufficiently large admissible orders.  Because the relation vector is
fixed, Note 2184 then converts the infinite zero sequence into tangent
vanishing and the Ax--Schanuel/arity descent.

This route does not need CTCD.  CTCD would provide additional margin, but
the already proved Hankel margin is quantitatively sufficient if FKHRP is
an exact row/column realization.

Run

    python tools/check-note2185-two-denominator-ledger.py

