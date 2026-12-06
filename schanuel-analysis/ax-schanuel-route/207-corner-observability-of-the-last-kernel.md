# Corner observability of the last asymmetric kernel

## 1. The frequency corner

Return to the original missing-edge source

```text
1<=i<=L,       0<=j<=L,       0<=c,d<=2L.                    (1.1)
```

The amplitude corner adjacent to the deleted edge is

```text
C={(i,j,c,d):i=1,j=0, 0<=c,d<=2L}.                          (1.2)
```

It contains exactly `B^2=(2L+1)^2` pure frequency coordinates.  After
factoring the common `U` of note 203, this is the constant amplitude corner
`i'=j=0` of the asymmetric rectangle.

Let

```text
K_L=ker J_(H_L-1)                                             (1.3)
```

be the actual residual kernel immediately before the candidate crossing.

## 2. Exact linear-algebra equivalence

Let `rho_C:K_L->Q^C` be coordinate restriction to the corner and let
`V_notC` be the span of all source columns outside `C`.

### THEOREM 2.1 -- CORNER OBSERVABILITY EQUIVALENCE

The following are equivalent:

1. `rho_C` is injective;
2. `J_(H_L-1)` restricted to `V_notC` has full column rank;
3. no nonzero last-nonsaturated relation is supported away from the
   constant amplitude corner.

### Proof

The kernel of `rho_C` consists exactly of source vectors whose corner
coordinates vanish.  Intersecting with (1.3) therefore gives the kernel of
the coefficient map restricted to `V_notC`.  This proves all three
equivalences.  QED.

Thus corner observability is itself a rectangular-Ferrers saturation
statement, but for a source with one whole `B by B` frequency block removed
and at the earlier cutoff `H_L-1`.

After removing the common factor `U` of note 203, this complement has a
more rigid description.  Put

```text
A=Q[U,V]/(U^L,V^(L+1)).                                     (2.1)
```

The constant amplitude corner is the residue class of `1`, and all other
amplitude monomials form the augmentation ideal

```text
m_A=(U,V)A.                                                  (2.2)
```

Hence the source decomposition is governed by the exact sequence

```text
0 -> m_A -> A -> Q -> 0.                                    (2.3)
```

Tensoring (2.3) with the `B by B` frequency packet identifies Theorem 2.1
with injectivity of the filtered coefficient map on the first term.  Since
`A` and `Q` have standard complete-intersection Koszul resolutions, `m_A`
has the explicit mapping-cone resolution between them.  This is the
preferred route to all-degree corner observability: compare that mapping
cone with the Weyl--Veronese coefficient complex and bound its last shift
at `H_L-2`.

### THEOREM 2.2 -- AUGMENTATION-IDEAL RESOLUTION

For `L>=2`, over `S=Q[U,V]` the augmentation ideal has the graded free
resolution

```text
0 -> S(-(2L+1))
  -> S(-2) direct_sum S(-L) direct_sum S(-(L+1))
  -> S(-1)^2 -> m_A -> 0.                                  (2.4)
```

The middle map, with columns indexed in the displayed order, is

```text
M=[[-V, U^(L-1),   0 ],
   [ U,    0,     V^L]].                                    (2.5)
```

The first map is the column

```text
(U^(L-1)V^L, V^(L+1), -U^L)^t.                             (2.6)
```

### Proof

The two generators of `m_A` are the classes of `U,V`.  Their relations are
the three columns of (2.5): commutativity, `U^L=0`, and `V^(L+1)=0`.
Multiplying (2.5) by (2.6) gives zero.  The three maximal minors of (2.5)
are, up to sign,

```text
U^L,       V^(L+1),       U^(L-1)V^L.                       (2.7)
```

They generate an ideal of grade two.  Hilbert--Burch exactness therefore
proves exactness of the displayed free complex.  Its Hilbert numerator is

```text
2t-t^2-t^L-t^(L+1)+t^(2L+1)
 =(1-t^L)(1-t^(L+1))-(1-t)^2,                              (2.8)
```

which is exactly the Hilbert numerator of `A` minus its constant class.
The induced surjection from the cokernel to `m_A` is therefore an
isomorphism.  All shifts follow from the displayed homogeneous entries.
QED.

For `L=1`, `U=0` in `A` and `m_A=(V)` is the elementary one-variable
exception.  Theorem 2.2 shows that deleting the corner introduces no
uncontrolled amplitude syzygy: its largest pure-amplitude shift remains
`2L+1`, the same scale as the rectangular complete intersection.

### THEOREM 2.3 -- SOCLE-SEPARATION FORM

Let

```text
E=Q[X,Y]/(X^B,Y^B)                                          (2.9)
```

be the frequency packet with its Macaulay pairing, and give `A tensor E`
the product Gorenstein pairing.  Put

```text
Soc_A=Q U^(L-1)V^L.                                        (2.10)
```

Then corner restriction on `K_L` is, up to the frequency-index reflection
`(c,d)->(2L-c,2L-d)`, the pairing map

```text
K_L -> (Soc_A tensor E)^*.                                 (2.11)
```

In particular, corner observability is equivalent to nondegeneracy of the
pairing between `K_L` and the top-amplitude socle frequency band.

### Proof

In the rectangular Gorenstein pairing, the complement of the constant
amplitude monomial `1` is `U^(L-1)V^L`; the complement of `X^cY^d` is
`X^(2L-c)Y^(2L-d)`.  Therefore each constant-corner coordinate is exactly
pairing with the reflected socle-frequency monomial.  Taking all corner
coordinates gives (2.11), and injectivity is precisely nondegeneracy on
`K_L`.  QED.

Because the amplitude socle degree is odd, note 204 shows that (2.11)
exchanges the two checkerboard parity sectors.  The parity switch is thus
forced by corner observability itself, rather than being an optional choice
of spectral basis.

## 3. Exact finite certificates

The option

```text
tools/analyze-asymmetric-last-layer.py --edge-pivots          (3.1)
```

constructs the actual kernel over `F_1000003`, restricts it to `i=1`, and
computes its lexicographically first coordinate pivots.  For every
`2<=L<=5` it gives

```text
rank rho_C = dim K_L = kappa_L.                              (3.2)
```

Moreover every selected pivot has `j=0`; no other point of the amplitude
edge is needed.  The dimensions are

```text
L                         1    2    3    4    5
kappa_L                   2    4   34   42   34.              (3.3)
```

At `L=1`, the full edge still has rank `2`, but the constant corner has
rank only `1`.  This is the elementary exception in which `U=0` in
`A=Q[U,V]/(U,V^2)`.  Degree one is already certified directly and is
excluded from the all-degree corner target below.

For `L=3,4,5`, the lexicographic pivot frequency sets are initial Ferrers
segments of the `B by B` grid:

```text
L=3: c=0,1,2,3 with all d, then (c,d)=(4,0),...,(4,5);
L=4: c=0,1,2,3 with all d, then (c,d)=(4,0),...,(4,5);
L=5: c=0,1,2 with all d, then (c,d)=(3,0).                    (3.4)
```

The exceptional `L=2` fold-back has pivots

```text
(c,d)=(0,0),(0,1),(0,3),(0,4).                              (3.5)
```

These are exact characteristic-zero nonvanishing certificates, because a
nonzero minor modulo the prime is a nonzero integer minor.

## 4. Spectral normalization

Assume corner observability.  Choose a `kappa_L`-coordinate pivot set
`P_L subset C` and normalize the kernel basis so that its restriction to
`P_L` is the identity.  The last coefficient layer then becomes a matrix

```text
Theta_L=(order-(H_L-1) rows) x P_L.                           (4.1)
```

Lemma 2.1 of note 206 says that missing-edge saturation is equivalent to
`rank Theta_L=kappa_L`.

Since `P_L` lies at constant amplitude, its source labels are only the two
frequency indices `(c,d)`.  Applying the binomial spectral transform makes
them a subset of the Cartesian grid `{0,...,2L}^2`.  Therefore `Theta_L`
is a finite two-variable Hahn endpoint matrix with all amplitude dependence
confined to the normalized kernel transport.

### TARGET CORNER OBSERVABILITY

Prove that `rho_C` is injective for every `L>=2`; retain the full two-point
amplitude edge for the already solved case `L=1`.

### TARGET CORNER-NORMALIZED ENDPOINT RANK

After the above normalization, prove `rank Theta_L=kappa_L` using the
Hahn/Jacobi spectral recurrence and opposite-parity Gorenstein pairing.

Together these two quadratic-size targets are equivalent to asymmetric
maximal rank at `H_L`.  The first may be approached by saturating the
amplitude Ferrers shape with one corner removed; the second is the genuine
endpoint cyclicity problem.

## 5. Why this is a real reduction

The original missing-edge matrix has `O(L^4)` columns.  Corner observability
embeds its last kernel into a fixed `B^2=O(L^2)` frequency block, and the
measured kernel itself has `O(L^2)` dimension.  No local collision packing
or unproved block-triangular determinant is used: Theorem 2.1 is exact
linear algebra, and the modular calculations test the actual global kernel.

## 6. Consecutive terminal-row phenomenon

After corner normalization, the same checker computes the first independent
rows of the last-layer matrix.  Put

```text
q_*=H_L-1,
c_*=floor((3 floor(q_*/B)+1)/2),
n_0=-L-q_*+c_*+1.                                           (6.1)
```

For `L=3,4,5`, the first `kappa_L` consecutive angular rows are independent:

```text
L=3: q_*=23, n=-20,...,13;
L=4: q_*=39, n=-36,...,5;
L=5: q_*=59, n=-55,...,-22.                                 (6.2)
```

In every line the first exponent is exactly `n_0`.  Thus these are the
leftmost `kappa_L` rows of the one-sided central interval.  At `L=2`, the
finite fold-back replaces the consecutive set by

```text
q_*=12,       n=-10,-8,-7,-5.                               (6.3)
```

### TARGET CONSECUTIVE ENDPOINT MINOR

For every `L>=3`, prove that the corner-normalized last-layer matrix on

```text
n=n_0,n_0+1,...,n_0+kappa_L-1                              (6.4)
```

has nonzero determinant.  This is the precise Hahn/Jacobi endpoint minor
suggested by the computations.  It is substantially narrower than total
positivity of every Hahn jet minor; only one initial consecutive minor at
the crossing is required.

Assuming the last-precrossing natural-cohomology target of note 206,
`kappa_L` in (6.4) is the explicit residue-class polynomial `c_L` from
note 206.  The left endpoint itself also has a closed form.  If `L=4k+s`,

```text
s=0: n_0=-32k^2- 5k+1,
s=1: n_0=-32k^2-21k-2,
s=2: n_0=-32k^2-37k-10,
s=3: n_0=-32k^2-53k-20.                                    (6.5)
```

These follow by substituting the quotient-remainder formulas (3.3) of note
205 into (6.1).  Thus both the size and position of the required spectral
minor are explicit for every residue class of `L`.
