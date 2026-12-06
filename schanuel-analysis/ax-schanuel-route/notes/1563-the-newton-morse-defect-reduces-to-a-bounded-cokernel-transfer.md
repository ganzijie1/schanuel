# Note 1563. The Newton--Morse defect reduces to a bounded cokernel transfer

Note 1560 disproves the literal lifting of Note 1559's raw horizontal
matching.  This note gives a more robust dimension reduction.  The defect of
the proposed matching is bounded by the nullity of the complete moving-window
Newton map, and that nullity is the sum of an explicitly bounded window-size
difference and its cokernel dimension.  Thus an (O(L_D)) cokernel theorem is
enough; no fixed coordinate matching is needed.

The window estimate and the linear-algebra reduction below hold for all
parameters.  The cokernel estimate itself is not yet proved.  Exact scans
through (D=20) support it, while single-layer and paired-layer associated
gradeds are shown not to prove it by themselves.

## 1. Complete moving-window map and matching defect

For a prime (p>D), let

\[
 A=A_{D,p}:H_D\longrightarrow H_{D-1}
\]

be the complete central-Newton matrix

\[
 A=\pi_{H_{D-1}}\operatorname {NF}_{G^{D-1}}\Delta_K|_{H_D}
       \pmod p,                                                     \tag{1.1}
\]

where each degree uses its own two-thirds cutoff.  Let (C) consist of the
formal lower-boundary and (p)-critical cells of Note 1559, and put
(M=H_D\setminus C).  Define

\[
 \epsilon(D,p)=\dim\ker(A|_{\langle M\rangle}).                    \tag{1.2}
\]

This is exactly the number of additional combinations which must be promoted
to the Schur state after the raw matching fails.

There is an immediate but useful injection

\[
 \ker(A|_{\langle M\rangle})
   =\langle M\rangle\cap\ker A\hookrightarrow\ker A.               \tag{1.3}
\]

Writing (S_D=|H_D|), rank--nullity gives the all-parameter identities

\[
 \boxed{
 \epsilon(D,p)\le\operatorname {null}A
 =S_D-S_{D-1}+\operatorname {coker}A.}                              \tag{1.4}
\]

The right side is nonnegative even when the displayed size difference is
negative.  Equation (1.4) is insensitive to where the hidden kernel vectors
occur and therefore survives the terminal fold of Note 1560.

## 2. The moving-window size difference is already (O(L_D))

Put ([x]_+=\max(0,x)) and (h=h_D).  The retained lengths in the central
Newton layers are, for (D=2d),

\[
 \ell_0=h,qquad
 \ell_{2j-1}=[h-(j-1)^2]_+,qquad
 \ell_{2j}=[h+1-(j-1)^2]_+,                                      \tag{2.1}
\]

and, for (D=2d+1),

\[
 \ell_{2j}=[h-j(j-1)]_+,qquad
 \ell_{2j+1}=[h+1-j(j-1)]_+.                                    \tag{2.2}
\]

These follow directly from the even/odd Ferrers widths.  For a fully explicit
all-parameter proof, extend the sums by zero and put

\[
 E(h)=h+\sum_{k\ge0}\bigl([h-k^2]_++[h+1-k^2]_+\bigr),
\qquad
 O(h)=\sum_{j\ge0}\bigl([h-j(j-1)]_+
                         +[h+1-j(j-1)]_+\bigr).                    \tag{2.3a}
\]

For even \(D\ge6\) and odd \(D\ge5\), respectively, every positive summand
corresponds to a layer \(v\le D\).  Hence \(S_D=E(h_D)\) in even degree and
\(S_D=O(h_D)\) in odd degree in that range.  At \(D=4\), the formal sum
\(E(4)=21\) has one term beyond \(v=D\), while the actual value is \(S_4=20\).
The inequalities \((k-1)k\le k^2\le k(k+1)\), after pairing consecutive
pronic summands with each square summand and keeping the \(j=0\) endpoint,
give the finite termwise interlacing

\[
                         O(h-1)\le E(h)\le O(h).                    \tag{2.3b}
\]

The first differences are exactly the active-layer counts:

\[
 E(h)-E(h-1)
 =1+\#\{k:k^2<h\}+\#\{k:k^2<h+1\}=L_E(h),                         \tag{2.3c}
\]
\[
 O(h)-O(h-1)
 =\#\{j:j(j-1)<h\}+\#\{j:j(j-1)<h+1\}=L_O(h).                    \tag{2.3d}
\]

These counts are nondecreasing.  Since \(h_D-h_{D-1}\in\{0,1\}\), the
even-degree positive difference is either zero or at most
\(E(h)-E(h-1)=L_E(h)\).  In odd degree it is at most \(L_O(h)\) if the two
values of \(h\) agree, and at most
\(L_O(h)+L_O(h-1)\le2L_O(h)\) if \(h\) jumps.  This proves (2.4) for
\(D\ge6\).  At the only remaining relevant endpoint,
\(S_5-S_4=23-20=3\le2L_5=12\).  Hence the result holds for every \(D\ge5\)
without appealing to the finite scan.

<!-- The following legacy fragment is retained only to avoid rewriting the
CRLF line in place; it is not part of the mathematical text.

(h_D-h_{D-1}\in\{0,1}).  Pairing the two summands in (2.1) with the
-->

\[
 \boxed{\max(0,S_D-S_{D-1})\le2L_D.}                              \tag{2.4}
\]

This is a combinatorial all-(D) bound.  Combined with Note 1559,

\[
 L_D\le2\lceil\sqrt {h_D}\rceil+4=O(D^{1/3}).                    \tag{2.5}
\]

Thus (1.4) reduces the desired scale to a cokernel theorem.  For example, the
still-open estimate

\[
                         \operatorname {coker}A_{D,p}\le2L_D       \tag{2.6}
\]

would imply

\[
                         \epsilon(D,p)\le4L_D=O(D^{1/3}).          \tag{2.7}
\]

No claim that (2.6) has been proved is made here.

## 3. Why the obvious associated gradeds do not prove (2.6)

Note 1549 gives

\[
                         A[w,v]=0\quad(w<v-1).                     \tag{3.1}
\]

Hence the honest layer filtration has graded diagonal block from source layer
(v) to target layer (v-1), not the same-layer raw horizontal symbol.  The
Newton transition is

\[
 N_v^{(D)}=\widetilde N_v^{(D-1)}
              +a_{D,v}\widetilde N_{v-1}^{(D-1)},                 \tag{3.2}
\]

where

\[
 a_{D,v}=\begin{cases}
 v,&D\text{ odd and }v\text{ odd},\\
 v,&D\text{ even and }v\text{ even},\\
 0,&\text{otherwise}.
 \end{cases}                                                       \tag{3.3}
\]

Every nonzero (a_{D,v}) is a unit modulo (p>D), but half of the honest
graded diagonal blocks vanish identically.  Therefore the raw same-layer
symbol is not the associated graded of this filtered map.

Pairing two adjacent layers does not cure the problem.  At
((D,p)=(12,13)), take source superlayers ((v,v+1)) and target superlayers
((v-1,v)).  Their exact complete-normal-form block defects are

\[
\begin{array}{c|rrrr}
v&0&2&4&6\\ \hline
\operatorname {null}&8&6&4&1\\
\operatorname {coker}&0&5&5&2.
\end{array}                                                        \tag{3.4}
\]

Thus the (E_0) cokernels of even the paired filtration have size comparable
with the layer width, not a constant.  The higher one-sided-Hessenberg blocks
are essential: they kill most of these classes.  Summing the (E_0)
cokernels would give the wrong scale.

## 4. Exact finite spectra

For every prime (D<p<T_D), the complete matrix, its restriction to the raw
noncritical columns, and all suffix blocks were reduced exactly over
(mathbf F_p).  The maxima over all such primes are

\[
\begin{array}{c|r|r|r|r|r|r|r}
D&L_D&S_D&S_{D-1}&\max\operatorname {null}A&
 \max\operatorname {coker}A&\max\epsilon&
 \max\operatorname {coker}(\text{suffix})\\ \hline
5&6&23&20&5&2&1&6\\
6&7&28&23&5&0&1&6\\
7&6&29&28&4&3&2&9\\
8&7&28&29&5&6&0&11\\
9&7&36&28&8&0&1&6\\
10&7&35&36&5&6&1&12\\
11&7&36&35&5&4&0&10\\
12&7&42&36&6&0&1&8\\
13&8&44&42&5&3&0&11\\
14&7&42&44&6&8&0&14\\
15&8&52&42&10&0&2&8\\
16&7&49&52&5&8&0&16\\
17&8&52&49&8&5&1&12\\
18&7&49&52&5&8&0&15\\
19&8&60&49&11&0&3&8\\
20&8&57&60&6&9&0&18
\end{array}                                                        \tag{4.1}
\]

In particular, throughout this exact range,

\[
 \epsilon(D,p)\le L_D,qquad
 \operatorname {coker}A_{D,p}\le2L_D.                             \tag{4.2}
\]

These inequalities in (4.2) are finite evidence only.  The last column is
important: an intermediate suffix cokernel can exceed (2L_D), as at
(D=20), where it reaches (18>16), before lower layers reduce the final
cokernel to at most (9).  Hence a monotone argument bounding every suffix
by (2L_D) is false.

For orientation, the individual values through (D=12) include

\[
\begin{array}{c|c|r|r|r|r|r}
D&p&S_D-S_{D-1}&\operatorname {null}A&
 \operatorname {coker}A&\epsilon&L_D\\ \hline
5&7&3&5&2&1&6\\
6&7&5&5&0&1&7\\
7&11&1&4&3&2&6\\
7&13&1&4&3&0&6\\
8&11&-1&4&5&0&7\\
8&13&-1&1&2&0&7\\
8&17&-1&3&4&0&7\\
8&19&-1&5&6&0&7\\
9&11&8&8&0&1&7\\
9&17&8&8&0&1&7\\
10&11&-1&4&5&1&7\\
11&13&1&5&4&0&7\\
12&13&6&6&0&1&7
\end{array}                                                        \tag{4.3}
\]

Every row satisfies (1.4) as an exact equality for the full nullity.

### 4.1 A sharper prefix-transfer statistic

The Hessenberg zero \(A[w,v]=0\) for \(w<v-1\) makes the following prefix
quantity intrinsic:

\[
 c_a=\dim\operatorname {coker}\left(
 A:\bigoplus_{v\le a+1}H_D(v)\longrightarrow
   \bigoplus_{w\le a}H_{D-1}(w)\right).                            \tag{4.4}
\]

It is the unresolved dual state after target layer \(a\); source layers above
\(a+1\) can never change it.  The all-prime scan through \(D=20\) finds

\[
                         c_a-c_{a-1}\le3.                          \tag{4.5}
\]

The constant two is false: the first increment three occurs at
\((D,p,a)=(16,71,5)\), where \(c_4=3\) and \(c_5=6\); it recurs at
\((18,89,5)\) and \((20,37,5)\).  Consequently a proof of (4.5) for all
parameters would immediately give

\[
 \operatorname {coker}A=c_{L_D-1}\le3L_D,                         \tag{4.6}
\]

and hence, by (1.4) and (2.4),
\(\epsilon(D,p)\le5L_D\).  This constant is fully adequate for the required
\(O(D^{1/3})\) compression.

The statistic (4.4) also explains why suffix cokernels are misleading:
prefixes follow the causal direction of the Hessenberg zero, whereas a
suffix can contain target states which only lower source layers can later
kill.  Inequality (4.5) is finite evidence, not an all-\(D\) theorem.

## 5. The remaining block-transfer theorem

The correct next theorem is not a matching theorem and not an (E_0)
layerwise exactness theorem.  It is:

> **Bounded Newton cokernel transfer.**  For the complete moving-window
> matrix (1.1), the causal prefix states (4.4) satisfy
> (c_a-c_{a-1}\le C) for one absolute constant (C), uniformly for every
> prime (p>D).

This implies (\operatorname {coker}A\le C L_D); the finite data support
(C=3), while the stronger final estimate (2.6) remains possible.  A proof
must control the new quotient created by one target layer against source
layer (a+1), while retaining the earlier pivot state.  The alternating unit
coefficients (3.3), monicity of every (G_v), and the fact that each retained
horizontal interval contains at most one multiple of (p) are the available
all-parameter inputs.

Once this theorem is proved, (1.4) and (2.4) give an (O(L_D)) augmented
Schur block.  One must still prove that the (p^2)-saturated mixed prefix is
nonsingular in that block; the dimension reduction alone is not the
saturated-prefix theorem and is not a proof of Schanuel.

`tools/check-newton-morse-defect-dimension.py` verifies (2.4) through
(D=10000), the exact paired-layer obstruction (3.4), every prime in the
spectra (4.1), the suffix profiles, and the linear-algebra identities (1.4).
The checker provides evidence for (2.6); it does not certify it for all
(D).
