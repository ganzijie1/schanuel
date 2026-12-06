# Closed relation-compatible spine lifts at `v=s`

## 1. Hermite factorization

Write

\[
 H_r(z)=\left(\frac{e^z-1}{z}\right)^r.
\]

The two spine symbols at level `v=s` are

\[
 g^{(s)}_0=H_s(tw),\qquad
 g^{(s)}_1=(1+t)^{-1}H_s(tw).
\]

At level `v=s-1`, the corresponding spine symbols are the same with
`H_{s-1}`.  Since

\[
 H_s(z)=H_1(z)H_{s-1}(z),
 \qquad H_1(z)=\frac{e^z-1}{z},                    \tag{1}
\]

the level-`s` spine is obtained from the level-`s-1` spine by the universal
Toeplitz operator `H_1(J)`.

## 2. Finite truncation lemma

Let `Pi_B` truncate radial source columns to `0<=u<B`.  Since `J` only
raises the radial/output index, for every finite source vector `x` one has

\[
 \Pi_B H_1(J)\Pi_B x
 =\Pi_B H_1(J)x.                                  \tag{2}
\]

The omitted terms have source index `u>=B`; every such term contributes
only to output rows `q>=B`.  Hence equality (2) is exact on all finite
lower rows, with no approximation or convergence argument.

## 3. Explicit relation-compatible lifts

Take either spine label `a=0,1`, either radial parity, and any radial
source position `u` used in the stage packet.  Let `y_{a,u}` be the level
`s-1` spine source column and let `x^{(s)}_{a,u}` be the level-`s` spine
column with the same radial coefficient.  Define

\[
 x_{<s,a,u}=\Pi_B H_1(J)y_{a,u},\qquad
 x_{s,a,u}=x^{(s)}_{a,u}.                            \tag{3}
\]

Then, by (1)--(2),

\[
 A_{<s}x_{<s,a,u}=A_sx_{s,a,u}                       \tag{4}
\]

on every lower row `q<B`.  Thus (3) is an actual finite relation-compatible
source pair, not a raw packet column.

The constant term of `H_1` is `1`; all other terms have positive excess.
Therefore the leading two-column spine jet of (3) is unchanged.  Taking
the two radial parities gives the explicit `4 x 4` unit diagonal block

\[
 D_k=I_2\otimes
 \begin{pmatrix}1&0\\ *&1\end{pmatrix}.              \tag{5}
\]

All additional terms have positive valuation and hence land in later
Ferrers stages (or at the wall).  Consequently these four columns give the
first-stage `beta_1` surjectivity, and the same construction applies to
every radial translate whose stage packet is within the finite window.

## 4. Scope

This closes the relation-compatibility problem for the spine part at
`v=s`: the correcting lower-level columns are given explicitly by the
finite Toeplitz operator `Pi_B H_1(J)`.  It does not yet construct the
full arm-packet normalization for general `q>0`; here `q=0`, so the spine
pair is the complete current chart.

