# Level-seven division-algebra rank certificate

## Status

`EXACT MODULAR CERTIFICATE` for `Q=7`, sheets `01`, and `K=6`.  This is a
finite-level check, not a uniform nonvanishing theorem.

## Certificate

On the curve

\[
 y^2=x^3-\frac7{12}x-\frac5{54},
\]

the three fibres over rational two-torsion give packet polynomials
`F_(7,T)` of degree `24`.  The union of sheets `0` and `1` has dimension
`48`.  Reducing

\[
 R_{2+3i}\bmod(F_{7,T_0}F_{7,T_1}),\qquad 0\leq i<48,
\]

and taking their coefficient determinant gives

\[
 \det C_{7,6}=108\pmod {293}.
\]

The maximum weight is `288`, strictly below `293`.  Since
`R_m=(2m+1)!P_(2m+2)`, all row-normalization factors are units modulo `293`.
Thus the residue proves the rational determinant is nonzero without the
factorial ambiguity present in tests at smaller primes.

Run:

```powershell
python ax-schanuel-route\check-q7-primitive-eisenstein-rank-modp.py
```

The checker constructs the level-seven division polynomials, extracts each
whole degree-24 packet from the square-free decomposition of
`(phi_7-T*psi_7^2)/(x-T)`, and forms the `48` by `48` matrix over `GF(293)`.

## The `103,109` degeneration

For the earlier `Q=5` matrices, every sheet pair and both tested starting
weights vanish modulo `103` and `109`.  This is not supersingular behavior:
direct point counts give `a_103=12` and `a_109=-14`.  The curve discriminant
is `9`, so both are also primes of good reduction.

The degeneration is global rather than sheet-specific.  All rows are built
from the same recurrence, and its leading coefficient obeys

\[
 \operatorname{lc}(\mathcal Lx^d)=2d(2d+1),\qquad
 \operatorname{lc}(R_m)=(2m+1)!.
\]

Both primes are `1 mod 6`, so the critical degree `(p-1)/2` lies in the
degree class `0 mod 3` met by the selected step-three sequence.  This gives
a concrete global recurrence explanation for the simultaneous vulnerability,
but is not alone a proof of the exact determinant zeros.  Because both primes
are below the maximum tested weights, those zeros cannot be interpreted from
the unnormalized matrices as primitive Smith content.  Note 486 performs the
corresponding divided-power/Hasse comparison.
