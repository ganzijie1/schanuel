# The Newton residual has a Cech cone, not a smaller-`L` copy

Status: exact column-module recursion after the uniform split of Note 1031,
and a minimal exact obstruction to the most natural smaller-`L` recursion.
This note does **not** prove the residual determinant nonzero.

## 1. Remove the common first-order factor

Keep the transformed columns of Note 1031,

```text
F_(e,r,u,v)=y^e x^r(1+x)^|e|(2+x)^r
            (exp(xy)-1)^u(exp(x/y)-1)^v.          (1.1)
```

Every column in the residual block has `r+u+v>0`.  It can therefore be
obtained from a predecessor by one of the three multipliers

```text
M_r=x(2+x),
M_u=exp(xy)-1,
M_v=exp(x/y)-1.                                  (1.2)
```

All three contain the same factor `x`; after dividing it out one gets

```text
g_r=2+x,
g_u=y (exp(xy)-1)/(xy),
g_v=y^(-1) (exp(x/y)-1)/(x/y).                   (1.3)
```

These are units in `Q[y,y^(-1)][[x]]`.  Thus the leading collisions of Note
1031 are not mysterious torsion: they arise because three unit multiples of
predecessor columns enter through the same `x`-adic shell.

## 2. An exact three-branch Cech cone

Let `C_L` be the explicit transformed staircase and put

```text
C_r={c in C_L:r(c)>0},
C_u={c in C_L:u(c)>0},
C_v={c in C_L:v(c)>0}.                            (2.1)
```

Their union is exactly the residual column set.  The augmented Cech complex

```text
0 -> Q[C_r cap C_u cap C_v]
  -> direct_sum_(a<b) Q[C_a cap C_b]
  -> direct_sum_a Q[C_a]
  -> Q[C_r union C_u union C_v] -> 0              (2.2)
```

is exact.  Indeed, it splits as a direct sum over columns; the summand of a
column is the augmented simplex on the nonempty set of its positive
coordinates among `{r,u,v}`.  Multiplying predecessor columns by (1.2)
turns (2.2) into an explicit mapping-cone presentation of the residual
column module.

This is a genuine recursion, but it is a recursion on three **truncated
predecessor domains** inside the same `L`, with pair and triple overlaps.
Those domains are not copies of the staircase for `L-1`.  Moreover, because
the row set is a moving central band, the unit shifts `1,y,y^(-1)` in (1.3)
meet different boundary rows.  Exactness of (2.2) alone therefore does not
give a square residual determinant.

The intersection dimensions for `L=1,2,3,4` are:

| `L` | residual | `r,u,v` | `ru,rv,uv` | `ruv` |
|---:|---:|:---|:---|---:|
| 1 | 24 | 3,16,16 | 1,1,9 | 0 |
| 2 | 203 | 85,163,163 | 65,65,127 | 49 |
| 3 | 754 | 418,649,649 | 355,355,553 | 301 |
| 4 | 2003 | 1283,1787,1787 | 1139,1139,1587 | 1011 |

In every row the alternating sum is the residual size, as required by
(2.2).

## 3. Leading collision classes and their Smith factors

The first nonzero label of `(e,r,u,v)` is

```text
(d,n_0)=(r+u+v,e+u-v),                            (3.1)
```

and its row-scaled coefficient is

```text
d! 2^r.                                          (3.2)
```

Consequently every collision class is a one-row integer matrix.  Its only
nonzero Smith invariant is exactly

```text
d! 2^min(r in the class).                         (3.3)
```

This is an all-degree formula, not a finite-rank observation.  Over `Q` each
class splits one leading direction and leaves `multiplicity-1` combinations
to lift to later shells.  Those lifted combinations are precisely why the
full Smith chains of Note 1026, rather than the associated graded alone,
are needed.

For the actual staircases the finite collision ledger is:

| `L` | residual size | classes | defect | largest class |
|---:|---:|---:|---:|---:|
| 1 | 24 | 17 | 7 | 3 |
| 2 | 203 | 70 | 133 | 6 |
| 3 | 754 | 159 | 595 | 10 |
| 4 | 2003 | 284 | 1719 | 15 |

For `L=1,2`, every class has `min r=0`.  At `L=3` there are three terminal
classes with `min r=1`.  At `L=4` the counts by minimum `r` are
`272,7,4,1` for `r=0,1,2,3`; hence powers of two genuinely enter the
integral residual even though they are harmless over `Q`.

## 4. The smallest smaller-`L` obstruction

The most natural proposed recursion deletes `q=0`, shifts `q` down by one,
and identifies the remainder with the central problem for `L-1`.  It fails
before any matrix entries are considered.  For `L=2`, the first shifted
residual shell has seven rows, while the `q=0` shell for `L=1` has three:

```text
7 != 3.                                          (4.1)
```

One might try to repair this by adjoining four permanent edge strands.  The
first four shell differences are instead

```text
row_L=2(q+1)-row_L=1(q) = 4,4,4,8                (4.2)
```

for `q=0,1,2,3`.  The jump from four to eight occurs when the smaller
moving quadrant crosses its first block boundary before the larger one.
Thus even “one `L-1` copy plus four fixed boundary chains” has the exact
counterexample `L=2,q=3`.

This does not rule out every conceivable recursion involving many
nonconstant boundary modules.  It identifies the correct surviving object:
the same-`L` three-branch Cech cone (2.2), coupled to moving-boundary row
corrections and to the higher-shell Smith lifts.

## 5. Verification

Run

```text
python tools/check-newton-residual-cech-recursion.py 1 2 3 4
```

The checker constructs the explicit staircase without pivots, records all
row and column graded dimensions, verifies the Cech inclusion--exclusion
identity column by column, audits (3.2)--(3.3), and checks the exact minimal
counterexample (4.1)--(4.2).  The Cech exactness and Smith formula are proved
uniformly above; the `L<=4` tables are finite audits.
