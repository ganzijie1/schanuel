# Note 1573. Reversible minor windows transport Bezout height linearly

Note 1570 reduces the terminal Fitting problem to a possible reversible
recurrence among adjacent maximal minors.  This note records the corresponding
height statement.  It is conditional on constructing that recurrence for the
Ferrers matrix, but shows that the passage from one anchor Bezout certificate
to all terminal windows creates no new polynomial height exponent.

## 1. Companion transport

Let \(A=\mathbf Z[1/M]\), and suppose a sequence \((\Delta_j)\) satisfies

\[
 \Delta_{j+s}=u_j\Delta_j+\sum_{k=1}^{s-1}a_{j,k}\Delta_{j+k},
 \qquad u_j\in A^\times .                                      \tag{1.1}
\]

Write \(w_j=(\Delta_j,\ldots,\Delta_{j+s-1})^t\).  Then

\[
 w_{j+1}=C_jw_j,
\]

where \(C_j\) is the usual companion matrix, with superdiagonal identity and
last row \((u_j,a_{j,1},\ldots,a_{j,s-1})\).  Since

\[
 \det C_j=(-1)^{s-1}u_j\in A^\times,                            \tag{1.2}
\]

both \(C_j\) and \(C_j^{-1}\) lie in \(\operatorname{GL}_s(A)\).  Hence all
window ideals \((\Delta_j,\ldots,\Delta_{j+s-1})\) are equal, recovering the
reversible-window lemma of Note 1570.

More explicitly, put \(P_j=C_{j-1}\cdots C_0\).  If a row \(q_0\in A^{1\times
s}\) is an anchor certificate

\[
 q_0w_0=g,                                                       \tag{1.3}
\]

then

\[
 q_j=q_0P_j^{-1},\qquad q_jw_j=g.                               \tag{1.4}
\]

Thus the certificate is transported constructively; no new gcd or selection
of a prime-dependent minor is required.

## 2. Adelic height bound

For a rational matrix \(X\), use the adelic sup-operator height

\[
 h_{\rm op}(X)=\sum_v\log\max(1,\lVert X\rVert_v),               \tag{2.1}
\]

with the standard normalized absolute values.  At an archimedean place,

\[
 \lVert XY\rVert_v\le s\lVert X\rVert_v\lVert Y\rVert_v,
\]

whereas the ultrametric inequality removes the factor \(s\) at finite
places.  Consequently

\[
 h_{\rm op}(XY)\le h_{\rm op}(X)+h_{\rm op}(Y)+\log s.           \tag{2.2}
\]

If \(h_{\rm op}(C_i^{-1})\le B\) for \(0\le i<j\), iteration and (1.4) give

\[
 \boxed{h_{\rm op}(q_j)\le h_{\rm op}(q_0)+j(B+\log s)+\log s.} \tag{2.3}
\]

The harmless final \(\log s\) accommodates row-by-matrix multiplication.
All finite-place support remains among the primes dividing \(M\), because
every inverse companion matrix lies in \(\operatorname{GL}_s(A)\).

Therefore a terminal diagonal of \(J=O(D)\) steps, recurrence order
\(s=O(D^{1/3})\), and inverse-step height \(B=O(D\log D)\) transports an
anchor certificate with additional height \(O(D^2\log D)\).  If instead
\(B=O(\log D)\), the extra cost is only \(O(D\log D)\).  In either case the
transport itself does not produce the present unconditional
\(O(D^6\log D)\) Newton height.

## 3. Exact remaining input

This lemma does **not** construct (1.1).  To close the terminal arithmetic
gate one still needs, uniformly in \(D\), after the full Newton and Bockstein
reductions:

1. a recurrence of order \(s=O(D^{1/3})\) whose endpoint \(u_j\) is a unit in
   \(\mathbf Z[1/D!]\);
2. an explicit bound for \(h_{\rm op}(C_j^{-1})\);
3. one anchor window whose maximal-minor ideal is \(D\)-smooth, together with
   an effective anchor Bezout certificate.

Once these are available, (1.4)--(2.3) simultaneously give all-prime rescue
and a global height bound.  The finite \(D=45,p=59\) certificate of Note 1570
checks the anchor phenomenon at the first hidden resonance, but does not prove
any of the three uniform inputs above.

`tools/check-reversible-window-bezout-transport.py` verifies the companion
inverse, equality of sliding ideals, and explicit certificate transport on
exact integer recurrences.
