# The standard Katz first layer consumes the entire `1/6` margin

## Status

- **THEOREM:** with the standard raw/divided coefficient metric, identifying
  the Katz first layer with the companion first Smith line costs at least
  `(1/6)T log q+O(1)` archimedean distortion.
- **BARRIER:** this cost exactly equals the candidate difference between the
  Airy second slope `2/3` and complex weight `1/2`.
- **CORRECTION:** Notes 839 and 843 are conditional on an `o(T)` metrized
  first-layer comparison; the existing Katz primitivity theorems do not
  supply it.
- **TARGET:** find a theta/Petersson/Hodge normalization with a strict
  contraction beyond `1/6`, or replace the Katz first layer by a source whose
  finite exponent is `1/3` but whose complex metric already has weight
  `1/2` up to `o(T)`.
- **RESOLUTION OF THIS TARGET:** Note 848 supplies the second alternative
  intrinsically: the first Fitting ideal and high quotient are metrized by
  the entries of the same companion return matrix.  The barrier in this note
  remains valid for every route that insists on the external Katz
  coefficient metric.

## 1. The two metrics on the same finite ideal

Normalize valuations by `v_q(q)=1`. At Airy depth `T`, the companion first
Smith ideal has order

\[
 a_T=T/3+O(1).                                    \tag{1.1}
\]

The companion is pure of complex weight one, so both of its singular
directions have size

\[
 q^{T/2}T^{O(1)}.                                  \tag{1.2}
\]

By contrast, the top raw/divided Katz layer of Note 824 is multiplication
by `p^N`. To match (1.1), take `p^N=q^(T/3+O(1))`. In the standard
coefficient metric its archimedean operator size is therefore

\[
 q^{T/3+O(1)}.                                     \tag{1.3}
\]

Both objects carry the same finite ideal to leading order, but their
archimedean norms differ by

\[
 q^{T/2}/q^{T/3}=q^{T/6}.                          \tag{1.4}
\]

## 2. Product-formula lower bound for any comparison

Let `phi_T` be a nonzero algebraic comparison between these two rank-one
ideal lines, integral and a unit at the selected finite place up to a fixed
ideal. If its archimedean distortion were `o(T)`, rescaling (1.3) to (1.2)
would require an algebraic scalar whose summed archimedean logarithm is

\[
 -\frac16T\log q+o(T)                              \tag{2.1}
\]

while its selected finite valuation and all other finite valuations remain
`O(1)`. The product formula forbids this. Equivalently, any such comparison
must acquire compensating denominators or conjugate expansion of total size

\[
 \boxed{\frac16T\log q-O(1).}                      \tag{2.2}
\]

This is an Arakelov degree statement: the underlying fractional ideal may
be the same, but the two hermitian line metrics differ by degree
`(T/6)log q+O(log T)`.

## 3. Exact cancellation of the proposed surplus

The high companion quotient offered

\[
 \left(\frac23-\frac12\right)T\log q
 =\frac16T\log q.                                  \tag{3.1}
\]

Subtracting the compulsory first-layer comparison cost (2.2) leaves

\[
 0\cdot T+O(\log T),                                \tag{3.2}
\]

before the positive Padé, grid, discriminant, and fixed comparison costs are
charged. Thus the standard Katz coefficient lattice makes the construction
critical, not contradictory.

The explicit bordered companion and Padé cokernel of Notes 844--845 remain
valid. What fails is the claim that the Katz identification of their first
layer has sublinear metric cost.

## 4. What could still repair the route

There are only two viable repairs.

1. **Theta/Hodge contraction.** Equip the Katz line with a genuine modular
   period metric and prove a uniform contraction strictly larger than
   `q^(-T/6)` after all coefficient and derivative growth is removed. The
   bare Rankin--Cohen and direct target Hodge metrics of Notes 389--390 do not
   provide this.
2. **Weight-matched first layer.** Construct a coherent primitive source
   with finite order `T/3` whose complex norm is already
   `q^(T/2+o(T))`, and whose nonsplit linking class lands in the marked Padé
   cokernel. Then the comparison has `o(T)` distortion and Note 839 applies.

Until one of these is proved, `FIL-COMP_(L,T)` cannot satisfy the metric
condition of Note 843 with the existing Katz tower.
