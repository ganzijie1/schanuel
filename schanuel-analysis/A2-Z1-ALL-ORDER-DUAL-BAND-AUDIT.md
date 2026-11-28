# A=2, z=1: all-order dual-band audit after expanded boundary closure

Date: 2026-11-26

## 0. Outcome

The four typed state lists in
`A2-Z1-EXPANDED-BOUNDARY-CLOSURE-E3.md` survive a genuinely held-out
period:

```text
r=15,16,17,18
```

gives, state by state, the same excess-at-most-three packets as
`r=7,8,9,10`.  Thus no strict counterexample occurs in the first period
which was not used to formulate or check the earlier closure certificate.

This is still not an all-order proof.  What can be proved uniformly is a
dual-band localization lemma.  It reduces the missing theorem to an
explicit finite-width transfer identity, but the required all-`r`
Hungarian potentials and transfer-state identity have not yet been
derived.

## 1. Uniform low-excess localization lemma

Let `C=(c_ij)` be a square assignment-cost matrix, with an absent edge
interpreted as infinity.  Suppose integral Hungarian dual potentials
`u_i,v_j` satisfy

```text
u_i+v_j <= c_ij
```

on every present edge and have total value equal to the assignment
optimum `omega`.  Put `d_ij=c_ij-u_i-v_j`.  Factoring the row and column
monomials gives the exact identity

```text
det(q^c_ij) = q^omega det(q^d_ij).
```

For every `e>=0`, reduction modulo `q^(e+1)` may therefore delete every
edge with `d_ij>e`.  Indeed, each determinant monomial using such an edge
has normalized degree greater than `e`, since all other reduced costs are
nonnegative.  This argument is independent of matrix size and requires
no uniqueness of either the optimum matching or the dual potentials.

For the present excess-three problem, only the graph of edges with
`d_ij<=3` can affect the first four normalized coefficients.  This is the
precise reason that a fixed-width transfer proof is possible in
principle; it is not merely a numerical sparsification heuristic.

## 2. Held-out anti-diagonal band

The checker constructs an exact integer Hungarian dual separately for
all 84 boundary states in the held-out period.  For a core row labelled
`(j,a)` and core column labelled `(m,k)`, every present edge of reduced
cost at most three lies in the following anti-diagonal bands:

```text
r=15:  0 <= j+m-r <= 6,
r=16:  0 <= j+m-r <= 6,
r=17: -1 <= j+m-r <= 7,
r=18: -1 <= j+m-r <= 6.
```

Thus the relevant graph has width bounded independently of the tested
matrix size, and its support types depend only on the two low binary bits
of `j` and `m`.  This is compatible with a period-four transfer, but does
not itself prove that the same bands and the same transfer state persist
for every later `r`.

## 3. Exact held-out packet

The exact `F_2[[q]]` computation gives

```text
r=15: (3,3,0,15),
r=16: (1,1,0,3),
r=17: (1,0,0,4),
r=18: (1,1,0,3),
```

where each tuple counts states of excess `0,1,2,3`.  More strongly, the
checker compares the complete `(excess,T)` lists with the four stored
typed lists, not just these counts.  Every retained determinant again has
initial coefficient one over `F_2`.

The held-out computation uses the same exact assignment normalization and
truncated-DVR elimination as the earlier certificate, but none of
`r=15,16,17,18` was part of the earlier fitting or first-cycle check.

## 4. Exact remaining theorem

An all-order proof now has a sharper target.  It is enough to construct,
for each residue class of `r mod 4` and each of the 84 typed states:

1. integral dual potentials valid for every sufficiently large `r`, with
   all reduced-cost-at-most-three edges in a fixed anti-diagonal window;
2. a boundary transfer state containing every partial matching of
   normalized degree at most three across that window; and
3. an exact equality of that state after insertion of four row blocks and
   four column blocks.

Item 1 must be proved by inequalities, not inferred from Hungarian output.
Item 3 must compare the coefficient-bearing transfer state, not only the
minimum assignment value.  Neither item has yet been completed.  In
particular, the held-out period cannot be promoted to an induction base
without this transition theorem.

## 5. Scope and status

```text
dual low-excess deletion lemma                         PROVED ALL SIZES;
held-out typed cycle r=15..18 -> lists at r=7..10     EXACT;
held-out reduced-cost-three anti-diagonal band         EXACT;
strict counterexample in first held-out period       NOT FOUND;
uniform all-r dual potentials                           OPEN;
finite-width coefficient transfer identity              OPEN;
all-order ExpandedBoundaryClosure(3)                     OPEN;
BinaryDoubleHasseStrictness                              OPEN;
TwoPrimaryPrimitiveContent                              OPEN;
PBH                                                NOT CLAIMED;
Schanuel                                           NOT CLAIMED.
```

Run

```powershell
python computations/check_a2_z1_all_order_dual_band_audit.py
```

for the exact held-out certificate.
