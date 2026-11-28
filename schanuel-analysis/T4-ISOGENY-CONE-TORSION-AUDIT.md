# Cleared B/R comparison cones: torsion and cyclic-consumer audit

Date: 2026-11-26

## Verdict

The cleared B/R mapping cones do **not** provide a finite correction killed
by the forward comparison denominator `3`.  Exact Smith calculations at
`q=1,2` show:

1. the full cone has large free `H1` and `H2`, so its homology is not finite;
2. its finite `H0` is 3-primary, but `H1` has independent 2-primary torsion
   of exponent `8`;
3. the total torsion exponent is therefore `lcm(3,8)=24`, for both clearance
   `3` and clearance `6`;
4. evaluation gives a surjection from `H0` to one `Z/3`, but this map has a
   rank-growing kernel and does not see the 2-primary `H1` torsion.

Thus a single cyclic evaluation consumer exists only as a **quotient**.  It
cannot identify, inject, or charge the whole cone defect once.  Any theorem
using this cone must separately cancel the free homology and prove that the
large kernel plus higher-degree torsion is irrelevant to its determinant
line.  No such theorem is currently emitted.

## What is being distinguished

There are four different integers/groups which must not be conflated.

| object | exact status |
|---|---|
| forward rational chain comparison | minimal denominator `3` for B and R |
| chosen integral clearance | either `3` (minimal) or `6` (previous common choice) |
| torsion exponent of the cleared cone | `24` at `q=1,2` |
| torsion order | grows with the window; it is not bounded by the exponent |

The denominator only makes `nJ0,nJ1` integral.  It does not imply that the
mapping cone homology is killed by `n`.

## Integral homology calculation

Write

```text
d_A = 3M,                       d_A J1 = J0 d_L,
D1  = [d_A, nJ0],               D2 = [-nJ1 ; d_L].
```

Here `J0` is a coordinate projection with one distinct unit pivot for every
actual target row.  For the minimal clearance `n=3`, an integral basis of
`ker D1` is therefore

```text
(a,k) |-> (a,-Ma,k),            a in A1, k in ker J0.
```

In this basis the presentation of `H1` is exactly

```text
F3 = [-3J1 ; pr_ker(J0) d_L].
```

This avoids a rational nullspace computation and proves that the displayed
Smith factors are Smith factors of integral homology, not of a nonsaturated
surrogate lattice.  `H2=ker F3` is free because it is a subgroup of a free
abelian group.

For `n=6`, `ker D1` instead requires `Ma=0 mod 2`.  The checker constructs the
saturated lattice `{a : Ma is even}` from a mod-2 kernel and Hermite normal
form, then expresses `-6J1` in that basis before taking Smith form.  This
accounts for the parity condition rather than silently dividing by two.

## Exact data for minimal clearance 3

At `q=1`:

| face | free ranks `(H0,H1,H2)` | `H0_tor` | `H1_tor` |
|---|---:|---|---|
| B | `(0,61,17)` | `(Z/3)^12` | `(Z/8)^2` |
| R | `(0,64,15)` | `(Z/3)^13` | `(Z/2)^5 + Z/4 + Z/8` |

The combined torsion has order

```text
2^16 3^25
```

and exponent `24`.

At `q=2`:

| face | free ranks `(H0,H1,H2)` | `H0_tor` | `H1_tor` |
|---|---:|---|---|
| B | `(0,91,31)` | `(Z/3)^16` | `(Z/8)^2` |
| R | `(0,94,29)` | `(Z/3)^17` | `(Z/2)^7 + Z/4 + Z/8` |

The combined torsion has order

```text
2^18 3^33
```

and exponent `24`.

The exact `q=1,2` results fit

```text
H0_tor(B+R)          = (Z/3)^(8q+17),
|H1_tor(B+R)|        = 2^(2q+14).
```

An optional exact regression through `q=6` continues this pattern.  This is
finite computational evidence only; this audit does not extrapolate it to an
all-`q` theorem.

## Exact data for clearance 6

At `q=1`:

```text
B: H0_tor=(Z/3)^9 +(Z/6)^3,   H1_tor=(Z/2)^3 +(Z/8)^2;
R: H0_tor=(Z/3)^9 +(Z/6)^4,   H1_tor=(Z/2)^6 +(Z/4)^2 +Z/8.
```

The combined torsion order is `2^29 3^25`, again with exponent `24`.

At `q=2`:

```text
B: H0_tor=(Z/3)^13+(Z/6)^3,   H1_tor=(Z/2)^5 +(Z/8)^2;
R: H0_tor=(Z/3)^13+(Z/6)^4,   H1_tor=(Z/2)^8 +(Z/4)^3 +Z/8.
```

The combined torsion order is `2^35 3^33`, with exponent `24`.  Clearance
`6` therefore adds parity cost; it does not turn the cone into a cyclic or
once-paid defect.

## Evaluation and the proposed cyclic consumer

For either clearance, every entry of `epsilon D1` is divisible by `3` and
`epsilon` is primitive modulo `3`.  Consequently evaluation descends
surjectively to

```text
H0(Cone(nJ)) -> Z/3.
```

For B and R together, summing the two evaluation functionals gives one
surjection to the same `Z/3`.  This is the strongest valid single-consumer
statement supplied by the current matrices.

It is not enough for once-paid finite accounting:

- already at `q=1`, the combined `H0` is `(Z/3)^25`, so the cyclic quotient
  has kernel `(Z/3)^24`;
- `H1` contains 2-primary torsion and cannot inject into `Z/3`;
- with clearance `6`, evaluation does not descend to `Z/6`, because
  `epsilon d_A` has entries congruent to `3 mod 6`.

Hence “both faces map to one cyclic consumer” is true only after discarding a
large kernel.  It does not prove that all finite charge is owned by that
consumer.

## Consequence for the current route

The proposed replacement

```text
rationally cancel common bulk;
integrally retain a finite cone killed by 3;
pay it once through the constant consumer
```

fails for the emitted full B/R cones at its second and third clauses.  A
viable repair would need an additional based splitting that isolates a
contractible/free summand and a proof that the residual kernel of evaluation
has determinant-line contribution one.  Exponent control alone cannot
replace that proof, because the exact torsion order grows with `q`.

## Checker and resource profile

Run the memory-conscious exact audit with

```text
python computations/t4_isogeny_cone_torsion_audit.py
```

On the current workspace it completes in about `7.5 s` with peak RSS about
`101 MiB`.  It computes full integral Smith data for both clearances at
`q=1,2`; no probabilistic rank test is used.

The optional finite regression

```text
python computations/t4_isogeny_cone_torsion_audit.py --extended
```

extends the clearance-3 Smith calculation through `q=6`.  It takes about
`16 s` and peaks near `200 MiB`, so it is not the default.  Both modes emit
`T4_ISOGENY_CONE_TORSION_AUDIT=PASS`; neither mode claims an all-window
theorem.
