# T4 label-local Gamma primitive cone

Date: 2026-11-27

## 1. Result

The missing map

```text
Gamma_q : P_1(q) tensor F_0 -> E_0(q)
```

has an explicit width-zero, coefficient-one realization after allowing new
mapping-cone target cells.  No Smith-coordinate global combinations are
needed.  With source labels `(s,m,k)`, put

```text
q=0:  Gamma_0 = coordinate row (0,1,2);

q>=1: Gamma_q = coordinate rows
       (s,0,0), (s,1,2)       for 0 <= s < q,
       (q,1,2).                                      (1.1)
```

Thus `Gamma_q` has exactly `2q+1` rows, which is the previously proved
minimum, and every row has one entry equal to one.  For the raw production
matrix `Phi_q`, the graph matrix

```text
G_q = [Phi_q; Gamma_q]
```

is a primitive injection over `Z` for every `q`.

Add one degree-one collar `a_q` and set

```text
d_q a_q = e_(q+1,1,1),
d_q|P_1 = G_q.                                      (1.2)
```

Then `coker(d_q)=Z^2`, represented by the two literal top value rows
`(q+1,0,0)` and `(q+1,1,0)`.  This is an actual-cell realization only in the
explicit sense authorized here: the `E_0(q)` rows and `a_q` are newly
declared mapping-cone cells.  They are not retroactively identified with a
cell in the old split four-face library.

```text
LABEL_LOCAL_GAMMA_WIDTH: 0
LABEL_LOCAL_GAMMA_ROWS: 2q+1
UNIT_MINOR_DETERMINANT: (-1)^q
AUGMENTED_COKERNEL: Z^2
ADJACENT_CHAIN_MAP_WIDTH: 1
SQUARE_ZERO_CONTINUATION: CONSTRUCTED
ACTUAL_LABEL_OWNER: NEW_MAPPING_CONE_CELLS
SCHANUEL_PROVED: FALSE
```

## 2. Integral proof

Delete from the production target rows the two identically zero top value
rows

```text
(q+1,0,0), (q+1,1,0)
```

and the top derivative row `(q+1,1,1)`.  Stack all remaining production
rows above (1.1).  The resulting matrix `M_q` is square of order `6q+6`.

**Unit-minor lemma.**  `det(M_q)=(-1)^q`.

Proof is a banded Laplace induction.  The coordinate rows in (1.1) first
remove their selected columns.  Passing from `q` to `q+1` removes the old
top column `(q,0,0)`, adds the five columns at `s=q+1`, and adds the four
now-nonzero/top derivative rows.  Expanding the two `j=0` value/derivative
pivots and then the `(q,1,2)` coordinate pivot leaves `M_q` with one row
interchange.  Hence

```text
det(M_(q+1)) = -det(M_q),   det(M_0)=1.                (2.1)
```

This proves the lemma.  Since `M_q` is a maximal minor of `G_q`, the latter
is a primitive full-column-rank map.  Adding the collar (1.2) restores the
one deleted nonzero row as a unit column.  A maximal minor of the augmented
boundary is again a unit, and its only omitted target rows are the two top
value rows.  Therefore its cokernel is exactly `Z^2`, not merely rationally
two-dimensional and not contaminated by residual 2-torsion.

The checker independently constructs the literal matrices, evaluates the
unit minors through `q=8`, and computes exact Smith forms through `q=12`.
The induction (2.1), rather than that finite range, is the all-`q` proof.

## 3. Strict adjacent continuation

The family is not a collection of unrelated finite-window repairs.  There
are explicit adjacent chain maps

```text
J_1(q): C_1(q) -> C_1(q+1),
J_0(q): C_0(q) -> C_0(q+1),
J_0(q) d_q = d_(q+1) J_1(q).                          (3.1)
```

All old production labels and all common `E_0` labels are included
literally.  The new Gamma row `(q,0,0)` receives the following local
correction from old production targets:

```text
e_(q,0,0)^* - e_(q+1,0,1)^*.                         (3.2)
```

The old collar has the universal local lift

```text
J_1(q) a_q =
  e_(q+1,0,1) + e_(q+1,0,2) - e_(q+1,1,1) + 2 a_(q+1).
                                                               (3.3)
```

Equations (3.2)-(3.3), substituted in the Hasse production formula, prove
(3.1) entrywise.  Their support uses only the new boundary layer; the
adjacent width is one and the largest coefficient is two.  The checker
verifies the exact integral identity through `q=7`.

## 4. Square-zero totalization and height

Let `C^Gamma(q)` be the two-term complex

```text
C_1=P_1(q) direct-sum Z a_q  --d_q-->  C_0=P_0(q) direct-sum E_0(q).
```

It is a genuine chain complex (there is no undeclared incoming degree-two
map).  For any already declared relation resolution `J_h(F)` and split
signed four-face complex `K`, use the standard tensor total differential

```text
D = d_q tensor 1 tensor 1
    + (-1)^production 1 tensor d_J tensor 1
    + (-1)^(production+relation) 1 tensor 1 tensor d_K. (4.1)
```

The three summands square to zero and anticommute by the tensor signs, so
`D^2=0` for every `q,h`.  The adjacent maps (3.1), tensored with identities,
give the corresponding strict continuation of (4.1).

The new Gamma entries have logarithmic height zero, the collar has height
zero, and adjacent transitions have logarithmic height at most `log 2`.
Consequently this repair adds `O(q)` cells but no growing coefficient-height
term.  It therefore stays below any previously used positive power height
budget.  This statement concerns the new cone incidence only; it does not
by itself establish the analytic moving-Roy estimate or Schanuel's
conjecture.

## 5. Reproduction

Run:

```text
python computations/check_t4_label_local_gamma_primitive_cone.py
```

The excluded Masullo manuscript is not used, cited, or mined.
