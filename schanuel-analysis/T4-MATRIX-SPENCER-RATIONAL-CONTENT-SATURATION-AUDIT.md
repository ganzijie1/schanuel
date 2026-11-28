# Rational matrix Spencer couplers: an exact content-saturation experiment

Date: 2026-11-28

## 0. Verdict

This audit tests the smallest full-rank matrix-Spencer example from
`T4-MATRIX-SPENCER-CONTACT-IDEAL-PRIMORIAL-AUDIT.md` after rationally
normalizing the transverse constants.  Put

```text
R0=M0/6,  R1=M1/12,                               (0.1)
```

so that `partial_X R_i(0,1)=1`.  Use the **saturated** integral source
contact lattice in the box `deg_Z<4, deg_X<3`, apply
`R_i partial_X delta`, and include every shift in the target box
`deg_Z<5, deg_X<7`.

After clearing the common denominator 12, the 35-by-70 integral output
matrix has rank 31 and nonzero Smith factors

```text
1^10, 2^10, 4^8, 12^1, 24^2.                       (0.2)
```

Its rational span is the complete rank-31 target contact kernel.  Dividing
by 12 and intersecting with the integral target lattice changes a Smith
factor `s` to `s/gcd(s,12)`.  Hence the integral part of the normalized
rational image has factors

```text
1^29, 2^2                                             (0.3)
```

and exact index 4 in the saturated target contact lattice.

Thus derivative content gives a **partial positive cancellation**, but not
complete saturation in this example.  The failure is purely 2-primary.
This finite computation is not an asymptotic no-go and is not extrapolated
to the active schedule.

```text
SOURCE_CONTACT_LATTICE_SATURATED:                   TRUE
NORMALIZED_RATIONAL_OUTPUT_RANK:                    31
TARGET_CONTACT_KERNEL_RANK:                         31
CLEARED_OUTPUT_SMITH_FACTORS:                       1^10,2^10,4^8,12,24^2
INTEGRAL_NORMALIZED_IMAGE_SMITH_FACTORS:             1^29,2^2
INTEGRAL_NORMALIZED_IMAGE_INDEX:                     4
DERIVATIVE_CONTENT_CANCELLATION_EXISTS:              TRUE
DERIVATIVE_CONTENT_CANCELLATION_COMPLETE:            FALSE
RESIDUAL_PRIMARY_OBSTRUCTION:                        2
ASYMPTOTIC_EXTRAPOLATION:                            NONE
SCHANUEL_PROVED:                                     FALSE
```

## 1. The saturated source lattice

Clearing denominators and primitively normalizing the eight columns of a
rational nullspace basis does not automatically produce the full integral
kernel.  In this example that naive lattice has index three.  If its first
and fifth displayed elements are `P0,P4`, the missing saturation vector is

```text
Pnew=(P0+2P4)/3
    =2X^2+2X-3Z^3-5Z^2-6Z-4.                       (1.1)
```

Replacing `P0` by `Pnew` gives a source basis whose Smith factors are all
one.  All output Smith calculations below use this corrected source basis.

## 2. Cleared and normalized output lattices

Let `C` be the integer matrix whose columns are all fitting shifts of

```text
12 R0 partial_X delta(P)=2 M0 partial_X delta(P),
12 R1 partial_X delta(P)=  M1 partial_X delta(P)     (2.1)
```

for the saturated source basis.  Column Hermite reduction gives a
35-by-31 basis, and Smith reduction gives (0.2).  Since its rational rank is
31 and every column lies in the primitive target contact kernel of rank 31,
the saturation of `C Z^70` in `Z^35` is exactly that target kernel.

In Smith coordinates, one summand of the cleared lattice is `s Z`.  The
integer part after division by 12 is

```text
(s/12)Z intersect Z = (s/gcd(s,12))Z.               (2.2)
```

Applying (2.2) to (0.2) proves (0.3) and the index four without any floating
point or heuristic saturation step.

## 3. A positive and a negative content witness

There is literal cancellation.  The source vector

```text
Pgood=6X-Z^3-3Z^2-6Z-6                              (3.1)
```

satisfies the four contact equations and

```text
partial_X delta(Pgood)=6.                            (3.2)
```

Therefore `R0 partial_X delta(Pgood)=M0` is integral: all of the denominator
six is supplied by derivative content.

Cancellation is not uniform.  For

```text
Pbad=2XZ-Z^3-2Z^2-2Z,
partial_X delta(Pbad)=2(Z+1),                        (3.3)
```

the normalized output is `M0(Z+1)/3`, which is not integral.  Its transverse
constant would be two.  But every integral contact-4 target has transverse
constant divisible by `2*3=6`, exactly as predicted by the prime-row
congruence.

This illustrates the reusable mod-`p` mechanism.  Normalizing a multiplier
removes its primorial from the transverse constant, so any integral output
must receive the missing prime from the source quotient
`partial_X delta(P)(0,1)` or from a combination of columns.  Smith
saturation measures whether those prime supplies occur simultaneously in
all coefficient coordinates.  Here they do for most directions, while two
independent factors of two remain.

## 4. Scope

The experiment answers only the requested minimum finite question:

```text
Can source derivative content cancel a normalized Spencer denominator?
Yes, partially; no, not completely in the first full-rank example.       (4.1)
```

It neither proves that the residual index persists nor proves it disappears
in larger boxes.  A general theorem would require the `p`-primary Smith
profile of the combined bilinear map, not the Smith profile of the
multiplier contact matrix alone.

## 5. Reproduction

Run

```powershell
python computations/check_t4_matrix_spencer_rational_content_saturation.py
```

The checker saturates the source lattice, constructs the literal output
matrix, computes its Hermite and Smith forms, verifies the index-four
intersection, and checks the positive and negative witnesses.
