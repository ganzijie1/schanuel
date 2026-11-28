# A=2, z=1: all-order binary leading forms in residues 0, 1, and 3

Date: 2026-11-27

## 0. Result

Write `n=4d+rho`, with `rho` in `{0,1,3}` and `d>=4`, and let `H_n(q)`
be the binary Hasse determinant.  The missing three residue classes are now
closed at every order:

```text
rho=0 binary leading coefficient for every d>=4               1
rho=1 binary leading coefficient for every d>=4               1
rho=3 first Bockstein for every d>=4               ANTI_IDENTITY_2
rho=3 binary leading coefficient for every d>=4               1
```

Together with the separate `rho=2` certificate, this proves the binary
initial term for every `n>=16`.  Exact finite-series elimination at the nine
remaining orders `7<=n<=15` gives the same order and leading coefficient.
Consequently the binary statement holds for every `n>=7`.  It does not by
itself prove Schanuel's conjecture.

## 1. Closed duals

For each residue, the row and column potentials have one uniform quadratic
formula on four-by-four blocks.  Only the first three and last three scalar
levels need boundary overrides.  In the interior, if `j=4s+r` and `m=4t+h`,
the reduced cost becomes, after `x=s+t-d`, an integral quadratic

```text
8 x^2 + b x + c.
```

The checker takes its exact integer minimum for all 64 supported residue and
colour types.  A special row against an interior column is reduced by
`x=t-d` at the head and `x=t` at the tail.  The transposed cases use `x=s-d`
and `x=s`.  The remaining finite boundary/boundary polynomials are written in
`q=d-4`; every coefficient is nonnegative.  Thus dual feasibility is proved
for every `d>=4`, rather than inferred from a scan.

The objectives are

```text
rho=0,1: mu_n;
rho=3:   mu_n-2,
mu_n = n(n-1)(n-2)/2+n+7.
```

Each objective is a degree-at-most-four polynomial in `d`; the checker
verifies the corresponding polynomial identity.

## 2. All-order primal certificate

For each residue, an exact zero-edge perfect matching is fixed at `d=4`.
Under `d -> d+1`, shift all old rows by four.  Only a finite boundary set is
then removed and replaced:

```text
rho=0:  3 removed, 15 added;
rho=1:  6 removed, 18 added;
rho=3:  4 removed, 16 added.
```

The added set covers the twelve new rows, the twelve new columns, and the
freed old endpoints.  More importantly, every edge required by the next
rewrite is the four-row shift of an edge just added.  The boundary signature
therefore reproduces itself literally.  Direct substitution in the closed
potentials gives reduced cost zero for every rewrite edge.  This proves a
zero-edge perfect matching for all `d>=4`, so the displayed dual objectives
are optimal.

## 3. Constant layer rank

Reverse the four-column blocks and eliminate row blocks from left to right.
The growing matrix compresses to a fixed frontier:

```text
rho=0: frontier dimension 12, middle increment 0;
rho=1: frontier dimension 15, middle increment 0;
rho=3: frontier dimension  9, middle increment 0.
```

The middle frontier is a literal fixed point of the same finite linear
relation.  The two boundary transitions give

```text
nullity(A0) = 0, 0, 2 for rho=0,1,3 respectively.
```

This is a finite-state induction in the number of repeated blocks.  The
checker also verifies the short cases before an ordinary middle repeat is
present.

For `rho=3`, with `n=4d+3`, explicit right-kernel generators are supported on

```text
K0: (3,0), (3,2);
K1: (n-4,1), (n-4,2), (n-1,2).
```

An explicit left basis consists of one fixed head vector and one vector on
colours one and two in the last four row levels.  In these bases, the degree
one layer induces

```text
L_i A1 K_j = [[0,1],[1,0]].
```

Hence the two missing powers are supplied at the first Bockstein, with
leading determinant one over `F_2`.

## 4. Consequence and scope

The three residues now have

```text
ord_q H_n = mu_n;
[q^mu_n] H_n = 1 in F_2.
```

Combining this report with the all-`d` `rho=2` certificate gives the same
binary statement for all four residue classes from `n=16` onward.  The exact
small-order audit gives

```text
n:                     7  8  9 10 11 12 13 14 15
ord_F2(H_n)-mu_n:       0  0  0  0  0  0  0  0  0
```

The rational all-`n` certificate already proves `ord_Q H_n=mu_n` for every
`n>=7`.  Therefore the merged result is

```text
ord_Q H_n = ord_F2(H_n mod 2) = mu_n             for every n>=7;
BinaryDoubleHasseStrictness              PROVED for n=3,4 and every n>=6;
n=5 first binary page                         GENUINELY SINGULAR, CLOSED;
TwoPrimaryPrimitiveContent                        PROVED for every n>=3.
```

At `n=5`, `v_2(content(H_5))=v_2(lowest(H_5))=3`; this second Smith page is
the required primitive-content equality even though first-page binary
strictness is false.  Thus the primitive-content contract is closed for all
orders in its domain.  Only the global transcendence bridge remains
separate.

## 5. Source discipline

```text
Masullo 940-page material                    EXCLUDED_FALSE_PROOF
external unverified RH proof claims                           NOT USED
Schanuel                                             NOT CLAIMED
```

Run

```powershell
python computations/check_a2_z1_binary_remaining_residues_alld_certificate.py
```

for the exact symbolic and finite-state certificate.
