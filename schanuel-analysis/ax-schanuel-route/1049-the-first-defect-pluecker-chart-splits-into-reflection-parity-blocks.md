# The first-defect Pluecker chart splits into reflection parity blocks

Status: an all-`L` reflection factorization of every compatible first-defect
chart, and a two-prime construction of nonzero parity charts for
`2<=L<=6`.  The factorization is exact; the particular greedy orbit charts
are still finite evidence, not an all-degree closed formula.

## 1. Reflection is an exact symmetry of the augmented matrix

Let

```text
R(i,j,u,v)=(j,i,v,u),             rho(q,n)=(q,-n).
```

For the augmented first-defect matrix

```text
F_L=[A_L;E_L]
```

of Note 1046, the source staircase and row set are invariant under these
involutions, and the entry formula gives

```text
F_L(rho(r),R(c))=F_L(r,c).                         (1.1)
```

Consequently the source and target split into `+` and `-` reflection
eigenspaces.  The full row dimension and the two parity dimensions are

```text
N_L = 4(L+1)(2L+1),
N_+ = (L+1)(4L+3),
N_- = (L+1)(4L+1).                                (1.2)
```

Indeed, there are `N_-` positive-frequency row pairs and `2L+2`
zero-frequency rows, so `N_+=N_-+2L+2`.

Choose one representative `c` from every nontrivial source orbit and put

```text
s_c=c+R(c),                    a_c=c-R(c).          (1.3)
```

A fixed source is used only in the plus block.  Let `P_L` be the matrix of
the symmetric columns on the rows `n>=0`, and let `N_L^-` be the matrix of
the antisymmetric columns on the rows `n>0`.  Equation (1.1) makes every
cross-parity entry zero.

## 2. The determinant factorization

Take any `N_+` symmetric orbit columns `K_+` and any `N_-`
antisymmetric orbit columns `K_-`.  Write `F_L(K_+,K_-)` for the square
matrix in the column basis (1.3).  Adding and subtracting each reflected
pair of target rows gives the exact identity

```text
det F_L(K_+,K_-)
 = epsilon_L 2^N_- det P_L[K_+] det N_L^-[K_-],    (2.1)
```

where `epsilon_L` is only the sign of the inherited row ordering.  To see
the exponent, the row change has determinant of absolute value `2^N_-`,
whereas its two nonzero diagonal blocks contain `2^N_-` each.  Dividing
the latter product by the former leaves the factor `2^N_-` in (2.1).

Thus first-defect nondegeneracy is equivalent to two determinants of about
half the original size.  More importantly, (2.1) separates the two endpoint
coordinates on each side into reflection parity before any elimination.
This is a genuine structural factorization, not a numerical observation.

There is a useful cancellation when the chart comes from original columns.
If `K_-` is a set of nonfixed orbits and `D` is a set of fixed columns,
take

```text
J(K_-,D) = union_(c in K_-) {c,R(c)} union D.       (2.2)
```

The change from each original pair `(c,R(c))` to `(s_c,a_c)` contributes
another factor of absolute value `2`.  It cancels the `2^N_-` in (2.1), so

```text
det F_L[J(K_-,D)]
 = +/- det P_L[K_- union D] det N_L^-[K_-].         (2.3)
```

Thus no power of two remains in the determinant of the original-column
minor.

## 3. A closed plus anchor and finite odd charts through `L=6`

Order reflection orbits by the first member in the inherited staircase
order, and scan the odd matrix `N_L^-` for its lexicographic pivot orbits;
call them `K_-(L)`.  The even completion does **not** need another rank
scan.  Define the closed diagonal Ferrers anchor

```text
D_L = the first 2L+2 columns (i,i,u,u),
      ordered first by i+u and then by i.            (3.1)
```

For every tested degree,

```text
P_L[K_-(L) union D_L]
```

is square and nonsingular.  Hence (2.2) gives a genuine reflection-stable
set of original staircase columns.  At both primes `1000003` and
`1000033`, the two parity determinants, the transformed full determinant,
and the original-column determinant are all nonzero and obey (2.1)--(2.3):

| `L` | full size | source orbits | `|K_+|` | `|K_-|` | unpaired columns in the old lex chart |
|---:|---:|---:|---:|---:|---:|
| 2 | 60 | 79 | 33 | 27 | 1 |
| 3 | 112 | 235 | 60 | 52 | 4 |
| 4 | 180 | 549 | 95 | 85 | 5 |
| 5 | 264 | 1103 | 138 | 126 | 5 |
| 6 | 364 | 1995 | 189 | 175 | 20 |

In all five degrees the plus chart is therefore

```text
K_+(L)=K_-(L) disjoint_union D_L,
|D_L|=2L+2.                                        (3.2)
```

The form of `D_L` is now all-degree and independent of elimination.  The
remaining finite part is solely the odd orbit chart `K_-(L)`: its greedy
definition has not yet been replaced by a closed all-`L` Ferrers rule, and
its determinant is not yet factored into elementary nonzero factors.

## 4. A precise obstruction in the original chart

The column sets `J_L` of Note 1046 are not reflection invariant.  The last
column of an orbit can be a pivot even when its mate was skipped earlier.
The final column of the selected chart then depends on global eliminations,
not just on depth or total degree.  The last column of the table records the
number of missing reflected mates; it is already nonzero at `L=2` and jumps
to `20` at `L=6`.

Therefore the original lexicographic `J_L` cannot itself admit a
reflection block factorization.  This is an obstruction to that particular
proposed closed chart, not a proof that no all-`L` chart exists.  The new
chart (2.2) removes the coordinate artefact and completely fixes the even
completion by (3.1).  Its remaining open problem is sharper: give the odd
orbit set `K_-(L)` without a rank scan and factor its odd determinant (then
the even determinant with the fixed anchor `D_L`) into manifestly nonzero
factors.

## 5. Verification

Run

```text
python tools/check-first-defect-reflection-chart.py 2 3 4 5 6
```

The checker builds only the first-defect augmented matrix, never the full
terminal central minor.  It verifies reflection closure, both parity ranks,
the closed anchor (3.1), nonvanishing at two primes, and both direct
determinant identities (2.1) and (2.3).  In particular, the `L=6`
computation is a first-defect chart computation only.
