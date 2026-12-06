# An explicit total-degree central staircase

Status: a non-circular candidate minor, with exact characteristic-zero checks
for `L=1,2` and finite-field checks through `L=5`.  Its definition does not
inspect the target matrix.  Nonvanishing for arbitrary `L` remains open.

## 1. Definition before elimination

Use the node columns `(i,j,u,v)` of Note 1023 and order them by

```text
(i+j+u+v, i, j, u, v).                            (1.1)
```

Let `G=G_L(Q_L)` be the central-row count from Note 1022 and define

```text
Lambda_L = the first G node columns in the order (1.1). (1.2)
```

This is a genuine closed prescription: neither row reduction nor a rank
oracle enters (1.2).  It is a product-order lower set, since decreasing any
coordinate strictly decreases the first component, or stays within an
earlier lexicographic position after a tie.

The simpler lexicographic initial segment is not adequate: its defects in
`L=1,2` are respectively `2,1`.  The total-degree refinement repairs both
smallest failures and remains full rank in the next two tested degrees.

## 2. Size of the omitted upper set

Put `B=2L+1` and write `L=4m+r`, `0<=r<4`.  The source surplus

```text
D_L=(L+1)^2 B^2-G_L(Q_L)                          (2.1)
```

is the following quasipolynomial:

```text
r=0: 11m^2+ 2m,
r=1: 59m^2+48m+ 9,
r=2: 43m^2+54m+17,
r=3: 27m^2+50m+23.                               (2.2)
```

To derive it without rank information, write `Q=aB+t`, `0<=t<B`, in the
row ledger of Note 1022 and use

```text
G=BQ+Q(Q-1)
  -B sum_(0<=h<a)(3h+(h mod 2))
  -t(3a+(a mod 2)).                               (2.3)
```

Substitution of `Q=floor((8L^2+11L+4)/4)` in the four residue classes gives
(2.2).  It also proves `0<=D_L<=B^2`: the four differences `B^2-D_L` are

```text
53m^2+14m+1,  5m^2,
21m^2+26m+8,  37m^2+62m+26,                      (2.4)
```

respectively.  Thus (1.2) deletes a completely explicit upper segment of
only `D_L` columns, never more than one node block in cardinality.  The last
phrase is a size statement, not a claim that the segment lies in one fixed
amplitude block.

## 3. Exact finite evidence

For the central node matrix with generating columns

```text
y^(i-j)(1+x)^(i+j) exp(x(uy+v/y)),                (3.1)
```

the square minors on `Lambda_L` have the following audited ranks:

| `L` | size `G` | rank | arithmetic |
|---:|---:|---:|:---|
| 1 | 27 | 27 | exact over `Z` |
| 2 | 208 | 208 | exact over `Z` |
| 3 | 761 | 761 | modulo `1000003` |
| 4 | 2012 | 2012 | modulo `1000003` |
| 5 | 4240 | 4240 | modulo `1000003` |

The integer matrices multiply row `(q,n)` by `q!`, so clearing divided-power
denominators does not alter rank in characteristic zero.  The modular cases
are finite evidence only; they do not prove a uniform theorem.

## 4. What this does and does not solve

The first missing item of Note 1023--a non-circular closed staircase--now has
a concrete candidate with substantially stronger evidence.  The second item,
uniform determinant nonvanishing, is still open.  In particular the highest
`lambda` matrices on this same staircase have defects

```text
L=1,2,3,4: 0,12,42,90.                           (4.1)
```

Therefore total degree does not resurrect a one-term Vandermonde proof.  A
proof must still control the lower parity/Schur layers, for example by the
successive kernel--cokernel corrections suggested in Note 1023.

## 5. Verification

Run

```text
python tools/check-explicit-total-degree-central-staircase.py 1 2 3 4
# Optional slower audit:
python tools/check-explicit-total-degree-central-staircase.py 5
```

The checker constructs `Lambda_L` before the matrix, verifies lower-set
closure and the quasipolynomial through `L=1000`, checks exact integer rank
for `L<=2`, modular rank in the requested degrees, and records the leading
`lambda` defects through `L=4`.  Degrees `L=4,5` are intentionally slower
audits; the `L=5` run takes several minutes on the reference machine.
