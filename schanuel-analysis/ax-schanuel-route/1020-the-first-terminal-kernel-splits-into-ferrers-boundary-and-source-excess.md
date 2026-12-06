# The first terminal kernel splits into Ferrers boundary and source excess

Status: **exact characteristic-zero theorem for `L=2,3,4,5`**, certified
from the actual centered Stirling--Hermite matrices.  The word "split" in
the title denotes the exact quotient decomposition of the new relation
space; no canonical choice of a complementary subspace to the boundary is
asserted.  In particular, the excess `Ex_L` is not the pointed carrier
`P_L`.

## 1. The crossing has three different spaces

Put

```text
B=2L+1,
Q_L=floor((8L^2+11L+4)/4).
```

Let `J_<` be the actual Hermite row map through radial orders `q<Q_L`, and
let `J_*` be its row map on the new shell `q=Q_L`.  With `V_L` the finite
source, define

```text
K_<=ker J_<,
K_T=ker(J_< direct_sum J_*),
P_L=V_L/im J_<.                                      (1.1)
```

At the first crossing the complete row map is surjective in the four
degrees checked below.  Hence restriction to the new-shell coefficient is
the exact sequence

```text
0 -> K_T/K_< -> H_* -> P_L -> 0.                    (1.2)
```

Let `C_<` be the span of the contracted critical Ferrers columns below the
crossing.  Let

```text
beta_L:S_L -> K_T/K_<                                (1.3)
```

be the terminal attachment of Note 1017: one shifted critical survivor for
each active height and chart.  Finally put

```text
Ex_L=(K_T/K_<)/im(beta_L).                           (1.4)
```

Thus the quotient of (1.2) by the boundary is

```text
0 -> Ex_L -> H_*/im(beta_L) -> P_L -> 0.             (1.5)
```

This locates the objects unambiguously.  Both `im(beta_L)` and `Ex_L` are
relation-kernel pieces.  The pointed terminal carrier `P_L` is the image
quotient on the other side of (1.5).

## 2. Actual-matrix theorem through degree five

### Theorem 2.1 -- preterminal spanning and terminal splitting

For `2<=L<=5`, over characteristic zero:

1. the contracted critical Ferrers columns span the entire preterminal
   kernel, `C_<=K_<`;
2. `beta_L` is injective modulo `K_<`, with
   `rank beta_L=delta_L=3L+(L mod 2)`;
3. the remaining new relation quotient is exactly `Ex_L`;
4. the full terminal map is onto `V_L`, so (1.2) and (1.5) are exact.

The complete dimension ledger is

| `L` | crossing `T` | `dim K_<` | `dim H_*` | `dim P_L` | new kernel `dim K_T/K_<` | `rank beta_L` | `dim Ex_L` | `dim K_T` |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | `14 -> 15` | 44 | 33 | 17 | 16 | 6 | 10 | 60 |
| 3 | `27 -> 28` | 130 | 61 | 23 | 38 | 10 | 28 | 168 |
| 4 | `44 -> 45` | 276 | 97 | 13 | 84 | 12 | 72 | 360 |
| 5 | `64 -> 65` | 496 | 139 | 116 | 23 | 16 | 7 | 519 |

In every row the two independent exact ledgers are

```text
dim H_*=dim P_L+dim(K_T/K_<),
dim(K_T/K_<)=rank(beta_L)+dim Ex_L.              (2.1)
```

### Proof certificate

The checker constructs the original centered Stirling--Hermite matrix, not
an associated-graded or Hilbert-series model.  It independently constructs
the critical Ferrers columns

```text
G_(u(H),H),
u(H)=0                         for H<=3,
u(H)=H-1-2 floor((H-1)/3)     for H>=4,              (2.2)
```

at every allowed shift.  Their operator order is the exact `r_*(H)` of Note
1017.  Before the crossing, their ranks are respectively

```text
44, 130, 276, 496,                                    (2.3)
```

equal to the complete actual nullities.  On adjoining shell `Q_L`, precisely
`delta_L` new columns occur, at shift

```text
q=Q_L-r_*(H)B.                                        (2.4)
```

Their terminal restrictions have full ranks `6,10,12,16`, and the old plus
new Ferrers matrices have ranks

```text
50, 140, 288, 512.                                    (2.5)
```

The actual full nullities are `60,168,360,519`.  Subtracting (2.5) gives
the excesses `10,28,72,7`.

These are characteristic-zero conclusions although the large rank
certificates are evaluated modulo a good prime.  The displayed Ferrers
columns are exact rational relations.  Independence modulo the prime gives
the same lower bound over `Q`, while the actual source rank modulo the prime
gives the matching upper bound on the rational nullity.  At the crossing,
the modular source rank is the full `dim V_L`, which forces rational
surjectivity.  The two bounds coincide in every assertion above.  A second
prime is available as an optional independent repetition.

## 3. The seven dimensions at `L=5, T=64/65`

This case is easily misread because `Q_5=64`, one shell earlier than
`(L+1)B-1=65`.  The analyzer's cutoff `T` includes orders `q<T`, so the
actual first crossing is

```text
T=64: q=0,...,63,
T=65: q=0,...,64.                                    (3.1)
```

At `T=64`, the source has dimension `4356`, the actual row rank is `4240`,
and the full nullity is `496`.  The critical Ferrers matrix also has rank
`496`; hence there is no preterminal deficit:

```text
K_<=C_<.                                               (3.2)
```

The shell `q=64` contains `139` raw rows.  Since

```text
dim P_5=4356-4240=116,                                (3.3)
```

only `116` shell directions increase the source rank.  The remaining

```text
139-116=23                                            (3.4)

```

are new relations.  The actual Ferrers attachment supplies `delta_5=16`
independent boundary relations, so

```text
dim Ex_5=23-16=7.                                     (3.5)

```

Equivalently,

```text
full nullity at T=65       =519=496+23,
old Ferrers plus beta_5    =512=496+16,
unspanned terminal excess  =  7.                      (3.6)
```

The seven-dimensional space is therefore `Ex_5`, the quotient of the new
relation kernel after removing the intrinsic Ferrers boundary.  It is
**not** `P_5`, whose dimension is `116`; `P_5` is the opposite quotient in

```text
0 -> Ex_5 -> H_*/im(beta_5) -> P_5 -> 0,
dimensions:  7          123             116.           (3.7)
```

This also reconciles the `T=64` rank `496` in Note 1010 with the terminal
attachment of Note 1017: Note 1010 reaches the complete preterminal kernel;
the next shell creates sixteen chart-boundary directions and seven further
finite-source redundancies.

## 4. Consequence and remaining map

The computation closes the finite-degree identification requested by Notes
1004 and 1017:

```text
preterminal actual kernel = contracted Ferrers span,
new terminal kernel       = beta boundary + Ex quotient,
terminal carrier          = P_L on the image side.      (4.1)
```

It does not turn `Ex_L` into a pointed Macaulay class.  The still-missing
arrow is the multiplication-linear endpoint comparison

```text
pointed quotient of P_L -> D_N(I),                      (4.2)
```

not a map out of `Ex_L`.

## 5. Verification

Run

```text
python tools/check-terminal-ferrers-kernel-split.py
```

This checks all four degrees modulo `1000003`.  For the slower independent
second-prime repetition, run

```text
python tools/check-terminal-ferrers-kernel-split.py --two-primes
```

