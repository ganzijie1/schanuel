# The local bounded-displacement criterion fails at (s=2)

Status: exact counterexample over (mathbf Q). This refutes the
per-primary-slope version of Note 1162, but does not refute the possibility
of cancelling the excess forcing jointly across several primary slopes.

## 1. The minimal counterexample

Take (s=2), primary slope (lambda=2), and first excess (j=1). The
source types with activation (a+vle2) have a one-dimensional diagonal
kernel. In the chart order

    (2,0,0), (2,2,0), (1,0,1), (1,1,1), (0,0,1), (0,0,2)

its primitive vector is

    x=(-1,1,-2,-2,1,1).

All corresponding source indices (u=lambda+a+v) lie in (0,ldots,B-1)
with (B=11), so this is a genuine finite diagonal relation, not a formal
infinite-series vector.

The (j=1) Hermite excess forcing at the lower slope (lambda-j=1), in
deficit coordinates (d=0,ldots,9), is

    F=(0,0,0,0,1/2,-1,0,0,0,0).

The target diagonal Padé columns satisfying the proposed displacement cap

    a'+v' <= (a+v)+j = 3

have rank (8), whereas adjoining (F) gives rank (9). Hence (F) is not
representable using only the capped chart types. The full target block does
represent (F) (its rank is unchanged after adjoining (F)), so the failure
is specifically the cap, not solvability of the complete formal recursion.

## 2. Interpretation

The bounded-displacement condition is therefore too strong when imposed on
each primary-slope kernel vector separately. The obstruction lives in a
cokernel class that can only be removed by allowing a correction with larger
activation, or by combining forcing terms from neighboring primary slopes
before imposing the source cap. The latter is compatible with the global
finite-wall recursion and remains the viable route to RSB.

Consequently Note 1162 must be downgraded from a sufficient condition to a
diagnostic local criterion. A correct replacement must be a joint filtered
statement for the whole slope complex, not a per-slope displacement bound.

## 3. Reproduction

Run

    python tools/check-bounded-displacement-s2.py

The checker constructs the exact rational Padé blocks, computes the stated
kernel vector and forcing, and verifies the rank jump (8	o9). A separate scan
that (s=1) has no such failure; the s=1 scan was performed separately.
