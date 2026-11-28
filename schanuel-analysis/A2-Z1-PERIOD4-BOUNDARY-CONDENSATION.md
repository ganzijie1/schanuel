# A=2, z=1: period-four boundary condensation for the binary Hasse determinant

Date: 2026-11-26

## 0. Outcome

Use the binary double-Hasse matrix

```text
H_n(q)=(q^(jm) b_a(m)b_k(j))_(j,a),(m,k),
b_0(t)=1, b_1(t)=t, b_2(t)=binom(t,2),
```

reduced modulo two.  Because `(b_0,b_1,b_2)` depends only on `t mod 4`,
one expects an `n -> n+4` transfer.  The literal one-state boundary
condensation is false: its distinguished Laplace term begins six powers of
`q` too late.  Exact boundary expansion shows that a transfer must retain
several three-column defect states and add their leading coefficients
modulo two.

This note proves the exact shift identity, the failure of the one-state
term, and the first nontrivial multi-state certificates at total orders ten
and eleven.  It does not yet prove that the displayed finite state family
is closed in every order.

## 1. Exact shifted core

Inside `H_(n+4)`, take rows with `0<=j<n` and columns with `4<=m<n+4`.
Writing `m=m'+4` and using `b_a(m'+4)=b_a(m') mod 2` gives

```text
q^(j(m'+4)) b_a(m'+4)b_k(j)
 =q^(4j) q^(jm') b_a(m')b_k(j).                       (1.1)
```

Thus this `3n by 3n` minor is `H_n` with the row block at `j` multiplied
by `q^(4j)`.  Its determinant is

```text
q^(6n(n-1)) det H_n.                                  (1.2)
```

This is the exact source of an `n -> n+4` transfer.  What remains is to
identify which twelve columns are consumed by the last four row blocks.

## 2. The one-state condensation is strictly too late

First consume all columns in the four complete blocks `m=0,1,2,3` with
the last four row blocks `j=n,n+1,n+2,n+3`.  The resulting `12 by 12`
boundary determinant is nonzero and has exact order

```text
18n+22.                                               (2.1)
```

Combining (1.2) and (2.1), this distinguished Laplace term raises order by

```text
6n^2+12n+22.                                          (2.2)
```

The experimentally stable initial-order formula

```text
mu_n=n(n-1)(n-2)/2+n+7
```

instead satisfies

```text
mu_(n+4)-mu_n=6n^2+12n+16.                            (2.3)
```

The gap is exactly six.  Therefore the complete-four-block boundary is not
the leading transfer term; a proof based only on this principal minor is
impossible.

## 3. The defect-state window

The minimum-cost matchings in the checked orders show the correct local
window.  The high four row blocks consume all nine columns at `m=0,1,2`
and three of the six columns at `m=3,4`.  The unconsumed three columns,
together with all blocks `m>=5`, form a defect core of size `3n`.

This leads to twenty a priori states, one for each three-element subset

```text
T subset {(3,0),(3,1),(3,2),(4,0),(4,1),(4,2)}.       (3.1)
```

For each state, let `B_T(n)` be the last-four-row boundary minor using the
nine full columns at `m=0,1,2` and the columns in `T`; let `C_T(n)` be the
complementary old-row minor.  Laplace expansion contains

```text
det B_T(n) det C_T(n).                                 (3.2)
```

At core order `n=6` (total order ten), exact polynomial determinants show
that the unique lowest state among this window is

```text
T={(3,1),(3,2),(4,2)},
ord B_T=133, ord C_T=244, total=377.                   (3.3)
```

This equals `ord H_10`.  The next state starts at 378.

At core order `n=7` (total order eleven), three states are co-leading:

```text
T_s={(3,0),(3,1),(4,s)},  s=0,1,2,
ord B_(T_s)=152, ord C_(T_s)=361, total=513.            (3.4)
```

Each leading coefficient is one in `F_2`; their sum is
`1+1+1=1`.  Hence the three-state packet gives the nonzero initial term of
`H_11`.  This is a literal example where statewise parity aggregation is
essential.

The principal state `T={(3,0),(3,1),(3,2)}` starts only at 519 in this
case, reproducing the six-power loss of Section 2.

## 4. The `n=5` support exception

The binary singularity at total order five is already visible before any
cost calculation.  Consider the four rows

```text
S={(0,1),(0,2),(4,1),(4,2)}.
```

Their only neighbors in the binary support are

```text
N(S)={(1,0),(2,0),(3,0)}.
```

Thus `|N(S)|=3<4=|S|`; Hall's condition fails and no supported perfect
matching exists.  At order six the new column `(5,0)` repairs this exact
defect.  This explains why `H_5 mod 2` is identically singular rather than
merely suffering cancellation of optimal matchings.  The integral second
Smith page, already computed in the binary-Hasse reduction, supplies the
missing factor `2^3`.

## 5. Exact remaining transfer lemma

An all-order proof can now be isolated as follows.

```text
PeriodFourBoundaryClosure:
  after Laplace expansion by the last four row blocks, every term at or
  below the candidate initial order belongs to a fixed finite family of
  boundary-defect states; their shifted complementary minors recur within
  the same family, and the mod-2 sum of initial coefficients is one.    (5.1)
```

A valid proof of (5.1) must include three pieces:

1. a Monge-exchange bound excluding columns outside a fixed boundary
   window at the relevant costs;
2. a closed transition matrix on the surviving defect states, indexed by
   `n mod 4` and cost excess;
3. parity propagation through that matrix, not just minimum costs.

The computations (3.3)--(3.4) prove that the state space cannot be reduced
to the principal state and cannot forget parity.  They do not prove that
the twenty states in (3.1) are all that occur in every order.

## 6. Status

```text
period-four shifted-core identity (1.1)--(1.2)       PROVED ALL ORDER;
principal boundary order 18n+22                     PROVED ALL ORDER;
one-state boundary condensation                     REFUTED (gap 6);
twenty local three-column defect states             EXACT REDUCTION WINDOW;
total order 10 unique leading defect state          EXACT CERTIFICATE;
total order 11 three-state odd packet               EXACT CERTIFICATE;
n=5 Hall-defect explanation                         PROVED;
all-order finite boundary closure (5.1)             OPEN;
BinaryDoubleHasseStrictness                         OPEN;
TwoPrimaryPrimitiveContent                         OPEN;
PBH                                                 NOT CLAIMED;
Schanuel                                            NOT CLAIMED.
```

Run

```powershell
python computations/check_a2_z1_period4_boundary_condensation.py
```

for exact low-memory verification.
