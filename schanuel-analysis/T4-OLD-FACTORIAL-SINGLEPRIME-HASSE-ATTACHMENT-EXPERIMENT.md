# Old-factorial single-prime Hasse attachment experiment

Date: 2026-11-28

## 0. Verdict

There is a nontrivial exact finite witness that the old factorial owner and
the high-precision rows can coexist at one Hasse prime with the same level
labels.  For the packet

```text
(A,B,r,nu)=(3,4,3,10),   T=5,   L=11,   p=13,
```

the old cleared Hasse matrix has rank `2`, hence defect `1`.  Adding one
high-precision row restores rank `3`.  Under the stricter same-label rule,
replacing one old row by the high-precision row at level `2` gives the
nonzero determinant

```text
40883660692637220864.
```

The determinant owns exactly

```text
F_T^(r-1) F_L = F_T^r (F_L/F_T).
```

```text
NONTRIVIAL OLD RANK DEFECT:                         1
MINIMAL HIGH-ROW AUGMENTATION:                      1
SAME-LABEL MINIMAL HIGH-ROW REPLACEMENT:            1
MIXED FACTORIAL OWNER LEDGER:                       EXACT_ON_SAMPLE
UNIFORM OLD-OWNER ATTACHMENT THEOREM:               OPEN
SCHANUEL PROVED:                                    FALSE
```

This experiment does not prove that minimal replacement equals the defect
uniformly in the active asymptotic family.  It identifies the precise next
statement: a labelled matroid exchange theorem for the old and
high-precision Hasse row systems, together with uniform height control of a
nonzero mixed minor.

## 1. Reproduction

Run

```powershell
python computations/check_t4_old_factorial_singleprime_hasse_attachment.py
```

The checker constructs the cleared old and high-precision tails, selects the
first prime preserving the required ranks, enumerates the same-label mixed
minors, and verifies the factorial identity exactly.
