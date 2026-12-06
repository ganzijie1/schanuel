# Rows and columns are four copies of the same Ferrers triangle

The primitive integer matrix of Note 1218 has a hidden square Ferrers
indexing.  Both its rows and columns are canonically four copies of one
triangular shape.

## 1. The common triangle

Let

\[
 \Delta_s=\{(p,x)\in\mathbb Z_{\ge0}^2:p+x\le s-3\}.
                                                               \tag{1}
\]

It has

\[
 |\Delta_s|={ (s-1)(s-2)\over2},
 \qquad4|\Delta_s|=2(s-1)(s-2)=N_s.              \tag{2}
\]

## 2. Row bijection

Every retained row `(r,t)` of the canonical minor has a unique expression

\[
 t=2p+\varepsilon,
 \qquad r=t+\eta+2x,                               \tag{3}
\]

where

\[
 \varepsilon,\eta\in\{0,1\},qquad(p,x)\in\Delta_s. \tag{4}
\]

The exceptional choice of odd rows on the top layer is exactly what makes
(3) a bijection; without it the four parity sectors would not have the same
Ferrers shape.

In these coordinates the row factorial boundary becomes

\[
 L=\min(2s+1+p,\ 3s-2-\eta-2x).                  \tag{5}
\]

It is independent of the first parity flag `epsilon`.

## 3. Column bijection

Write

\[
 a=2q+\delta,qquad c=s-j-2,qquad\delta\in\{0,1\}. \tag{6}
\]

Split at the column-content boundary `q=c`.

If `q<=c`, put

\[
 \beta=0,qquad p=q,qquad x=c-q.                  \tag{7}
\]

If `q>c`, put

\[
 \beta=1,qquad p=c,qquad x=q-c-1.                \tag{8}
\]

Then

\[
 (j,a)\longleftrightarrow(\delta,\beta,p,x)        \tag{9}
\]

is a bijection from all old-source columns to
`{0,1}^2 x Delta_s`.  Moreover the column content simplifies to

\[
                         h_{j,a}=p.                 \tag{10}
\]

Thus the primitive column divisor is simply `p!` in both halves of the
Ferrers triangle.

## 4. Consequence for the proof

After the two bijections, `U_s` is a `4 x 4` block matrix whose every block
is indexed by `Delta_s x Delta_s`.  The four flags have concrete meanings:

\[
 (\varepsilon,\eta)quad\hbox{on rows},
 \qquad(\delta,\beta)quad\hbox{on columns}.        \tag{11}
\]

This is the correct setting for the desired Ferrers/Hermite theorem.  The
remaining task is no longer to prove nonvanishing for an arbitrary-looking
`N_s x N_s` array.  It is to find integral flag operations and the Ferrers
peeling order on the one triangle (1) which transform this `4 x 4` block
operator to unit triangular form.

The checker `tools/check-interior-canonical-wedge-minor.py` now verifies
both bijections at every audited order in addition to the primitive
determinant.
