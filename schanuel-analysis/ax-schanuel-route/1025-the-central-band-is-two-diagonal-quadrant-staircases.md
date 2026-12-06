# The central band is two diagonal-quadrant staircases

Status: exact lattice reformulation for every `L`.  Together with Note 1024,
this turns the remaining determinant into a two-channel Cartesian Birkhoff
problem with an explicit moving quadrant boundary.  It does **not** prove
that determinant nonzero.

## 1. Parity bidegrees

For a central row `(q,n)`, put

```text
epsilon = (q+n) mod 2,
P=(q+n+epsilon)/2,
S=(q-n+epsilon)/2.                                (1.1)
```

Then

```text
q=P+S-epsilon,  n=P-S.                            (1.2)
```

This is a bijection from integer `(q,n)` labels to the disjoint union of two
integer `(P,S)` lattices, one for each `epsilon`.

## 2. The central inequalities become coordinate inequalities

Recall

```text
r=floor(q/(2L+1)),
c_r=floor((3r+1)/2),
-L-q+c_r <= n <= L+q-c_r.                         (2.1)
```

Substitute (1.2).  The left inequality is equivalent to

```text
2P >= c_r-L+epsilon,
```

and the right one to the identical inequality for `S`.  Therefore define

```text
d_epsilon(q)=ceil((c_floor(q/(2L+1))-L+epsilon)/2). (2.2)
```

The entire last-preterminal central row set is exactly

```text
epsilon in {0,1},
0 <= P+S-epsilon < Q_L,
P >= d_epsilon(P+S-epsilon),
S >= d_epsilon(P+S-epsilon).                      (2.3)
```

Thus every fixed-total-degree shell is an interval cut out by a symmetric
quadrant.  The boundary moves only when `q` crosses a `(2L+1)` block and the
subsequent ceiling changes.

## 3. Interaction with the Laurent--Pascal symbols

In these coordinates, Note 1024 says that a column `(i,j,u,v)` has entries

```text
[X^P Y^S] X^iY^j E_(i+j)(XY)e^(uX+vY)  (epsilon=0),
[X^P Y^S] X^iY^j O_(i+j)(XY)e^(uX+vY)  (epsilon=1). (3.1)
```

Every correction `Z^(-h)` shifts the exponential bidegree by `(h,h)`.  Hence
the amplitude coupling travels along diagonal rays, while the central set is
bounded by the two coordinate axes (2.3).  This cleanly isolates the only
place where the Pólya-frequency positivity of Note 1024 can be lost: a
diagonal convolution meets the moving quadrant boundary and the terminal
total-degree cutoff.

An all-degree proof can now be targeted more narrowly.  It would suffice to
give a column staircase and an elimination ordered by

```text
(P+S, min(P,S)-d_epsilon(P+S-epsilon)),            (3.2)
```

for which the Cartesian node Vandermonde blocks and the two totally
nonnegative diagonal convolutions have a sign-coherent Cauchy--Binet
expansion.  This is a proposed target, not a proved elimination.

A particularly natural candidate, independently suggested by the exact
small-degree computations, orders columns by

```text
(i+j+u+v, i, j, u, v)                             (3.3)
```

and takes the first `G_L(Q_L)` columns.  This is compatible with the present
geometry in two useful senses.  First,
`X^iY^j exp(uX+vY)=partial_u^i partial_v^j exp(uX+vY)`, so `(i,u)` and
`(j,v)` are the two confluent node coordinates; (3.3) is a graded lower set
for their product order.  Second, the `E/O` corrections move only along the
diagonal bidegree direction and have Pólya-frequency coefficient sequences,
so they do not destroy lower-set closure internally.  This makes (3.3) a
credible planar-network/Cauchy--Binet staircase.  Compatibility is not yet a
determinant proof: the mixed signs in Note 1024 show that one must still
construct a network/order whose relevant path families, rather than all
lexicographic minors, have one sign.

## 4. Verification

Run

```text
python tools/check-central-band-diagonal-quadrants.py
```

The checker compares the endpoints and cardinality of the two parity
intervals in every shell through `L=150`, and at every block boundary plus
representative shells through `L=500`.  The substitution proving (2.3) is
uniform and does not depend on the finite check.
