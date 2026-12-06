# The new-side repetition content is already paid

Let

\[
 C_M^{\rm new}
 =\frac{\prod_s|P_{M,s}|}{\operatorname{lcm}_s|P_{M,s}|}
\]

be the new-shell repetition content from Note 2396.  Let
$d_{M-1,M}$ denote the second-largest Smith factor of the full
$M\times M$ companion presentation, and let

\[
 D_2(M)=\prod_{1\le i<i'\le M}(2^{i'}-2^i),\qquad
 D_3(M)=\prod_{1\le j<j'\le M}(3^{j'}-3^j).
\]

Then

\[
 \boxed{
 C_M^{\rm new}\mid d_{M-1,M}D_2(M)D_3(M).}
\tag{2397.1}
\]

## Layer proof

Fix a prime $p\nmid6$.  At level $k$, retain those new-shell cells whose
radial-primitive factor has valuation at least $k$, and call their number
$e_k$.  Since

\[
 v_p(C_M^{\rm new})
 =\sum_{k\ge1}\max(e_k-1,0),
\tag{2397.2}
\]

it suffices to pay all active cells except one at every level.

The new shell is the union of one row and one column.  Consequently every
matching in its level graph has size at most two.  If $\nu_k$ is the
maximum matching number, then

\[
 \max(e_k-1,0)
 \le (e_k-\nu_k)+\max(\nu_k-1,0).
\tag{2397.3}
\]

As in Note 2386, the first term is bounded by colliding row and column
pairs.  Summing it over $k$ is paid by $D_2(M)D_3(M)$.

The second term is either zero or one.  Because the active level graphs
are nested as $k$ increases, its sum is the largest level at which the
new shell contains a matching of size two.  At that level the full
presentation also has a matching of size two, so the second-largest Smith
bar has at least that length.  It is therefore paid by $d_{M-1,M}$.
This proves (2397.1).

## Oriented consequence

Split the multiplicity residual $R_M^{\rm mult}=F_ME_M$ primewise as

\[
 R_M^{\rm mult}=R_M^{\rm new}R_M^{\rm old},
\]

where a prime is placed in $R_M^{\rm new}$ when the largest new-factor
valuation is no larger than the largest old-cell valuation, and in
$R_M^{\rm old}$ otherwise.  Note 2396 gives

\[
 R_M^{\rm new}\mid C_M^{\rm new}.
\]

Hence

\[
 \boxed{
 R_M^{\rm new}\mid d_{M-1,M}D_2(M)D_3(M).}
\tag{2397.4}
\]

The entire new-oriented multiplicity gap is thus already contained in the
two discarded top bars or in the established collision budget.  The only
unresolved packet is $R_M^{\rm old}$: primes for which one new radial
factor has strictly larger valuation than every old cell, while the old
box supplies enough additional total valuation to leave a residual.
This is precisely the confluent/Wieferich orientation, with no generic
distinct-bar contribution left.

## A tempting one-step target is false

The exact two-generator mapping cone of Note 2391 suggests the sharper
old-oriented target

\[
 R_M^{\rm old}
 \stackrel{?}{\mid}
 d_{M-2,M-1}k_{1,M},
\tag{2397.5}
\]

where $k_{1,M}$ is the small Smith factor of the new two-arm kernel.
Exact Smith computation verifies (2397.5) through $M=20$, but it fails at
$M=22$.  There

\[
 R_{22}^{\rm old}=11^9 19^2,
\]

whereas $d_{20,21}k_{1,22}$ contains only $11^7 19^2$ of this packet.
Thus a one-step two-by-two kernel is not the final multiplicity theorem.
The corrected active-lift decomposition is given in Note 2398.

## Verification

Run

    python tools/check-note2397-new-repetition-is-paid.py

The checker verifies (2397.1), together with the low-level validity of
(2397.5), exactly through $M=20$.
