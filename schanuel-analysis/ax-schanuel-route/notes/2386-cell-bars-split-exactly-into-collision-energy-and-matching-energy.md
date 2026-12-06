# Cell bars split exactly into collision energy and matching energy

## From the top two Smith factors to individual cells

For a prime \(p\nmid6\), put

\[
 h_{ij}=v_p(2^i3^j-1),\qquad1\le i,j\le M.
\]

The total \(p\)-adic resultant length is \(\sum_{i,j}h_{ij}\).  By Note
2376, \(d_{M-1}d_M\) is divisible by the least common multiple of all
two-row products.  Its \(p\)-adic valuation is therefore at least the sum of
the two largest row sums \(\sum_jh_{ij}\).

That sum is at least the sum of the two largest individual cell heights: if
the two cells lie in different rows, use those rows; if they lie in the same
row, that row already contains both and any second row has nonnegative sum.
Consequently

\[
 v_p(B_M)\le
 \sum_{i,j}h_{ij}-\text{(two largest cell heights)}.
\tag{2386.1}
\]

For each \(k\ge1\), let \(G_{p,k}\) be the bipartite graph with row vertices
\(i\), column vertices \(j\), and edge set

\[
 E_{p,k}=\{(i,j):h_{ij}\ge k\}.
\]

Writing \(e_{p,k}=|E_{p,k}|\), (2386.1) is equivalently

\[
 v_p(B_M)\le\sum_{k\ge1}\max\{e_{p,k}-2,0\}.
\tag{2386.2}
\]

## Collision edges versus a maximum matching

Let \(\nu_{p,k}\) be the maximum matching number of \(G_{p,k}\).  The
elementary inequality

\[
 \max\{e-2,0\}\le(e-\nu)+\max\{\nu-2,0\}
\tag{2386.3}
\]

separates repeated-row/column edges from a matching core.

Modulo \(p^k\), label row \(i\) by \(2^i\) and column \(j\) by \(3^{-j}\).
Edges join equal labels.  Hence \(G_{p,k}\) is a disjoint union of complete
bipartite graphs \(K_{a,b}\).  In one component,

\[
 ab-\min(a,b)\le\binom a2+\binom b2.
\tag{2386.4}
\]

Indeed, assuming \(a\le b\), the right side minus the left side is
\((b-a)(b-a-1)/2\ge0\).

Summing (2386.4) over components shows that \(e_{p,k}-\nu_{p,k}\) is bounded
by the number of colliding row pairs plus colliding column pairs modulo
\(p^k\).  Summing over \(k\) gives exactly

\[
 \sum_{k\ge1}(e_{p,k}-\nu_{p,k})
 \le v_p(D_2(M)D_3(M)),
\tag{2386.5}
\]

where \(D_a(M)\) is the prime-to-base Vandermonde product of Note 2385.

Combining (2386.2)--(2386.5) proves

\[
 \boxed{
 v_p(B_M)\le v_p(D_2D_3)
 +\sum_{k\ge1}\max\{\nu_{p,k}-2,0\}.}
\tag{2386.6}
\]

This explains the \(M=24,p=5\) counterexample in Note 2385: the excess over
\(v_5(D_2D_3)\) belongs to the matching term, not to an unaccounted
normalization loss.

## Collinear and non-collinear matching energy

At every level choose a maximum matching of size \(\nu_{p,k}\).  If its
matched exponent points are collinear, charge the layer to its primitive
direction; otherwise call it non-collinear.  The proof of Note 2384 uses only
the facts that the points form a matching and that \(p^k\) divides the
corresponding direction integer.  It does not require the prime to be etale
or the chosen matchings to be nested.  Grouping all levels with the same
direction still uses at most the available valuation of that direction
integer.

Thus, after summing (2386.6) over primes,

\[
 \log B_M\le
 \log D_2(M)+\log D_3(M)
 +E_{\rm coll}(M)+E_{\rm nc}(M).
\tag{2386.7}
\]

Using the sharp direction sum in Note 2384, Notes 2384--2385 give

\[
 \log D_2+\log D_3+E_{\rm coll}
 \le(0.485100\ldots+o(1))M^3.
\]

Therefore the entire top-two Smith estimate is now reduced to

\[
 \boxed{
 \limsup_{M\to\infty}\frac{E_{\rm nc}(M)}{M^3}
 <\frac{\log6}{6}-C_{\rm coll}
 =0.1121526730\ldots.}
\tag{2386.8}
\]

This is the non-collinear moving exceptional-intersection estimate.  All
collision and collinear multiplicities have been removed unconditionally.
