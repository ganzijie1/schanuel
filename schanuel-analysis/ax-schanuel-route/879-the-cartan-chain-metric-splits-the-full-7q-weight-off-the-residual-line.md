# The Cartan-chain metric splits the full `7^q` weight off the residual line

## Status

- **THEOREM:** the product of the nonresidual singular values of the marked
  chain is `sqrt(1+7^2+...+7^(2q))`.
- **THEOREM:** the residual singular coefficient is
  `7^q/sqrt(1+7^2+...+7^(2q))`; their product is exactly `7^q`.
- **POSITIVE ADVANCE:** with the standard marked Euclidean metric, the entire
  linear archimedean determinant weight lies in the transverse block while
  the residual quotient has only `O(1)` distortion.
- **OPEN:** strict global comparison must preserve this filtration; total
  determinant conservation alone forgets the separation.

## 1. Exact transverse determinant

Retain the row matrix `R_q` of Note 875:

\[
 r_i=7e_i+e_{i+1},
 \qquad0\le i<q.
\]

Its Gram determinant satisfies

\[
 D_q=50D_{q-1}-49D_{q-2},
 \qquad D_0=1,
 \qquad D_1=50.                                           \tag{1.1}
\]

The solution is

\[
 \boxed{D_q=1+49+49^2+\cdots+49^q.}                       \tag{1.2}
\]

Equivalently, Cauchy--Binet identifies the `q+1` maximal minors of `R_q`
with `1,7,...,7^q` up to sign.  Hence the product of its nonzero singular
values is

\[
 \prod_{i=1}^q\sigma_i(R_q)=\sqrt{D_q}.                   \tag{1.3}
\]

## 2. Exact residual coefficient

Normalize the right kernel vector by last coordinate one.  Note 875 gives

\[
 \|v_q\|^2=1+7^{-2}+\cdots+7^{-2q}
 =\frac{D_q}{7^{2q}}.                                     \tag{2.1}
\]

The left kernel vector is the marked last target coordinate and has norm
one.  Therefore first-order singular perturbation by the residual entry
`mu` gives

\[
 \boxed{
 \sigma_{\rm res}(J_q(\mu))
 =\frac{7^q}{\sqrt{D_q}}|\mu|+O(|\mu|^2).}                \tag{2.2}
\]

Multiplying (1.3) and the linear coefficient in (2.2) yields

\[
 \sqrt{D_q}\frac{7^q}{\sqrt{D_q}}=7^q,                  \tag{2.3}
\]

exactly the nonresidual factor in `det J_q(mu)=7^q mu`.

## 3. Arakelov interpretation

Since

\[
 D_q=\frac{49^{q+1}-1}{48},                               \tag{3.1}
\]

one has

\[
 \log\sqrt{D_q}
 =q\log7+\log\frac7{\sqrt{48}}+o(1),                     \tag{3.2}
\]

while

\[
 \log\frac{7^q}{\sqrt{D_q}}
 =\log\frac{\sqrt{48}}7+o(1).                            \tag{3.3}
\]

Thus the transverse block carries the entire linear `q log 7` complex
weight.  The marked residual quotient carries `log|mu|` plus a bounded
constant independent of `q`.

There is no violation of determinant conservation: (3.2) and (3.3) add to
`q log 7`.  The useful datum is the filtered separation.  Forgetting the
marking and taking only the total determinant recombines the two terms and
loses all potential slope surplus.

## 4. Consequence for the remaining metric target

For the abstract Cartan receiver with its standard marked metric, the
first-layer metric target of Note 878 is proved: its residual distortion is
`O(1)`, not `q log 7`.

What remains unproved is functoriality under the same-period comparison.
The global Airy--Padé chain map must send its high/transverse filtration to
`R_q` and its exponential residual line to the marked last quotient without
mixing them by a matrix of height proportional to `q`.  Such mixing would
move (3.2) back into the residual line and restore the critical wall.

