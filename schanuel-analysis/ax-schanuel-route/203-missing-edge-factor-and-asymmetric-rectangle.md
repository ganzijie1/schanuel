# Missing-edge factorization and the asymmetric rectangle

## 1. Exact removal of the missing amplitude edge

On the double cover, after the binomial frequency change, write

```text
F_(i,j,c,d)=a^(L+i-j)b^(L-i+j)
             (exp(a^2)-1)^c(exp(b^2)-1)^d(1+ab)^(i+j).       (1.1)
```

The missing-edge source is `1<=i<=L`, `0<=j<=L`.  Put `i=i'+1` and

```text
U=(a/b)(1+ab)=a/b+a^2.                                      (1.2)
```

Then the identity

```text
F_(i'+1,j,c,d)=U F_(i',j,c,d)                               (1.3)
```

is exact, where the source on the right has the asymmetric amplitude
rectangle

```text
0<=i'<=L-1,       0<=j<=L.                                  (1.4)
```

Let `h_(q,n)` denote the coefficient of
`a^(L+q+n)b^(L+q-n)` in a series `H`.  Directly from (1.2),

```text
[UH]_(q,n)=h_(q,n-1)+h_(q-1,n-1),                            (1.5)
```

with the second term zero at `q=0`.

### THEOREM 1.1 -- ASYMMETRIC-RECTANGLE EQUIVALENCE

At every radial cutoff `T`, multiplication by `U` induces an invertible
lower-unitriangular change on the truncated coefficient target, after the
angular reindexing `n->n+1`.  Consequently the missing-edge matrix and the
asymmetric-rectangle matrix (1.4) have the same rank at every cutoff.

### Proof

Order coefficient rows first by `q` and then by `n`.  In (1.5), the first
term is the angularly shifted diagonal term and has coefficient one; the
second comes from radial order `q-1`.  The truncated transformation is
therefore lower unitriangular.  Identity (1.3) identifies its columns with
the missing-edge columns bijectively.  QED.

This removes the Laurent factor from the problem: the remaining source is
an ordinary `L by (L+1)` amplitude rectangle with the same `B by B`
frequency grid, where `B=2L+1`.

## 2. The predicted asymmetric central interval

For the full `(L+1) by (L+1)` rectangle, note 94 proves that before finite
source saturation the order-`q` image is the central interval

```text
-L-q+c_r <= n <= L+q-c_r,
c_r=floor((3 floor(q/B)+1)/2).                               (2.1)
```

The asymmetric source has raw angular range `[-L,L-1]`.  The corresponding
candidate interval is

```text
-L-q+c_r <= n <= L-1+q-c_r.                                 (2.2)
```

Its length is exactly

```text
g_L(q)-1=B+2q-2c_r-1.                                       (2.3)
```

Under multiplication by `U`, (2.2) becomes the full central interval with
its lower endpoint removed.  Thus the experimentally observed missing-edge
pivots have a direct structural explanation: they are the one-sided
central interval, not a collection of independently packed collision
blocks.

### STABLE TARGET ASYMMETRIC CENTRAL-INTERVAL STRICTNESS

Extend the filtered chain equivalence of note 94 from the square Koszul
module `Q[U,V]/(U^(L+1),V^(L+1))` to

```text
Q[U,V]/(U^L,V^(L+1)).                                      (2.4)
```

and determine the range in which its order-`q` image is (2.2).  The
ordinary Koszul resolution remains exact for the unequal exponents; what
must be checked is compatibility of the Weyl--Veronese transition with the
shifted angular endpoint and the finite-source fold-back near the crossing.

The unrestricted assertion all the way to the crossing is false in one
small case: at `L=2`, order `q=11`, (2.2) predicts `20` new rows but the
actual increment is `18`.  Thus (2.2) is the stable one-sided interval, not
an unconditional finite-source Hilbert function.  The full matrix still
saturates at the candidate crossing `H_2=13`; the last layer kills the
larger residual kernel.

## 3. A sharper regularity target

The finite-source statement needed after the dimension crossing is

```text
S_edge(L) <= 2L(L+1)+1.                                    (3.1)
```

The closed terminal cutoff of note 198 satisfies the exact identity

```text
Q_L-[2L(L+1)+1]=floor(3L/4).                                (3.2)
```

Hence (3.1) implies missing-edge saturation at the terminal cutoff for all
`L`, with a growing linear margin.  Exact computations give

```text
L                         1    2    3    4    5
actual S_edge(L)           5   13   24   40   60
bound in (3.1)             5   13   25   41   61.            (3.3)
```

The checkerboard theorem of note 202 identifies every parity-local
amplitude fibre with the inverse system of the total-degree triangle
`Q[s,r]_(degree<L)`.  This suggests resolving the global asymmetric module
as a filtered deformation of two parity copies of a complete-intersection
fat-grid module.  The required conclusion is only the regularity bound
(3.1); an isomorphism with two copies of a power of the grid ideal is
false, since their exact Hilbert functions already differ at the first
frequency relation block.

The general formulas for powers of complete intersections in reference 69
therefore give a comparison model, not a theorem that can be applied
directly.  A valid proof must construct a filtered comparison map and bound
the shifts of its mapping cone.

## 4. Why disjoint local bases do not suffice

The script

```text
tools/analyze-missing-edge-greedy-allocation.py              (4.1)
```

processes collision fibres in increasing lowest frequency layer and greedily
chooses pairwise disjoint coefficient-row bases.  It succeeds through
`L=5`, with maximal chosen radial orders

```text
L                         1    2    3    4    5
maximal q                  4   12   24   40   59.             (4.2)
```

However, assembling those rows against all columns gives global ranks

```text
L=2: 148/150,          L=3: 579/588.                         (4.3)
```

Thus pairwise disjoint local interpolation minors do not make the global
matrix block triangular: cross-fibre entries can cancel the putative
product.  Any packing proof must additionally supply a genuine triangular
order, a valuation with unique leading determinant term, or a global
mapping-cone argument.  The local allocation pattern is evidence for the
regularity scale in (3.1), but it is not a proof of saturation.

## 5. Current gate

The exact reduction of Theorem 1.1 replaces `MISSING-EDGE RECTANGLE
SATURATION` by the following single algebraic task:

### TARGET ASYMMETRIC FAT-GRID REGULARITY

For the `L by (L+1)` amplitude rectangle over the `B by B` frequency grid,
construct a filtered free resolution whose last relevant shift is at most

```text
2L(L+1).                                                   (5.1)
```

The checkerboard interpolation theorem controls every local fibre, and the
unequal-exponent Koszul complex controls the finite amplitude boundary.
The missing step is to compare these local triangles globally across the
two-periodic Veronese frequency relations without losing more than `L`
orders beyond the leading grid shift `LB`.

### Later exact crossing ledger

Note 205 proves that the first cutoff allowed by the one-sided central
Hilbert function is

```text
H_L=2L(L+1)+1-floor((L+1)/4).
```

It agrees with every certified saturation order through `L=5` and lies
`L` or `L-1` orders below `Q_L`.  The preferred target is therefore maximal
rank at `H_L`, stronger and more precise than the coarse bound (3.1).
