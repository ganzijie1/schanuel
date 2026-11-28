# Origin-jet maximum projected slope: exact duality and active-scale test

Date: 2026-11-28

## 0. Verdict

Let `J=J_m` be the literal origin-jet matrix on the `(A+1) by (B+1)`
coefficient box, and put

```text
F=ker_Z J,       k=rank F,       H=K K^t,
```

where the rows of `K` are any integral basis of the primitive kernel.  Every
rank-`r` projected quotient of `F` is exactly dual to a primitive rank-`r`
sublattice of

```text
F^*=K^t H^(-1) Z^k=P_F Z^n.                         (0.1)
```

If `U in Z^(k by r)` is primitive and `C` is a basis of
`ker_Z(U^t)`, then

```text
det(U^t H^(-1)U)=det(C^t H C)/det H,                (0.2)
covol(pi_(span(KC)^perp) F)=det(U^t H^(-1)U)^(-1/2). (0.3)
```

Thus the maximum projected-slope problem is literally the minimum
subdeterminant problem in the dual Gram form.  At logarithmic exponent scale
it is already rank-one: if

```text
ell=lambda_1(F^*),
```

then Minkowski gives

```text
1/ell <= mu_det(F) <= k/ell.                         (0.4)
```

The worst rank-one direction need not be a projected ambient coordinate and
need not be detected by the full determinant.  For `(A,B,m)=(2,2,7)`, the
kernel has rank two and an exact reduced dual Gram form

```text
diag(403,1842)/1484652=diag(1/3684,1842/1484652).
```

Consequently the rank-one term is the exact `mu_det` owner:

```text
mu_det(F)^2=3684,
min_i ||P_F e_i||^2=2245/1484652 > 1/3684,
2*covol(F)=4 sqrt(742326) < 3684.                    (0.5)
```

Its shortest dual vector is the dense reflected array

```text
[-2/307, 4/307, -2/307;
 -3/1228, 0, 3/1228;
 -1/3684, 2/921, -1/3684],                          (0.6)
```

so the observed owner is a global confluent/Pade-type direction, not a
coordinate quotient.

Most importantly, the earlier square confluent-minor no-go does **not**
falsify the active theorem.  Repeating its balanced-versus-packed minor
comparison on the active schedule gives only

```text
log R_active=Theta(T^2 log N),
(log R_active)/k=N^(9/10+o(1)),                      (0.7)
```

because `k~AB=N^(9/5)` and `T=N^(27/20+o(1))`.  This forces a Pade-type
rank-one bad slope of order at least `N^(9/10+o(1))`, but that is still below
the requested `N^(1+o(1))` ceiling.  It is compatible with, and does not
prove, `JetKernelMaximumProjectedSlope`.

```text
PROJECTED_QUOTIENT_DUAL_SUBDETERMINANT_FORMULA:      PROVED
ALL_RANK_EXPONENT_REDUCES_TO_RANK_ONE:               PROVED
COORDINATE_PROJECTIONS_DETECT_WORST_SLOPE:           FALSE
FULL_DETERMINANT_DETECTS_WORST_SLOPE:                FALSE
EXACT_RANK_TWO_OWNER:                                DENSE_CONFLUENT_PADE
SQUARE_CONFLUENT_MINOR_NOGO_APPLIES_ACTIVE:          FALSE
ACTIVE_CONFLUENT_MINOR_BAD_EXPONENT:                 9/10
JET_KERNEL_MAXIMUM_PROJECTED_SLOPE:                  OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Exact quotient duality

The map `x -> K^t H^(-1)x` identifies the coordinate dual `Z^k` with the
Euclidean dual of `F`.  Let the columns of primitive `U` define a rank-`r`
dual sublattice.  The kernel of `U^t:Z^k -> Z^r` is primitive; choose its
basis `C` and choose `V` with `U^t V=I_r`.  In the unimodular coordinates
`[C,V]`, Schur complementation of the Gram matrix `H` says that the metric
on the orthogonal quotient by `span C` is `(U^t H^(-1)U)^(-1)`.  Taking
determinants proves (0.2).  Since `KC` is the corresponding primitive
sublattice of `F`, its orthogonal quotient is (0.3).

For every rank-`r` sublattice `Gamma subset F^*`, Minkowski's first theorem
inside `span Gamma` gives

```text
det(Gamma)^(1/r)>=ell/sqrt(r).
```

Hence its contribution to `mu_det` is at most `r/ell<=k/ell`; rank one
itself contributes `1/ell`.  Therefore higher ranks can change only the
polynomial factor `k`, never the active logarithmic exponent.

## 2. Exact non-coordinate example

For `(A,B,m)=(2,2,7)`, Hermite normal form gives the saturated kernel basis

```text
K=[-39,48,-9,-16,-16,2,-2,8,0;
   -12105,14880,-2775,-4967,-4976,613,-621,2480,1].
```

Its Gram determinant is `2969304=4*742326`.  The unimodular change
`[[1,310],[1,311]]` diagonalizes the dual binary form as displayed above.
Both diagonal entries are positive and the first is smaller, so the first
vector is the exact shortest vector, without relying on floating-point LLL.
There are only ranks one and two.  The two exact inequalities in (0.5)
therefore prove that rank one is the exact maximum and that neither ambient
coordinates nor the full quotient finds it.

The alternating reflection pattern in (0.6) is the finite confluent analogue
of a discrete orthogonal/Pade residual.  Small experiments for nearby boxes
show the same dense symmetry and long plateaux as `A` grows.  This is
diagnostic evidence, not an asymptotic theorem.

## 3. Comparison with the existing confluent-minor no-go

Write `a=A+1`, `q=B+1`, and assume divisibility only to expose the scale.
A balanced maximal minor uses multiplicity `u=T/q` at each of `q` nodes;
a packed minor uses multiplicity `a` at `p=T/a` consecutive nodes.  The
confluent Vandermonde formula gives

```text
D(v)=product_j G(v_j) product_(i<j)(j-i)^(v_i v_j).
```

The Vandermonde portions dominate and their logarithmic difference is

```text
(T^2/2) log(q/p)+O(T^2)+O(Ta log A)+O((T^2/q)log T).
```

On the active schedule

```text
a=N^(6/5+o(1)), q=N^(3/5+o(1)),
T=N^(27/20+o(1)), p=T/a=N^(3/20+o(1)),
k=(A+1)(B+1)-T=N^(9/5+o(1)).
```

Thus `log(q/p)=(9/20+o(1))log N`, while both displayed factorial errors
have smaller power than `T^2`.  Cauchy--Binet and Minkowski, exactly as in
the square no-go, produce a short dual vector with

```text
log(1/ell) >= (log R_active)/k-O(log k)
            =N^(27/10-9/5+o(1))=N^(9/10+o(1)).
```

In the old square regime, the minor-ratio exponent divided by the kernel
rank was quadratic and contradicted a little-oh quadratic target.  The
active box has much greater redundancy, so the same mechanism is
subcritical.  It supplies a lower benchmark for any future upper theorem,
not a counterexample to the desired exponent one.

## 4. Reproduction

Run

```powershell
python computations/check_t4_origin_jet_maximum_projected_slope_duality.py
```

The checker verifies (0.2) on exact primitive examples, reconstructs the
literal rank-two jet kernel and its reduced dual form, proves both strict
comparisons in (0.5), checks the dense vector, and verifies the active
exponent arithmetic.
