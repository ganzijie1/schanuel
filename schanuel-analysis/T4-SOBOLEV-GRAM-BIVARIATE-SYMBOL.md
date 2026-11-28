# Exact bivariate symbol of the stationary Sobolev Gram matrix

Date: 2026-11-28

## 0. Verdict

Let `J=J_(A,W-1,T)` be the stationary confluent jet matrix, put `m=A+1`,
and let `G=J J^t`.  Before truncating the row indices at `T`, its exact
exponential generating kernel is

```text
F_(m,W)(u,v)
 =sum_(a,b>=0) G_(a,b) u^a/a! v^b/b!
 =(sum_(i=0)^(m-1)(uv)^i)(sum_(j=0)^(W-1) exp(j(u+v))).   (0.1)
```

Equivalently,

```text
F_(m,W)(u,v)
 =(1-(uv)^m)/(1-uv)
  *(1-exp(W(u+v)))/(1-exp(u+v)).                    (0.2)
```

The active matrix `G` is exactly the north-west `T x T` coefficient section
of this kernel.  Thus the growing-order discrete Sobolev Christoffel problem
has an explicit two-factor symbol: a derivative geometric kernel in `uv` and
a finite-interval Dirichlet kernel in `u+v`.  Both derivative and endpoint
boundaries occur as the two numerator factors in (0.2).

```text
BIVARIATE_SOBOLEV_GRAM_SYMBOL:                      PROVED
DERIVATIVE_NODE_FACTOR_SEPARATION:                  PROVED
ACTIVE_GRAM_IS_T_BY_T_COEFFICIENT_SECTION:          PROVED
EXACT_BOUNDARY_NUMERATORS_RETAINED:                 PROVED
DOUBLE_DISPLACEMENT_RANK_AT_MOST_FOUR:              PROVED
FINITE_SECTION_CHRISTOFFEL_INVERSE_ASYMPTOTICS:     OPEN
PRIMITIVE_EXTERIOR_BOUND_FROM_BIVARIATE_SYMBOL:      OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Coefficient proof

The jet column indexed by derivative order `i` and node `j` has entry

```text
J_(a;(i,j))=(a)_i j^(a-i),
```

with zero value for `a<i`.  Therefore

```text
G_(a,b)=sum_(j=0)^(W-1) sum_(i=0)^(m-1)
        (a)_i(b)_i j^(a+b-2i).                     (1.1)
```

After multiplication by `u^a/a! v^b/b!`, summing `a,b>=i` gives

```text
(uv)^i exp(ju)exp(jv).
```

Summing `i` and `j` proves (0.1).  The two finite geometric-sum identities
give (0.2).

## 2. Why this improves the analytic target

Formula (0.2) is more specific than an abstract Sobolev orthogonality
statement.  It provides:

* an exact coefficient symbol with no bulk approximation;
* a separation of the derivative cutoff `m` from the spectral window `W`;
* explicit numerator terms encoding both growing-order and spatial boundary
  layers;
* a natural starting point for a two-variable saddle point, displacement
  equation, or integrable-kernel analysis of the finite section.

Multiplying (0.2) through gives the exact functional equation

```text
(1-uv)(1-exp(u+v))F_(m,W)
 =(1-(uv)^m)(1-exp(W(u+v))).                        (2.1)
```

Coefficient extraction turns (2.1) into a finite-difference/displacement
recurrence with explicit boundary forcing.  It may be preferable to forcing
the problem into scalar Hahn or fixed-order Sobolev families.

More explicitly, index matrices from `0` to `T-1`, let

```text
U_(a,r)=binom(a,r),
S_(a,r)=a if r=a-1, and 0 otherwise,
P(G)=U G U^t,  Q(G)=S G S^t.
```

Multiplication of an exponential generating kernel by `exp(u+v)` and `uv`
corresponds respectively to `P` and `Q`.  Hence (2.1) gives the exact finite-
section identity

```text
G-P(G)-Q(G)+Q(P(G))
 =e_0 e_0^t-w w^t-r r^t+z z^t,                    (2.2)
```

where

```text
w_a=W^a,
r_a=m! if a=m and 0 otherwise,
z_a=(a)_m W^(a-m) if a>=m and 0 otherwise.
```

Vectors with indices outside the `T` section are zero.  Therefore the double
displacement rank is at most four, uniformly in `m,W,T`.  This is a genuine
structured-matrix tool for the active growing-order kernel.  It does not by
itself control `G^(-1)` in the arithmetic metric, but it reduces all
nonstationarity to four explicit boundary generators.

## 3. Remaining arithmetic step

Knowing the real kernel does not yet bound primitive integer classes.  The
needed result is still a uniform estimate on all exterior minors of

```text
Pi_F=I-J^t G^(-1)J
```

for primitive classes modulo the saturated jet-row lattice.  A successful
analysis of (0.2) must therefore deliver not only entrywise or operator-norm
asymptotics for `G^(-1)`, but fraction-free denominator control and lower
bounds for primitive exterior projection volumes at the rank-proportional
scale.

## 4. Audit

Run:

```powershell
python computations/check_t4_sobolev_gram_bivariate_symbol.py
```

The checker compares direct Gram entries with coefficient extraction from
(0.1) in multiple finite models and checks the active exponent parameters.
