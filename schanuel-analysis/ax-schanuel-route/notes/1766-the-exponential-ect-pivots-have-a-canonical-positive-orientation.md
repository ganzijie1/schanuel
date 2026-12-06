# Note 1766. The exponential ECT pivots have a canonical positive orientation

## 1. Strict orientation theorem

Let `c>0` and order the functions

\[
 1,x,\ldots,x^k,e^{cx},xe^{cx},\ldots,x^ke^{cx}.       \tag{1.1}
\]

For every `2k+2` increasing real nodes `x_0<...<x_(2k+1)`, their
collocation determinant in the order (1.1) is strictly positive.

Indeed, the zero-count argument of Note 1761 applies to every initial
segment of (1.1), so this is a complete Chebyshev system.  Its full
Wronskian is the confluent-exponential Vandermonde

\[
 W_k(x)=
 e^{(k+1)cx}
 \left(\prod_{j=0}^{k}j!\right)^2
 c^{(k+1)^2}>0.                                      \tag{1.2}
\]

The collocation determinant cannot change sign without vanishing.  As
the nodes coalesce in increasing order, division by their positive
Vandermonde tends to a positive factorial multiple of (1.2), fixing the
sign.

## 2. Consequence for successive ECT pivots

Take `2k` old increasing nodes and orient the two-dimensional kernel of
their evaluation map by the exterior-cofactor convention induced from
(1.1).  At two further nodes `q_0<q_1`, let `P` be the matrix whose columns
are the two kernel-basis evaluations.  Exterior Laplace expansion gives

\[
 \det P
 =\frac{\det E(x_0,\ldots,x_{2k-1},q_0,q_1)}
 {\Delta_{\rm old}},                                  \tag{2.1}
\]

where `Delta_old>0` is the positive oriented normalization of the old
evaluation wedge.  Hence

\[
 \boxed{\det P>0.}                                    \tag{2.2}
\]

Thus the scalar `delta` in the rank-one Darboux identity of Note 1764 has
a canonical positive sign whenever pivots are taken in increasing real
order.  The fraction-free pivot Pluecker coordinates form the alternating
(cyclic) oriented matroid; their signs do not fluctuate with the chosen
legal pair.

This strengthens Note 1761 from nonvanishing to oriented nonvanishing.
It removes one possible source of sign cancellation in the cross-row
construction.

## 3. The carry gap is smaller, but still present

Positivity of every pivot determinant does **not** by itself solve the
carry collision of Note 1763.  A global coefficient determinant also has
shuffle signs from contracting several rank-one boundary tensors into the
same scalar `Theta` degree.  Formula (2.2) proves that a cancellation cannot
be blamed on arbitrary pivot orientation; the remaining target is now:

> prove that the contraction/shuffle sign is compensated by the oriented
> rank-one boundary factors in Note 1764, or exhibit the first actual
> Hermite packet where it is not.

This is a more rigid question than the abstract cancellation
`V-U^2`: all local Pluecker factors in the genuine packet have their
canonical positive orientation.

## 4. Checker

`tools/check-positive-exponential-ect-orientation.py` verifies the exact
Wronskian formula through `k=4` and exact positivity of integer-node
collocation determinants for `e^(cx)=2^x` through `k=5`.
