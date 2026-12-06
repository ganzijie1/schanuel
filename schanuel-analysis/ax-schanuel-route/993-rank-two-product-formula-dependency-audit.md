# Audit of the rank-two minimal-envelope product formula

## 1. Verdict

Theorem 3.1 of note 222 is not established by notes 186, 188--190, and
219--225.  The first missing implication occurs in Reduction 3.1 of note
221:

```text
boundary z-torsion saturation
        => integral consecutive Jacobi-band identification.             (1.1)
```

Notes 224--225 prove the premise only at the proper-checkerboard boundary:
they identify the local Koszul fibres and show that shifted truncation adds
no boundary homology.  They do not construct a filtered global chain map
from the actual envelope-quotient row complex to the coordinate-edge
Jacobi lattice, do not prove that its image is `J_L`-invariant, and do not
identify the first surviving anchor class with the cyclic endpoint moment
functional.

This is not merely an omitted citation.  Section 3 of note 197 explicitly
states that local square compatibility leaves both

```text
MISSING-EDGE RECTANGLE SATURATION,
EDGE SPECTRAL-BAND IDENTIFICATION
```

open.  Note 224 closes the first item (and single-edge observability), but
neither note 224 nor note 225 proves the second.  Interval support in the
companion-string model plus injectivity into an edge does not imply that
the image is a consecutive primary band for `J_L`.

The checker

```text
tools/check-note221-observability-vs-band.py
```

exhibits this logical failure already for the exact `L=2` Taylor matrix of
`J_L`: an endpoint interval embeds injectively in the edge lattice, while
its image is not `J_L`-invariant and hence is not a primary band.

## 2. Quantifier and dependency ledger

| Required assertion | What the cited notes prove | Audit status |
|---|---|---|
| One fixed number field for the envelope quotient, jet rows, and anchor rows | Notes 188--190 define `B`, `J^E`, and `ell_s` over a number field containing `K_0`; adjoining the fixed fourth root used by note 194 is harmless | available after explicitly fixing one common extension `K/K_0` |
| A nonzero first anchor class | Note 190 proves `ell_S` is nonzero in the rational cokernel and that `Pi_S` is a nonzero Pluecker line | proved over `K` |
| Radial zeros survive the auxiliary construction | Every actual vector `P in ker J^E` has the required zeros; Cramer applied to an actual nonzero minor of `[J^E;ell_S]` would preserve them | proved only for an actual Cramer vector, not for a coordinate existing solely in the terminal model |
| Boundary comparison at finite cutoff | Notes 224--225 prove the proper-checkerboard local fibre comparison and shifted-truncation exactness | proved in their stated rank-two boundary scope |
| Single-edge observability | Note 224 derives missing-edge saturation and injection/detection on one edge | proved, but it is only injectivity |
| Actual image is a consecutive `J_L` primary band | Note 221 asserts this in Reduction 3.1; its steps give model companion intervals, local gauge squares, and an independent Jacobi edge basis | **not proved**: no global filtered intertwiner or `J_L`-invariance argument is supplied |
| First anchor quotient equals the cyclic endpoint moment quotient | Asserted in steps 3 and 6 of note 221 | **not proved** for the same missing global identification |
| Pointed maximum-slope bound (221.4.1) | Deduced from the preceding band identification and Smith factors of note 195 | conditional on the missing implication |
| A single primitive algebraic number `Delta_L` is both the chosen Pluecker/Cramer coordinate and the analytic leading coefficient | Note 190 states this as clauses 1--4 of TARGET 4.1; note 221 addresses only the claimed quotient slope | **not constructed** |
| The same `Delta_L` is controlled at every place | Note 222 says the saturated lattice and Hilbert--Samuel bounds contribute `H_L`, but gives no adelic normalization or coordinatewise inequalities | **not proved**; a projective line-height statement must be converted to bounds for one fixed Cramer coordinate |
| Distinguished-place estimate `log|Delta_L| <= -G(S)+o(A log x)` | Note 189 proves a disk estimate for the leading coefficient of a specified actual exponential polynomial, including its coefficient norm | **not proved for the terminal primitive coordinate** until the missing Cramer/chain comparison is written |
| Product formula excludes the `m=2` minimal-envelope branch | Would follow once the preceding same-number adelic comparison is proved | not currently established |

## 3. The first invalid implication in note order

The earliest failure relevant to note 222 is not the product formula
itself but the proof of note 221, Reduction 3.1.  Its six-step ledger never
supplies a map

```text
Phi_L : actual pointed terminal quotient -> coordinate-edge Jacobi lattice
```

with all of the following properties:

```text
Phi_L is integral after the stated saturation;
Phi_L is filtered and triangular with controlled diagonal;
Phi_L intertwines the actual transfer with J_L;
im(Phi_L) is a consecutive primary band;
Phi_L sends [ell_S] to the endpoint moment class.            (3.1)
```

Theorem 1.1 of note 221 concerns interval support inside the algebraic
`A_3` companion model.  Notes 224--225 compare boundary complexes and
fibres.  Note 147 independently diagonalizes `J_L` on a coordinate edge.
None of these facts identifies the two filtered operators.  The transition
from these ingredients to (3.1) is precisely the global target retained in
note 197.

Consequently Corollary 4.1 of note 221 remains conditional, and the phrase
in note 222 that notes 219--221 "give [the Pluecker line's] nonzero
primitive coordinate and height bound" is premature.

## 4. The later same-number gap in note 222

Even after (3.1), note 222 must write one explicit determinant identity.
Choose one fixed column set `I` for which

```text
Delta_L=det([J_I;ell_S,I]) != 0.                (4.1)
```

The adjugate construction must then produce a vector `Q_L` over the same
number field satisfying

```text
J^E Q_L=0,
ell_s(Q_L)=0  (s<S),
ell_S(Q_L)=Delta_L.                             (4.2)
```

Only (4.2) makes the analytic leading coefficient of the actual function
`Q_L(tc,exp(tc))` equal to the very algebraic number used in the product
formula.  One must additionally fix an adelic primitive representative of
(4.1) and prove, for that same representative,

```text
sum_(v != v_0) n_v log|Delta_L|_v <= H_L.       (4.3)
```

A bound for an abstract quotient line or a place-dependent choice of a
nonzero coordinate is not (4.3).  Notes 189--190 already formulate this as
the pointed saturated-Wronskian target; note 221 does not state or prove
(4.1)--(4.3).

## 5. Exact repair target

The rank-two route can be repaired without changing the analytic
parameters if one proves the following combined statement.

### TARGET 5.1 -- ADELIC FILTERED INTERTWINER AND CRAMER IDENTITY

Construct `Phi_L` satisfying (3.1) over one fixed ring of integers after
the explicitly listed factorial, collision, and Bernstein saturations.
Transport the endpoint Smith quotient back to an actual minor (4.1), and
prove (4.2)--(4.3) with

```text
H_L=O_K(L log L+T log N+log(S+1))
    + the envelope-quotient Siegel cost.
```

Until this target is met, notes 221--222 should be labelled conditional and
the arity-two minimal-envelope branch remains open.
