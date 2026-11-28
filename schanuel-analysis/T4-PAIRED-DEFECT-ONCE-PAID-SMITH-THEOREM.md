# T4 paired-defect once-paid Smith theorem

Date: 2026-11-26

## 1. Scope

Fix the actual production subfamily

```text
M=2, E=3, R=B=1
```

and let `A_q` be its old production matrix.  Let `K_q` have columns
`z_{a,0},z_{a,1}` (`0<=a<q`), the translates of the two local relations in
`T4-ACTUAL-DEFECT-TRANSLATION-CELLS.md`.  Write

```text
D_col(q)=B_col(q) K_q,
D_jet(q)=B_jet(q) K_q,
D_pair(q)=[D_col(q);D_jet(q)].
```

The theorem below concerns the complete adjacent-face readouts, including
their boundary rows.  It does not concern only the previously selected
interior minors of determinants `24^q` and `(-4)^q`.

## 2. Integral-kernel basis

For every shift `a`, select the two source coordinates

```text
(a,1,2), (a,0,2).
```

On the columns `(z_{a,0},z_{a,1})` their same-shift coefficient block is the
identity.  A selected coordinate can also see only the preceding translate,
so the resulting `2q x 2q` minor of `K_q` is block lower triangular with
identity diagonal.  Its determinant is one.  Hence the column lattice of
`K_q` is primitive.

The old-rank theorem gives `dim_Q ker A_q=2q`, and the translated relations
are in that kernel.  Primitivity therefore upgrades the earlier rational
statement to

```text
col_Z(K_q)=ker_Z(A_q).                              (2.1)
```

This step is necessary: Smith data of a face readout on a finite-index
sublattice would not describe the actual integral kernel.

## 3. Fixed readout stencils

Order the kernel coordinates in pairs `(z_{a,0},z_{a,1})`.  Direct
substitution in the production formula gives the following translation
stencils, where `d=t-a` and omitted blocks are zero:

```text
colour r=0: d=0 (-2,-5), d=1 ( 4, 8)
colour r=1: d=0 ( 4,-2), d=1 (-2, 0), d=2 ( 0, 8)

jet j=0:    d=0 ( 2, 2), d=1 (-4,-2), d=2 ( 2,-1)
jet j=1:    d=0 ( 4, 2), d=1 (-4,-4), d=2 (-2, 2).
                                                               (3.1)
```

Every first entry in (3.1) is even.  Consequently every row of either full
face readout lies in

```text
L_q = direct_sum_(a=0)^(q-1) (2 Z e_(a,0) + Z e_(a,1)).       (3.2)
```

## 4. Fixed-height coordinate generation

Take, inside the complete paired readout, the four row types at target
levels `0<=t<q`, ordered by cell.  This is the lower block-Toeplitz matrix
`J_q` whose symbol is displayed in
`T4-PAIRED-DEFECT-COORDINATE-ROW-LATTICE.md`.  That certificate constructs
an explicit degree-two integer polynomial matrix `Q(z)` satisfying

```text
Q(z) J(z) = diag(2,1).                              (4.1)
```

Finite lower-Toeplitz truncation gives, without a boundary correction,

```text
Q_q J_q = direct_sum_(a=0)^(q-1) diag(2,1).         (4.2)
```

The coefficientwise row and column `l1` bounds are respectively `5998` and
`3593`, independent of `q`.  Thus (4.2) places every generator of `L_q` in
the row lattice of the complete paired readout.  Section 3 gives the reverse
containment, and hence

```text
row_Z(D_pair(q)) = L_q.                             (4.3)
```

This is a native-coordinate equality with a fixed-height generator
certificate, not merely an abstract Smith isomorphism.

### 4.1 Jet-only backward elimination

For `a=q-1,...,0`, use the two actual jet rows with `t=a+2`.  Their block on
the `a`-th kernel pair is

```text
Q_terminal = [ 2 -1
              -2  2],        det Q_terminal=2.                (4.4)
```

They have no support on pairs before `a`; their possible support on pairs
after `a` belongs to the corresponding summands of `L_q`.  Start at
`a=q-1`.  The two rows have only the final block `Q_terminal`.  Since its row
lattice is contained in `2Z+Z` and has the same index two, it equals
`2 Z e_(a,0)+Z e_(a,1)`.

Inductively suppose the later summands of `L_q` have already been generated.
Subtract integral combinations of those later generators from the two rows
at `t=a+2`.  The remaining block is exactly `Q_terminal` on the `a`-th pair, so it
generates the next summand.  Descending induction proves

```text
row_Z(D_jet(q)) = L_q.                               (4.5)
```

The exact regression also finds `row_Z(D_col(q))=L_q` throughout its checked
range, but that additional all-`q` colour-only statement is not used or
claimed here.

## 5. Smith conclusion and charge interpretation

Equations (3.2), (4.3), and (4.5) give, for every `q>=0`,

```text
SNF(D_jet(q))  = 1^q,2^q,
SNF(D_pair(q)) = 1^q,2^q,

coker(row lattice -> Z^(2q)) = (Z/2Z)^q.              (5.1)
```

Therefore the largest Smith factor, and hence the denominator exponent
needed to clear this readout lattice, is the fixed number `2`, independent
of `q`.  Equation (4.2) also shows that the corresponding labelled
coefficient-height contribution is `O(1)`.  This is the precise once-paid
statement.

It is important not to replace it by a false stronger statement.  The group
order is `2^q`, so a determinant/covolume budget still sees `q log 2` unless
another signed cancellation removes it.  Only exponent-type denominator
clearing costs `log 2` once.

The earlier selected interior determinants `24^q` and `(-4)^q` are valid but
non-saturated witnesses: boundary rows reduce their full row lattices to
(5.1).  The rational leading-cell comparison with denominators 2 and 3 is
therefore not the canonical integral invariant of the complete readouts.

## 6. Consequences and remaining interfaces

This closes an all-window finite-lattice statement for the displayed actual
subfamily.  In particular, (2.1) identifies the relation coordinates with
the actual integral old-face kernel rather than an abstract cell, and (4.2)
supplies a fixed 2-primary exponent and height owner for the two adjacent
target faces.  It does not by itself close `FINITE_OWNER` or
`ADJACENT_BULK`, because the following are still required:

1. place the readout in the actual signed four-face complex with its mode and
   Euler-order faces and prove `d^2=0`;
2. construct the actual `P_N,C_N,R_N` and evaluation-compatible returned-face
   null-homotopy;
3. decide whether the `(Z/2)^q` order contributes to a determinant budget or
   only the fixed exponent contributes to coefficient height;
4. bind the result to the same saturated augmented endpoint and weighted
   Gram used by `CommonRoyCertificate`.

No CRC-1, Gate I, or Schanuel conclusion is claimed.

## 7. Verification

`computations/t4_paired_defect_once_paid_smith.py` verifies the local
relations, the unimodular kernel minor, the fixed stencils, the backward
elimination lattice, and exact Smith forms through a regression range.  The
all-`q` proof is the fixed-stencil induction in Sections 2--4; the bounded
loop is not used as an inference from samples.
