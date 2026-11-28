# Multi-auxiliary exterior endpoint and contact-amortization audit

Date: 2026-11-28

## 0. Verdict

Independent Waldschmidt--Roy auxiliary polynomials do give an honest
rank-`r` analytic gain.  In one common coefficient lattice and for one
common Roy sampling map, one can choose rationally independent

```text
P_1,...,P_r
```

such that an adaptively selected `r` by `r` sampling minor is nonzero and

```text
-log |det E_I(P_1,...,P_r)|
 >= r sigma_N-O(r log r),          sigma_N=N^(u+o(1)).       (0.1)
```

Thus the negative logarithm has exponent `u+rho` when
`r=N^(rho+o(1))`.  This is a genuine exterior gain from distinct
polynomials, not a power of one scalar value.

Exterior algebra does **not** by itself amortize the `AB/K` contact defect.
If every selected direction pays

```text
C_contact,1=(AB/K) log H(P)=N^(1+ell+o(1)),
ell=t0+t1-kappa,                                      (0.2)
```

then the determinant line pays `r C_contact,1`.  Its exponent is
`rho+1+ell`, and comparison with (0.1) reduces to the same scalar
inequality `1+ell<u`; the rank exponent cancels.  This inequality fails on
both parameter tracks audited below.

There is nevertheless a numerically viable higher-rank route if a new
**joint** same-object theorem makes the contact divisor a shared cost paid
once before exteriorization:

```text
C_contact,r
 <=N^(1+ell+o(1))+r N^(c+o(1)),       c<u.             (0.3)
```

Then contact is subcritical exactly when

```text
rho>1+ell-u.                                           (0.4)
```

For the CommonRoy track the threshold is `17/100`; the available choice
`rho=3/5` has a large numerical margin.  What is missing is not independent
small polynomials or a raw nonzero minor.  It is the joint-contact estimate
(0.3), prescribed-label survival through the literal T4 endpoint, and an
adelic return on that same determinant line.

```text
RAW_R_FOLD_ANALYTIC_GAIN:                         PROVED
RAW_ADAPTIVE_NONZERO_MINOR:                       PROVED
UNIVERSAL_CONTACT_AMORTIZATION_FROM_EXTERIORS:    FALSE
PER_DIRECTION_AB_OVER_K_DEFECT:                   NOT_AMORTIZED
COMMONROY_SHARED_CONTACT_THRESHOLD:               17/100
COMMONROY_FEASIBLE_TEST_RANK_EXPONENT:             3/5
PRINCIPAL_THETA_DIMENSION_SURVIVAL_AT_H_EQ_3_5:    PROVED
ACTUAL_T4_PRESCRIBED_LABEL_SURVIVAL:               OPEN
JOINT_ALTERNATING_CONTACT_RETURN:                  OPEN
SAME_OBJECT_ADELIC_PRODUCT_FORMULA:                OPEN
SCHANUEL_PROVED:                                   FALSE
```

## 1. The proved raw rank-r analytic gain

Let `F_Z` be the single Waldschmidt coefficient lattice, `S_short` the
rational span of the simultaneous affine-box differences, and

```text
E_N:F_C -> C^D
```

the complete raw Roy sampling map.  The affine-fibre argument gives

```text
dim S_short
 >=N^(t0+t1+o(1))-O(N^(2u-1+o(1))).                    (1.1)
```

Every integral vector in the displayed independent family obeys every
declared Roy inequality individually.  The exponential-polynomial
Chebyshev theorem makes `E_N` injective.  Hence for independent
`P_1,...,P_r` in this family,

```text
wedge^r E_N(P_1 wedge ... wedge P_r) !=0.               (1.2)
```

Some coordinate minor `I` is nonzero.  If each entry is at most
`exp(-sigma_N+eta_N)`, Hadamard gives

```text
0<|det E_I(P_1,...,P_r)|
 <=r^(r/2) exp(-r sigma_N+r eta_N).                      (1.3)
```

Therefore

```text
-log |det|>=r sigma_N-r eta_N-(r/2)log r.                (1.4)
```

For `r=N^(rho+o(1))`, the leading gain has exponent `u+rho`.
Primitive division of the coefficient Pluecker vector only divides all
image minors by its positive content, so it does not weaken (1.4).

The row set `I` in this argument is adaptive.  Nothing here identifies it
with the prescribed conormal/Hasse/four-face labels of an arbitrary
relation or proves survival under the later T4 quotient.

## 2. Why the contact defect normally also multiplies by r

Let `L=AB/K=N^(ell+o(1))`.  The fixed-node spectral-Hermite contact pencils
show that a scalar primitive adjacent certificate can have logarithmic
defect

```text
delta_1 >= L log H(P)+O(1).                            (2.1)
```

For determinant lines, direct sums become tensor products:

```text
det(Q_1 direct_sum ... direct_sum Q_r)
 =det Q_1 tensor ... tensor det Q_r.                    (2.2)
```

Consequently covolumes, finite indices, denominators and contact divisors
multiply, while their logarithms add:

```text
delta_r=sum_(j=1)^r delta_(1,j).                        (2.3)
```

Taking `r` independent tagged copies of any one contact pencil gives the
exact block-diagonal counterexample

```text
C_r(T)=diag(C_1(T),...,C_1(T)),
gcd/contact factor=(g_1(T))^r,
delta_r=r delta_1.                                      (2.4)
```

The columns in different blocks are independent and the top exterior is
nonzero.  Thus independence, transversality of coefficient supports, or
nonvanishing of a top exterior cannot imply a once-paid contact bound.
This refutes a universal formal amortization theorem.  It does not refute a
special theorem exploiting correlations among the actual common-source
Roy polynomials before the determinant is formed.

If (2.1) is paid per direction, the comparison is

```text
analytic gain exponent:       u+rho,
contact cost exponent:        1+ell+rho.                 (2.5)
```

Thus higher rank helps iff `1+ell<u`, exactly the scalar condition.

## 3. Exact exponent budgets

### 3.1 Standard 13/10 track

Use

```text
t0=6/5, t1=1/2, kappa=49/40, u=13/10.
```

Then

```text
ell=t0+t1-kappa=19/40,
1+ell=59/40,
(1+ell)-u=7/40.                                      (3.1)
```

Per-direction contact is supercritical by `7/40` at every rank.  A shared
contact cost would become subcritical for any `rho>7/40`.

### 3.2 CommonRoy 27/20 track

Use

```text
t0=6/5, t1=3/5, kappa=s0=32/25, u=27/20.
```

Then

```text
ell=13/25,
1+ell=38/25,
(1+ell)-u=17/100.                                     (3.2)
```

Again the per-direction defect is supercritical at every rank.  Under the
shared estimate (0.3), any `rho>17/100` works.  A conservative test choice

```text
rho=h=3/5                                               (3.3)
```

has the following ledger:

| Quantity | Logarithmic exponent |
|---|---:|
| analytic determinant gain `r N^u` | `39/20` |
| shared `AB/K` contact term | `38/25` |
| coefficient exterior `r N` | `8/5` |
| per-column structural height `r N^kappa` | `47/25` |
| selected normal/readout cost `r(B+H)` | `6/5` |
| Hadamard `r log r` | `3/5` |

Every displayed cost is strictly below `39/20`.  Even the conservative
`r N^kappa` charge leaves margin `7/100`.  This table is conditional on
sharing the first contact term and on all quantities belonging to the same
determinant line; it is not a proof of that sharing.

More generally, suppose the total upper ledger has the form

```text
C_shared(N)+r C_linear(N),
C_shared=N^(a+o(1)), C_linear=N^(c+o(1)).               (3.4)
```

Against rank-`r` Roy gain, the necessary and sufficient exponent-level
conditions away from equality are

```text
a<u+rho,                 c<u.                           (3.5)
```

The first condition is where rank can amortize a genuinely shared cost.
The second shows that rank never repairs a cost repeated independently in
every direction.

## 4. Dimension survival and its exact boundary

Raw supply is not limiting.  On CommonRoy,

```text
coefficient exponent=t0+t1=9/5,
short-space exceptional codimension exponent=2u-1=17/10. (4.1)
```

The principal thickening map `Theta_H` has rational rank exponent

```text
R(h)=min(t0+t1,t0+h).                                  (4.2)
```

Pure dimension theory forces nonzero short images precisely after

```text
R(h)>2u-1,
```

which, before saturation at `h=t1`, is

```text
h>2u-1-t0=1/2.                                         (4.3)
```

The choice `h=3/5` gives `R=9/5>17/10`, so it leaves far more than
`N^(3/5)` independent short images.  The selected packet rank
`r=N^(3/5+o(1))` therefore survives the **principal rational theta map**.

This does not imply survival through the literal actual T4 totalization.
An arbitrary quotient after `Theta_H` can kill the selected exterior.
Moreover, raw injectivity only selects adaptive analytic rows; a fixed
symmetric Hasse label set can still have deficient rank.  These are
qualitative same-object obstacles, not failures of the numerical budget.

For higher-codimension relation primes, the principal rank formula (4.2)
must be replaced by the Hilbert function of the conormal symmetric powers,
including torsion and strict cutoff.  No principal calculation may be
silently reused there.

## 5. Same-object product-formula conditions

An `r`-fold small determinant closes a product formula only if all of the
following data refer to one object key `(N,p,P_1,...,P_r)`.

1. A primitive rank-`r` source lattice `W_N` and its primitive determinant
   section `omega_N in det W_N`.
2. The literal relation-descended T4 endpoint and a based rank-`r` quotient
   `Q_N` on which the image of `omega_N` is nonzero.
3. A prescribed integral row lattice whose distinguished archimedean
   pairing is exactly the Roy minor in (1.3), with all multiplier and metric
   transfers included.
4. A nonzero rational or number-field determinant section `s_N` of
   `det Q_N`, not merely a complex adaptive minor.
5. Primitive finite lattices at every finite place.  Their Smith content,
   contact divisor, factorials, normal-form denominators and return index
   must each have one owner.
6. The same metric at the distinguished place and in the structural upper
   bound.  Rational row reduction requires an explicit quotient metric.
7. A return comparison to the actual weighted T2 determinant line; it may
   not factor through the existing rank-one scalar evaluation.

With these conditions, write

```text
G_N=r sigma_N
```

and let `E_N` be all analytic evaluation/multiplier losses, `F_N` all finite
indices, and `M_N` all metric/return losses on that same determinant line.
The exact closure condition is

```text
E_N+F_N+M_N+(r/2)log r < G_N.                          (5.1)
```

Primitive exterior normalization already contains the finite content of
the selected source span.  It must not be charged a second time.

## 6. Minimal new lemma

The smallest useful new statement is not another multivector Siegel lemma.
It is the following joint return theorem.

```text
JointAlternatingContactReturn(N,p,r,H):
  common_body:
    select independent P_1,...,P_r in one Waldschmidt--Roy body;
  fixed_rows:
    one prescribed production/Hasse row set I has
    det(E_I(P_1,...,P_r)) != 0;
  actual_survival:
    the same primitive exterior survives the literal relation/conormal/
    four-face T4 quotient;
  arithmetic_section:
    it defines one nonzero section of the actual determinant line over
    the declared number field/integral model;
  joint_contact_bound:
    log Norm(D_contact,r)
      <=O_p(N^(1+t0+t1-kappa) polylog N)
        +O_p(r N^c polylog N),        c<u;
  metric_return:
    the based comparison with the actual weighted T2 exterior has the same
    shared-plus-linear bound and preserves the Roy pairing;
  owner_rule:
    every Smith, factorial, normal and return factor is charged once;
  product_formula:
    equation (5.1) holds for one admissible rank schedule.
```

For CommonRoy, it is enough to prove this with `r=H=N^(3/5+o(1))` and any
`c<27/20`, provided all remaining shared costs have exponent below `39/20`.
The genuinely new content is `joint_contact_bound`: the block-diagonal
counterexample proves that it cannot follow from independence or exterior
nonvanishing alone.  It must use a special common-source identity, joint
subresultant cancellation, or a bounded-rank contact divisor before taking
the exterior power.

## 7. Reproduction

Run

```powershell
python computations/check_multiauxiliary_exterior_contact_amortization.py
```

The checker verifies both parameter ledgers, the shared-contact thresholds,
the feasible CommonRoy schedule, the principal dimension-survival boundary,
and exact finite block-diagonal determinant multiplication showing that a
generic contact defect is additive in the exterior rank.
