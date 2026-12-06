# The central band is an explicit symmetric bivariate Ferrers region

> **Relation to root Note 1025.**  This is the same two-quadrant geometry in
> the convention (q=p+t+\epsilon), rather than
> (q=P+S-\epsilon).  The new point is its use with GLOBAL TAIL INJECTIVITY;
> it does not supersede the earlier warning that Cartesian poisedness alone
> does not prove the prescribed minor.

## 1. Row coordinates after the parity split

For a row ((q,n)), put

\[
 \epsilon\equiv q+n\pmod2,
 \qquad p={q+n-\epsilon\over2},
 \qquad t={q-n-\epsilon\over2}.                   \tag{1.1}
\]

Then (q=p+t+\epsilon) and (n=p-t).  The global central bounds are

\[
 -L-q+c_L(q)\le n\le L+q-c_L(q),
 \qquad
 c_L(q)=\left\lfloor{3\lfloor q/(2L+1)\rfloor+1\over2}\right\rfloor.
                                                               \tag{1.2}
\]

Substitution gives

\[
 2p\ge c_L(q)-L-\epsilon,
 \qquad 2t\ge c_L(q)-L-\epsilon.                  \tag{1.3}
\]

Thus the row set is exactly the disjoint union

\[
 \Omega_L^\epsilon=
 \left\{(p,t)\in\mathbf Z^2:
 \begin{array}{l}
 0\le p+t+\epsilon<Q_L,\\[1mm]
 p,t\ge h_L^\epsilon(p+t+\epsilon)
 \end{array}\right\},                             \tag{1.4}
\]

where

\[
 h_L^\epsilon(q)=
 \left\lceil{c_L(q)-L-\epsilon\over2}\right\rceil. \tag{1.5}
\]

## 2. Geometry

On each global period of length (2L+1), the lower wall (1.5) is constant.
As the period number increases, two coordinate-axis wedges are removed
symmetrically.  The diagonal cutoff supplies the third edge.  Hence each
(Omega_L^\epsilon) is a symmetric stepped Ferrers triangle.

For small periods the wall is nonpositive, so the Laurent multiplicities
of Note 1334 are visible.  Near the terminal diagonal the wall is positive;
both exponential directions have accumulated genuine order.  This is why
the terminal part is a bivariate Hermite interpolation problem rather than
another endpoint-source extension.

## 3. Exact determinant target

Let

\[
 \mathcal E_L=
 \operatorname {span}\left\{
 (P^{(0)}_{ij},P^{(1)}_{ij})e^{uX+vY}:
 0\le i,j\le L,\ 0\le u,v\le2L
 \right\}.                                        \tag{3.1}
\]

The explicit total-degree source staircase removes the known terminal
surplus from this box.  The remaining square determinant pairs its columns
with the coefficient functionals indexed by

\[
                         \Omega_L^0\sqcup\Omega_L^1.             \tag{3.2}
\]

The all-period rank theorem is precisely the nonvanishing of this paired
Ferrers--Hermite determinant.  A proof can now be stated without ambiguous
radial-page indices:

1. clear the bounded Laurent powers in (P^{(\epsilon)}_{ij});
2. compare (1.4) with a tensor confluent-Vandermonde rectangle by adjacent
   Ferrers exchanges;
3. identify the exchange factors with the proved RGL, tail, and FACE
   boundary symbols; and
4. control the four terminal residue classes of (L), which account for
   the period-four surplus.

The missing content is the global exchange recurrence, not the row
geometry or the local boundary factors.

## 4. Check

The bivariate parity checker also verifies that (1.2) and (1.4) are
equivalent for every row in its audited degrees.
