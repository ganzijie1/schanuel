# A unit-Toeplitz lemma for the `v=s` local beta recursion

The `v=s` data suggest a general mechanism behind the unit pivot minors.
After removing the common factor `t^s w^(2s)`, the two endpoint spine symbols
are

`h_0(z)=H_s(z)`,  `h_1(z)=(1+t)^(-1)H_s(z)`,

with `z=tw` and `H_s(0)=1`. Consequently both lie in
`1+(t,w)Q[[t,w]]`.

## Unit-Toeplitz lemma

Let `h_0,h_1` be formal power series with constant term `1`. Form the
coefficient map on a finite initial Ferrers staircase using the two radial
parities of `h_0,h_1`, and order rows by increasing stage and then parity.
The matrix of the coefficient map, after the within-stage parity shear, is
block lower triangular with diagonal blocks

`I_2 tensor [[1,0],[*,1]]`.

Hence every initial-stage restriction has determinant `1`, and the successive
right inverses are integral and compatible with truncation.

### Proof

Multiplication by a series with constant coefficient `1` is a lower
unitriangular Toeplitz operator in coefficient order.  The two parity copies
give `I_2 tensor T(h_0)` and `I_2 tensor T(h_1)`.  The only coefficient that
can remain in the same Ferrers stage is the explicitly prescribed parity
shear; factoring it leaves a strictly stage-raising operator.  Every finite
initial restriction therefore has determinant equal to the product of unit
diagonal entries, namely `1`.

## Application to `v=s`

The Hermite support identity gives, for the `v=s` stages,

`(Q_k+epsilon,2s+j) -> (Q_k+epsilon+r,2s+j+2r)`.

All positive excesses raise the stage; the possible same-stage term is the
known parity shear.  Thus the only missing identification is that the
relation-compatible common-image sections used to define `beta_k` have
coefficient symbols `h_0,h_1` above.  If this identification is established,
the all-order `v=s` local surjectivity and unimodular pivot theorem follows
immediately from the lemma, without any dimension count or large determinant.

The exact recursion for `s=1,2,3` and the lightweight modular recursion for
`s=4` both produce precisely the predicted unit diagonal blocks.  The
remaining proof task is therefore an explicit construction of the
common-image sections realizing these two Toeplitz spines; this is a
generating-function identity, not a new nonvanishing conjecture.
