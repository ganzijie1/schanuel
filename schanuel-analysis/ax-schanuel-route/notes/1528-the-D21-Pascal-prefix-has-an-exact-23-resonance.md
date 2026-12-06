# Note 1528. The D=21 Pascal prefix has an exact 23-resonance

## 1. Pascal tails are primitive boundary coordinates

On one high `K`-tail

\[
 q=q_0,q_0+1,\ldots,q_0+a-1,
\]

put

\[
 E(i,j)={q_0+j\choose i},\qquad 0\le i,j<a.             \tag{1.1}
\]

Successive column differences reduce `E` to the lower unit Pascal matrix,
so

\[
                         \det E=1.                       \tag{1.2}
\]

Thus the Pascal-tail frame is an integral Hasse boundary frame at `K=1`.
It is related to a full Hermite-CRT boundary frame by an invertible matrix
over `A_D=Z[1/D!]`: the latter has only node-difference and factorial
determinants, while (1.2) adds no determinant at all.  Consequently neither
frame can manufacture a prime larger than `D`; a residual large prime in a
Pascal prefix is intrinsic to the primitive Bockstein map.

## 2. The proposed R+1 formula is false

The finite data of Note 1527 suggest that the first `R+1` central Pascal
columns generate the primitive rows over `A_D`.  This fails exactly and
nontrivially at

\[
 D=21,\qquad h=9,\qquad T=123,\qquad R=5.             \tag{2.1}
\]

Let `M_w` be the first `w` columns of the exact primitive matrix after the
Pascal transformation.  Smith reduction gives

\[
 \operatorname{Fitt}_0(\operatorname{coker}M_6)A_{21}=(23),
 \qquad
 \operatorname{Fitt}_0(\operatorname{coker}M_7)A_{21}=A_{21}. \tag{2.2}
\]

Hence the width is genuinely `R+2`, not an artefact of the search order.
The formula "the first `R+1` Pascal columns always suffice" is disproved.

## 3. Exact mod-23 relation

The first seven labels are

\[
 (123,0),(124,0),\ldots,(129,0).                        \tag{3.1}
\]

After reducing the primitive matrix modulo `23`, the first six columns
have rank four.  Their unique left relation, normalized on the fourth row,
is

\[
             14\beta_1+10\beta_2+13\beta_3+\beta_4=0,   \tag{3.2}
\]

with coefficient zero on `beta_5`.  On the seventh column the left side of
(3.2) is `7`, so that column raises the rank to five.

The relation polynomial factors as

\[
 14+10Z+13Z^2+Z^3=(Z-9)(Z^2-Z+1)\pmod {23},             \tag{3.3}
\]

and

\[
                         9\equiv T+1\pmod {23}.           \tag{3.4}
\]

Equations (3.3)--(3.4) identify the defect as a boundary resonance, rather
than a lack of columns or a denominator introduced by the Pascal frame.

## 4. Why the prime is precisely the forced prime

For every `1<=r<=5`,

\[
                         23r<T=123.                      \tag{4.1}
\]

Thus all five raw normal rows have a forced factor `23`; in particular the
last forced content is exactly `23`.  After dividing those factors, the
first six boundary columns still retain the one residual relation (3.2).
Smith reduction shows that no other prime larger than `21` remains in this
prefix.  The seventh column kills precisely this residual first-Bockstein
class.

This explains the observed `R+2`: it is a length-two boundary Bockstein
event at the first admissible prime, not a failure of primitive saturation.
It also shows what an all-degree recurrence must allow: one extra boundary
column is not uniformly enough when the saturated boundary polynomial
acquires a root at `T+1 mod p`.

## 5. The k=1 truncated-log shortcut is not the recurrence

The Pascal frame is a `K=1` Hasse frame for the **high tail**.  It must not
be identified with direct local interpolation of

\[
                         C_1(N)=\log(1+N).                \tag{5.1}
\]

The first Bockstein is a connecting map for the high/low filtration.  Low
coefficients, which are discarded in the high quotient, still contribute
to that connecting map.  Directly interpolating (5.1) therefore computes a
different row space.

The earliest exact counterexample is already

\[
                         D=5,qquad p=7.                  \tag{5.2}

\]

In the four central Pascal/CRT boundary coordinates, the genuine divided
row and the directly interpolated logarithm row are respectively

\[
 (5,6,6,6),\qquad(6,1,1,2)\pmod7,                       \tag{5.3}

\]

and they are not proportional.  Since the boundary transformation is
invertible, no reordering of the same boundary coordinates repairs this
mismatch.

Even the natural leading-minor version fails early: at `D=10,p=11`, the
first two Pascal/CRT boundary columns have determinant zero, while columns
one and three give a nonzero determinant.  Finally, the central `k=1` tail
has only `h` states; its first dimension failure occurs at

\[
                         D=82,\quad p=83,\quad m_p=21>h=20. \tag{5.4}
\]

Thus (5.1) is useful for understanding local coefficients, but it is not an
all-degree primitive boundary recurrence.

## 6. Correct surviving target

The calculations through `D=30` support the weaker bounded-width target

\[
 \text{a central Pascal prefix of width }R+O(1)
 \text{ is primitive over }A_D,                          \tag{6.1}

\]

with width `R+1` except `R+2` at `D=21` in the tested range.  No proof of
(6.1) for all `D` is presently available.  Any proof must use the actual
filtered Bockstein/Newton recurrence and permit resonant extra columns; a
proof based solely on the local truncated logarithm is ruled out by (5.3).

`tools/check-D21-pascal-boundary-resonance.py` verifies (2.2)--(3.4).
`tools/check-k1-truncated-log-failure.py` verifies (5.2)--(5.4), and
`tools/check-bockstein-crt-boundary-frame.py` constructs the primitive
Hermite-CRT Schur frames and the genuine divided matrices.
