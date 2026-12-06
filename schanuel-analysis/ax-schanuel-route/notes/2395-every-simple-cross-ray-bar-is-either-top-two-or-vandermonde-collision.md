# Every simple cross-ray bar is either top-two or Vandermonde collision

Let \(P_{M,s}\) range over the individual radial-primitive factors on the
new shell and let

\[
 N_{i,j}=2^i3^j-1
 \qquad(1\le i,j<M).
\]

Define the simple new--old barcode

\[
 J_M=
 \operatorname{lcm}_{s,\ i,j<M}
 \gcd(P_{M,s},N_{i,j}).
\tag{2395.1}
\]

This is the lcm of bars witnessed by one new radial factor and one old
cell.  It forgets multiplicity from several old cells or shells.

Let \(d_{M-1,M}\) be the second-largest Smith factor of the \(M\)-th
companion presentation, and retain

\[
 D_2(M)=\prod_{d<M}(2^d-1)^{M-d},\qquad
 D_3(M)=\prod_{d<M}(3^d-1)^{M-d}.
\]

Then

\[
 \boxed{
 J_M\mid d_{M-1,M}D_2(M)D_3(M).}
\tag{2395.2}
\]

Equivalently,

\[
 \boxed{
 \frac{J_M}{\gcd(J_M,D_2(M)D_3(M))}
 \mid d_{M-1,M}.}
\tag{2395.3}
\]

## Prime-power proof

Fix \(p^k\mid J_M\).  There are a new shell cell and an old cell whose
resonance heights are both at least \(k\).

If their row residues and column residues are both distinct modulo
\(p^k\), they form a matching of size two in the level graph.  The two
largest Smith bars therefore both have length at least \(k\), and in
particular

\[
 v_p(d_{M-1,M})\ge k.
\]

If the row residues coincide, then for two distinct row indices

\[
 p^k\mid2^{|i_1-i_2|}-1,
\]

which is paid by \(D_2(M)\).  If the column residues coincide, the
analogous factor \(3^{|j_1-j_2|}-1\) is paid by \(D_3(M)\).

These cases exhaust all possibilities and prove (2395.2) prime by prime.

## Consequence for the remaining gap

Recall the theta decomposition

\[
 X_M=L_ME_M
\]

from Note 2392.  Since \(J_M\mid L_M\), put

\[
 F_M=L_M/J_M.
\tag{2395.4}
\]

The simple part \(J_M\) costs nothing new in the bottom Smith product:
it is already paid either by the two discarded top bars or by the
Vandermonde collision budget of Note 2386.

Thus the genuinely unresolved cross-ray contribution consists only of

1. \(F_M\): several old cells in one historical shell contribute to the
   same new bar;
2. \(E_M\): the same prime accumulates across several historical shells.

Both are multiplicity phenomena.  The distinct-bar exceptional
intersection is closed by (2395.2); only confluent/higher-jet theta
lifting remains.

Exact computation through \(M=20\) independently verifies (2395.2) and
(2395.3).

## Verification

Run

    python tools/check-note2395-simple-bars-are-top-or-collision.py
