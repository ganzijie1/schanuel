# Barycentric simplex form of the collision chambers

## 1. Three boundary distances

Fix a leading collision label

```text
w=r+k+l,       m=e+k-l.                         (1.1)
```

On either sign chamber define

```text
alpha=r,
beta=|e|,
gamma=L-r-|e|.                                  (1.2)
```

The source constraints say exactly

```text
alpha,beta,gamma>=0,       alpha+beta+gamma=L.  (1.3)
```

Thus every collision chamber is a parity sublattice of the standard
integer `L`-simplex.

### THEOREM 1.1 -- COLLISION-SIMPLEX-PARAMETRIZATION

On the positive chamber `e>=0`,

```text
k=(w+m-L+gamma)/2,
l=(w-m-alpha+beta)/2.                           (1.4)
```

On the negative chamber `e<=0`,

```text
k=(w+m-alpha+beta)/2,
l=(w-m-L+gamma)/2.                              (1.5)
```

Conversely every nonnegative triple satisfying (1.3), the displayed parity
conditions, and `0<=k,l<=2L` reconstructs one column in the corresponding
chamber.

### Proof

For `e>=0`, equations (1.1) give

```text
r+e=w+m-2k,       r-e=w-m-2l.                  (1.6)
```

Use `r=alpha`, `e=beta`, and `alpha+beta=L-gamma` to obtain (1.4).  For
`e<=0`, put `beta=-e` and use

```text
r-e=w+m-2k,       r+e=w-m-2l.                  (1.7)
```

This gives (1.5).  The converse follows by reversing the calculation.

## 2. The amplitude is a simplex Bernstein kernel

In the barycentric coordinates, the normalized Newton amplitude is simply

```text
A_(alpha,beta)(t)=(2+t)^alpha(1+t)^beta.        (2.1)
```

Its coefficient is

```text
[t^h]A_(alpha,beta)
 =sum_(j=0)^h binom(alpha,j)2^(alpha-j)
                 binom(beta,h-j).               (2.2)
```

Every summand is nonnegative, and the falling factorials in (2.2) vanish
automatically on the appropriate simplex faces.  The unused barycentric
coordinate `gamma` is the distance to the third face.  Hence the amplitude
convolution is not an arbitrary column-dependent unit: it is the binomial
path kernel on an integer simplex.

The two sign chambers use the same kernel (2.1); only the affine recovery of
`(k,l)` from `(alpha,beta,gamma)` changes according to (1.4) or (1.5).
Their common face is `beta=0`, i.e. `e=0`.

## 3. A positive-network formulation

Formula (2.2) is the weight of paths with `alpha` steps of type `(2+t)` and
`beta` steps of type `(1+t)`.  Tensor it with the falling-factorial
coefficient networks of the two chamber power kernels in note 121.  On one
open chamber, all edge weights are fixed-sign after orienting the tanh
coordinate once; the node labels are affine functions of the simplex
coordinates by (1.4) or (1.5).

### SUPERSEDED TARGET SIMPLEX-LGV-COLLISION-MINOR

Construct sources and sinks on the triangular network (1.3) so that its
nonintersecting path determinant is the collision minor in the blown cone
chart.  Prove that the parity sublattice has a unique extremal path family,
or that all path families have the same orientation.

This would prove chamber regularity coefficientwise and prevent the
specialization at the actual binomial weights from cancelling.  The common
face `beta=0` would then glue by the identity, because the chart ratio in
note 121 is `(1+t)^(2e)=1` there.

Note 126 proves the same local noncancellation more sharply: after scaling,
the pure tanh Newton determinant is `1 mod 3` and every nonconstant
amplitude diagonal step has strictly larger 3-adic valuation.  Thus an LGV
orientation is no longer needed for the local theorem.

## 4. Relation to multivariate Hahn theory

The state space (1.3), its binomial edge kernel (2.2), and the quadratic
spectral labels inherited from `(k,l)` have the form of a finite
multivariate Hahn/Krawtchouk system on a simplex.  This explains why the
one-variable Hahn transform and the earlier Veronese parity correction meet
at the terminal crossing.

No multivariate orthogonality theorem is invoked here: ordinary
orthogonality alone would not prove the required selected minor.  The usable
statement must be the explicit LGV orientation in the preceding target.
