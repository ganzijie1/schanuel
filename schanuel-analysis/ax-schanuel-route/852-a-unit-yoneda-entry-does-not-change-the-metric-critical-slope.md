# A unit Yoneda entry does not change the metric-critical slope

## Status

- **THEOREM:** with the standard induced Euclidean/quotient metrics, the
  primitive unit in the full framed Airy extension does not change any
  exponential archimedean singular-value slope.
- **THEOREM:** the ordered return flag still has Arakelov slopes `-1/6` and
  `+1/6`; the unit Yoneda class proves nonsplitting but does not cancel the
  selector degree.
- **CONSEQUENCE:** option B of Note 851 cannot be obtained from the bare
  algebraic extension with its standard metric.  It needs an additional
  biextension, Green, Petersson, or Hodge metric carrying a genuine negative
  linear term.

## 1. Powers of the framed extension

Use the algebraic normal form of Note 844,

\[
 \widehat\Phi=
 \begin{pmatrix}1&e\\0&C\end{pmatrix},
 \qquad e=(1,0).                                         \tag{1.1}
\]

Then

\[
 \widehat\Phi^T=
 \begin{pmatrix}
  1&e(I+C+\cdots+C^{T-1})\\
  0&C^T
 \end{pmatrix}.                                         \tag{1.2}
\]

At every complex embedding the roots of `C` have absolute value
`q^(1/2)`.  Hence

\[
 \|C^T\|=q^{T/2}T^{O(1)},
 \qquad
 \|I+C+\cdots+C^{T-1}\|=q^{T/2}T^{O(1)}.               \tag{1.3}
\]

The upper-right geometric sum therefore has the same exponential weight as
the Airy block.  It supplies no factor `q^(-epsilon T)`.

Fixed triangular row and column operations compare (1.2), up to
`T^{O(1)}`, with one boundary singular direction of weight zero and two
Airy directions of weight `1/2`.  Thus the exponential singular weights of
the full extension are

\[
 0,\quad\frac12,\quad\frac12.                            \tag{1.4}
\]

The entry `1` in (1.1) is essential algebraically--it makes the extension
primitive--but it does not alter (1.4).

## 2. The return flag remains degree-critical

The two consecutive return differences are the rows of `C^T`.  Their finite
Smith weights are `1/3,2/3`, while both complex row/quotient weights are
`1/2`.  Therefore the two filtered Arakelov differences are

\[
 \frac13-\frac12=-\frac16,
 \qquad
 \frac23-\frac12=+\frac16.                              \tag{2.1}
\]

They sum to zero, as they must because the determinant of the pure
weight-one Airy block is globally balanced.  Equation (1.2) does not add a
third linear term which could cancel only the negative first layer while
leaving the positive second layer.

In particular, the map from the boundary framing to the first return line
has finite order `T/3` and complex operator size `q^(T/2)`.  Calling its
initial Yoneda coefficient a unit does not make this iterated map an
isometry of metrized lines.

## 3. Exact scope of the no-go

This argument rules out only the **standard induced metric** on the bare
extension.  It does not rule out a metric containing additional geometric
height data.  A viable correction would have to prove, for the actual
marked normal function, a term

\[
 -\varepsilon T\log q                                  \tag{3.1}
\]

in the norm of the first return comparison after every coefficient and
Tate factor is charged.

Possible carriers of (3.1) are:

1. a genuine biextension height of the marked Airy normal function;
2. a Petersson/Green metric on a theta lift of the return line; or
3. a polarized Hodge metric whose second fundamental form yields strict
   negative curvature along the cofactor--Airy line.

The bare unit extension, a fixed algebraic gauge, and ordinary quotient
metrics are exhausted by (1.2)--(2.1).

## 4. Revised live target

Construct and compute one of the metrics above on the exact marked relative
Airy extension of Note 809.  The acceptance inequality is

\[
 \text{metric correction}>rac16T\log q
   +O_m(L\log L)+o(T),                                  \tag{4.1}
\]

or, after combining it with a partial selector saving, any strictly
positive residual `epsilon T`.  Without such a term, increasing the
Frobenius level cannot cross the critical wall.

