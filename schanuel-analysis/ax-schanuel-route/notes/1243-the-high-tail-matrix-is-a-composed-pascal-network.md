# The high-tail matrix is a composed Pascal network

The determinant problem left in Note 1242 has no sign-cancellation beyond
the interval matching.  After positive scalings and one order reversal, the
combined high-tail matrix is a path matrix obtained by composing a
polynomial Pascal network with the reciprocal-factorial Pascal network of
Note 1106.

## 1. Polynomial coefficient network

Every unnormalized interior or missing polynomial is a monomial times a
product of

\[
                         1+z,\qquad 2+z.             \tag{1}
\]

Multiplication by `z`, `1+z`, or `2+z` is represented by one planar layer:
from degree `j`, an edge of weight `1` stays at `j`, while an edge of weight
`1` or `2` moves to `j+1`, according to the factor.  Concatenating the
layers gives

\[
                         [z^k]P(z)                   \tag{2}
\]

as the total weight of paths from the column source to coefficient vertex
`k`.  This is the standard weighted Pascal network.  Its minors are
nonnegative by Lindstrom--Gessel--Viennot, and a minor is positive exactly
when the ordered endpoints admit a vertex-disjoint path family.

## 2. Hermite factorial network

At row label `H`, equation (7) of Note 1242 leaves the kernel

\[
                         {1\over(q-L_0-H+\lambda)!}. \tag{3}
\]

Multiply rows by suitable factorials and reverse the slope-column order.
As in Note 1106, (3) becomes a positive Pascal minor

\[
                         {r_i+C\choose d_j}.         \tag{4}
\]

Hence it is the path matrix of a second planar Pascal network.  Every
admissible ordered minor is strictly positive; undoing the reversal restores
the fixed sign `(-1)^(h(h-1)/2)`.

## 3. Composition at the coefficient label

For a column `(lambda,P)` and a row `(q,d)`, the intermediate coefficient
degree is forced by

\[
                         k=L_0+H-2\lambda.           \tag{5}
\]

Thus the polynomial network ends at the unique label vertex prescribed by
`H`, and the factorial network starts there.  Concatenating paths at this
vertex multiplies (2) and (3), exactly reproducing the high-tail entry.

Order the sources by their low labels and then by `lambda`; order target
vertices by `H` and then by `q`.  The composed strips are planar.  We obtain:

> **Composed-network lemma.** After the fixed column reversal in each
> factorial block and positive row/column scalings, every high-tail minor
> has the LGV sign.  It is nonzero whenever its source intervals and target
> rows admit an order-preserving vertex-disjoint matching.

The column interval is precisely the range between the least and greatest
degrees of its polynomial.  The support identity of Note 1242 is the left
endpoint of this interval.

## 4. Compatibility with the interior pivot family

The interior minor of Note 1236 is itself a disjoint-path minor of the same
network: its diagonal chain blocks are reciprocal-factorial Hankel path
families, and its off-diagonal zeros impose the chain order.  Contract this
fixed family.  Any disjoint family for the remaining missing sources in the
residual network extends it to a family for the combined minor.

Equivalently, for selected remaining rows `R`, the determinant identity

\[
 \det\begin{pmatrix}A&C\\B_R&D_R\end{pmatrix}
 =\det(A)\det(S_R)                                  \tag{6}
\]

shows that the residual path family proves the Schur minor nonzero.
Therefore no separate analytic estimate or cancellation bound is needed.

## 5. Remaining integer lemma

It remains only to prove that the explicit Ferrers rows admit the required
order-preserving interval matching.  For every audited order through `s=8`:

1. every suffix has at least as many rows as columns born in that suffix;
2. every prefix has at least as many rows as columns ending in that prefix;
3. scanning rows increasingly and matching the available column with the
   smallest right endpoint produces a perfect matching.

These checks are performed by

```text
python tools/check-missing-combined-explicit-minor.py 2 3 4 5 6 7 8 --prime 1009
```

The outstanding proof is now a floor-function Hall calculation, including
the one-cell correction first visible at `s=8`.  Once that calculation is
written, the first `L` missing packets are independent at every order.
