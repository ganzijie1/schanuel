# Quadratic rectangular width removes simple irregular spikes but exceeds Ax capacity

## Status

`THEOREM` conditional on Kellner nonsingularity for all visible irregular
branches.  `BARRIER` because the uniform width supplied by the theorem is
quadratic, whereas Note 455 permits only sublinear redundancy without
changing the Ax critical ledger.

## 1. Bad-column deletion

Use rows \(I=\{0,\ldots,n-1\}\) and a column reservoir
\(J=\{0,\ldots,N-1\}\).  For a fixed prime let

\[
 t=t_p=\frac{p-1}{\gcd(6,p-1)}
\]

and let the visible irregular branches be indexed by
\(1\le\beta\le B_p\), with \(B_p\le t\).  On branch \(\beta\), write

\[
 s=\rho_\beta+tq,
 \qquad
 a_\beta(s)=1+v_p(q-\chi_\beta).
\]

At valuation level \(k\), the bad antidiagonals occupy one class modulo

\[
 L_k=tp^{k-1}
\]

on each branch.  Let \(D_{p,k}\) be the columns \(c\) for which some row
\(i\) makes \(i+c\) bad at level \(k\).  A union bound gives

\[
 |D_{p,k}|
 \le B_pn\left(\frac{N}{tp^{k-1}}+1\right).
\]

Choose \(k_p\) with

\[
 p^{k_p-1}\ge\frac{4B_pn}{t}
\]

and take \(N\ge4B_pn+2n\).  Then at least \(n\) columns remain outside
\(D_{p,k_p}\).  Any maximal minor on such columns has every entry below
level \(k_p\), and hence irregular tropical cost

\[
 \tau_p^{\mathrm{rect}}le n(k_p-1)
 \ll n(1+\log_p n).
\]

Since \(B_p,t,p\le2n\), the uniform choice \(N=10n^2\) works for every
\(p\le2n\), and

\[
 \sum_{p\le2n}\tau_p^{\mathrm{rect}}\log p=O(n^2).
\]

No bound on the p-adic digits of \(\chi_\beta\) is used.

## 2. Double Kummer gain survives arbitrary selected columns

If the selected \(n\) columns have residue counts \(C_a\) modulo \(t\),
their column Kummer exponent is

\[
 E_p(C)=\sum_{a\bmod t}\binom{C_a}{2}.
\]

Convexity shows that this is minimized by the balanced counts, so

\[
 E_p(C)\ge E_p(n).
\]

The fixed rows contribute another \(E_p(n)\).  Every locally selected
minor therefore retains at least \(2E_p(n)\), and Note 455 makes the
prime-dependent selections legitimate as local generators of the Fitting
line, once the integral lattice is constructed.

## 3. Why linear width is insufficient under simple-zero data alone

Let \(N=mn\) with fixed \(m\).  Use \(m\) different irregular branches
and place arbitrarily high simple-zero spikes at

\[
 s_j=(j+1)n-1\qquad(0\le j<m).
\]

Their supporting column intervals partition the reservoir into blocks of
length \(n\).  Any choice of \(n\) columns contains a matching of size at
least \(n/m\) along these spike antidiagonals.  If the spike height is
\(D\), then

\[
 \min_{|C|=n}\tau_p(C)\ge Dn/m.
\]

Simple zeros do not bound \(D\).  Thus no fixed linear-width reservoir can
give a uniform theorem from nonsingularity and periodicity alone.  This is
a tropical counterexample; an actual determinant could still gain from
additional numerator cancellation not encoded in the model.

## 4. Capacity collision

The quadratic reservoir proves that rectangular Fitting geometry can, in
principle, eliminate the irregular point-value obstruction while
preserving Kummer gain.  But Note 455 shows that \(m=O(n^2)\) forces the
ordered-word degree from \(D\) to roughly \(D^2\), changing a \(D^4\)
collision ledger to \(D^8\).  It cannot be inserted into the current Ax
critical argument.

`TARGET.` Compress the branch deletion by exploiting structure absent
from the worst-case model: numerator cancellation, a low-rank Iwasawa
resolvent, character projectors sharing global columns, or an average
bound on \(B_p\).  The needed redundancy must be \(o(n)\), or the complete
Ax coefficient optimization must be redone for linear redundancy.  Merely
adding the quadratic reservoir solves the p-adic problem at an
unacceptable geometric degree cost.

