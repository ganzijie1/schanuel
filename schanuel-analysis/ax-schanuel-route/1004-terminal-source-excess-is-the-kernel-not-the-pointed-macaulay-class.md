# Terminal source excess is the kernel, not the pointed Macaulay class

Status: EXACT SMALL-DEGREE THEOREM over characteristic zero for `L=2,3`;
STRUCTURAL SEPARATION of boundary relations, terminal source saturation,
and the pointed anchor class.

Update: Note 1020 extends the actual-matrix kernel/boundary/carrier
separation through `L=5`, using the first crossing `Q_L` rather than the
later uniform cutoff `(L+1)(2L+1)-1`.  In particular, at `L=5` it proves
`dim beta_5=16`, `dim Ex_5=7`, and `dim P_5=116`; the latter two spaces
remain on opposite sides of the terminal exact sequence below.

## 1. Three spaces which must not be identified

Let

```text
B=2L+1,       T=(L+1)B,
V_L=the finite centered source,       dim V_L=T^2,
J_<: H_< -> V_L,                      q<T-1,
J_*: H_* -> V_L,                      q=T-1.              (1.1)
```

Here `H_<` is the span of all preterminal Hermite row labels and `H_*` is
the last radial shell.  Put

```text
P_L=V_L/im(J_<),
K_T=ker(J_< direct_sum J_*),
K_<=ker(J_<).                                           (1.2)
```

The terminal-shell sequence is

```text
0 -> K_T/K_< -> H_* -> P_L -> 0.                        (1.3)
```

The middle arrow is the last-shell row map followed by the quotient.  It
is surjective because the full terminal matrix has source rank `T^2`.

Let `C_T subset K_T` be the explicit minimal `4,2` chart-relation space of
Note 1003 and `C_< subset K_<` its preterminal part.  In the tested degrees
`C_<=K_<`.  Define

```text
Bdry_L=C_T/C_<,
Ex_L=K_T/C_T.                                            (1.4)
```

Then (1.3) descends to

```text
0 -> Ex_L -> H_*/Bdry_L -> P_L -> 0.                    (1.5)
```

Thus `Ex_L` is a relation kernel.  The pointed Macaulay carrier `P_L` is
the image quotient.  They occur on opposite sides of (1.5).

## 2. Exact dimensions for `L=2,3`

The complete dimension ledger is

| `L` | `T` | `dim H_*` | `dim P_L` | `dim K_T/K_<` | `dim Bdry_L` | `dim Ex_L` |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 15 | 33 | 17 | 16 | 6 | 10 |
| 3 | 28 | 61 | 23 | 38 | 10 | 28 |

In particular,

```text
33=16+17,       16=6+10,
61=38+23,       38=10+28.                               (2.1)
```

These are characteristic-zero equalities, not numerical rank guesses.
All matrices have rational entries.  The explicit candidate columns are
rational relations.  Their reduction modulo `1000003` is independent and
spans the whole preterminal kernel, giving the matching upper and lower
rank bounds over `Q`.  At the terminal cutoff the reduction has all `T^2`
source pivots, so the rational matrix also has full source rank.  These
facts force every dimension in the table.  The checker repeats the same
certificates modulo `1000033`.

The formula for the two pointed carrier dimensions is

```text
dim P_2=225-208=17,
dim P_3=784-761=23.                                     (2.2)
```

The terminal excesses `10,28` therefore are not the pointed quotient
dimensions `17,23`.

## 3. The anchor maps to `P_L`, not to `Ex_L`

Let `a_L in V_L` be the centered rational anchor row of the existing
checker.  Exact augmented ranks give

```text
rank(im J_<+<a_L>)=rank(im J_<)+1                       (3.1)
```

for both `L=2,3`.  Hence `[a_L]` is nonzero in `P_L`.

The canonical parity quota rows give respectively `17` and `23` terminal
rows, and adjoining them to a central basis of `im J_<` gives a full
`225 x 225` or `784 x 784` matrix.  Therefore the quota subspace maps
isomorphically to `P_L`, and `[a_L]` has a unique nonzero quota coordinate
vector modulo the old image.

Every element of `Ex_L`, on the other hand, maps to zero in `P_L` by
(1.5).  Consequently the anchor cannot lie in the excess.  A coefficient
lift of the anchor to the complete terminal shell is defined only modulo
`K_T/K_<`; after quotienting the chart boundary it is defined only modulo
`Ex_L`.  Choosing a terminal cofactor is a splitting choice in (1.5), not
an identification of the anchor with its kernel.

One may subsequently choose a one-dimensional pointed quotient of `P_L`
by adjoining `dim P_L-1` quota rows.  That pointed line is again a quotient
of `P_L`; it is not one of the `10` or `28` terminal relations.

## 4. Naive truncation is not Macaulay contraction

A tempting operation on a terminal relation is to delete its coefficients
on `H_*`.  Denote this coordinate restriction by `rho`.  For
`r=(r_<,r_*) in K_T`, the relation equation is

```text
J_<(r_<)=-J_*(r_*).                                     (4.1)
```

Thus `rho(r)=r_<` belongs to `K_<` only when the terminal contribution
vanishes.  Exact ranks give

| `L` | rank of the restriction defect on `K_T` | on `C_T` | residual modulo boundary |
|---:|---:|---:|---:|
| 2 | 16 | 6 | 10 |
| 3 | 38 | 10 | 28 |

The first column equals `dim K_T/K_<`: coordinate restriction is maximally
non-chain-like on every new terminal relation.  The second column is the
new `4,2` boundary contribution.  After quotienting it, the defect still
has ranks `10,28`, exactly the source-saturation excess.

Therefore the terminal row matrix supplies no contraction

```text
Ex_L -> K_<                                                (4.2)
```

by jet truncation.  The Macaulay contraction required by Note 995 is the
transpose of multiplication in the circuit local algebra.  To act on this
Hermite terminal package it must be transported by the endpoint-to-dual-
Koszul chain map of Note 1000.  It cannot be inferred from the existence or
dimension of `Ex_L`.

## 5. Boundary relation versus terminal Macaulay class

The exact small-degree picture is consequently

```text
preterminal chart relations:       K_<=C_<,
new terminal chart boundary:       Bdry_L, dimensions 6,10,
source-saturation relation kernel: Ex_L, dimensions 10,28,
terminal Macaulay carrier:         P_L, dimensions 17,23,
anchor:                            0 != [a_L] in P_L.     (5.1)
```

Adding `Ex_L` to `K_chart` would quotient out finite-source redundancy, but
it would not itself construct or remove the pointed anchor class.  The
correct endpoint package should retain the surjection in (1.5), choose or
construct a pointed line in `P_L`, and separately prove that its image in
the circuit Macaulay dual intertwines multiplication with contraction.

This corrects the shorthand phrase "terminal excess = Macaulay quotient":
the excess is the kernel in the terminal presentation of the Macaulay
carrier, not the carrier or its pointed class.

## 6. Verification

Run

```text
python tools/check-terminal-excess-vs-pointed-quotient.py
```

It reconstructs the actual centered Stirling--Hermite matrices and the
explicit minimal `4,2` columns, verifies (1.3)--(2.2), checks the parity
quota isomorphisms and anchor gains, and computes all three restriction-
defect ranks in Section 4 over two exact finite fields.
