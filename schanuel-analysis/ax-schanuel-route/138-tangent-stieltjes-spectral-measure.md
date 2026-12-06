# Stieltjes spectral measure of the positive kappa kernel

## 1. The positive-sign kernel

Put

```text
g(s)=h(-s)=tan(sqrt(s)/2)/(sqrt(s)/2)
    =sum_(a>=0) mu_a s^a.                         (1.1)
```

The coefficients used in the kappa kernel differ only by the predictable
sign

```text
[s^a]h(s)^k=(-1)^a [s^a]g(s)^k.                 (1.2)
```

Thus all determinant signs can be separated from the positive kernel.

## 2. Exact positive spectral measure

Euler's partial-fraction expansion gives

```text
tan x/x=sum_(n>=1) 8/((2n-1)^2 pi^2-4x^2).      (2.1)
```

Substituting `x=sqrt(s)/2` yields

```text
g(s)=sum_(n>=1) w_n/(1-lambda_n s),              (2.2)

w_n=8/((2n-1)^2 pi^2),
lambda_n=1/((2n-1)^2 pi^2),
sum_n w_n=1.                                     (2.3)
```

### THEOREM 2.1 -- STRICT STIELTJES MOMENTS

The coefficient sequence of `g` is the moment sequence of the positive
discrete probability measure

```text
mu=sum_(n>=1) w_n delta_(lambda_n):

mu_a=int lambda^a dmu(lambda)
    =8(1-2^(-2a-2)) zeta(2a+2)/pi^(2a+2).       (2.4)
```

Every minor of the infinite moment matrix `(mu_(p_i+q_j))` with strictly
increasing nonnegative exponent lists is positive.

### Proof

Formula (2.4) follows by expanding the resolvents in (2.2).  For a square
minor, Andreief's identity writes its determinant as an integral of the
product of two generalized Vandermonde determinants.  On positive,
strictly ordered nodes both determinants have the same positive Schur
factor times the ordinary Vandermonde.  The measure has infinite support,
so the integral is strictly positive.

This supplies a genuine positive self-adjoint spectral model: multiplication
by `lambda` on `L^2(mu)` is compact and positive, with eigenvalues
`lambda_n`; orthogonalizing `1,lambda,lambda^2,...` tridiagonalizes it to a
Jacobi operator whose moments are `mu_a`.

## 3. Powers are also moment sequences

Write

```text
v_a^+(k)=[s^a]g(s)^k.                            (3.1)
```

Condition on independent spectral atoms `Lambda_1,...,Lambda_k` with law
`mu`.  The coefficient of `s^a` in the product of their resolvents is the
complete homogeneous polynomial `h_a(Lambda_1,...,Lambda_k)`.

If `(T_1,...,T_k)` is independent and uniform on the probability simplex,

```text
h_a(lambda_1,...,lambda_k)
 =binom(a+k-1,a)
  E_T[(sum_i T_i lambda_i)^a].                   (3.2)
```

Therefore

```text
v_a^+(k)/binom(a+k-1,a)
```

is itself a Stieltjes moment sequence: it is the moment sequence of the
random convex spectral average `sum_i T_i Lambda_i`.

This proves positivity and Hankel total positivity for every fixed `k`.
It does not by itself prove total positivity of the two-index matrix
`(v_a^+(k))_(a,k)`; that stronger claim is not made.

## 4. Exact raising/lowering recurrence

The tangent differential equation gives

```text
2s g'(s)=1-g(s)+(s/4)g(s)^2.                     (4.1)
```

Apply `2s d/ds` to `g(s)^k` and compare coefficients.

### THEOREM 4.1 -- SPECTRAL POWER RECURRENCE

For `a>=0`, `k>=1`, with `v_(-1)^+(k)=0`,

```text
(2a+k)v_a^+(k)
 =k v_a^+(k-1)+(k/4)v_(a-1)^+(k+1).             (4.2)
```

For the signed coefficients `v_a(k)=[s^a]h(s)^k`, this becomes

```text
(2a+k)v_a(k)
 =k v_a(k-1)-(k/4)v_(a-1)(k+1).                 (4.3)
```

Equation (4.2) is the missing explicit coupling between spectral power `k`
and radial order `a`.  It is triangular in `a` and nearest-neighbor in the
power index after shifting one radial level.

## 5. Consequence for the terminal complex

The double-cover entry of note 135 is the tensor product

```text
v_a(k)v_b(ell).                                  (5.1)
```

Applying (4.3) in the two coordinates expresses every higher radial row as
a combination of four nearest power neighbors.  The resulting operator is
a tensor sum of two Jacobi-type raising/lowering operators, while amplitude
order moves diagonally in the cover lattice.

### TARGET STIELTJES-KOSZUL INTERTWINER

Use (4.3) to construct the basis-level chain map from the restricted tensor
staircase of note 135 to the rectangle Koszul complex.  Prove that:

1. the two one-variable recurrences give the horizontal and vertical
   Veronese maps `A=x^2` and `C=y^2`;
2. amplitude multiplication gives the diagonal map `B=xy`;
3. the identity `AC-B^2=0` is exactly the commutation relation between the
   two recurrences on the double cover;
4. the positive Stieltjes pairing is carried to the Gorenstein pairing at
   the terminal boundary.

This would turn the observed four-state obstruction complex into an exact
spectral/Koszul complex and is the current all-degree route to terminal
saturation.

## 6. Exact checks and later geometric refinement

The checker

```text
tools/verify-tangent-stieltjes-recurrence.py
```

uses rational arithmetic.  In the recorded range it verifies `90` instances
of (4.2), `24309` strict generalized Hankel minors, and `38250` minors of
the two-index power array without finding a nonpositive minor.  Only the
Hankel statement is proved above; the last search is diagnostic and is not
promoted to a total-positivity theorem.

Notes 141--143 refine the algebraic side of the proposed intertwiner.  The
Cartier coordinate turns each spectral fibre into a complete Bernstein
flag.  The four amplitude residues form the power basis
`1,eta,eta^2,eta^3` over `O[[U,V]]`; separately, the normalization of the
`A_3` singularity has four character/divisor-class modules.  Note 173
explains why these two four-fold structures require a comparison map and
cannot be identified automatically.  Thus the Jacobi/Stieltjes operator
supplies a positive real pairing, while the `A_3` matrix factorizations
supply candidate algebraic differentials.  Compatibility of these
structures at the finite terminal boundary remains to be proved.
