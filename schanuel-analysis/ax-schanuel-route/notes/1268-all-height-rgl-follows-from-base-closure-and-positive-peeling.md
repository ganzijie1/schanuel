# All-height RGL follows from base closure and split packet lifting

Note 1266 proves the base-page rank.  Notes 1273--1274 construct the
corrected packet lifts, and Note 1267 gives the Hermite peeling recurrence
without determinant cancellation.  This note records the resulting
unconditional iteration.

Fix `(s,v)` and put

\[
                         q=s-v,
 \qquad                  n=v-1=s-q-1.              \tag{1}
\]

The full-wall guard distance obeys

\[
 D_{s,q}=2s+D_{s-1,q},
 \qquad D_{q+1,q}=2.                                \tag{2}
\]

Applying the recurrence of Note 1267 successively gives

\[
 \begin{aligned}
 R_{s,q}(D_{s,q})
 &=R_{s-1,q}(D_{s-1,q})\\
 &\;\vdots\\
 &=R_{q+1,q}(2).
 \end{aligned}                                      \tag{3}
\]

By Note 1266,

\[
                         R_{q+1,q}(2)=4q(2q+1).      \tag{4}
\]

Therefore

\[
 \boxed{R_{s,q}(D_{s,q})=4q(2q+1)}                 \tag{5}
\]

for every `s>=q+1` and `q>=1`.  This is the rank form of the full local
RGL.

Moreover the pivot basis is explicit.  Starting from the base board and
iterating `(Q,d)->(Q+2,d+2)`, it is the all-height Ferrers board of Note
1255, with deficit flags

\[
                         2v,\ldots,2v+2j-1,
 \qquad                  1\le j\le2q.              \tag{6}
\]

Its cell count is

\[
                         4q(2q+1).                  \tag{7}
\]

Thus the full local RGL is proved at every Hermite height.  Notes 1275--1276
show that neither a positive-capacity neighbourhood of the isolated
incidence nor a literal number-field specialization is available.  Notes
1277--1278 replace that invalid placeholder by the precise remaining
option: globalize the local packet to a square integral system on the
defect relation quotient and beat its Hilbert-function determinant cost.
