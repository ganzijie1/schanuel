# T4 six-term coordinate normal-function rank-two audit

## 0. Verdict

The optimized six-term family does not need two unrelated motivic classes in
order to obtain two infinitesimal regulator directions.  The single family of
coordinate symbols

```text
xi_(A,b) = {X,Y,Z}
```

has a rank-two Gauss--Manin derivative at `(A,b)=(8,3)`.  In logarithmic
coordinates `u=log A`, `v=log b`, it is

```text
nabla AJ(xi) = A du tensor [omega_p] + b dv tensor [omega_q],
```

where

```text
omega_p = Res(Z Omega/P),
omega_q = Res(YZ^2 Omega/P),
Omega   = dlog X wedge dlog Y wedge dlog Z.
```

The exponent vectors `p=(0,0,1)` and `q=(0,1,2)` are exactly the two strict
interior lattice points of the Newton tetrahedron.  Their residue forms are a
basis of `H^(2,0)`.  Therefore the displayed differential has rank two; at
the target its coefficient matrix in these bases is `diag(8,3)`.

This is a rational/complex infinitesimal-owner theorem.  It does not identify
the real Mahler Hessian with a positive height, construct a self-dual integral
extension, or prove an all-place primitive return.  Those remain the terminal
arithmetic gates.

## 1. The theorem being applied

Doran--Kerr, *Algebraic K-theory of toric hypersurfaces*, Lemma 4.17, treats
a smooth family of toric hypersurfaces whose variable coefficients
`beta_j(s)` multiply the strict interior monomials `y^(mu_j)`.  It proves:

1. the forms

   ```text
   omega_j=Res(y^(mu_j) dlog(y_1)...dlog(y_l)/G)
   ```

   form a basis of the holomorphic top forms; and

2. for the coordinate-symbol Abel--Jacobi class,

   ```text
   nabla_(partial_s) AJ(xi_s)
     = sum_j beta'_j(s) [omega_j(s)].
   ```

The statement is written for a one-parameter disc.  Applying it after
pullback along every analytic curve through a point gives the corresponding
cotangent-valued identity on a multi-parameter base.  No inference from the
Mahler Hessian is used.

Primary source:

- Doran--Kerr, *Algebraic K-theory of toric hypersurfaces*, Lemma 4.17,
  <https://arxiv.org/abs/0809.4669>.

## 2. Application to the optimized family

Write

```text
P_(A,b) = A Z + b YZ^2 - 1 - XY^4Z^7 + X^-1 - Y^-1.
```

Only the two strict-interior coefficients vary.  Thus

```text
beta_p=A, beta_q=b,
d beta_p=A du, d beta_q=b dv.
```

The tetrahedron has cyclic quotient weights `(1,1,1,4) mod 7`, age spectrum
`0,1,1,2,2,3,3`, and `h*=(1,2,2,2)`.  Hence it has precisely the two strict
interior points `p,q`, and the toric residue theorem gives

```text
H^(2,0) = C[omega_p] direct-sum C[omega_q].
```

At `(8,3)` the primitive discriminant is

```text
Delta(8,3)=874628343 != 0,
```

so the characteristic-zero torus fiber is smooth.  Proper faces do not
contain `p,q`; their fixed root-of-unity binomials/trinomials are
nondegenerate.  After a fixed toric resolution there is therefore a smooth
compactified family on a sufficiently small analytic neighbourhood of the
target, as required by the lemma.

In the tangent basis `(partial_u,partial_v)` and Hodge basis
`([omega_p],[omega_q])`, the derivative matrix is

```text
[[8,0],
 [0,3]],
```

with determinant `24`.  The coordinate normal function consequently has
rank two at the target.  The circuit-coordinate comparison still has matrix

```text
[[-2,1],
 [ 1,3]]
```

and determinant `-7`; thus passing to the primitive circuit lattice incurs
the already recorded index seven but does not lower rational rank.

## 3. What this closes

The earlier formulation required either two independent fiber classes or
one family class with rank-two infinitesimal invariant.  The second
alternative is now supplied:

```text
ONE_COORDINATE_CLASS:                         YES
HOLOMORPHIC_TOP_FORM_RANK:                    2
COORDINATE_NORMAL_FUNCTION_DERIVATIVE_RANK:   2
SECOND_UNRELATED_FIBER_CLASS_REQUIRED:        NO
```

This also explains why the exact Boolean Bloch no-go is not fatal.  That
audit proves there is no second cohomology class in its finite alphabet; it
does not contradict a rank-two derivative of the one coordinate class over
the two-dimensional base.

## 4. What remains open

The rank-two identity lives in the complex Gauss--Manin/Hodge realization.
It does not provide any of the following by itself:

1. a saturated integral comparison from the label/circuit lattice;
2. a self-dual integral mixed realization with a canonical positive height;
3. a comparison of that height with the real-slice Mahler Hessian;
4. all remaining Nygaard Smith factors and period-lattice primitivity;
5. payment of the circuit index seven, the large nodal prime, and 2-primary
   boundary torsion with strict surplus; or
6. attachment of this same family owner to the theta/CommonRoy consumer.

In particular, the Mahler function is pluriharmonic in the dominant chamber;
its SPD real Hessian is not thereby a positive `(1,1)` curvature form.

```text
RANK2_COMPLEX_INFINITESIMAL_OWNER:            PROVED
RANK2_INTEGRAL_SELFDUAL_HEIGHT_OWNER:         OPEN
ALL_PLACE_PRIMITIVE_RETURN:                   OPEN
THETA_COMMONROY_SAME_OBJECT_ATTACHMENT:       OPEN
SCHANUEL_PROVED:                              FALSE
```

## 5. Reproducibility

Run

```text
python computations/check_t4_sixterm_coordinate_normal_function_rank2.py
```

The checker reconstructs the simplex age data, the two interior points, the
rank-two coefficient differential, the index-seven circuit comparison, and
the nonzero target discriminant.
