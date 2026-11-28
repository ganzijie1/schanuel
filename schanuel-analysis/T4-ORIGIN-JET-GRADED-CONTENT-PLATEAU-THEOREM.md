# Origin-jet graded-content plateau theorem

Date: 2026-11-28

## 0. Verdict

Let

```text
F_s=ker_Z J_s,
J_s(P)=((D^kP)(0,1))_(0<=k<s),
j_s(P)=(D^sP)(0,1),
D=partial_Z+W partial_W,
```

in one fixed ordinary coefficient box.  Define the rank-one graded content

```text
g_s=positive generator of j_s(F_s) subset Z.          (0.1)
```

Equivalently, when the first `s+1` jet rows have full rank,

```text
g_s=Delta_(s+1)(J_(s+1))/Delta_s(J_s).               (0.2)
```

Then

```text
g_(s-1) divides g_s.                                  (0.3)
```

For every maximal constant plateau

```text
g_u=g_(u+1)=...=g_v=g,                                (0.4)
```

choose one seed `P_v in F_v` with `j_v(P_v)=g`.  The derivative orbit

```text
D^(v-u)P_v,...,DP_v,P_v                               (0.5)
```

is an integral basis of the graded image lattice on rows `u,...,v`.
Combining (0.5) over all plateaux in `[T,T+q-1]` gives a literal integral
basis of

```text
J_[T,T+q)(F_T) subset Z^q.                            (0.6)
```

Thus the adjacent quotient always has an exact block-cyclic basis of its
image lattice.  It is Smith-normalized in the sense that it has the exact
image index, although its coordinates need not be diagonal Smith coordinates.
Its number of independent seeds is the number of distinct values among
`g_T,...,g_(T+q-1)`, not necessarily `q`.

This is an algebraic reduction, not yet the active height theorem.  If every
plateau-end seed can be chosen with coefficient log height `N^(1+o(1))`, all
its derivatives remain within that scale because their extra cost is at most

```text
q log(A+B)=N^(3/5+o(1)).                              (0.7)
```

No current result bounds the height of those prescribed generator seeds in
the active rectangle, nor the number of content jumps asymptotically.

```text
GRADED_CONTENT_DIVISIBILITY_CHAIN:                  PROVED
ONE_SEED_PER_CONSTANT_CONTENT_PLATEAU:              PROVED
PLATEAU_ORBITS_GENERATE_FULL_ADJACENT_IMAGE:        PROVED
BLOCK_CYCLIC_SPLITTING_IS_SMITH_NORMALIZED:         PROVED (EXACT IMAGE BASIS)
DERIVATIVE_PROPAGATION_ACTIVE_HEIGHT:               SUBCRITICAL
ACTIVE_SHORT_PLATEAU_END_SEEDS:                     OPEN
ACTIVE_PLATEAU_COUNT_BOUND:                         OPEN
ACTIVE_ADJACENT_PRIMITIVE_SMALL_SPLITTING:          OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. The graded content and its determinantal formula

The exact sequence

```text
0 -> F_(s+1) -> F_s --j_s--> g_s Z -> 0             (1.1)
```

defines `g_s`.  Smith normal form for the first `s` rows and then the first
`s+1` rows gives (0.2).  Multiplying (0.2) from `s=T` through `T+q-1` yields

```text
[Z^q:J_[T,T+q)(F_T)]
 =product_(s=T)^(T+q-1) g_s
 =Delta_(T+q)(J_(T+q))/Delta_T(J_T).                 (1.2)
```

This refines the adjacent index formula into its canonical rank-one factors.

## 2. Divisibility from the literal derivation

For `P in F_s`, commutation with evaluation gives

```text
DP in F_(s-1),       j_(s-1)(DP)=j_s(P).             (2.1)
```

Therefore

```text
g_s Z=j_s(F_s) subset j_(s-1)(F_(s-1))=g_(s-1) Z,   (2.2)
```

which proves (0.3).  The sequence of positive contents is a divisibility
chain; in particular equal values occur in consecutive plateaux.

## 3. Exact orbit on one plateau

Choose `P_v` as in (0.4)--(0.5).  Such a seed exists by the definition of
`g_v`.  Order rows increasingly from `u` to `v` and columns as

```text
D^(v-u)P_v,...,DP_v,P_v.
```

Since `P_v` has all jets below `v` equal to zero and `j_v(P_v)=g`, the
resulting square matrix is triangular with every diagonal entry equal to
`g`.  Its determinant is `g^(v-u+1)`.

On the other hand, (1.2) applied to this plateau shows that the full image
lattice has index

```text
product_(s=u)^v g_s=g^(v-u+1).                       (3.1)
```

The orbit lattice is contained in the full image and has the same index in
`Z^(v-u+1)`, so the two lattices are equal.  This proves (0.5) without an
abstract saturation step.

## 4. Concatenating the plateaux

Partition `[T,T+q-1]` into maximal plateaux and take one orbit (0.5) per
plateau.  Every orbit vector belongs to `F_T`.  In the full adjacent row
order the union of the orbit matrices is block triangular: vectors attached
to a later plateau vanish on every earlier row below their exact order.
Its determinant is

```text
product_(s=T)^(T+q-1) g_s.                           (4.1)
```

By (1.2), (4.1) is exactly the index of the full adjacent image.  Hence the
union is an integral basis of (0.6).  Nonuniform Smith factors therefore do
not obstruct a derivative construction; they only force a new seed when the
rank-one content changes.

For example, at `(A,B,T,q)=(3,4,8,3)` the graded contents are

```text
(g_8,g_9,g_10)=(16,48,48).                           (4.2)
```

One seed at level eight and one seed at level ten (differentiated once)
give determinant `16*48^2`, the exact adjacent index.  This repairs the
single-orbit noncube obstruction without losing Smith normalization.

## 5. Height propagation and the remaining inequality

On the ordinary coefficient lattice,

```text
D(Z^iW^j)=i Z^(i-1)W^j+j Z^iW^j,
```

so

```text
||D^rP||_1 <=(A+B)^r ||P||_1.                        (5.1)
```

Once a short seed is known at every plateau end, (5.1) proves that all
members of the block-cyclic basis are short at the active scale.  The exact
remaining statement is therefore

```text
ShortGradedContentGenerators:
  for every plateau end
    s in {s<T+q-1:g_s!=g_(s+1)} union {T+q-1},
  find P_s in F_s with j_s(P_s)=g_s and
  log ||P_s|| <=N^(1+o(1)).                           (5.2)
```

The terminal index in (5.2) is essential: a constant-content window has no
jump but still requires one seed at its final level.

Equation (5.2) is a family of particular inhomogeneous extension-class
estimates.  Average Bombieri--Vaaler or Bost slopes do not imply it.  The
plateau theorem reduces the number of required estimates but does not bound
that number or their heights.

## 6. Reproduction

Run

```powershell
python computations/check_t4_origin_jet_graded_content_plateau.py
```

The checker verifies (0.2)--(0.6), the divisibility chain, exact plateau
orbit equality, the `(16,48,48)` two-seed repair, and the report contract on
literal finite jet matrices.
