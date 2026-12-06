# Note 1523. The central Ferrers band has unweighted parity Hall capacity

## 1. The uniform unweighted capacity graph

Put

\[
 h=\lceil D^{2/3}\rceil+1,
 \qquad T=\tau_D-h,
 \qquad R=\left\lfloor{T-1\over D+1}\right\rfloor .       \tag{1.1}
\]

For the Ferrers row `v`, let

\[
 n_v=[\lambda_v+v-T]_+                                  \tag{1.2}
\]

be its exposed right-tail length.  Reflection is `K -> S-K`.  On the
associated graded for polynomial degree in `K`, it acts on the degree-`q`
line by `(-1)^q`.  Hence every consecutive tail of length `n_v` contains
at least

\[
                         \lfloor n_v/2\rfloor             \tag{1.3}
\]

slots of each reflection character.

Ignoring operator weights for the moment, define the uniform combinatorial
capacity graph by:

* left vertices: the odd and even Bockstein orders `1<=r<=m_p`;
* right vertices: the reflection-graded exposed endpoint slots;
* an edge whenever the local chain has at least `r+1` states.

This graph is independent of `p`.  The correction in Notes 1518 and 1521
shows that an edge in this capacity graph need not be realized by a nonzero
reflected Bockstein endpoint: the proposed `L^+Q^r` weight can be zero.

## 2. An explicit central band

Let

\[
                         J=\lfloor\sqrt{h/2}\rfloor .      \tag{2.1}
\]

For `D=2d`, retain the central row and the first `J` pairs.  Their exact
tail lengths are

\[
 h,\qquad h-(j-1)^2,\qquad h+1-(j-1)^2
 \quad(1\le j\le J).                                    \tag{2.2}
\]

For `D=2d+1`, retain the first `J+1` pairs, whose lengths are

\[
 h-j(j-1),\qquad h+1-j(j-1)
 \quad(0\le j\le J).                                    \tag{2.3}
\]

Every displayed length is at least `h/2`.  Consequently the number of
available slots of **either** character in this smaller central band is at
least

\[
 A(h)=(1+2\lfloor\sqrt{h/2}\rfloor)\lfloor h/4\rfloor . \tag{2.4}
\]

The odd case has one additional retained row, so the same lower bound
applies.

## 3. The all-degree Hall inequality

### Theorem 3.1

For every `D>=5`, the central band of Section 2 has the following
properties.

1. Every retained fibre has `s>0`.
2. Every retained local Jordan length `m=D-s+1` satisfies `m>=R+1`.
3. Each reflection character has at least `ceil(R/2)` exposed unit endpoint
   slots.

Therefore the **unweighted capacity graph** has a matching for all rows
`1<=r<=R`, and hence for the smaller divided block `1<=r<=m_p`, for every
`D<p<T`.  This statement does not assert that the proposed reflected edge
weights are nonzero.

### Proof

The exact central order gives the fibres `d,d-j,d+j` in even degree and
`d-j,d+1+j` in odd degree.  With `j<=J`, the inequalities `s>0` and
`D-s+1>=R+1` follow from

\[
 J\le\sqrt{h/2},\qquad R<{D\over4}+1.                    \tag{3.1}
\]

For `D>=32`, cubing after substituting
`h=ceil(D^(2/3))+1` proves them directly; the finitely many smaller values
follow by substitution in (2.2)--(2.3).

For the parity count, (2.4) and

\[
 R\le\left\lfloor{D+3\over4}\right\rfloor,
 \qquad D\le(h-1)^{3/2}                                 \tag{3.2}

reduce the claim to

\[
 (1+2\lfloor\sqrt{h/2}\rfloor)\lfloor h/4\rfloor
 \ge \left\lceil {R\over2}\right\rceil .              \tag{3.3}

For `h>=16`, use

\[
 1+2\lfloor\sqrt{h/2}\rfloor\ge\sqrt{2h}-1,
 \qquad \lfloor h/4\rfloor\ge h/4-1.                   \tag{3.4}

The product in (3.4) is at least
`((h-1)^(3/2)+3)/8`; this is an elementary monotone inequality beginning
at `h=16`.  Equations (3.2) then imply (3.3).  The cases `h<16` are the
same finite substitutions already used above.  For completeness, their
degree ranges and minimum parity slack are

\[
\begin{array}{c|cccccccccccc}
h&4&5&6&7&8&9&10&11&12&13&14&15\\ \hline
D&5&6\!:\!8&9\!:\!11&12\!:\!14&15\!:\!18&19\!:\!22&23\!:\!27&
28\!:\!31&32\!:\!36&37\!:\!41&42\!:\!46&47\!:\!52\\
A-\lceil R/2\rceil&7&6&8&8&17&18&21&22&24&26&28&29
\end{array}                                                \tag{3.5}
\]

The corresponding minimum chain-depth slacks `m-(R+1)` are
`0,1,1,2,2,2,3,5,6,7,8,9`; thus the one equality case is harmless and
occurs only at `D=5`.

Now fix one character.  Items 2 and 3 make every left vertex adjacent to
every retained slot in the unweighted capacity graph.  Hall's condition
therefore reduces to the total count (3.3).  Apply this separately to the
two characters. `square`

## 4. Exact pivot evidence through degree 30

The genuine `p^2`-divided matrix, using the first prime `D<p<T`, has an
especially simple canonical matching for every `5<=D<=30`: after splitting
the rows by parity, all greedy pivots lie in the single central Ferrers row
`v=0`.  They are successive columns in its exposed tail, apart from small
prime-dependent skipped columns at `D=5` and `D=10`.

This is stronger than the theorem in this finite range because
`m_p<=h`.  It cannot persist for all `D`: asymptotically `m_p` can be about
`D/4`, whereas the central tail has only `h=O(D^(2/3))` columns.  The
central-band matching of Theorem 3.1 is the correct scalable replacement.

`tools/extract-bockstein-parity-pivot-matching.py` prints these actual
odd/even pivots.  It uses the divided matrix over `Z/p^2Z`, not a guessed
support graph.

## 5. Why this Hall theorem does not close endpoint matching

Theorem 3.1 closes only the numerical, parity and nilpotent-depth parts of
the proposed endpoint matching.  It does **not** prove even local
nonvanishing of every proposed reflected edge.  Note 1521 gives the exact
defect:

\[
 [N^{m-1}](L^+Q^r)=(-1)^r[N^{m-1-r}]L^+,
\]

so the unshifted complementary endpoint can be shifted out of the truncated
block.  The admissible case `D=8,p=11,s=6,k=3,m=3,r=1` has
`L^+Q=0`.  Thus the earlier promotion of Theorem 3.1 to a unit endpoint
Hall matching is withdrawn.

Even after replacing the invalid edges, a second problem remains: the
weighted determinant must survive Newton gluing.  The weights contain
Fermat quotients and depend on `p`; different local matching terms may
cancel.

This distinction is forced, not cosmetic.  Note 1519 gives the explicit
counterexample `D=14`: although every relevant prime has full saturated
rank, every fixed Ferrers coordinate `3x3` minor vanishes for at least one
relevant prime.  Hence no prime-independent coordinate-unitriangular
realization of the Hall matching exists.

The remaining all-degree theorem must first construct genuine nonzero local
edges of the required character without the invalid shift, and must then
show that the **sum** of the CRT-local matching terms is nonzero for each
`p`, or construct a prime-dependent/non-coordinate Bezout frame.  A proof
based only on Hall capacity or on one fixed pivot set is impossible.

`tools/check-ferrers-parity-hall-capacity.py` checks the exact selected
fibres, both parity counts, and the one-step Jordan-depth margin through
`D=10000` without computing a matrix rank.
