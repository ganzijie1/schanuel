# Radial derivatives are finite combinations of Tate derivatives

## Commuting tangent derivations

On the ambient exponential group use

    delta_i = partial_{x_i} + y_i partial_{y_i}.

These derivations commute:

    [delta_i,delta_j] = 0,

and the radial derivation is

    R = sum_i x_i delta_i.

The coefficient identities are

    delta_i(x_j) = KroneckerDelta(i,j),
    delta_i(y_j) = KroneckerDelta(i,j)y_j.

## Normal-ordering lemma

For every `k >= 0` there are polynomials
`P_(k,alpha)(x,y)`, with `|alpha| <= k`, such that

    R^k = sum_{|alpha|<=k} P_(k,alpha)(x,y) delta^alpha.

This follows by induction.  The case `k=0` is immediate.  If the formula
holds for `k`, then applying `R=sum_i x_i delta_i` and using the Leibniz rule
gives

    R(P delta^alpha f)
      = sum_i x_i (delta_i P) delta^alpha f
        + sum_i x_i P delta^(alpha+e_i) f.

The first term preserves the derivative order and the second raises it by one,
so the claimed finite expansion follows for `k+1`.

In one variable this is the familiar Stirling normal ordering

    (x delta)^k = sum_{j=0}^k S(k,j)x^j delta^j.

## Consequence at the selected point

Let `p=(a,exp(a))`.  If

    (delta^alpha f)(p)=0       for every |alpha| <= N,

then

    (R^k f)(p)=0               for every k <= N.

Indeed, every term in the normal-ordered expansion of `R^k` has derivative
order at most `k`.

Therefore the finite AJR package from Note 616, provided its Tate-jet depth
`N` is at least the Noetherian stabilization index `q_0` of Note 672, implies
all pointed differential-closure hypotheses:

    AJR_N  +  N >= q_0
       =>  (R^k f_j)(p)=0 for k<=q_0.

Combining Notes 672 and 674 then produces an `R`-stable variety through `p`
of dimension at most `dim W`, contradicting the Ax--Schanuel radial gap.

## Exact remaining issue

This bridge removes the directional mismatch between the arithmetic and
geometric constructions.  The remaining requirements are now finite and
explicit:

1. bound or compute a Noetherian stabilization index `q_0` for the chosen
   relation generators;
2. construct AJR certificates through Tate order `N >= q_0`;
3. verify that the AJR comparison is faithful on the actual ideal `I(W)`.

No assertion that the tangency locus itself contains `p` is used.

## Status

`PROVED`: finite normal-ordering implication from Tate jets to radial jets.

`REDUCED`: the Ax--Schanuel route now has one finite arithmetic target, AJR at
depth at least the differential-ideal stabilization index.
