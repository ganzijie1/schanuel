# The local obstruction board has a closed all-height size

The remaining local-surjectivity theorem of Note 1270 has a simple exact
row ledger.  This removes the counting part of the proposed interval/Hall
argument and isolates nonvanishing as the real issue.

Put

\[
 q=s-v,\qquad h=2q+1,
 \qquad G={s(s+1)-q(q-1)\over2}.                    \tag{1}
\]

There are `G` Ferrers stages, and stage `k` has

\[
                         |E_k|=4\min(k,h).          \tag{2}
\]

Since `v>=1`, one has `s>=q+1`, and

\[
 2(G-h)=(s-q-1)(s+q+2)\ge0.                        \tag{3}
\]

Thus the board always reaches the plateau.  Its prefix size is

\[
 \sum_{k=1}^j|E_k|=
 \begin{cases}
 2j(j+1),&j\le h,\\
 4hj-2h(h-1),&h\le j\le G.
 \end{cases}                                       \tag{4}
\]

At the full board this gives

\[
\begin{aligned}
 |F_{s,v}|
 &=2h(h+1)+4h(G-h)\\
 &=2h(2G-h+1)\\
 &=2(2q+1)\bigl(s(s+1)-q(q+1)\bigr)\\
 &=\boxed{2(2q+1)v(s+q+1)}.                        \tag{5}
\end{aligned}
\]

For the base page `v=1`, `s=q+1` and `G=h`; (5) becomes

\[
                         |F_{q+1,1}|=4(q+1)(2q+1), \tag{6}
\]

exactly the common-image dimension closed in Note 1266.

## Consequence

Any proposed all-height minor now has a fixed required size (5), and every
prefix must supply exactly the demand (4).  Hence the remaining Hall check
is not a vague dimension estimate: for a candidate family of translated
rational/two-spine sections, its first `j` source intervals must contain at
least the number in (4), with equality at the selected diagonal blocks.

The arithmetic is formalized in
`lean_checks/LocalObstructionBoardLedgerCheck.lean`.  What is not yet
proved is that the translated sections meet these prefix demands and have
nonzero exact Toeplitz determinants.
