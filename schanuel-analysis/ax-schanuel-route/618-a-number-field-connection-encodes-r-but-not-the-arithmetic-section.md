# A number-field connection encodes the residual, but not its arithmetic section

## 1. Explicit connection

Work on the cofactor curve over a number field `F`.  Let `f` and `A` be
algebraic functions and let `C` be the algebraic coordinate appearing in the
matched cylinder residual

`R=f(C-c A)`,  `c=log(q)`.

Consider the rank-two connection

`Gamma = [[-dlog(f), dA], [0, -dlog(f)]]`

and the vector

`s = ( f(C-c A), f c )^T`.

On the constant extension containing `C` and `c`, direct calculation gives
`d s + Gamma s = 0`.  Thus the first coordinate of a horizontal solution is
exactly the desired residual.  Its jet prolongations recover all ordinary
derivatives of `R`; for each fixed order their connection matrices are
algebraic after clearing finitely many denominators.

This proves that the analytic/differential encoding of the residual is not
the hard part.

## 2. Arithmetic-section obstruction

The connection matrix `Gamma` itself is defined over `F(B)`.  The horizontal
section is not: its second coordinate is `f c`.  Suppose that a finite
number-field extension `F'/F` contained a horizontal section and all the
required comparison jets.  Since `f` is nonzero on the working open set,

`c = s_2/f in F'(B) intersection C = Qbar`.

But `c=log(q)` is transcendental for nontrivial algebraic `q` by
Lindemann--Weierstrass.  Therefore the section cannot be defined over a
finite number-field extension while retaining the number-field connection.

Trying to absorb `c` into the connection only moves the problem: the entry
`c dA` then leaves `F(B)` and the connection itself is no longer arithmetic.

The same argument applies to any gauge-equivalent rank-two realization.  A
horizontal solution of the scalar equation for `f` has the form `k f` with
`k` a constant; retaining the coefficient of `A` forces that constant to be
the transcendental branch `c`.

## 3. Jet consequence

For every fixed order `N`, the prolongation can be localized and its finite
connection denominators cleared.  This yields an algebraic jet *module* over
`F(B)`, but not an arithmetic horizontal *point* in that module.  Covariant
jets of a horizontal section vanish tautologically; ordinary derivatives are
`F(B)`-linear combinations of the initial vector `(f(C-cA),fc)` and hence
still retain `c` (and, in a general cylinder, the selected `C`).

Thus finite-order integrality of the differential operator does not imply
the arithmetic vanishing certificates required by `AJR_N`.

## 4. Implication for the Ax--Schanuel route

This example separates two often conflated tasks:

1. constructing a connection whose period coordinate differentiates to the
   residual; and
2. producing a number-field horizontal section at the selected logarithmic
   branch.

The first task is elementary in the matched cylinder.  The second is
impossible for this ordinary connection and any finite arithmetic gauge,
unless one supplies a new comparison object in which the transcendental
constant is an allowed period with a separately controlled integral lattice.

Therefore an `AJR_N` proof cannot be obtained merely by taking a higher jet
prolongation of this connection.  It needs a genuinely arithmetic period
point or an irregular/relative construction that controls the initial period
without putting `c` into the number-field coefficients.

## Status

`THEOREM`: the explicit connection and the finite-number-field section
obstruction under the stated hypotheses.

`BARRIER`: ordinary prolongation does not provide `AJR_N`.

`TARGET`: an arithmetic comparison object allowing `c` as a controlled
period while keeping the finite jet certificates over a number field.
