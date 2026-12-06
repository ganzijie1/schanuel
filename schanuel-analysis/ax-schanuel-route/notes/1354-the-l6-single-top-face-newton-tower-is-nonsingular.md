# The L=6 single-top-face Newton tower is nonsingular

For `L=6`, the exact ledger gives

\[
 B=13,\qquad Q=89,\qquad G=8167,\qquad \Delta_6=114,
\]

and hence the top-face quota

\[
 K_6=B^2-\Delta_6=169-114=55.                  \tag{1}
\]

Take all 8112 Newton columns on faces `(i,j) != (6,6)` and append the first
55 lexicographic Newton columns on the top face `(6,6)`.  This is a fixed
8167-column set, chosen before elimination.  Direct reduction gives

\[
 \boxed{\operatorname {rank}_{\mathbf F_{1000003}}=8167.} \tag{2}
\]

The matrix entries are rational numbers whose denominators are invertible
modulo the chosen prime.  Therefore (2) exhibits a maximal minor nonzero
modulo `1000003`, and the same fixed minor is nonzero over `Q`.  This is a
genuine characteristic-zero nonvanishing certificate.

Together with Note 1350, this proves two separate facts at `L=6`:

1. all non-top columns are independent;
2. their cokernel is completed by the first 55 top-face Newton columns.

Thus the single-top-face profile valid at `L=3,4` returns at `L=6`.  The
modular L=5 two-level profile cannot be extrapolated monotonically in `L`.
Any uniform multilevel theorem must compute the filtered circuit homology
at each face boundary; it cannot prescribe a carry merely because an earlier
degree displayed one.

Run

```text
python tools/check-l6-single-amplitude-tower.py
```

This is an expensive audit because it constructs and reduces the full dense
8167-square modular matrix, so it is kept outside the default regression
suite.

