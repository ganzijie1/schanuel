# Graded alternating Roy consumer: independent small-column audit

Date: 2026-11-27

## 1. Verdict

There is no shortage of independent small vectors in the **raw
Waldschmidt coefficient lattice**.  Keeping the whole affine fibre in the
box argument, rather than one difference of two points, gives

```text
q >= L-O(U^2/Delta)
```

linearly independent integer auxiliary polynomials, each satisfying the
same individual Roy small-value bound.  For the current tuple

```text
(t0,t1,s1,u)=(6/5,3/5,33/50,27/20),
```

this is `N^(9/5)-O(N^(17/10+o(1)))`, much larger than every proposed packet
rank `r=N^(rho+o(1))` with `rho<=33/50`.

This does **not** yet provide the `r` columns of a
`GradedAlternatingRoyConsumer`.  The actual relation-descended/T4 endpoint
is a quotient of the coefficient lattice.  The exceptional codimension
`N^(17/10+o(1))` is larger than both the proposed packet rank and the
`N^(6/5+o(1))` curve section rank, so dimension theory permits the endpoint
map to kill the entire short space.

Multiplying one selected polynomial `P` by distinct monomials gives
independent coefficient columns, but it does not solve this problem.  Its
evaluation determinant is exactly a product of repeated values of the same
function; at one confluent node its Wronskian is `f^r` times a fixed
Vandermonde.  This is a top exterior power of one principal module, not `r`
independent arithmetic certificates.

Bombieri--Vaaler's full-basis Siegel lemma also does not close the gap.  It
controls a **product** of norms in the exact homogeneous kernel by the
primitive row-Pluecker quotient.  Waldschmidt's disk inequalities are
archimedean approximate inequalities, not that exact kernel, and the
primitive row-Pluecker quotient is not the actual T2 weighted Gram.  The
latter can vary arbitrarily after fixing the former.

```text
RAW_WALDSCHMIDT_INDEPENDENT_SMALL_COLUMNS: PROVED
RAW_INDIVIDUAL_NOT_MERELY_PRODUCT_SMALLNESS: PROVED
ONE_P_MONOMIAL_SHIFTS_COEFFICIENT_INDEPENDENCE: PROVED
ONE_P_MONOMIAL_SHIFTS_ARITHMETIC_INDEPENDENCE: FALSE
ONE_P_CONFLUENT_DETERMINANT: SAME_FUNCTION_POWER
BOMBIERI_VAALER_PRODUCT_EQUALS_T2_WEIGHTED_GRAM: FALSE
ACTUAL_T4_ENDPOINT_SURVIVAL_OF_R_SHORT_COLUMNS: OPEN
MINIMAL_NEW_THEOREM: RestrictedMultiAuxiliaryRoySurvival
GRADED_ALTERNATING_ROY_CONSUMER: OPEN
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not used, cited or mined.

## 2. The raw multivector theorem

Let `ell_1,...,ell_mu` be the complex linear forms used in Waldschmidt's
auxiliary-function lemma, let `X=floor(exp(S))`, and partition
`{0,...,X}^L` by the same real and imaginary value boxes as in the one-vector
proof.  If their number is `B_box`, one box contains at least

```text
(X+1)^L/B_box                                      (2.1)
```

integer points.  An affine real `d`-plane meets this cube in at most
`(X+1)^d` points: some projection to `d` coordinate axes is injective on its
direction space.  Hence the affine span of the selected fibre has dimension
at least

```text
q=L-ceil(log(B_box)/log(X+1)).                     (2.2)
```

Taking differences from one base point gives `q` linearly independent
integer vectors.  Every difference has coefficient norm at most `2X`, and
every linear form is bounded by twice one box diameter.  Thus **each** of the
`q` vectors belongs to the enlarged Roy convex body.  This is stronger than
a bound on the geometric mean of their norms.

In Waldschmidt's proof the logarithm of the box count is

```text
O(U^2/log(R/r_disc)),
```

so with coefficient logarithmic height `Delta` and fixed radius ratio,

```text
codim(short span)=O(U^2/Delta).                    (2.3)
```

At the current scale `Delta=N`, `U=N^u`, and
`L=N^(t0+t1+o(1))`, equations (2.2)--(2.3) give

```text
dim(short span)
 >= N^(9/5+o(1))-O(N^(17/10+o(1))).               (2.4)
```

The result is simultaneous: the polynomials can be selected at once in one
coefficient lattice, for the same exponential tuple and the same set of Roy
rows.  They are not obtained by rerunning an existential theorem with
unrelated object keys.  The theorem only asserts linear independence and
individual smallness.  It does not assert that the generated sublattice is
primitive; any saturation index must still have an explicit owner.

Disjoint `W`-spectral blocks give an even more visibly independent raw
family, but their number has exponent below
`1+t0+t1-2u=1/10`.  Internal independent vectors in each block remain
plentiful; the block labels themselves cannot be counted again as an
additional independent dimension budget.

## 3. Why shifts of one polynomial are not the desired columns

Let

```text
f(z)=P(z,exp z).
```

If the degree box has a margin of at least `r-1`, then

```text
P, ZP, ..., Z^(r-1)P                              (3.1)
```

are linearly independent in the coefficient lattice.  Their disk norms are
still small: on `|z|<=R`, the largest extra logarithmic cost is

```text
(r-1) log R.                                      (3.2)
```

For `r=N^(rho+o(1))`, `rho<=33/50`, this is `o(N^u)`, and
`r=o(N^t0)` leaves the original coefficient dimension asymptotically
unchanged.  Thus (3.1) is a valid raw independent small-column construction.

However, at distinct nodes `x_0,...,x_(r-1)`, its evaluation matrix is

```text
(x_i^j f(x_i))_(i,j),
det = (product_i f(x_i)) product_(i<j)(x_j-x_i).   (3.3)
```

At one node, using derivative rows `0,...,r-1`, the exact Wronskian identity
is

```text
Wr(f,zf,...,z^(r-1)f)(x)
 = f(x)^r product_(j=0)^(r-1) j!.                 (3.4)
```

Equations (3.3)--(3.4) distinguish coefficient independence from arithmetic
independence.  All columns lie in the principal module generated by `P`, and
the alternating value repeats the same scalar factor.  Calling (3.4) `r`
independent certificates would merely rename a power of one certificate.

The same warning applies to translated production grades of one selected
column.  A nonzero top exterior vector in the coefficient lattice is not yet
the nonzero top exterior of the actual endpoint map.  To avoid the common
factor one must use genuinely independent `P_1,...,P_r` from Section 2 and
then prove that their actual endpoint images remain independent.

## 4. What Bombieri--Vaaler proves here

For a full-row-rank integer matrix `A` of size `m x L`, Bombieri--Vaaler
provides `L-m` independent vectors in `ker_Z A` with

```text
product_i ||x_i||_infinity
 <= sqrt(det(A A^T))/Delta_m(A),                   (4.1)
```

where `Delta_m(A)` is the gcd of the maximal minors.  The right side is the
Euclidean norm of the primitive row-Pluecker vector.

The exact origin constraints

```text
A0[k,(i,j)]=(k)_i j^(k-i)                         (4.2)
```

are an admissible matrix for (4.1).  They encode exact origin vanishing, but
not the approximate disk and translated-grid inequalities.  Applying (4.1)
to (4.2) therefore supplies a homogeneous origin-kernel basis, not
individually Roy-small functions on the required disk.  Conversely, replacing
the approximate complex inequalities by rounded integer equations changes
their kernel and needs a separate residual estimate.

For the finite fragment `0<=i,j<=2`, `0<=k<3`, the checker obtains

```text
Delta_3(A0)=1,
det(A0 A0^T)=310,
LLL kernel sup norms=(1,1,2,2,2,2),
product=16<=sqrt(310).                              (4.3)
```

Thus the full-basis product theorem is genuinely visible on the exact
CommonRoy origin-jet matrix.  The failure below is not a failure of
Bombieri--Vaaler; it is the mismatch between that exact homogeneous matrix
and the approximate analytic/actual-endpoint requirements.

There are two additional strict boundaries.

First, (4.1) is a product estimate.  It permits one last successive minimum
to be as large as the whole right side while all earlier minima are one.
The affine-box argument in Section 2 avoids this particular weakness by
placing every selected difference in the same convex body.

Second, the quotient in (4.1) is not the missing T2 Gram determinant.  Fixing
`A0` fixes its primitive row-Pluecker norm.  After choosing an integral basis
`K` of its kernel, postcomposing a prospective endpoint map by
`diag(H,1,...,1)` multiplies the endpoint Gram determinant by `H^2` and
leaves (4.1) unchanged.  Hence no linear-algebra identity can identify the
two quantities.  An actual based intertwining theorem and pullback identity
are required.

The checker evaluates (4.2) for finite boxes, its Smith maximal-minor gcd and
its exact Gram determinant, and verifies this independent variation.

## 5. Exact endpoint-survival obstruction

Let `S_short` be the rational span of the raw small columns, with

```text
codim S_short=C,
```

and let `Q:L_Q -> Y_Q` be an endpoint map of rank `R`.  Pure dimension theory
only gives

```text
dim Q(S_short) >= max(0,R-C).                      (5.1)
```

This is sharp: whenever `C>=R`, one can choose a codimension-`C` subspace
inside `ker Q`, so that every short column dies at the endpoint.

For the current parameter tuple,

```text
C=N^(17/10+o(1)),
R_packet=N^(rho+o(1)), rho<=33/50,
R_curve=N^(6/5+o(1)).                              (5.2)
```

Both ranks are smaller than `C`.  Therefore neither the near-full raw short
space, a Bombieri--Vaaler kernel basis, nor Minkowski's second theorem forces
even one nonzero short endpoint column.  This is the same sharp obstruction
as the affine certificate-covering problem, now stated for the proposed
alternating consumer.

## 6. Minimal new theorem

The raw supply is sufficient if one adds the following genuinely new
same-object statement.

```text
RestrictedMultiAuxiliaryRoySurvival(N,p,r):
  coefficient_lattice   the single Waldschmidt coefficient lattice;
  roy_body               the exact disk/grid convex body with all costs;
  columns                independent P_1,...,P_r, each in roy_body;
  lattice_content        saturation/Smith owner for their span;
  relation_key           one arbitrary relation prime p for all columns;
  actual_endpoint_map    the complete relation/conormal/four-face T4 map;
  survival               wedge^r Q(P_1,...,P_r) != 0;
  quantitative_angle     a primitive Pluecker/quotient-covolume bound
                         of logarithmic cost o(r N^u);
  row_attachment         the same r analytic rows used by the production-
                         Hasse prefix consumer, not merely raw evaluations;
  nonprincipal_factor    the alternating value is tracked as the determinant
                         of the P_h images, not replaced by one P to power r;
  weighted_identity      a based pullback equality with the actual growing
                         T2/Gamma-square Gram;
  product_formula        all finite content, return and metric costs have
                         one owner and leave a strict positive net gain.
```

The first three fields are supplied at the raw level by Section 2.  Every
field from `survival` onward is open.  A block-incoherence or restricted
invertibility theorem for the actual translated exponential endpoint would
prove `survival`; generic successive-minima theory cannot, because (5.1) is
sharp.

## 7. Reproduction

Run:

```powershell
python computations/check_graded_alternating_roy_independent_small_columns.py
```

The checker verifies the affine-fibre dimension bound on an exact finite box,
the monomial-shift independence and determinant factorizations, the exact
origin-constraint Pluecker quotient, its independence from a post-endpoint
Gram, the product-versus-last-minimum distinction, and the sharp endpoint
annihilation example.
