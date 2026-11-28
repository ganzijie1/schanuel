# A=2, z=1: exact support ages and the candidate potential boundary band

Date: 2026-11-26

Update: the candidate band recorded here was subsequently converted into an
all-order primal/dual induction in
`A2-Z1-ALL-ORDER-CORE-PERIODIC-CERTIFICATE.md`.  This report retains the
independent Hall-age proof and the template-discovery audit.

## 0. Outcome

The five `r=13 -> 17` activations now have an exact all-order explanation.
After grouping rows and columns into twelve residue/label types, every Hall
defect is affine in the number of four-step lifts and has nonnegative slope.
This proves that feasibility is monotone in each residue class and computes
the exact first feasible order for every one of the 119 corner states.

The five exceptional states have the same unique age-two obstruction:

```text
all three row types j=0 (mod 4)
    can see only
the four column-residue types with label k=0.
```

At orders `9,13,17` the corresponding Hall margin is `-2,-1,0`.  Thus the
activation at 17 is forced, not experimental.  All 119 states are feasible
at every integer order `r>=14`, while five fail at `r=13`; the smallest
uniform integer cutoff is therefore `R=14`.

For costs, the canonical Hungarian potentials exhibit a universal fixed
boundary band on all 119 states at `r=14,...,21`: after the period-four
interior lift, deviations occur only in old row levels `0,1,2` and the last
three old column levels.  The exact four residue templates are recorded in
the checker.  This is a finite discovery, not yet an all-order induction.

## 1. Twelve-type Hall theorem

Use row types `(j mod 4,a)` and column types `(m mod 4,k)`.  There are twelve
of each.  On a four-step lift, the multiplicity of every row type and every
column type increases by one.  For a set `X` of row types its Hall margin is

```text
h_X(n) = sum_(c in N(X)) b_c(n) - sum_(x in X) a_x(n)
       = h_X(0) + n (|N(X)|-|X|).
```

The fixed type support graph satisfies

```text
|N(X)| >= |X|
```

for all `2^12-1` nonempty type sets.  Hence every Hall margin is
nondecreasing.  If the slope is positive, its first nonnegative age is

```text
ceil(-h_X(0) / (|N(X)|-|X|));
```

if the slope is zero, the checker verifies that the initial margin is already
nonnegative.

These type-set inequalities are sufficient as well as necessary.  An
arbitrary vertex subset can be enlarged to include every copy of each type
it meets; this does not change its neighbourhood and can only make its Hall
inequality harder.  Ordinary Hall therefore reduces exactly to the 4095
type subsets.

## 2. Exact age distribution

Take base orders `8,9,10,7` for residues `0,1,2,3`.  The exact numbers of
states by the required number `n` of four-step lifts are

```text
rho=0: n=0  -> 119
rho=1: n=0  -> 82,   n=1 -> 32,   n=2 -> 5
rho=2: n=0  -> 114,  n=1 -> 5
rho=3: n=0  -> 114,  n=1 -> 5.
```

Thus the latest first feasible orders by residue are

```text
rho=0: 8;
rho=1: 17;
rho=2: 14;
rho=3: 11.
```

This residue-sensitive statement is preferable to the single cutoff
`R=14`: for `r>=14`, the next occurrence of residue one is already 17.

## 3. The five age-two defects

The exceptional states are

```text
E={},      H={(3,0),(4,0),(5,0)};
E={(2,1)}, H={(3,0),(3,1),(4,0),(5,0)};
E={(2,1)}, H={(3,0),(3,2),(4,0),(5,0)};
E={(2,2)}, H={(3,0),(3,1),(4,0),(5,0)};
E={(2,2)}, H={(3,0),(3,2),(4,0),(5,0)}.
```

For all five, the controlling type mask is the three row labels at residue
zero.  Its neighbourhood consists of the four column residues with label
zero.  At the residue-one base order `r=9`, its Hall data are

```text
initial margin = -2,
slope          = 4-3 = 1.
```

No new state field is needed to describe these activations: `(E,H)`, the
order residue, and the Hall age determine them exactly.

## 4. Fixed-width candidate for the cost potentials

Let `(u,v)` be the canonical optimal dual at order `r` and `(U,V)` the one at
order `r+4`.  After a residue-dependent gauge `c_r=4r+c_rho`, the observed
form is

```text
U_(j+4,a) = u_(j,a) + c_r + epsilon^row_rho(j,a),
V_(m,k)   = v_(m,k) + 4m - c_r + epsilon^col_rho(m-r-3,k).
```

For every residue, `epsilon^row` is supported on `j<=2`, and
`epsilon^col` is supported on the last three old column levels.  The twelve
new top-row potentials have the form `jr+constant`; the twelve new high-column
potentials are constant.  All constants are independent of `(E,H)` and are
listed literally in the checker.

The slower `--potentials` audit verifies the same four templates on all 119
states over two complete residue cycles, `r=14,...,21`.  It also confirms
that the band is much smaller than the entire core.

This does not yet prove that the template propagates forever.  The missing
induction has two precise obligations:

1. show that every old/old inequality with a positive boundary correction
   has the fixed slack prescribed by the template;
2. show that the top/old and old/high envelope minima always occur in the
   fixed three-level boundary band.

Both are symbolic monotonicity statements in the age of a row or column.
Once proved, the 24-variable boundary LP becomes genuinely finite for each
of the four residues and each `(E,H)` type.

## 5. Consequence for Gamma and honest status

The previous audit proved symbolically that a support-age-qualified core
recurrence implies `Gamma_(r+4)=Gamma_r`.  The Hall result now supplies the
exact support-age cutoff.  Therefore, conditional on closing the displayed
potential induction, `Gamma>=4` reduces to one finite boundary-LP check per
state, residue, and transition type after activation, plus the finitely many
preperiod orders.

```text
twelve-type Hall slopes nonnegative                    PROVED ALL r;
exact feasibility age of all 119 states                PROVED ALL r;
five r=13 -> 17 activations classified                 PROVED ALL r;
smallest uniform integer support cutoff R=14            PROVED;
universal three-level potential band r=14,...,21     VERIFIED FINITE;
all-order potential-band induction                         OPEN;
all-order closure of the 119 transition family             OPEN;
uniform Gamma>=4                                           OPEN.
```

No Schanuel conclusion follows from this audit.
