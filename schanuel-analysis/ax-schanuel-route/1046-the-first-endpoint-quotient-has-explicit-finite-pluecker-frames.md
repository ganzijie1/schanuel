# The first endpoint quotient has explicit finite Pluecker frames

Status: an exact Cramer/Pluecker construction of the four endpoint
circuits, certified for `2<=L<=5`, and a uniform proof that the relevant
source coefficients start at depth two.  These particular Pluecker charts
remain degree-dependent, but Note 1050 now proves the same first endpoint
quotient has rank four for every `L>=2` using a bounded transpose--Smith
chart.

## 1. The augmented endpoint matrix

Put

```text
B=2L+1,             q*=B+1.
```

Let `A_L` be the integer Newton matrix whose rows are all central rows of
degrees `q<=B` and whose columns are the staircase columns of valuation
`q0<=B`.  Let `E_L` be its four-row continuation at

```text
(q*,-3L), (q*,-3L+1), (q*,3L-1), (q*,3L).       (1.1)
```

Thus a vector `x` is an old boundary state exactly when `A_L x=0`, and its
missing endpoint values are `E_L x`.  Notes 1042--1044 compress this map to
the correct outer/inner depths `D=2,3`.  The present note gives actual
Pluecker representatives in the original staircase columns.

For each tested `L`, reduce the augmented integer matrix modulo the fixed
discovery prime `1000003`, scan the old columns in their fixed staircase
order, and retain its lexicographic pivot columns

```text
             Mbar_L = [ A_L ; E_L ].             (1.2)
```

Call the resulting square column set `J_L` and the corresponding square
restriction of the original integer matrix `M_L`.  Modular column scanning
is used only to *discover* `J_L`; no claim is made that this chart is the
lexicographically first chart over `Q`.  The certificate is the subsequent
direct fact

```text
det(M_L) != 0.                                   (1.3)
```

Nonzero reduction modulo one prime already proves (1.3) over the integers;
the checker uses two unrelated primes as a regression guard.

## 2. Four explicit cofactor circuits

Number the endpoint rows in the order (1.1).  For `k=1,...,4`, define the
integer vector supported on `J_L` by the corresponding adjugate column:

```text
C_(L,k) = sum_(j in J_L) adj(M_L)_(j,m+k) [j],   (2.1)
```

where `m` is the number of old rows and `[j]` denotes the `j`-th staircase
column.  This is an explicit Pluecker formula: every coefficient is a
signed maximal minor, not an RREF coefficient.  The adjugate identity gives

```text
A_L C_(L,k)=0,
E_L C_(L,k)=det(M_L) e_k.                         (2.2)
```

After division by `det(M_L)`, the four circuits form a right inverse of the
endpoint quotient.  In particular, they prove the first defective page is
onto in the tested degrees without appealing to full terminal invertibility.

The certified sizes are:

| `L` | old rows | old columns | supports of the four circuits |
|---:|---:|---:|:---|
| 2 | 56 | 150 | `34,29,29,34` |
| 3 | 108 | 456 | `67,60,67,74` |
| 4 | 176 | 1077 | `121,113,113,121` |
| 5 | 260 | 2176 | `181,171,171,181` |

The asymmetry at `L=3` is only the lexicographic chart; reflecting a circuit
gives a symmetric alternative chart.

## 3. Why the representatives really begin at depth two

For a source column `(i,j,u,v)`, define its upper source depth

```text
D_+ = L-(i-j)+min(i,j)+2v.                        (3.1)
```

The only columns of depth zero are `(L,0,u,0)`.  On the upper outer rows
through degree `2L` their coefficient matrix is

```text
u! {q\brace u},                                  (3.2)
```

which is triangular with nonzero diagonal.  Hence every old boundary state
has zero coefficients on this entire family (Note 1039).  After those
coefficients vanish, the only depth-one columns are `(L-1,0,u,0)`, and the
same matrix (3.2), now on the deficit-one rows, kills their coefficients as
well.  Therefore every positive-endpoint circuit has relevant source depth
at least two.  Reflection gives the lower depth

```text
D_- = L+(i-j)+min(i,j)+2u                         (3.3)
```

and the same conclusion for the negative endpoint circuits.

This agrees with the sharper endpoint analysis: the outer endpoint lives at
depth `D=2`, while its neighbour requires the coupled `D=3` moment.  It does
**not** say that all four circuits are pure depth-two vectors.

## 4. What this does and does not solve

Equations (2.1)--(2.2) are genuine rational circuits for `L=2,3,4,5`;
modular arithmetic is only a compact certificate that their defining
integer determinants are nonzero.  However, the supports grow from roughly
thirty to roughly one hundred eighty columns.  Thus the natural
lexicographic Pluecker chart does not reveal a bounded local fan or a closed
all-`L` coefficient formula.

The uniform task stated in the original version of this note is solved by
Note 1050: its eight-family transpose chart has a fixed five-jet state and
a nonzero boundary minor `-13/2640`, independent of `L`.  The remaining
problem begins at the later endpoint bands, whose widths are `8,12,...`.

## 5. Verification

Run

```text
python tools/check-first-defective-page-depth-two-pluecker.py 2 3 4 5
```

The checker constructs (1.2), discovers one column chart at the first
prime, then directly verifies the same square minor and all four identities
(2.2) at both primes.  It also verifies that every nonzero coefficient of
each endpoint representative has the relevant source depth at least two.
