# Full staircase terminal: dyadic Sobolev-Gram and complete Smith gap

Date: 2026-11-28

## 0. Terminal verdict

For the true short staircase, the desired estimate

```text
sum_r log(g_r/rho_r)=O(T^2/log T)                  (0.1)
```

has not been proved or disproved.  Here `rho_r` is the orthogonal row pivot
and `g_r` is the complete successive Smith image gcd on the same previous
kernel.  The exact identity

```text
sum_r log(g_r/rho_r)
 =log covol(L)-log covol(L_S)                      (0.2)
```

reduces the problem correctly, but the currently available estimates leave
the interval between `Omega(T^2/log T)` and `O(T^2)`.

This audit identifies the exact analytic object and a sufficient multiscale
criterion.  The row Gram is a discrete two-variable Sobolev moment matrix,
followed by a Schur projection against all base monomials `x^h`, `h<T`.
Partitioning the staircase into dyadic `k` blocks gives block sizes
`q_b=Theta(T/log T)` and

```text
sum_b q_b^2=Theta(T^2/log T).                      (0.3)
```

The initially proposed bare block bound `log(G_b/V_b)=O(q_b^2)` is false:
the first block already carries the forced primorial baseline
`Omega(T^2/log T)`, while its square size is only
`Theta(T^2/(log T)^2)`.  The corrected supplier subtracts this explicit
baseline and asks for only the excess Smith and angle loss to be `O(q_b^2)`.

Standard continuous Christoffel/Hilbert estimates do not prove the supplier:
the active degrees satisfy `a>>B`, causing exponential endpoint
concentration in the discrete measure.  A fixed exact model verifies this
degeneration.  Random concentration also does not apply directly because
the matrix and its weights are deterministic and highly nonisotropic.

```text
FULL_STAIRCASE_SUM_LOG_G_OVER_RHO:                 OPEN
TRUE_GRAM_OBJECT:                                  DISCRETE_DIAGONAL_SOBOLEV_SCHUR_COMPLEMENT
DYADIC_BLOCK_SQUARE_BUDGET:                        Theta(T^2/log_T)
BARE_BLOCK_O_q2_SUPPLIER:                          FALSE_PRIMORIAL_BASELINE
EXCESS_BLOCK_O_q2_SUPPLIER_IMPLIES_TARGET:         PROVED_CONDITIONALLY
CONTINUOUS_CHRISTOFFEL_TRANSFER:                   INVALID_WITHOUT_HIGH_DEGREE_DISCRETE_CONTROL
ENDPOINT_CONCENTRATION:                            PROVED_IN_POWER_MOMENT_SUBMODEL
COMPLETE_SMITH_EXCESS_BY_BLOCK:                    OPEN
ACTIVE_OMEGA_T2_COUNTEREXAMPLE:                    NOT_OBTAINED
TARGET_ARCHIMEDEAN_TERMINAL:                       OPEN_PRECISE_SUPPLIER_IDENTIFIED
SCHANUEL_PROVED:                                   FALSE
```

## 1. The exact discrete Sobolev moment object

For a polynomial `f(x,y)`, define its row on coefficient columns `(i,j)` by

```text
R_f[i,j]=(partial_x^i f)(j,j),
0<=i<m, 0<=j<=B.                                   (1.1)
```

Then

```text
R_(x^h)=F_h,
R_(x^a y^k)=ell_(k,a).                             (1.2)
```

The ambient row inner product is exactly

```text
<f,g>_Sob
 =sum_(j=0)^B sum_(i=0)^(m-1)
   (partial_x^i f)(j,j)(partial_x^i g)(j,j).        (1.3)
```

Let `U=span{x^h:0<=h<T}` and let `pi_U_perp` denote orthogonal projection
for (1.3).  The staircase Schur matrix is

```text
S_(alpha,beta)
 =<pi_U_perp(x^a y^k),pi_U_perp(x^b y^l)>_Sob.     (1.4)
```

This identifies the needed Christoffel problem exactly.  It is not the
ordinary continuous moment problem on `[0,1]^2`: the support is the diagonal
integer set `(j,j)`, derivatives occur only in `x`, and the projection degree
`T` is much larger than the number `B+1` of spectral nodes.

## 2. Dyadic staircase geometry

Use the certified lengths

```text
A_k asymp T/(k log T),  1<=k<=K asymp T/m.         (2.1)
```

Put level `k` in block `b` when `2^b<=k<2^(b+1)`.  Then

```text
q_b=sum_(k in block b) A_k
    =Theta(T/log T),                               (2.2)
number of nonempty blocks=Theta(log K)=Theta(log T). (2.3)
```

Consequently

```text
sum_b q_b^2=Theta(T^2/log T).                      (2.4)
```

This is the useful multiscale gain.  Treating all `q=Theta(T)` rows as one
moment block permits an `O(q^2)=O(T^2)` angle loss and misses the target by a
logarithm.

## 3. A sufficient same-object block theorem

Order the dyadic blocks and let `L_(b-1)` be the saturated kernel after the
base rows and all earlier blocks.  Within block `b`, let

```text
G_b=product of the complete successive image gcds g_r,
V_b=product of the orthogonal pivots rho_r.         (3.1)
```

These are computed on the same object `L_(b-1)`.  Exact Schur--Smith
factorization gives

```text
log(covol(L_(b-1))/covol(L_b))=log(G_b/V_b).        (3.2)
```

The bare block estimate

```text
log(G_b/V_b)<=C q_b^2                              (3.3)
```

is false for the first block, whose left side is
`Omega(T^2/log T)` while `q_b^2=Theta(T^2/(log T)^2)`.

After removing the explicit primorial-minus-numerator baseline, the
structured sufficient pair is

```text
log(G_b/Pi_b)<=C_1 q_b^2,
-log(V_b/N_b)<=C_2 q_b^2,                          (3.4)
```

where `Pi_b` is the product of the certified primorial factors and `N_b` is
the product of the corresponding ambient numerator bounds.  The already
proved frontier estimate controls `log(Pi_b/N_b)` in total by
`O(T^2/log T)`.  Summing (3.4) would therefore prove (0.1).

Neither inequality in (3.4) is currently known.  Importantly, proving only
the Gram inequality while leaving `G_b/Pi_b` uncontrolled, or only the Smith
inequality while leaving `V_b/N_b` uncontrolled, does not close the same-
object comparison.

## 4. Why continuous Christoffel asymptotics do not transfer

Already for `m=1`, monomial rows on nodes `0,...,B` have power sums

```text
S_d=sum_(j=0)^B j^d.                               (4.1)
```

The correlation of consecutive degree rows is

```text
corr(d,d+1)=S_(2d+1)/sqrt(S_(2d)S_(2d+2)).         (4.2)
```

When `d/B` grows, both rows concentrate at the endpoint `j=B`.  The first
correction is governed by

```text
((B-1)/B)^d=exp(-d/B+O(d/B^2)),                    (4.3)
```

so the angle can be exponentially small in `d/B`.  The checker verifies
this monotonically in exact rational examples.

In the active frontier,

```text
max a/B asymp T/(B log T)=N^(3/4+o(1))/log N,      (4.4)
```

and hence the regime is far outside uniform Riemann-sum approximation by a
continuous Hilbert or Jacobi weight.  Continuous Christoffel formulas can
still guide a conjecture, but they are not a proof of (3.3).

The derivative multiplicity `m` spreads mass over confluent columns, but it
does not remove the need for a discrete high-degree estimate after the large
base-space Schur projection.

## 5. Status of other proposed tools

### Toeplitz or block-moment symbols

The unprojected matrix has a moment structure, but the Schur complement by
`U=span{x^h:h<T}` is neither stationary nor a fixed-band Toeplitz section.
No uniform positive symbol has been established.  A symbol argument would
need to retain the finite endpoint and confluent derivative weights.

### Bost slopes and capacity

The exact slope identity is (3.2).  General slope inequalities recover the
global primitive bound but do not bound the block quotient slope without a
metric estimate for this evaluation map.  Capacity language repackages the
missing lower bound; it does not currently supply it.

### Random concentration

There is no independent sampling in (1.3).  Randomly thinning nodes can give
an average Gram estimate, but transferring it back to the deterministic full
matrix and simultaneously controlling the Smith index is unproved.  Thus no
probabilistic statement is used as a deterministic certificate.

## 6. Fixed endpoint-degeneration certificate

For `B=8`, define the exact rational angle

```text
sin^2 angle_d
 =1-S_(2d+1)^2/(S_(2d)S_(2d+2)).                  (6.1)
```

At degrees `d=16,32,64`, direct exact arithmetic shows strict decay of the
angle and growth of `-log sin angle_d` comparable to `d/B`.  This is a
low-memory certificate of the obstruction in Section 4, not an active-scale
counterexample.

The earlier Hilbert determinant model also gives a quadratic block-angle
loss `exp(-Theta(R^2))`.  Dyadic summation shows why an `O(q_b^2)` theorem
would be exactly affordable, rather than harmless term by term.

## 7. Current terminal interval

For the true active staircase, what remains rigorous is

```text
Omega(T^2/log T)
 <=sum_r log(g_r/rho_r)
 <=O(T^2).                                         (7.1)
```

No `Omega(T^2)` example has been obtained for the true projected staircase,
and no proof of the upper bound `O(T^2/log T)` has been obtained.  The
smallest precise next theorem is the block supplier (3.3), or equivalently
the paired estimates (3.4), for the discrete Sobolev Schur object (1.4).

## 8. Reproduction

Run

```powershell
python computations/check_t4_staircase_dyadic_sobolev_gram_terminal.py
```

The checker verifies the exact Sobolev row identity, the dyadic square
budget, the conditional block implication algebra, and the exact endpoint
concentration certificate using fixed small matrices only.
