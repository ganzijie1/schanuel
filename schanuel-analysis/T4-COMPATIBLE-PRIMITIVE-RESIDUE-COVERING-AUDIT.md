# T4 compatible primitive-residue and short-body covering audit

Date: 2026-11-27

## 0. Verdict

Let

```text
C_(A,B)=span_Z{Z^i W^j:0<=i<=A,0<=j<=B},
R=(A+1)(B+1),
D=partial_Z+W partial_W,
O_T(P)=((D^kP)(0,1))_(0<=k<T),
Lambda_T=ker(O_T:Z^R->Z^T).                         (0.1)
```

Replacing the incompatible residue `P congruent Z (mod m)` by a residue in
the reduction of `Lambda_T` removes the exact origin-filtration
contradiction.  There is a clean positive finite-field statement.  Let `p`
be a prime different from three, let `q>B` divide `p-1`, and choose
`omega in F_p` of order `q`.  The complete phase-coefficient read

```text
E_(p,q)(P)=
 ( coefficient of Z^i in P(Z,3 omega^a) )_(0<=a<q,0<=i<=A)             (0.2)
```

is injective on the full coefficient space over `F_p`.  Consequently its
restriction to `Lambda_T/p Lambda_T` is injective.  Every nonzero liftable
compatible residue has some phase coefficient nonzero modulo `p`; after
rescaling the residue, that coefficient is one.  The read matrix on any
basis of the liftable kernel also contains a maximal minor which is a unit
modulo `p`.

This does **not** supply the requested Schanuel endpoint.

1. `ker(O_T mod p)` can be strictly larger than the reduction of the
   integral kernel at a Smith prime.  Only the latter classes lift to exact
   integral origin jets.
2. A coefficient or minor which is a unit at one prime is not a global unit
   or a primitive integral minor.  It may have arbitrary prime divisors away
   from `p`.
3. The Waldschmidt argument produces homogeneous short vectors but gives no
   covering-radius bound for a prescribed nonzero class in
   `Lambda_T/m Lambda_T`.  It controls fewer than all successive minima.
4. Even a genuinely global-unit leading coefficient would not remove the
   cyclotomic field degree.  The scalar norm polynomial still has degree
   `d(A+1)` and the coherent branch values still occur at different
   transcendental arguments.

Thus compatible residues are algebraically available, but current
Waldschmidt--Roy technology neither places one in the actual short body nor
turns its local unit read into a degree-free product-formula scalar.

```text
COMPATIBLE_LIFTABLE_RESIDUES_EXIST:                    PROVED
FULL_MOD_P_KERNEL_ALWAYS_LIFTS:                        FALSE
COMPLETE_PHASE_COEFFICIENT_READ_INJECTIVE:             PROVED
P_ADIC_UNIT_COEFFICIENT_IN_A_COMPATIBLE_RESIDUE:       PROVED
P_ADIC_UNIT_MAXIMAL_MINOR_IN_COMPATIBLE_READ:          PROVED
GLOBAL_UNIT_OR_PRIMITIVE_MINOR_FROM_ONE_RESIDUE_PRIME:  FALSE
WALDSCHMIDT_SHORT_BODY_COVERS_PREASSIGNED_RESIDUE:     NOT SUPPLIED
LAST_SUCCESSIVE_MINIMUM_CONTROL:                       NOT SUPPLIED
GROWING_CYCLOTOMIC_NORM_REPLACED:                      FALSE
R3_FULL_RANK_MINOR_CONTENT_IN_STABLE_RANGE:            2^T
R1_SPECIALIZATION_RANK:                                A
R1_EXTRA_ODD_PRIMES_TRANSFER_TO_R3:                    FALSE
ARITHMETIC_PERIOD_CELL_OBSERVABILITY_PROVED:           FALSE
SCHANUEL_PROVED:                                       FALSE
```

## 1. Which finite-field kernel classes actually lift

Write the nonzero Smith factors of `O_T` as

```text
s_1 | s_2 | ... | s_T.                                (1.1)
```

The origin matrix has full row rank for `T<=R`.  Reduction of the exact
sequence for its image gives

```text
0 -> Lambda_T/p Lambda_T
  -> ker(O_T mod p)
  -> coker(O_T)[p]
  -> 0.                                                (1.2)
```

Hence

```text
dim_Fp(Lambda_T/p Lambda_T)=R-T,
dim_Fp ker(O_T mod p)=R-T+#{a:p divides s_a}.           (1.3)
```

The extra classes in the last term satisfy the origin equations only modulo
`p`; they do not lift to an integer polynomial with exact zero origin jets.
This distinction is essential when prescribing a residue.  The correct
procedure is to reduce a saturated integer basis of `Lambda_T`, not merely
to solve `O_T r=0` over `F_p`.

The checker obtains a saturated basis without rational denominators.  If

```text
H=U O_T^t
```

is row Hermite normal form with `U` unimodular, the last `R-T` rows of `U`
are a basis of `Lambda_T`.  They remain independent after reduction at every
prime.

## 2. Exact phase-read theorem

For fixed `i`, the corresponding component of (0.2) is evaluation of

```text
g_i(W)=sum_(j=0)^B c_(i,j) W^j                         (2.1)
```

at the `q` distinct nonzero points

```text
3, 3 omega, ..., 3 omega^(q-1).                       (2.2)
```

Since `deg g_i<=B<q`, vanishing at every point in (2.2) forces `g_i=0`.
Doing this for all `i` proves that `E_(p,q)` is injective on `F_p^R`.
Therefore

```text
rank(E_(p,q)|_(Lambda_T/p Lambda_T))=R-T.              (2.3)
```

Choose any nonzero column image.  At least one phase coefficient is nonzero;
multiplication by its inverse gives a compatible residue whose selected
coefficient equals one modulo `p`.  Equation (2.3) also selects `R-T` read
rows with nonzero determinant modulo `p`.  This is the precise positive
result behind the proposed primitive-residue repair.

It is only a local result.  If an integral determinant `Delta` obeys
`Delta=1 (mod p)`, then `p` does not divide `Delta`, but `Delta` need not be
`+/-1`; already `1+p` is a counterexample.  Repeating the condition at a
finite set `S` excludes the primes in `S` and no others.

## 3. Small exact Smith and read calculations

The following table uses a saturated integer kernel.  `k_p` is the dimension
of the full finite-field kernel, `l_p=R-T` is the liftable dimension, and
`e_p` is the rank of the complete phase read on liftable classes.

| `(A,B,T;p,q)` | Smith factors of `O_T` | `k_p` | `l_p` | `e_p` |
|---|---|---:|---:|---:|
| `(1,1,3;5,4)` | `1,1,1` | 1 | 1 | 1 |
| `(2,2,5;7,3)` | `1,1,1,1,2` | 4 | 4 | 4 |
| `(2,3,7;5,4)` | `1,1,1,1,2,2,4` | 5 | 5 | 5 |
| `(3,2,8;7,3)` | `1,1,1,1,2,2,2,2` | 4 | 4 | 4 |
| `(3,3,11;5,4)` | `1,1,1,1,2,2,2,2,16,48,48` | 5 | 5 | 5 |
| `(3,1,7;3,2)` | `1,1,1,1,2,2,6` | 2 | 1 | 1 |

The last line exhibits the strict distinction in (1.2): one of the two
solutions modulo three is a Smith-torsion class and does not lift.  In every
line the phase read has full rank on the liftable kernel and contains a unit
maximal minor.

## 4. The missing affine-covering theorem

Let `K_N` be the centrally symmetric Waldschmidt coefficient body after
intersection with `Lambda_T tensor R`, and let `d_N=rank Lambda_T`.  A
preassigned compatible residue `r bar` asks for

```text
(r+m Lambda_T) intersect K_N != empty.                (4.1)
```

Large volume and many short homogeneous vectors do not imply (4.1).  A
standard sufficient condition for simultaneous coverage of all translates
would be

```text
mu(K_N,m Lambda_T)<=1,                                 (4.2)
```

where `mu` is the covering radius.  Jarnik's inequality gives only

```text
mu(K_N,m Lambda_T)
 <= (1/2) sum_(a=1)^d lambda_a(K_N,m Lambda_T)
 <= (m d_N/2) lambda_d(K_N,Lambda_T).                  (4.3)
```

Thus the usual route needs the **last** successive minimum.  The current
affine-box argument gives a short space of dimension at least

```text
d_N-O(N^(2u-1+o(1)))
 =d_N-O(N^(17/10+o(1))),                               (4.4)
```

not control of `lambda_d`.  The uncontrolled complement can contain the one
dual direction detecting the desired unit coefficient.  A diagonal body
which is wide in `d-C` directions inside the read kernel and thinner than
one in the remaining directions has arbitrarily many homogeneous short
vectors but misses the prescribed affine class.  This is the same
Fibonacci/covering-radius obstruction recorded in
`AFFINE-SIEGEL-COVERING-BARRIER.md`, now applied after enforcing residue
compatibility.

The mod-`p` computation proves that the desired class exists in the ambient
lattice quotient.  It says nothing about (4.1), because reduction rank of
the **actual short set** is not controlled.

## 5. Exponent budget

At the active tuple

```text
t0=6/5, t1=3/5, u=27/20,
d_N=N^(t0+t1+o(1))=N^(9/5+o(1)).                      (5.1)
```

Prescribing a complete coefficient residue modulo `m` has entropy price

```text
d_N log m.                                             (5.2)
```

The main coefficient-box entropy has exponent

```text
t0+t1+1=14/5.                                          (5.3)
```

Therefore a fixed prime, or the polynomial-sized prime needed to take a
phase order `q>B` (for which `log p=O(log B)`), has lower-order cost
`N^(9/5+o(1))`.  More generally a modulus with
`log m=N^(eta+o(1))` is volume-subcritical when `eta<1`.  This confirms
that the compatible one-prime proposal is not rejected by coarse volume.
It does not prove affine coverage.

To upgrade a congruence coefficient to the exact integer `1` using only the
height bound `H<=exp(N+o(N))`, one needs `m>2H`; hence
`log m=N^(1+o(1))`.  The loss (5.2) then has the full leading exponent
`14/5`, so the strict volume margin is no longer available.  For a single
read congruence the formal index is smaller, but current short-space results
still permit every short vector to lie in its kernel; no equidistribution or
quotient covering theorem is known.

If one instead prescribes an output **value** equal to one at a point inside
the smallness disk, the Schwarz lower bound in
`ORIGIN-AFFINE-SPECIALIZATION-MODEL.md` gives the stronger direct cost
`exp(N^(u-o(1)))`.  A coefficient-unit condition avoids that immediate
contradiction, but it also supplies no analytic value lower bound.

## 6. Why this does not replace the growing cyclotomic norm

Let `K=Q(zeta_q)` have degree `d` and

```text
q_a(X)=P(X,3 zeta_q^a).                               (6.1)
```

A `p`-unit coefficient of one `q_a` has only one local consequence.  It does
not make that coefficient a unit of `O_K`, does not isolate the chosen
complex embedding, and does not relate the distinct arguments

```text
log 3+2 pi i(a/q+ell).                                 (6.2)
```

Even if the leading coefficient were assumed to be a genuine global unit,
the scalar coefficient norm polynomial still has degree `dA`, while its
coefficient module has rank

```text
d(A+1)=N^(9/5+o(1)).                                  (6.3)
```

Both quantities have exponent `9/5`.  Unit leading content changes neither
this degree nor the optimistic one-log measure cost exponent `27/5`
already audited in
`T4-TWO-PERIOD-TRANSCENDENCE-MEASURE-OBSERVABILITY-AUDIT.md`.  A local unit
maximal minor is weaker still.  Normalized adelic slopes retain weight
`1/d` at a selected embedding, and recovering all embeddings restores the
same field-degree/discriminant charge.

Finally, the actual Waldschmidt polynomial has a forced escaping phase cell,
as proved in `T4-ACTUAL-ROY-SHORTSPACE-BRANCH-ESCAPE-AUDIT.md`.  A unit
leading coefficient makes that finite-difference escape visible; it does
not propagate central smallness to the long branch.  Hence the compatible
residue construction cannot substitute for the missing
`ArithmeticPeriodCellObservability` theorem.

## 7. The `c=1` primorial cannot be transferred to the `c=3` target

There is a sharper same-object calculation.  For

```text
R_c:Lambda_T -> Z[Z]_(<=A),       R_c(P)=P(Z,c),       (7.1)
```

exact saturated-kernel Smith calculations in the stable range `B>=T` give

```text
rank R_c=A+1,  [Z^(A+1):R_c(Lambda_T)]=|c-1|^T,  c!=1. (7.2)
```

The checker verifies (7.2) for `1<=A<=4`, `1<=T<=6`, `B=T` and
`c=2,3,4,5`.  This is the finite form of formal Hermite division by
`e^z-c`: its constant term `1-c` is invertible over `Q`, and solving the
first `T` jet equations contributes the resultant `(c-1)^T`.  The endpoint
`c=2` is saturated, while the actual target `c=3` has

```text
gcd of all full-rank minors of R_3|_(Lambda_T)=2^T.    (7.3)
```

Consequently no full-rank target read can have a primitive/unit maximal
minor.  A compatible residue can make a selected coordinate nonzero at an
odd prime, but it cannot erase the fixed two-adic determinant content.

At `c=1`, division by `e^z-1` is singular.  The constant origin equation
forces `P(0,1)=0`, so

```text
rank R_1=A,                                            (7.4)
```

with image in `Z Z[Z]_(<=A-1)`.  Its nonzero Smith factors accumulate
factorial/primorial divisors; the checker sees factors divisible by both
three and five in the displayed small range.  This larger finite-place gain
does not live on the `c=3` target.

The incompatibility is exact, not a height estimate.  For every
`Q(Z,W)` allowed by the remaining bidegrees,

```text
P=(W-1)^T Q                                             (7.5)
```

belongs to `Lambda_T`, since `(e^z-1)^T Q(z,e^z)` has order at least `T`.
But

```text
R_1(P)=0,
R_3(P)=2^T Q(Z,3).                                     (7.6)
```

Taking `Q=Z^i` shows that `ker R_1 intersect Lambda_T` changes every target
coefficient by `2^T`.  Modulo any odd prime this is an arbitrary change,
because `2^T` is a unit.  Therefore none of the odd primorial divisors in
the `R_1` image descends to `R_3`; only the prime dividing `3-1`, namely
two, can survive.  Equivalently, evaluation at `W=3` does not factor through
the quotient `W=1`, and the large kernel `(W-1)` is precisely what destroys
such a comparison.

This also closes the possible hybrid interpretation.  Reading a primitive
minor at `c=1` would be the wrong endpoint and has rank defect one.  Reading
at `c=3` restores full rank but owns the fixed content `2^T`.  Combining the
two as separate observations requires a two-node comparison determinant;
it does not transport the `c=1` divisors for free, and (7.6) supplies an
explicit kernel witness against such transport.

## 8. Reproduction

Run

```text
python computations/check_t4_compatible_primitive_residue.py
```

The checker constructs saturated kernels by unimodular Hermite reduction,
verifies the Smith-torsion dimension formula for all small boxes in the
audited range, checks the table above, certifies injective phase reads and
unit maximal minors, and verifies the active exponent and local-unit/global-
unit distinctions.
