# Page six: the coupled relative minor continues to survive

The hardest distance case ((s,n)=(6,6)) was audited with the corrected
actual-quotient pivot fallback.

```text
p=101:       det 4,       dimension 9, block ranks (A,B,C,D)=(6,3,3,0)
p=1,000,003: det 434196, dimension 9, block ranks (6,3,3,0)
```

The prescribed closed-Ferrers coordinates are not used: the audit reports
`actual_quotient_pivots_missing_closed_labels`.  The determinant nevertheless
remains nonzero at both primes, and strict triangle/half filtration remains
false.  This extends the coupled-minor evidence from pages (s\le5) to
page six and reinforces that the all-order object must be defined
coordinate-free in the relative quotient.

