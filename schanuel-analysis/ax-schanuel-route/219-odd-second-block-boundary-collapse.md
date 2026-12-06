# Odd proper rectangles: principal boundary symbol and the z-torsion gap

## 1. Raising symbols of the label operators

Use the lower-chart formulae of note 218 and filter normal-ordered Weyl
operators by their maximal increase of `z`-degree.  Put

```text
X=us^2,       Y=av.                                           (1.1)
```

### LEMMA 1.1 -- RAISING-SYMBOL LINEARIZATION

The degree-one raising symbols of the commuting amplitude-label operators
are

```text
sigma_+(Ehat)=z(Y-X),
sigma_+(Dhat)=-z(X+Y).                                      (1.2)
```

The change `(X,Y)->(Y-X,-X-Y)` has determinant `-2`.  Commutators produced
by normal ordering have strictly smaller raising degree.

### Proof

In (1.6) of note 218, retain only terms containing multiplication by `z`
and no compensating `partial_z`.  This gives (1.2).  A Weyl commutator
replaces one product `partial_z z` by one, lowering the raising degree.
The determinant assertion is immediate. QED.

Consequently, for a homogeneous label polynomial `P` of degree `m`,

```text
sigma_+(P(Ehat,Dhat))
 =z^m P(Y-X,-X-Y).                                           (1.3)
```

## 2. Associated-graded checkerboard complex

Let `L=2k+1`.  Include both maps of the homogeneous checkerboard
resolution:

```text
0 -> S(-L-1)^k --H--> S(-L+1)^(k+1)
  --(G_0,...,G_k)--> I ->0.                                 (2.1)
```

### THEOREM 2.1 -- PRINCIPAL BOUNDARY COMPLEX AWAY FROM z-TORSION

After inverting `z`, or in a Rees generic fibre where the forced powers of
`z` can be cancelled, the raising associated graded of (2.1) is the
`GL_2` pullback of (2.1).  Its point-fibre homology is the local `(1,2,1)`
complete-intersection Koszul fibre.

### Proof

Formula (1.3) applies to the degree-`L-1` generators and degree-two entries
of `H`; the shifts in (2.1) make the powers of `z` agree in every square.
Where `z` is cancellable, every differential is obtained from
the original homogeneous differential by the same `GL_2` substitution.
Exactness away from the point fibres is therefore preserved.  At a reduced
point, Theorem 2.1 of note 218 identifies the remaining fibre with the
two-parameter Koszul fibre.  Note 64 contains exactly that vertex module,
so it is part of the comparison target rather than additional mapping-cone
homology. QED.

The last possible boundary map is the first prolongation

```text
K[X,Y]_1 tensor W_epsilon -> K[X,Y]_L.                       (2.2)
```

By Theorem 3.1 of note 216 it is an isomorphism.  On the nontrivial parity
its determinant is

```text
(-1)^(k+1)[binom(2k,k)/4^k]^2.                              (2.3)
```

Thus the cancellable principal boundary complex has no first-prolongation
endpoint class beyond the modelled Koszul fibre.  This does not control
classes killed by powers of `z` after imposing a finite radial cutoff.

## 3. The finite frequency grid is faithful in this range

Write

```text
q_L^-=B+delta_L,
delta_L=floor((L-2)/4)+1_(L=5).                              (3.1)
```

All residual frequency coefficients occurring in (2.1)--(2.2) have degree
at most

```text
L+1+delta_L < 2L+1=B,       L>=3.                           (3.2)
```

### LEMMA 3.1 -- NO GRID FOLDBACK

Evaluation on either residual `B`-point frequency packet is injective on
the coefficients of the principal boundary complex.

### Proof

The degree bound follows from the last resolution shift `L+1` and the
residual second-block depth `delta_L`.  Inequality (3.2) is direct; the
exceptional `L=5` value is still `8<11`.  A univariate polynomial of degree
less than `B` that vanishes at all `B` distinct grid nodes is zero.  Apply
this separately on the lower and upper packets. QED.

In particular, the nonzero determinant (2.3) cannot be killed by a finite
frequency-grid relation.

## 4. Exact remaining z-torsion target

### TARGET 4.1 -- ODD BOUNDARY z-TORSION SATURATION

For every odd `L>=3`, prove that the comparison complex modulo the finite
radial cutoff has no `z`-power torsion beyond the local Koszul fibres already
present in the model.

### REDUCTION 4.2

Target 4.1, Theorem 2.1, and Lemma 3.1 imply the odd
`PROPER-RECTANGLE SECOND-BLOCK COMPARISON`.  There is no lower/upper grid
overlap before `2B`, and (2.3) removes the first endpoint prolongation.

Without Target 4.1 the common powers of `z` cannot be stripped: `z` is a
zero divisor modulo `z^T`, and further boundary Tor may survive even though
the cancellable principal symbol is exact.  Odd-degree edge observability
is therefore not asserted here.

### Later resolution

Note 225 proves the missing local Koszul-fibre isomorphism by its normal-map
determinant, and note 224 then proves that shifted radial truncation creates
no new homology.  This closes Target 4.1 without cancelling `z`.
