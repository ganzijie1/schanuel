# Clean reduction of an affine exceptional branch

## Rational coordinate change

Suppose a minimal counterexample `a=(a_1,...,a_n)` lies on an affine rational
hyperplane

    m_1 a_1 + ... + m_n a_n = c,

with `m in Z^n` primitive and `c in C`.  Choose
`M in GL_n(Q)` whose first row is `m`, and put `b=M a`.  After clearing
denominators, the fields

    Qbar(a, exp(a))  and  Qbar(b, exp(b))

are algebraic over one another: each `exp(b_i)` is a rational monomial in the
`exp(a_j)`, and conversely.  Hence

    trdeg Qbar(a,exp(a)) = trdeg Qbar(b,exp(b)).

The affine branch is therefore normalized to

    b_1=c.

The remaining coordinates `b'=(b_2,...,b_n)` are the lower-arity problem.

## Exact arithmetic split

The desired inequality for `b` is

    trdeg Qbar(c,b',exp(c),exp(b')) >= n.

Lower-arity Schanuel gives only

    trdeg Qbar(b',exp(b')) >= n-1

when `b'` is Q-linearly independent.  Thus the affine step is equivalent to
the following one-dimensional extension assertion:

    trdeg Qbar(c,b',exp(c),exp(b'))
      >= trdeg Qbar(b',exp(b')) + 1.       (AE)

This assertion is not formal.  It is precisely the arithmetic content that
must be supplied by the affine-exception argument.

There are two cases:

1. If `c` is algebraic, Lindemann--Weierstrass gives that `exp(c)` is
   transcendental for `c != 0`, but one still has to prove that it is not
   algebraic over `Qbar(b',exp(b'))`.
2. If `c` is transcendental, one has to prove that at least one of `c` and
   `exp(c)` is transcendental over the lower-arity field.  Again this is an
   extension statement, not a consequence of lower-arity Schanuel alone.

Therefore “affine exception = induction” is valid only after adding (AE), or
after deriving (AE) from the pointed AJR/differential-closure package.

## Geometric formulation of (AE)

Let `H` be the codimension-one algebraic subgroup of `G_a^n x G_m^n` defined
by the rational character `m`, and let `g_c` be the translate corresponding
to `b_1=c`.  The affine branch is an intersection with the coset `g_c H`.
The needed assertion (AE) says that the fibre coordinate `(c,exp(c))`
contributes a new transcendence direction over the function field generated
by the `H`-coordinates.  In Ax--Schanuel language this is a pointed
one-dimensional exceptional-intersection statement.

The differential-ideal construction of Note 672 supplies the correct place
to insert this condition: if all finite radial derivatives of the branch
equations vanish at the selected point, the resulting stable closure cannot
remain inside a codimension-one affine coset.  Otherwise the failure is
recorded as the explicit extension defect (AE).

## Status

`PROVED`: rational coordinate normalization and equality of transcendence
degrees under the finite algebraic field extension.

`ISOLATED`: the exact missing arithmetic statement is (AE).

`OPEN`: prove (AE) from the finite AJR certificates or from a stronger
pointed Ax--Schanuel theorem; do not infer it from lower-arity Schanuel alone.
