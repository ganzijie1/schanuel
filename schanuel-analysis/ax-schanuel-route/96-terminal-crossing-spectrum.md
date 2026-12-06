# Terminal crossing as a parity-split spectral problem

## 1. The finite-source crossing

Put

```text
B=2L+1,             M=(L+1)B.
```

Let `A_L(T)` be the exact rational coefficient matrix through radial orders
`0,...,T-1`, in the basis used by `analyze-logproduct-anchor-base-locus.py`.
The source has dimension `M^2`.  Let `T_L` be the last integer for which

```text
rank A_L(T_L)=G_L(T_L)<M^2,
```

where `G_L` is the pre-saturation formula of note 94.  Restrict the rows of
order `T_L` to the terminal kernel

```text
K_L=ker A_L(T_L).                                  (1.1)
```

This gives the terminal spectral crossing map

```text
C_L: K_L -> direct_sum_n Q e_n,                    (1.2)
```

where `n` is the angular exponent at the new radial order.  Finite-source
saturation at its first possible order is exactly

```text
rank C_L=dim K_L.                                  (1.3)
```

Thus saturation is a finite spectral injectivity statement.

## 2. Exact certificates in the first three degrees

### PROPOSITION 2.1 -- TERMINAL CROSSING FOR `1<=L<=3`

The terminal crossing map is injective for `L=1,2,3`.  The exact data are

| `L` | `T_L` | old rank | `dim K_L` | new rows | even/odd ranks | total rank |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 5 | 27 | 9 | 13 | 5/4 | 9 |
| 2 | 14 | 208 | 17 | 33 | 9/8 | 17 |
| 3 | 27 | 761 | 23 | 61 | 11/12 | 23 |

In each case a consecutive angular-frequency minor is nonzero.  One exact
choice is

```text
L=1: n=-4,...,4,
L=2: n=-12,...,4,
L=3: n=-25,...,-3.                                (2.1)
```

The corresponding determinant sizes, after reduction to a rational number,
are respectively `(1,7)`, `(107,177)`, and `(1497,1779)` decimal digits for
the numerator and denominator.  For `L=1` the numerator is a unit and the
denominator factors as

```text
2^6 3^6 5^2.                                      (2.2)
```

### Proof

The script `tools/analyze-terminal-crossing-determinant.py` forms the exact
matrix over `Q`, computes `K_L` by rational row reduction, restricts the next
radial layer to it, and checks the displayed square minors by exact
determinants.  No floating-point rank decision is used.

## 3. Why ordinary total positivity is false

Scanning all consecutive windows of length `dim K_L` gives respectively
`5,17,39` possible windows.  Many are singular.  For example, for `L=3`
the left endpoints

```text
-30,-29,-28,-27,-26,-24,-22,...,4,5,6,7,8        (3.1)
```

give singular windows, whereas

```text
-25,-23,-21,...,-1,1,3                            (3.2)
```

give nonsingular windows.  Moreover the exact even-row and odd-row ranks add
to the total crossing rank in all three cases, as displayed in the table.
This matches the Veronese parity splitting from note 63.  Parity count is
necessary but is not sufficient: already for `L=1`, some windows with the
correct even/odd count are singular because of boundary support.  Consequently
`C_L` is not an ordinary strictly totally positive matrix.  Any proof based
on an unqualified Chebyshev-system claim would be false.

There is also no direct parity splitting of the old row space.  Modulo
`1000003`, the even/odd old-row ranks for `L=1,2,3,4` are

```text
(17,18), (116,116), (417,416), (1080,1080),       (3.3)
```

whereas the total old ranks are `27,208,761,2012`.  The two parity row spaces
therefore overlap before restriction.  Their complementary ranks in Section
2 arise only on the terminal kernel.  The desired parity splitting is an
associated-graded terminal statement, not a grading of the original source.

## 3.1 Further modular evidence

For `L=4`, `T_L=44` and `dim K_L=13`.  Modulo both `1000003` and `1000033`,
the crossing has rank `13`, with even/odd restricted ranks `7/6`.  Modulo
`1000003`, every length-13 consecutive window with even left endpoint from
`-42` through `30` is nonsingular.  This is evidence only: it does not replace
a characteristic-zero determinant proof.

For `L=5`, the larger calculation modulo `1000003` has old rank `4240`,
terminal-kernel dimension `116`, crossing rank `116`, and even/odd ranks
`58/58`.  The quota comb has pivots `-61,...,54` and rank `116`.  This adds
one substantially larger test, but remains finite-field evidence only.

## 4. The correct spectral target

### TARGET PARITY-SPLIT-TERMINAL-WRONSKIAN

Pass to the even and odd Krawtchouk eigenspaces computed in note 99, and
refine them by the Koszul boundary-depth filtration of notes 89--94.  Use the
cone-gauge chain equivalence to choose a basis of `K_L` adapted to both
filtrations.  After adjoining all lower central-interval rows and scaling
every order-`q` row by `q!`, prove that the parity-adapted terminal comb of
note 99 gives a strictly positive integral maximal minor.

The expected matrix is block triangular on the associated graded: its
diagonal blocks are confluent Vandermonde matrices, while the zero blocks
encode both parity mismatch and boundary support.  This formulation explains
why only selected windows are nonsingular without asserting false total
positivity for all parity-compatible windows.

The earlier formulation using one of two consecutive windows works through
`L=4` but is false in general.  Note 99 proves that at `L=6` the terminal
parity quotas are `58/56`, while every length-114 consecutive window has
quota `57/57`.

Note 102 resolves this mismatch structurally: after centering the spectral
nodes by the common exponential gauge, the full matrix splits into even and
odd Krawtchouk blocks.  The quota comb becomes a consecutive weight interval
inside each block, and the terminal determinant factors into the two block
determinants.

A stronger product formula of the form

```text
unit * factorial products * spectral-difference products       (4.1)
```

is false for the canonical integral minor: note 98 finds prime factors larger
than every factorial and grid difference occurring for `L=2`.  The diagonal
Vandermonde blocks do not prevent the full determinant from being a genuine
sum of path-family weights.

This target is narrower than full total positivity and stronger than an
unstructured rank computation.  It is also compatible with the modular
Wronskian of note 95: after the parity block is isolated, its spectral
differences are the Vandermonde factors of the cyclic modular packet.

## 5. What this does and does not settle

Proposition 2.1 shows that spectral theory survives the first finite-source
crossings and identifies the likely general mechanism.  It does not yet prove
the positive-path assertion for arbitrary `L`.  Even after that assertion,
pointed survival at
`(rho_1,rho_2)=(1/2,1/3)` requires tracking the lowest-weight projection of
the surviving terminal kernel, as in note 95.  Integral height control and
the final Ax--Schanuel exceptional-intersection step also remain separate.
