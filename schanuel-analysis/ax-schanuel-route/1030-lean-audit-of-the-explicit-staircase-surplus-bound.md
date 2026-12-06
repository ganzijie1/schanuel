# Lean audit of the explicit staircase surplus bound

Status: machine-checked arithmetic supporting Note 1027.  This is not a
formal proof of the central-minor nonvanishing.

The file

```text
lean_checks/CentralStaircaseSurplusCheck.lean
```

checks the four inequalities obtained by writing `L=4m+r`:

```text
11m^2+ 2m       <= (8m+1)^2,
59m^2+48m+ 9   <= (8m+3)^2,
43m^2+54m+17   <= (8m+5)^2,
27m^2+50m+23   <= (8m+7)^2.
```

Together with the quasipolynomial identity derived in Note 1027, these are
exactly `D_L<=(2L+1)^2`.  The audit therefore verifies the polynomial
arithmetic behind the statement that the omitted upper set has at most one
node block in cardinality.

Run

```text
cd lean_checks
lake env lean CentralStaircaseSurplusCheck.lean
```

The check passes in the pinned Lean environment.  It deliberately does not
formalize the coefficient matrix, its finite-field ranks, the Smith lifting
chains of Note 1026, or the still-open all-degree determinant.
