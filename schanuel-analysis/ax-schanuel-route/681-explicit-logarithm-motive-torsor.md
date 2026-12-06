# Explicit logarithm-motive torsor model

## The mixed Hodge object

Let `K=Q(alpha_1,...,alpha_n)` and

    X=G_m,   Y={1,alpha_1,...,alpha_n}.

For multiplicatively independent `alpha_i`, the relative object
`M=H^1(X,Y)` has one Tate direction and `n` independent extension directions.
In a Betti/de Rham basis its comparison matrix can be represented schematically
by

    C = [ 2*pi*i   log(alpha_1) ... log(alpha_n) ]
        [   0          1       ...       0       ]
        [   0          0       ...       1       ]

up to the choice of dual bases and signs.  The corresponding motivic Galois
group is the semidirect product

    G = G_m ⋉ G_a^n,

represented by matrices

    [ lambda  u_1 ... u_n ]
    [   0      1  ...  0  ]
    [   ...                ]

and has dimension `n+1`.

The multiplicative-independence hypothesis is exactly what prevents the
extension coordinates `u_i` from satisfying a rational linear relation.

## Arithmetic period inequality

For this explicit object, the classical André inequality is the concrete
statement

    trdeg_Q Q(2*pi*i, alpha_1,...,alpha_n,
              log(alpha_1),...,log(alpha_n)) >= n+1.

Since `2*pi*i` is transcendental and adjoining it can increase the
transcendence degree by at most one, this implies

    trdeg_Q Q(alpha_1,...,alpha_n,
              log(alpha_1),...,log(alpha_n)) >= n.

Taking `alpha_i=exp(a_i)` gives Schanuel.

## Fixed-fibre AJR interpretation

The desired pointed AJR can now be phrased as a finite comparison-torsor
statement for this explicit matrix: after choosing the selected logarithm
branch, the horizontal coordinate functions of the torsor must map to the
actual generators of `I(W)` and their first `q_0` covariant derivatives must
vanish at the selected comparison point.

The matrix model alone does not provide this vanishing.  It provides the
correct dimension and identifies the exact source of the `2*pi*i` period, but
the fixed-fibre specialization must still show that no nontrivial polynomial
relation collapses the `n` extension coordinates.

## Consequence

This explicit model separates three independent assertions:

1. `dim G=n+1` (algebraic/motivic computation);
2. the classical period inequality for the selected fibre;
3. the finite horizontal jet comparison with `I(W)`.

Only (1) is currently unconditional in the arbitrary complex setting.  The
Ax--Schanuel route can use (3) to reduce (2) to the pointed stable-closure
contradiction, but cannot infer (2) from (1) alone.

## Status

`PROVED MODEL`: explicit group, dimension, and target period matrix.

`OPEN`: fixed-fibre comparison/period inequality and its finite jet realization.
