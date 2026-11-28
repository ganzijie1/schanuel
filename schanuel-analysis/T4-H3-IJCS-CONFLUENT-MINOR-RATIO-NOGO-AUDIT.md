# IJCS no-go from two confluent maximal minors

Date: 2026-11-28

## 0. Verdict

Let

```text
N=s^2/2,                 n=s^2,
A_s(h;(j,r))=(h)_r j^(h-r),
Lambda_s=ker_Z A_s,      L_s=Lambda_s^*=P_s Z^n
```

for even `s`.  Two explicit maximal minors of `A_s` force the saturated
kernel covolume to grow too rapidly for the integral jet-code separation
inequality.  Writing `s=2m` and

```text
G(q)=product_(r=0)^(q-1) r!,
```

the balanced half-depth minor and the left-block full-depth minor have ratio

```text
R_s=G(2m)^(m^2-m)/G(m)^(4m^2-2m),                  (0.1)
log R_s=(log 2/8)s^4+O(s^3 log s).                 (0.2)
```

If `H_s=B_s B_s^t` for any saturated kernel basis, then

```text
det H_s>=R_s^2.                                     (0.3)
```

Minkowski's first theorem applied to the dual lattice gives

```text
ell_s=lambda_1(B_2,L_s)
 <=sqrt(k) R_s^(-1/k),       k=s^2/2,               (0.4)
```

and hence

```text
liminf_(even s) -log ell_s/s^2 >=log 2/4.           (0.5)
```

The IJCS polar minimum satisfies `gamma_s<=s ell_s`, so it obeys the same
positive quadratic lower exponent.  Therefore the desired statements

```text
-log ell_s=o(s^2),       -log gamma_s=o(s^2)
```

are false.  By the rank-one propagation theorem, the all-rank hereditary
Schur-slope condition is false as well.

This is a no-go for the global worst-phase covering-radius route only.  It
does not prove that the particular endpoint affine coset has quadratic
height.  The valid replacement target is a phase-specific closest-vector
estimate for the displacement determined by `b_s=(s^h)`, or a direct short
endpoint-one construction that avoids the full kernel covering radius.

```text
BALANCED_CONFLUENT_MINOR_FORMULA:                    PROVED
BLOCK_CONFLUENT_MINOR_FORMULA:                       PROVED
MINOR_RATIO_LOG_ASYMPTOTIC:                          LOG2_OVER_8_TIMES_S4
SATURATED_KERNEL_GRAM_LOWER_BOUND:                   PROVED
DUAL_RANKONE_EXP_MINUS_C_S2_UPPER_BOUND:             PROVED
EUCLIDEAN_RANKONE_GAP_LITTLE_O_S2:                   FALSE
IJCS_LITTLE_O_S2:                                    FALSE
ALLRANK_HEREDITARY_SLOPE_LITTLE_O_S2:                FALSE
GLOBAL_COVERING_RADIUS_AAC_ROUTE:                    CLOSED_NEGATIVELY
PHASE_SPECIFIC_ENDPOINT_CVP_HEIGHT:                  OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Two exact confluent minors

For multiplicities `0<=u_j<=s` with `sum_j u_j=N`, select at node `j` the
ordinary derivative columns `r=0,...,u_j-1`.  The standard confluent
Vandermonde determinant is

```text
D(u)=product_j product_(r=0)^(u_j-1) r!
     *product_(i<j)(j-i)^(u_i u_j).                 (1.1)
```

No divided-derivative normalization is being used; the factorials in (1.1)
are part of the literal ordinary-jet matrix.

Take `s=2m`.  For the balanced pattern

```text
u_j=m,                 0<=j<2m,
```

and the block pattern

```text
v_j=2m for 0<=j<m,     v_j=0 for m<=j<2m,
```

formula (1.1), together with

```text
product_(0<=i<j<q)(j-i)=G(q),                       (1.2)
```

gives

```text
D_bal=G(m)^(2m) G(2m)^(m^2),
D_blk=G(2m)^m G(m)^(4m^2),                          (1.3)
D_bal/D_blk=R_s.                                    (1.4)
```

For all sufficiently large `m`, `R_s>1`; its exact positivity is not needed
before that cutoff because an infinite even subsequence already refutes a
little-oh assertion.

## 2. The quadratic exponent in the minor ratio

The elementary sum

```text
log G(q)=sum_(d=1)^(q-1)(q-d)log d                  (2.1)
```

and integral summation give

```text
log G(q)=(1/2)q^2 log q-(3/4)q^2+O(q log q).        (2.2)
```

Substitute (2.2) into

```text
log R_s=(m^2-m)log G(2m)-(4m^2-2m)log G(m).         (2.3)
```

The `m^4 log m` and constant `m^4` terms cancel, while the dilation by two
leaves

```text
log R_s=2(log 2)m^4+O(m^3 log m)
       =(log 2/8)s^4+O(s^3 log s).                  (2.4)
```

This is the required positive fourth-power gap between two literal maximal
minors of the same matrix.

## 3. From the minor ratio to a short dual vector

Let `Delta_N(A_s)` be the gcd of all maximal minors.  Since both minors in
(1.3) occur in `A_s`,

```text
Delta_N(A_s)<=D_blk.                                (3.1)
```

The saturated-kernel covolume identity and Cauchy--Binet give

```text
det H_s=det(A_s A_s^t)/Delta_N(A_s)^2
       =sum_I (det A_s[:,I]/Delta_N(A_s))^2.        (3.2)
```

The balanced summand alone, combined with (3.1), proves

```text
det H_s>=(D_bal/D_blk)^2=R_s^2.                     (3.3)
```

The geometric determinant of `L_s=Lambda_s^*` is `det(H_s)^(-1/2)`.
Minkowski's first theorem in dimension `k=n-N=s^2/2`, using the elementary
cube constant, yields

```text
ell_s<=sqrt(k) det(H_s)^(-1/(2k))
     <=sqrt(k) R_s^(-1/k).                          (3.4)
```

Equations (2.4) and (3.4) prove (0.5).  Since the polar gauge comparison is

```text
ell_s<=gamma_s<=sqrt(n)ell_s=s ell_s,               (3.5)
```

the same obstruction applies to IJCS.

## 4. Consequence for the proof program

The former sufficient chain

```text
CDR + IJCS -> subcritical global covering radius -> short endpoint coset
```

cannot be completed because its middle premise is false on every sufficiently
large even subsequence.  Reverse Minkowski does not repair this: rank-one is
already one of its hereditary sublattices.

The endpoint problem may still avoid the bad dual direction.  If `c_*` is a
real endpoint solution and `c_0` an integral one, the actual quantity is

```text
dist_infinity(c_0-c_*,Lambda_s),                    (4.1)
```

not the supremum of that distance over all phases.  The next valid targets
are therefore:

1. a phase-specific transference estimate using the pairings of the bad dual
   vectors with `c_0-c_*`;
2. a structured rounding algorithm for the endpoint vector `b_s`;
3. a direct certificate construction of height `exp(o(s^2))`.

Any continuation that still assumes IJCS or the global covering radius must
be removed from the Schanuel assembly.

## 5. Reproduction

Run

```powershell
python computations/check_t4_h3_ijcs_confluent_minor_ratio_nogo.py
```

The checker verifies the literal confluent determinants through `s=6`, the
closed minor-ratio formula, the exact `s=4` kernel-Gram implication, and the
positive asymptotic coefficient using low-memory scalar calculations.
