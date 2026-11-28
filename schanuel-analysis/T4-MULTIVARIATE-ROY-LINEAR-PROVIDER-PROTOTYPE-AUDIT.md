# T4 genuinely linear multivariate Roy-provider prototype

Date: 2026-11-27

## 1. Verdict

For `r=2` and prefix height `H<=3`, a genuinely linear multivariate analytic
provider exists at the finite algebraic level.  It is not obtained by
multiplying scalar Roy values.  Use the single integer coefficient lattice

```text
P_(A,B)=Z{X_1^a1 X_2^a2 Y_1^b1 Y_2^b2:
             0<=a_j<=A, 0<=b_j<=B},
rank P_(A,B)=(A+1)^2(B+1)^2,                            (1.1)
```

the commuting integral derivations

```text
D_j=partial_(X_j)+Y_j partial_(Y_j),                    (1.2)
```

and the ordinary multijet at one exponential point

```text
J_H(P)=(D^beta P)(xi_1,xi_2,eta_1,eta_2),
|beta|<H.                                               (1.3)
```

Every coordinate in (1.3) is a linear functional of the same integer
coefficient vector.  For `H=3`, the six labels are

```text
(0,0),(1,0),(0,1),(2,0),(1,1),(0,2).                  (1.4)
```

On the six source columns `X^gamma` with the same labels, the evaluation
minor is triangular for every `(xi_1,xi_2)` and has determinant

```text
F_(2,H)=product_(|beta|<H) beta_1! beta_2!,
F_(2,1)=1, F_(2,2)=1, F_(2,3)=4.                      (1.5)
```

Thus the analytic rank is exactly six at `H=3`, independently of the
exponential coordinates `eta_j`.  Placing the six coordinates into the
identically labelled conormal grades and applying the rank-two transverse
readout gives the same exterior, with owner

```text
F_(2,H) Delta^binom(H+1,3).
```

At `H=3` this is `4 Delta^4`.  No copied label or nonlinear value product is
counted.

The finite prototype does not yet supply the required Roy theorem.  A direct
complex pigeonhole/Minkowski estimate at one fixed node sees `2M_H` real
small directions, where `M_H=binom(H+1,2)`.  For the smallest full box
`A=B=1`, the source rank is `16`; at `H=3`, it gives the one-node power

```text
max_(|beta|<3)|D^beta P(xi,eta)|
 <= C(xi,eta) Q^(1-16/12)=C(xi,eta)Q^(-1/3)            (1.6)
```

for a nonzero coefficient vector of height at most `Q`, up to an absolute
partition constant.  With `K` independent nodes, `12` in (1.6) becomes
`12K`.  Already `K=2` is not paid for by the minimal rank-16 box.  The
Waldschmidt--Roy multi-node halo, its exponential scale, relation descent,
nonvanishing and the weighted boundary exterior therefore remain open.

```text
R2_H_LE_3_GENUINELY_LINEAR_PROVIDER:                 CONSTRUCTED_ALGEBRAICALLY
H3_SYMMETRIC_LABEL_COUNT:                            6
H3_SELECTED_ORDINARY_JET_MINOR:                      4
H3_ANALYTIC_EVALUATION_RANK:                        6
SAME_LABELLED_EXTERIOR_OWNER:                       4_TIMES_DELTA_TO_4
MINIMAL_FULL_BOX_SOURCE_RANK_A_EQ_B_EQ_1:           16
ONE_NODE_DIRICHLET_SMALLNESS_EXPONENT_IN_Q:         NEGATIVE_ONE_THIRD
MULTINODE_ROY_HALO_SMALLNESS:                       OPEN
TENSOR_PRODUCT_OF_SCALAR_VALUES_IS_LINEAR_PROVIDER: FALSE
SCHANUEL_PROVED:                                    FALSE
```

## 2. Exact linearity and analytic rank

Write

```text
P=sum_c c_(a1,a2,b1,b2) X_1^a1 X_2^a2 Y_1^b1 Y_2^b2. (2.1)
```

Both operators in (1.2) preserve the integer polynomial ring, commute, and
act linearly on `c`.  Hence (1.3) is one linear map

```text
Phi_H: Z^L -> C^M_H,       L=(A+1)^2(B+1)^2.          (2.2)
```

It is not a map from a rank-one tensor locus and does not use products of
already evaluated values.

Restrict (2.2) to `Y`-degree zero and to the columns `X^gamma`,
`|gamma|<H`.  There `D_j=partial_(X_j)`, so the matrix is

```text
Phi_H[beta,gamma]
 =product_j (gamma_j)_(beta_j) xi_j^(gamma_j-beta_j). (2.3)
```

Order rows and columns by total degree.  Equation (2.3) is triangular and
its diagonal is `product_j beta_j!`, proving (1.5).  In particular, the
full four-variable matrix has rank at least `M_H`; since it has only `M_H`
rows, its rank is exactly `M_H`.

Dividing the rows in (2.3) by `beta!` makes this selected minor unimodular,
but `D^beta/beta!` does not preserve the complete integer lattice with
arbitrary `Y` modes.  Therefore the valid integral provider uses ordinary
jets and pays the factorial index (1.5) once.  This is separate from the
Jacobian-minor owner `Delta^binom(H+1,3)`.

## 3. Same labelled exterior

Let

```text
B_H={beta in N^2: |beta|<H}.                           (3.1)
```

Use `B_H` in the same order for the analytic target of `Phi_H` and for

```text
direct_sum_(h<H) Sym^h(p/p^2).                         (3.2)
```

The placement from (1.3) to (3.2) is the identity on labels.  If the
selected transverse Jacobian is `J` with determinant `Delta`, the returned
readout is

```text
direct_sum_(h<H) Sym^h J                              (3.3)
```

and has determinant `Delta^binom(H+1,3)`.  Composing the selected analytic
minor (2.3), the identity placement, and (3.3) gives exactly

```text
F_(2,H) Delta^binom(H+1,3).                            (3.4)
```

All three maps use the same six labels at `H=3`.  Thus this prototype meets
the finite ``same labelled exterior'' requirement that the scalar Roy packet
failed.

By contrast, if `ell_1(c)` and `ell_2(c)` are scalar Roy values, then
`ell_1(c)ell_2(c)` is quadratic in `c`: scaling `c` by two scales the product
by four.  Such products cannot be columns of (2.2) and are not used here.

## 4. Smallness and height budget

Let `S_H(xi,eta)` be the largest coefficient-row `l1` norm of (2.2).  The
`(Q+1)^L` coefficient vectors in `{0,...,Q}^L` map into a complex box of
radius at most `Q S_H`.  Partitioning its `2M_H` real coordinates and taking
a collision gives a nonzero difference vector of height at most `Q` with

```text
max_beta |Phi_H(c)_beta|
 <= C_H S_H Q^(1-L/(2M_H)).                            (4.1)
```

This proves the elementary one-node estimate (1.6).  It also displays the
exact cost of adding nodes: for `K` nodes, replace `M_H` by the rank of the
combined observation, at most `K M_H` and generically equal to it.  Calling
the output one vector does not remove the factor `2K M_H` from volume.

The ordinary derivations have a transparent coefficient-height cost.  On
the box (1.1), each application of `D_j` increases coefficient `l1` norm by
at most `A+B`.  Therefore

```text
log H_coeff(D^beta P)
 <= log Q+log L+|beta|log(A+B),                        (4.2)
```

and for `H<=3` the added differential height is `O(log(A+B))`.  The source
dimension, however, is the tensor-square

```text
L=((A+1)(B+1))^2,                                     (4.3)
```

not the scalar Roy dimension `(A+1)(B+1)`.  A future asymptotic theorem must
pay for (4.3), all Roy nodes and jets, the ordinary-to-divided factorial
index, and relation descent on this same lattice.  The one-node Dirichlet
bound does not establish the existing `exp(-N^(27/20+o(1)))` halo estimate.

## 5. Exact remaining theorem

A usable continuation may start from (2.2), but must prove a
`MultivariateRoyHaloProvider` with:

1. one integral lattice (1.1) and the literal observations (1.3);
2. simultaneous Waldschmidt--Roy smallness at every required node and jet;
3. a nonzero selected exterior on the same labels `B_H`;
4. relation/conormal/four-face descent with the sole owners in (3.4);
5. total coefficient, factorial, inverse-angle and boundary height below the
   active product-formula budget.

The audit proves that there is no finite rank obstruction at `r=2,H<=3`.
It does not prove this multivariate small-value theorem and does not prove
Schanuel's conjecture.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_multivariate_roy_linear_provider_prototype.py
```

The checker verifies the six-label analytic rank, the ordinary factorial
minor, integral ordinary derivations, literal linearity, the same labelled
exterior owner, failure of scalar-value products to be linear, and the
one-node versus multi-node dimension budget.
