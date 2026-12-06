# Lean audit of the Ferrers terminal-pivot reduction

Status: machine check of the arithmetic core of Notes 1021--1022, not of
the remaining central-minor theorem.

The file

```text
lean_checks/FerrersTerminalPivotCheck.lean
```

formalizes over `Nat` and `Int`:

1. equality of two lower endpoint labels forces equality of `(H,q)`;
2. the reflected upper endpoint has the same injectivity;
3. `H<L+R` forces strict lower/upper chart sign separation;
4. `2 floor((3r+1)/2)=3r+(r mod 2)`;
5. the resulting central-interval length identity.

The Lean statement deliberately takes the operator-depth function `rho` as
arbitrary.  Thus endpoint injectivity uses only the two displayed labels and
does not smuggle in monotonicity or the three-cycle formula.

Run

```text
cd lean_checks
lake env lean FerrersTerminalPivotCheck.lean
```

This audit does not formalize two genuinely separate inputs:

- the Hermite calculation that the endpoint coefficient is nonzero;
- nonvanishing of the last-preterminal central minor `C_L`.

The first is proved by monicity/factorial normalization in Note 1021 and
checked on the actual matrices in the existing exact scripts.  The second
is precisely the open surjectivity target isolated in Note 1022.
