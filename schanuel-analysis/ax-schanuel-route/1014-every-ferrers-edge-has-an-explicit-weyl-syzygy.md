# Every Ferrers edge has an explicit Weyl syzygy

Status: theorem, with the homological correction of Note 1015.  The first
source differential is now written on every edge of the chart Ferrers
region.  Note 1006 is its first special case.  The resulting one-chart edge
map is injective; there is no signed-square/second-syzygy module for this
single Pascal edge family.  The remaining local task is to identify its
cokernel by an explicit unit contraction, including the lower-`H` terms.

## 1. Relation generators

Use Note 1013's notation

```text
F_(c,H)=[s^H](1+sz)^cT,
mu_(c,H)=min{H,max{H-c-1,floor((H+c)/2)}},
r_(c,H)=mu_(c,H)+1,
G_(c,H)=P^r_(c,H) F_(c,H).                       (1.1)
```

Every `G_(c,H)` is an actual row-valued zero relation.  The underlying
coefficients satisfy

```text
F_(c+1,H)=F_(c,H)+zF_(c,H-1).                    (1.2)
```

## 2. Uniform edge differential

For an elementary Pascal edge put

```text
r_N=r_(c+1,H),
r_L=r_(c,H),
r_D=r_(c,H-1),
R=max{r_N,r_L,r_D+1}.                             (2.1)
```

### Theorem 2.1 -- Ferrers/Weyl edge syzygy

The actual relation columns satisfy

```text
P^(R-r_N) G_(c+1,H)
-P^(R-r_L) G_(c,H)
-zP^(R-r_D) G_(c,H-1)
-R P'P^(R-1-r_D) G_(c,H-1)=0.                   (2.2)
```

All exponents are nonnegative by (2.1).

### Proof

Multiply (1.2) by `P^R`.  The first two terms become the first two terms of
(2.2).  For the last term use the exact Weyl identity

```text
P^R z=zP^R+R P'P^(R-1).                          (2.3)
```

and substitute `G_(c,H-1)=P^r_DF_(c,H-1)`.  This gives (2.2) literally.

At coefficient shift `q`, multiplication by a constant operator
`Q=sum q_jD^j` means

```text
(Q star A)(q)=sum_j q_j (q+j)!/q! A(q+j),        (2.4)
```

while the leading `z` is the backward coefficient shift.  Hence (2.2) is
an explicit finite source differential in the divided-power Hermite basis.

## 3. Recovery of the first coupling differential

Take `(c,H)=(0,h+1)`.  Then

```text
G_(1,h+1)=C_h,
G_(0,h+1)=A_(h+1),
G_(0,h)=A_h,
R=h+1.                                            (3.1)
```

Equation (2.2) becomes

```text
P C_h-A_(h+1)-zP A_h-(h+1)P'A_h=0,              (3.2)
```

which is exactly Note 1006, including its previously essential `zP` term
at nonzero coefficient shifts.

## 4. Odd corners and even edges

At the odd-tail corner `H=3c+1`, the four powers occurring on the first
incoming edge are

```text
(r_N,r_L,r_D,R)=(2c+1,2c+2,2c+1,2c+2).          (4.1)
```

Thus the corner generator enters with one factor of `P`, while the adjacent
edge relation enters without one.  This is the same unitriangular pattern
that repaired the `L=4,T=44` failure: an even propagation column cannot be
deleted as a vector, but it is removed by the edge differential.

Every noncorner boundary point of the Ferrers diagram belongs to at least
one edge (2.2).  In particular, the alleged even-tail generators lie on
these edges rather than at branch-change corners.  Equation (2.2) is the
promised concrete meaning of “even tails are boundaries.”

This statement is stronger than parity counting: it gives the exact powers
of `P`, the coefficient shifts, the `P'` correction, and the sign.

## 5. Verification

Run

```text
python tools/check-ferrers-weyl-edge-syzygies.py
```

The checker constructs every `G_(c,H)` independently in the original
Hermite row labels and verifies (2.2) over `Q` at 190 representative edges:

```text
3<=L<=5,
0<=c<L-1,
1<=H<=min(3L,11),
q=0,1.                                            (5.1)
```

All residues vanish exactly.  The corner samples reproduce the power
quadruples

```text
(3,4,3,4), (5,6,5,6), (7,8,7,8),...             (5.2)
```

predicted by (4.1).

## 6. Corrected remaining local theorem

The chart source now has explicit vertices and edges.  Note 1015 proves
that the edge map is injective: order a finite edge combination by maximal
`c`; the vertex `(c+1,H)` is a unique pivot with nonzero coefficient
`P^(R-r_N)`, and the first Weyl algebra is a domain.  Hence

```text
ker(d1)=0,             C2=0.                     (6.1)
```

In particular, the `P''` terms obtained when normal-ordering `P^R z^2`
belong to a two-step propagation identity.  They are not a cycle between
the edges (2.2), so introducing a Ferrers square differential here would
add a spurious module.

The genuine remaining local task is instead:

1. perform the unit matching on the same-`H` principal edge matrix;
2. restore the strictly lower-`H` terms in (2.2) by finite triangular
   elimination (equivalently, a finite homological perturbation);
3. identify the resulting cokernel with the baseline strands, odd corners,
   and explicit terminal-boundary states, without confusing rectangular
   truncation states with intrinsic generators.

Only after that cokernel theorem may this two-term chart presentation be
tensored with the frequency-grid and amplitude-rectangle Koszul complexes
of Notes 1009 and 1007.  Their tensor totalization supplies genuine mixed
degree-two terms; the one-chart Ferrers factor itself does not.
