# The stage diagonal is a unipotent shear times the chart packet

## 1. The exact stage source quotient

Fix `s,v`, put `q=s-v`, and write

\[
 W=\operatorname {im}A_{<v}\cap\operatorname {im}A_v.
\]

It is useful to retain source representatives.  Define

\[
 \mathcal P=
 {\{(x_{<v},x_v):A_{<v}x_{<v}=A_vx_v\}
  \over\ker A_{<v}\oplus\ker A_v}.                     \tag{1}
\]

The common-image map identifies `P` canonically with `W`.  Let

\[
 F_{le k}=E_1\sqcup\cdots\sqcup E_k
\]

and set

\[
 \mathcal P^{(k)}={[x_{<v},x_v]\in\mathcal P:
 (A_vx_v)|_{F_{\le k}}=0\}.                            \tag{2}
\]

The source quotient at stage `k` is

\[
 \boxed{\mathcal S_k=\mathcal P^{(k-1)}/
                         \mathcal P^{(k)}.}             \tag{3}
\]

Restriction induces an injective map

\[
 \delta_k:\mathcal S_k\longrightarrow\mathbb Q^{E_k}. \tag{4}
\]

It is an isomorphism exactly when

\[
 \dim\mathcal S_k=|E_k|=4\min(k,2q+1).                 \tag{5}
\]

Thus (3), rather than an arbitrary complement of the final kernel, is the
precise source object whose diagonal must be computed.

## 2. The universal within-stage shear

Put

\[
 m=\min(k,2q+1).
\]

Order `E_k` first by radial parity `epsilon=0,1` and within each parity by
the `2m` consecutive deficits.  Let `S_m` be the `2m x 2m` shift

\[
 (S_m)_{a+2,a}=1\quad(0\le a<2m-2),                   \tag{6}
\]

with all other entries zero.

Only `J^1` can remain inside the same radial pair.  Every `J^j`, `j>=2`,
moves to a later pair.  Hence the exact diagonal block of the Hermite
shear is

\[
 \boxed{
 U_{v,m}=\begin{pmatrix}
 I_{2m}&0\\ {v\over2}S_m&I_{2m}
 \end{pmatrix}.}                                      \tag{7}
\]

In particular

\[
 \det U_{v,m}=1,
 \qquad\ker U_{v,m}=0,
 \qquad\operatorname {coker}U_{v,m}=0.                \tag{8}
\]

For example, when `m=2`, the only nonidentity entries are

\[
 (U_{v,2})_{6,0}=(U_{v,2})_{7,1}={v\over2}             \tag{9}
\]

in zero-based indexing.  When `m=3`, they are

\[
 (U_{v,3})_{8,0},(U_{v,3})_{9,1},
 (U_{v,3})_{10,2},(U_{v,3})_{11,3}={v\over2}.          \tag{10}
\]

These are the symbolic blocks seen on pages two and three.

## 3. Exact off-diagonal support law

Suppose a row in `E_k` has radial parity `epsilon`.  Excess `j` lands in
stage `ell` and parity `epsilon'` given by

\[
 \boxed{
 \ell-k=\left\lfloor{\epsilon+j\over2}\right\rfloor,
 \qquad
 \epsilon'\equiv\epsilon+j\pmod2,}                    \tag{11}
\]

and increases the deficit by `2j`.  Terms whose target deficit is outside
the Ferrers height simply leave the selected minor.

Consequences of (11):

1. positive excess never reaches an earlier stage;
2. it remains in the same stage only for `epsilon=0,j=1`;
3. all other positive-excess terms are strictly block-lower-triangular.

This is the complete cross-stage support rule, independent of `s,v,a,r`.

Higher excesses can survive between different stages.  For example, on
`s=2,v=1`, excess two sends the lowest row of `E_2` into `E_3`.  Thus the
full relative Bernoulli polynomial is needed off the diagonal; only the
within-stage diagonal truncates to (7).

## 4. The chart-packet part of the diagonal

The `q`-chart contains `h=2q+1` pairs of columns: `q+1` spine pairs and
`q` arm pairs.  Let

\[
 G_{q,m}=\operatorname {diag}
 (G_{q,1},\ldots,G_{q,m}),                             \tag{12}
\]

where each local `2 x 2` block is a spine unit pivot or one of the arm
blocks `H_{q,r}`.  Every local determinant is `+/-1`.

After earlier fine rows and the relative Bernoulli shears have been
eliminated, the proposed stage map is

\[
 \boxed{
 D_{s,v,k}=U_{v,m},(I_2\otimes G_{q,m}).}             \tag{13}
\]

Therefore

\[
 \operatorname {rank}D_{s,v,k}=4m,
 \qquad\ker D_{s,v,k}=0,
 \qquad\operatorname {coker}D_{s,v,k}=0.              \tag{14}
\]

Formula (13) explains both factors in the observed increment:

* `I_2` is the two radial parities;
* `G_{q,m}` contains the first `m` two-column chart packets.

## 5. Page-two and page-three blocks

The symbolic stage diagonals predicted by (13) are:

\[
\begin{array}{c|c|c}
(s,v)&m\text{ by stage}&\text{block sizes}\\ \hline
(2,1)&1,2,3&4,8,12\\
(2,2)&1,1,1&4,4,4\\
(3,1)&1,2,3,4,5&4,8,12,16,20\\
(3,2)&1,2,3,3,3,3&4,8,12,12,12,12\\
(3,3)&1,1,1,1,1,1&4,4,4,4,4,4.
\end{array}                                            \tag{15}
\]

Exact common-image restriction ranks show that every actual stage quotient
`S_k` has the displayed dimension.  Consequently the actual maps (4) have
zero kernel and cokernel on `s=2,3`.  Separately, the coefficient checker
verifies the universal matrices (7) and support law (11).

What is not yet established is that the actual source quotient (3) is
identified with the chart-packet source of (13) by a closed all-`s`
construction.

## 6. The unique remaining lemma

All remaining uncertainty can be isolated as follows.

> **Relative-shear packet strictness lemma.**  After imposing the common-
> image equations through `E_1,...,E_{k-1}` and eliminating the relative
> Bernoulli shears
> \[
> R_{w,v}(J)=((e^J-1)/J)^{w-v},
> \]
> the first `m=min(k,2q+1)` chart pairs give a basis of the source quotient
> `S_k`; in these bases the excess-zero map is `I_2 tensor G_{q,m}`.

If this lemma holds, (7) and (11) immediately give (13), (14), and the
full Ferrers minor theorem.  Conversely, failure of this lemma is the only
place where an additional kernel or cokernel can occur: the Hermite shear
itself is already explicitly unipotent.

The lemma is stronger than a dimension count because it specifies the
source packets and their exact diagonal map.  It is also the correct place
to use the packet decomposition of Notes 1134--1135.

## 7. Verification

Run

```text
python tools/check-d2-ferrers-shear-blocks.py
```

The checker prints the symbolic blocks for every page-two and page-three
stage, verifies their kernel/cokernel dimensions, and checks (11) for all
positive shifts that remain in the Ferrers row set.

The same symbolic support audit has now been run for all `s=5` levels
`v=1,2,3,4,5`. It gives exactly the predicted blocks

```text
U_(v,m) = [[I_(2m),0],[(v/2)S_m,I_(2m)]],
```

with stage sizes `4 min(k,2(s-v)+1)` and positive-excess offsets bounded by
`0,...,s-v`. This is still the associated stage/relative-shear statement;
it does not replace the missing all-page identification of the actual source
quotient with the chart packets.

The support-only audit also passes selected complete and intermediate levels
through `s=7` (`s=6,v=1,...,6` and `s=7,v=1,3,6`). The stage sizes and
offset sets remain exactly `4 min(k,2(s-v)+1)` and `0,...,s-v`.
