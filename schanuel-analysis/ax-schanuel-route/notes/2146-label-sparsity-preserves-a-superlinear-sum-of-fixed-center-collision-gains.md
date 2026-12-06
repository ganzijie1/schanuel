# Note 2146. Conditional label aggregation, and why tuple labels do not satisfy its fixed-center hypothesis

## 1. Center and label counts

Assume conditionally that every label block shares one fixed-center Weyl
recurrence.  The conjugate-tuple layout used in Note 2129 has, at scale \(Q\),
\[
M_Q\ge aQ^\rho                                      \tag{1.1}
\]
centers and at most
\[
C_Q\le bQ^{\rho-1}                                  \tag{1.2}
\]
labels, for fixed \(a,b>0\).  Let \(m_\mu\) be the number of centers
carrying label \(\mu\).  Then
\[
\sum_\mu m_\mu=M_Q.                                  \tag{1.3}
\]
Under the additional fixed-center hypothesis, Notes 2144--2145 would apply
to each entire label block.

## 2. Convex aggregation

Put
\[
p=1+{1\over n-1}={n\over n-1},\qquad
\kappa_d={n-1\over n}
\left({(n-1)!\over d}\right)^{1/(n-1)}.              \tag{2.1}
\]
The local quotient collision law is
\[
W_\mu(m_\mu)\ge\kappa_d m_\mu^p-O(m_\mu).           \tag{2.2}
\]
By convexity,
\[
\sum_\mu m_\mu^p\ge C_Q\left({M_Q\over C_Q}\right)^p
=M_Q^pC_Q^{1-p}.                                     \tag{2.3}
\]
Using (1.1)--(1.2) gives
\[
\boxed{
\sum_\mu W_\mu(m_\mu)
\ge \kappa_d a^p b^{-1/(n-1)}
Q^{\rho+1/(n-1)}-O(Q^\rho).}                        \tag{2.4}
\]
Thus, **under that extra hypothesis**, the fixed-center gain would remain
strictly superlinear after all labels are combined.

For the critical two-logarithm case,
\[
\boxed{
\sum_\mu W_\mu(m_\mu)
\ge {a^2\over2db}Q^{\rho+1}-O(Q^\rho).}              \tag{2.5}
\]
The average block size is \(\asymp Q\); label proliferation does not reduce
the quadratic local collision to a linear global term.

## 3. The hypothesis fails for the actual tuple labels

Proposition 10.4 and Lemma 12.1 of arXiv:2611.39117 give
\[
Y_c=Y^0_{\mu(c)}+s_cL,
\]
with \(s_c\) varying among centers with the same label.  Lemma 12.2 groups
rows by \((\mu(c),a)\), not by \((\mu(c),s_c,a)\).  The fixed-center
recurrence of Note 2144 has coefficients \(s_c^{d-|\alpha|}\), so it is
not common to the whole \((\mu,a)\)-group.

Consequently (2.4)--(2.5) are a valid convex aggregation lemma but do not
apply directly to the reference determinant.  Uniform homogenization adds
the \(S\)-variable and loses the claimed dimension drop, as already warned
in Note 2144.

## 4. Conditional consequence for the all-place ledger

All costs of order \(O(M_Q\log Q)=O(Q^\rho\log Q)\) are now lower order
than (2.4).  In particular, bounded-degree factorial normalization,
sorting signs, a bounded logarithmic cost per matrix entry, and one
polylogarithmic overhead per label cannot consume the gain.

The costs that still require exact constants are those capable of living at
the same scale \(Q^{\rho+1/(n-1)}\):

1. the Pluecker height of the kernel-adapted completion when entry heights
   themselves grow with the interpolation radius;
2. the nonarchimedean denominator of the mixed polynomial-exponential
   columns;
3. the ordinary conjugate-tuple collision/label loss already present in the
   reference determinant;
4. the analytic coefficient constants \(C_c,R_c\) in Note 2145.

These conclusions apply only after a construction supplies genuinely
fixed-center blocks of sufficient multiplicity and bounded Weyl-module
thickness.  Note 2147 audits the second requirement.

## 5. Precise next target

Let \(G_{\rm quotient}\) be the leading constant in (2.4), and let
\(C_{\rm Pl},C_{\rm fin},C_{\rm label},C_{\rm tail}\) be the normalized
same-scale costs of the four items above.  The required global theorem is
\[
\boxed{
G_{\rm quotient}>
C_{\rm Pl}+C_{\rm fin}+C_{\rm label}+C_{\rm tail}.}   \tag{4.1}
\]
All lower-order terms are already harmless.  Establishing (4.1) for the
separated-weight interpolation parameters would complete the nonlinear
LVLI bridge; it would then feed the Ax-minimal-counterexample reduction.

This note proves the conditional convex exponent and records why the actual
label blocks do not meet its hypothesis.  It does not prove (4.1).

Run `python tools/check-note2146-label-sparse-collision.py`.
