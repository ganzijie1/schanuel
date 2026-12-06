# Terminal-to-first-block reflection in the fat-grid model

## 1. The equal-degree complete-intersection power

Let `S=K[x,y]`, and let `F,G` be a homogeneous regular sequence of the same
degree

```text
B=2L+1.                                                       (1.1)
```

Put `I=(F,G)`.  The power `I^L` has generators

```text
F^L,F^(L-1)G,...,FG^(L-1),G^L,                              (1.2)
```

all of degree `LB`.

### THEOREM 1.1 -- TWO-GENERATOR POWER RESOLUTION

There is a graded minimal resolution

```text
0 -> S(-((L+1)B))^L
  -> S(-(LB))^(L+1)
  -> I^L -> 0,                                                (1.3)
```

whose syzygy matrix has `G` on one diagonal and `-F` on the adjacent
diagonal.  Consequently

```text
reg(S/I^L)=(L+1)B-2.                                        (1.4)
```

### Proof

The adjacent identities

```text
G F^(L-j)G^j-F F^(L-j-1)G^(j+1)=0,
0<=j<L,                                                      (1.5)
```

give the displayed band matrix.  Its maximal minors are precisely the
generators (1.2), up to sign.  Since `F,G` is a regular sequence, these
minors have grade two, so Hilbert--Burch proves (1.3).  Splicing with
`0->I^L->S->S/I^L->0` gives (1.4).  QED.

This is the rank-two specialization of the complete-intersection-power
resolution in reference 69.

## 2. Length match and its limitation

If `F,G` cut out a reduced `B by B` Cartesian grid, then

```text
length(S/I^L)=B^2 binom(L+1,2).                              (2.1)
```

Two parity copies therefore have length

```text
2 B^2 binom(L+1,2)=L(L+1)B^2=D_edge.                        (2.2)
```

This is exactly the missing-edge source dimension.  The checkerboard
theorem of note 202 explains the local match: each parity fibre is a full
total-degree jet triangle of order `<L`.

Nevertheless the actual Appell module is not the direct sum of these two
graded quotients.  Their Hilbert functions differ beginning at the first
frequency-relation block.  The power model supplies a resolution and a
duality shift to compare against, not an isomorphism that may be cited
without constructing a filtered deformation.

## 3. The terminal cutoff lies in block `L`

The crossing formula of note 205 can be written

```text
H_L=LB+r_L,       0<r_L<B,                                  (3.1)
```

where, for `L=4k+s`,

```text
s=0: r_L=3k+1,
s=1: r_L=3k+2,
s=2: r_L=3k+3,
s=3: r_L=3k+3.                                               (3.2)
```

Thus the last layer `q_*=H_L-1` always lies in frequency relation block
`L`.  Define the complementary first-block order

```text
q_0=(L+1)B-2-q_*=B-r_L-1.                                  (3.3)
```

Explicitly,

```text
s=0: q_0=5k-1,
s=1: q_0=5k,
s=2: q_0=5k+1,
s=3: q_0=5k+3.                                               (3.4)
```

In every admissible case

```text
0<=q_0<B.                                                    (3.5)
```

Hence the regularity reflection of the comparison model sends the actual
terminal layer to the first frequency block, where Theorem 2.1 of note 85
already proves tensor-grid unisolvence in every degree.

## 4. Opposite-parity reflection

The two comparison copies correspond to the two amplitude checkerboards.
For the asymmetric rectangle, note 204 proves that the amplitude socle has
odd degree and exchanges these parity sectors.  Therefore the relevant
dual of the order-`q_*` endpoint block is the opposite-parity order-`q_0`
first-block evaluation, not the same-parity copy.

This exactly matches the socle-separation formulation of corner
observability in Theorem 2.3 of note 207.

## 5. Precise comparison target

### TARGET SHIFT-PRESERVING FAT-GRID COMPARISON

Construct a filtered chain map from the actual asymmetric Appell complex to
the two parity copies of (1.3) such that:

1. on every collision fibre its associated graded is the checkerboard
   isomorphism of note 202;
2. it intertwines the asymmetric Koszul transition of note 204;
3. its duality map exchanges parity and has total radial shift
   `(L+1)B-2` (proved for every allowed gauge in note 209);
4. its mapping cone has no cohomology in the paired orders `(q_*,q_0)` for
   `L>=3`.

Under these four clauses, the consecutive endpoint minor of note 207 is
dual to a first-block grid minor.  The latter is nonzero by note 85, so the
terminal minor is nonzero.  The same comparison also gives
`kappa_L=c_L` and corner observability.  Thus this one chain-level target
simultaneously closes all three remaining items in the current plan.

## 6. Status boundary

The resolution (1.3), regularity (1.4), arithmetic reflection (3.3), and
first-block unisolvence are proved.  Note 209 also proves that all actual
Appell/Weyl--Veronese gauges preserve the shift and opposite-parity pairing.
What remains unproved is acyclicity of the filtered comparison mapping cone
in the reflected pair of orders.  Equality of lengths (2.2) alone is
insufficient, and the `L=2` fold-back in note 206 demonstrates that the
mapping cone can carry a small finite-source correction.
