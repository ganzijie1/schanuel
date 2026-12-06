# Full rows factor through an endpoint tail, but actual wall rows have a window commutator

Correction: the identity below is exact for the full coefficient row extended
over every source column.  The actual wall matrix in `page_data` also applies
the row-dependent mask `P_q : u>=q-B+1`.  Since `P_q` does not commute with
`Q_m`, the actual normalized jump has an additional window-commutator term.
Note 1115 gives the corrected formula and finite shell audit.  Thus this note
isolates the endpoint-tail summand, but its original claim that the complete
actual page jump was only that tail was false.

## 1. Exact factorization

For one chart kind let

\[
 C_{q,d;u}=[t^{q-u}w^d]g(t,w)
\]

be the level-zero row.  Put

\[
 b_h(u)=[t^h]\left({e^t-1\over t}\right)^u,
 \qquad
 (Q_m)_{u+h,u}=b_h(u)quad(u+h<B,\ h\le m).
\]

The raw level-`m` entry is

\[
 (A_m)_{q,d;u}=\sum_{0\le h\le m}b_h(u)C_{q,d;u+h}.
\]

Split the sum according to whether the shifted source node remains inside
the finite window.  Then

\[
 \boxed{A_m=A_0Q_m+R_m},
\]

where

\[
 \boxed{(R_m)_{q,d;u}=
 \sum_{\substack{0\le h\le m\\u+h\ge B}}
 b_h(u)[t^{q-u-h}w^d]g(t,w).}
\]

Consequently the normalized **full-row extension** is

\[
 \widehat A_m=A_mQ_m^{-1}=A_0+R_mQ_m^{-1},
\]

and its full-row page jump has the exact form

\[
 \boxed{
 \widehat A_{m+1}-\widehat A_m
 =R_{m+1}Q_{m+1}^{-1}-R_mQ_m^{-1}.}
\]

For actual masked wall rows one must add the commutator described above; an
interior coefficient can occur in that additional term.

## 2. Sharp support before inverse transport

The tail formula immediately gives

\[
 R_m[:,u]=0\qquad(u<B-m).
\]

Thus the unnormalized defect occupies only the last `m` source nodes.  Also,
for the old/current wall `q<=B+s`, every surviving coefficient in `R_m`
has local `t`-degree

\[
 q-u-h\le q-B\le s.
\]

Hence `JNB` is not an infinite-series problem: it is a finite endpoint
Toeplitz calculation involving the last `m` source nodes and local degrees
at most `s`.

The warning is equally exact.  Since `Q_m^{-1}` is lower triangular,
`R_mQ_m^{-1}` can have normalized output columns earlier than `B-m`.
Therefore endpoint support alone does not prove `JNB`; the needed assertion
is cancellation of those backflow coefficients after passing to the actual
relation shell.

## 3. Reduced form of JNB

Conditional on the window-commutator annihilation `WCA(s,n)` of Note 1115,
combining this identity with Note 1113 reduces jet no-backflow to the rank
profile of

\[
 \lambda\left(R_{m+1}Q_{m+1}^{-1}-R_mQ_m^{-1}\right),
 \qquad [\lambda]\in K_m/K_{m+1}.
\]

The candidate pivots all have `u=1` and unit local coefficient.  It is now
enough to prove that the endpoint-tail Toeplitz operator above has zero
prefix minors between the labels of `Pi_n`, while its diagonal minors at
`Pi_n` are units.  This is a finite-window cancellation identity, not a new
transcendence estimate.

## 4. Verification

Run

```text
python tools/check-finite-window-tail-factorization.py 1 2 3
```

The checker verifies both boxed identities entry by entry for the **unmasked
full-row extensions** at the displayed wall labels and checks the sharp
last-`m` support.  It is not a checker for the complete actual wall jump;
use `check-tail-jnb-rank-profile.py` for the masked formula.
