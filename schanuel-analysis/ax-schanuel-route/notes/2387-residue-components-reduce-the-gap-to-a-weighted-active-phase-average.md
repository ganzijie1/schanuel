# Residue components reduce the gap to a weighted active-phase average

## The moving-target theorems do not give the required box sum

Grieve--Wang's moving-target gcd theorem
([arXiv:1902.09109](https://arxiv.org/abs/1902.09109), Theorem 1.2)
requires:

1. degrees independent of the moving index;
2. coefficient height
   \(o(\max_i h(u_i))\);
3. after excluding the exceptional alternative, a conclusion on an
   infinite index subset.

These quantifiers do not give a uniform sum over every finite
\(M\times M\) exponent box.  The recent multi-recurrence extension of
Nair--Rout
([arXiv:2612.05959](https://arxiv.org/abs/2612.05959), Theorem 1.4)
classifies infinite sets on which a *single pair* of multi-recurrences has
large gcd.  It likewise does not bound the sum of the gcd heights of the
many relation pairs selected by all prime-power layers of one box.

Thus neither result may be cited as the missing estimate.  They still
explain why the only persistent exceptional sets should be translated
subtori, in agreement with Note 2383.

## Exact decomposition of one prime-power layer

Fix \(q=p^k\), with \(p\nmid6\), and put

\[
 I_z=\{1\le i\le M:2^i\equiv z\pmod q\},\qquad
 J_z=\{1\le j\le M:3^{-j}\equiv z\pmod q\}.
\]

The resonance graph

\[
 2^i3^j\equiv1\pmod q
\]

is the disjoint union

\[
 \coprod_z K_{|I_z|,|J_z|}.
\]

Set

\[
 m_z=\min(|I_z|,|J_z|),\qquad
 \nu_q=\sum_zm_z.
\]

Then \(\nu_q\) is exactly the maximum matching size.  If

\[
 r_q=\operatorname{ord}_q(2),\qquad
 s_q=\operatorname{ord}_q(3),
\]

the increasing elements of \(I_z\) differ by \(r_q\), and the increasing
elements of \(J_z\) differ by \(s_q\).  Pairing them in increasing order
therefore puts the \(m_z\) matched exponent points on one affine line of
direction \((r_q,s_q)\).

Consequently the matching energy at this layer splits exactly as

\[
 \max(\nu_q-2,0)
 =
 \sum_z\max(m_z-2,0)+B_q,
\tag{2387.1}
\]

where

\[
 B_q=
 \max\left(\sum_zm_z-2,0\right)
 -\sum_z\max(m_z-2,0).
\]

If \(t_q=\#\{z:m_z>0\}\), then

\[
 0\le B_q\le \max(2t_q-2,0).
\tag{2387.2}
\]

Indeed, when \(\sum_zm_z\ge2\),

\[
 B_q=\sum_z\min(m_z,2)-2.
\]

This is an exact structural reduction: the first term in (2387.1) is
energy internal to affine residue-class lines, while \(B_q\) is the cost
of joining distinct active phases.

## Important boundary on Note 2384

Note 2384 bounds layers whose *entire chosen matching* lies on one affine
line.  Its direction charge cannot simply be reused for every summand in
\(\sum_z\max(m_z-2,0)\), because several different affine lines can have
the same direction at one level.  Formula (2387.1) is valid, but it does
not by itself prove the earlier proposed \(0.18647\,M^3\) bound for this
finer internal-line sum.

This is not a contradiction: a layer containing several such lines was
classified as non-collinear in Note 2384.

## Exact numerical scale

The checker factors all \(2^i3^j-1\), reconstructs every prime-power
layer from residues, and evaluates (2387.1).  Dividing by \(M^3\) gives:

\[
\begin{array}{c|ccc}
M&\text{internal lines}&\text{phase bridges}&\text{total matching}\\ \hline
12&0.003726&0.122784&0.126509\\
16&0.004094&0.109588&0.113682\\
20&0.003387&0.110456&0.113843\\
24&0.003054&0.114601&0.117655\\
28&0.003496&0.109917&0.113413\\
30&0.003355&0.110251&0.113605
\end{array}
\]

The total matching energy is therefore empirically much smaller than its
available budget

\[
 \frac{\log6}{6}=0.2986265782\ldots.
\tag{2387.3}
\]

This suggests a safer target than separately optimizing the collinear and
non-collinear constants:

\[
 \boxed{
 \sum_{p\nmid6}\sum_{k\ge1}
 \max(\nu_{p^k}-2,0)\log p
 \le
 \left(\frac{\log6}{6}-\delta+o(1)\right)M^3
 }
\tag{2387.4}
\]

for some fixed \(\delta>0\).  Combined with Note 2386 and the collision
budget \((\log6/6+o(1))M^3\), (2387.4) is already sufficient.

## A tempting order bound is far too coarse

The cyclic subgroup structure gives

\[
 \nu_q\le
 \gcd(r_q,s_q)
 \left\lceil\frac{M}{\max(r_q,s_q)}\right\rceil.
\tag{2387.5}
\]

Although correct, summing (2387.5) over the active prime powers discards
the phases of the truncated progressions \(I_z,J_z\).  Its normalized
value grows from \(6.32\) at \(M=12\) to \(18.04\) at \(M=30\), instead
of the true value near \(0.114\).  Hence an argument using only the two
multiplicative orders cannot close (2387.4).

The remaining lemma must retain the active-phase condition

\[
 I_z\ne\varnothing\ne J_z
\]

inside the finite box.  Equivalently, it is a weighted average for the
lattice congruences

\[
 2^i3^j\equiv1\pmod{p^k},
 \qquad 1\le i,j\le M,
\]

after deleting two matching bars at every prime-power level.  This is
strictly sharper than a pointwise BCZ theorem and strictly weaker than
bounding all relation triangles without their layer weights.

## Verification

Run

    python tools/check-note2387-component-bridge-split.py

The checker verifies (2387.1), (2387.2), (2387.5), the exact residue
decomposition, and the displayed numerical profile through \(M=30\).
