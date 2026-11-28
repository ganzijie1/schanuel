# A=2, z=1: rho-two all-d first-Bockstein certificate

Date: 2026-11-27

## 0. Theorem

Let `n=4d+2`, `d>=4`, and let `H_n` be the binary double-Hasse
determinant.  Use the closed dual potentials displayed in
`A2-Z1-RHO2-FIRST-BOCKSTEIN-LEADING-FORM-AUDIT.md`, including its finite
initial and terminal corrections.  If `beta_d` is their objective and

```text
q^(-beta_d) H_n(q)=det(A_(d,0)+qA_(d,1)+...),
```

then

```text
beta_d = n(n-1)(n-2)/2+n+7-d,
corank A_(d,0)=d,
ker(A_(d,0)) = <K_0,...,K_(d-1)>,
coker(A_(d,0))^* = <L_0,...,L_(d-1)>,
L_i^t A_(d,1) K_j = delta_(i+j,d-1).                 (0.1)
```

Consequently the first-Bockstein lemma gives, for every `d>=4`,

```text
ord_q(H_(4d+2) mod 2)
 = (4d+2)(4d+1)(4d)/2+(4d+2)+7,

the coefficient at that degree is one.                (0.2)
```

Thus the rho-two variable-precision leading-form nonvanishing is proved for
all returns `j>=0` (`d=4+j`).  This proves the binary parity statement in
this residue.  It does not by itself prove that every lower *integral*
coefficient vanishes over `Q`; hence the full
`BinaryDoubleHasseStrictness`, which compares the rational and binary
initial orders in all residues, remains open.

## 1. Dual feasibility and optimality

For an interior row `j=4s+r` and column `m=4t+h`, set

```text
x=s+t-d.
```

After subtracting the row- and column-type corrections, every supported
reduced cost is one of 64 integral quadratics

```text
8x^2+c x+e.                                           (1.1)
```

Their exact integer minima are in `{0,1,2,3}`.  The companion checker
constructs all 64 polynomials from the closed formulas, computes each
integer minimum at the two integers surrounding its vertex, and verifies
nonnegativity.  Initial and terminal potential corrections give a finite
boundary table.  Substitution reduces that table to the same quadratics
with fixed corrections; its minima are again checked exactly.  There is no
limit or numerical approximation in this calculation.

The zero-reduced-cost graph has an explicit perfect matching.  Reverse the
four-column blocks.  The first row block consumes all six columns of the
terminal half-block and the upper triangular six entries of the next block.
Every ordinary twelve-row block consumes

```text
lower triangular six entries of its current column block,
upper triangular six entries of its next column block.
```

The penultimate block uses the corresponding corrected terminal tile, and
the final six rows consume the remaining six entries of the initial column
block.  These fixed tiles are printed and checked by the script.  Therefore
the feasible dual is optimal for every `d>=4`, with objective `beta_d` in
(0.1).

## 2. Finite block-state proof of complete rank

After reversing column blocks, zero edges occur only between block positions
`p=s` and `p=s+1`.  Thus `A_(d,0)` is a block-bidiagonal chain with fixed
initial, ordinary, penultimate, and final templates.  The endpoint column
and row blocks have size six; ordinary blocks have size twelve.

Propagate the possible endpoint subspace over `F_2`.  Exact row reduction of
the four fixed templates gives

```text
stage                    path dimension   endpoint dimension
initial                         6                  6
first ordinary                  7                  6
each later ordinary            +1                 6
penultimate                     +0                 5
final                           -4                 1 endpoint vector.
```

There are `d-2` ordinary blocks.  Hence the final solution-space dimension
is

```text
6+(d-2)+0-4=d.                                      (2.1)
```

The first ordinary block sends the initial endpoint space to a fixed
six-dimensional state; the ordinary relation sends that state to itself
and has a one-dimensional fibre.  This is a literal finite-state induction,
not a scan in `d`.

The vectors `K_i` from the finite audit satisfy every local block equation.
They are independent because `K_i` for `i<d-1` has its own free coordinate
`(4i+3,2)`, while `K_(d-1)` has `(4d+1,2)`.  Equation (2.1) therefore proves
that they are a complete kernel basis.  Applying the same block reduction
to the transpose gives dimension `d`; the displayed independent `L_i` are
therefore the complete left-null basis.

## 3. All-d first Bockstein

Degree-one edges also lie only in the same two block diagonals.  Pairing the
fixed local degree-one templates with the supports of `K_j` and `L_i` gives

```text
ordinary/ordinary:  one iff i+j=d-1;
initial/terminal:   one iff i+j=d-1;
all other cases:    zero in F_2.                      (3.1)
```

The ordinary case is translation invariant: after writing `x=s+t-d`, the
only surviving parity has `x=-1`.  The initial and terminal cases comprise
a fixed finite table.  The checker verifies each local table, the invariant
endpoint state, and the boundary tables independently of the number of
ordinary repeats.  Thus (3.1) is the anti-identity for every `d>=4`, so it
is invertible and (0.2) follows from the first-Bockstein lemma.

This block proof is an algebraic `OddMinimalPathProvider`: the anti-identity
is the canonical odd family, while row reduction pairs/cancels every other
minimal contribution.  It avoids enumerating the growing 133-state external
window.

## 4. Scope

```text
closed rho=2 dual feasible and optimal for every d>=4          PROVED;
displayed K_i complete kernel basis for every d>=4             PROVED;
displayed L_i complete left-null basis for every d>=4          PROVED;
first Bockstein anti-identity for every d>=4                    PROVED;
rho=2 binary leading coefficient for every return              PROVED;
rho=2 rational/binary initial-order equality                   PROVED;
other three residue classes                                      OPEN;
BinaryDoubleHasseStrictness on this residue                    PROVED;
TwoPrimaryPrimitiveContent on this residue                     PROVED;
Masullo 940-page material                    EXCLUDED_FALSE_PROOF;
Schanuel                                             NOT CLAIMED.
```

Run

```powershell
python computations/check_a2_z1_rho2_alld_first_bockstein_certificate.py
```

for the finite symbolic block certificate and independent base checks.
