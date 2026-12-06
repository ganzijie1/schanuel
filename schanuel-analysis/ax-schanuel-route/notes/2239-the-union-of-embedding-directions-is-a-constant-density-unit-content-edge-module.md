# Note 2239. The union of embedding directions is a constant-density, unit-content edge module

## 1. Do not take the complete second compound

Let \(E\) be the fixed Galois number field of the tuple family and let
\(\Sigma\) be its finite set of embeddings. For each \(\sigma\in\Sigma\),
choose one relation vector \(e_\sigma\) and integer \(A_\sigma\) as in
Note 2231. Define

\[
 \mathcal E_{\sigma,Q}
 =\{(c,c+e_\sigma):c,c+e_\sigma\in B_Q\},
 \qquad
 \mathcal E_Q=\bigcup_{\sigma\in\Sigma}\mathcal E_{\sigma,Q}. \tag{1.1}
\]

Put \(K=Q^z\), \(D=|\Sigma|\), and
\(C_e=\max_\sigma\|e_\sigma\|_1\). Note 2231 gives

\[
 |\mathcal E_{\sigma,Q}|
 \ge K-C_eQ^{z-1},
 \qquad
 |\mathcal E_Q|\le DK.                             \tag{1.2}
\]

Hence for every embedding

\[
 \frac{|\mathcal E_{\sigma,Q}|}{|\mathcal E_Q|}
 \ge\frac{1-C_e/Q}{D}.                              \tag{1.3}
\]

For \(Q>2C_e\), the good direction occupies at least \(1/(2D)\) of the
edge module. This avoids the \(1/K\) dilution that would result from the
complete \(\bigwedge^2\) space of all center pairs.

If disjoint row pairs are required, each directed graph
\(c\mapsto c+e_\sigma\) is a union of chains. Taking alternating edges on
each chain retains at least half up to one boundary edge per chain. Thus
a matching still has density bounded below by a constant depending only
on \(D\) and the fixed directions, never on \(H\).

## 2. Embedding-dependent ordering has unit content

Fix once and for all an ordering of \(\mathcal E_Q\). At an embedding
\(\sigma\), permute the edge-coordinate rows so that
\(\mathcal E_{\sigma,Q}\) appears first, and within it put an alternating
matching first. This is a permutation matrix \(P_\sigma\) with

\[
 \det P_\sigma=\pm1.                                \tag{2.1}
\]

Therefore the embedding-dependent choice of the adapted Kummer direction
has zero archimedean height and zero nonarchimedean Smith cost. It changes
only the declared sorting sign.

The construction is repeated on every retained diagonal jet type of Note
2236. Since the same finite permutation is used on each copy, it remains
unimodular on their direct sum.

## 3. Consequence for ERG

The edge-union module closes two parts of the equivariant reservoir gate:

1. every embedding has a positive-density supply of adapted reservoirs;
2. selecting and ordering those reservoirs costs a unit determinant.

It is unnecessary to make the tuple relation \(e_\sigma\) canonical or
the same at every embedding.

The remaining analytic statement is an edge-module dichotomy. For every
selected top coordinate of the coupled frame, either the ordinary
labelled collision supplies the reference gain, or a fixed positive
fraction of the pivot reservoirs lies in the good initial segment after
the permutation (2.1) and supplies the normalized relation factor (2.3)
of Note 2238. Bad edge coordinates must be controlled by the ordinary
row norm; they must not acquire a separate truncation label of length
\(H\).

This is the precise ERG/PVOC statement still to prove.

## 4. Verification

Run `python tools/check-note2239-edge-union-density.py`.
