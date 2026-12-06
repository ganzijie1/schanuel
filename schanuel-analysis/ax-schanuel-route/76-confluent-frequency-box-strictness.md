# Confluent perfectness of the finite frequency boxes

## 1. One formal exponential coordinate

Fix integers `B>=1`, `R>=0` and consider

```text
F_(r,U)(A)=A^r(exp(A)-1)^U,
0<=r<=R,       0<=U<B.                            (1.1)
```

### THEOREM 1.1 -- FINITE-BOX CONFLUENT PERFECTNESS

The first `B(R+1)` Taylor coefficient rows of the functions (1.1) have full
rank `B(R+1)` over every characteristic-zero field.

### Proof

The binomial transform

```text
(exp(A)-1)^U
 =sum_(v=0)^U (-1)^(U-v)binom(U,v)exp(vA)          (1.2)
```

is unitriangular.  It is therefore enough to use the functions

```text
A^r exp(vA),       0<=r<=R, 0<=v<B.               (1.3)
```

Their derivative matrix at zero is the confluent Vandermonde matrix for the
distinct nodes `0,1,...,B-1`, each of multiplicity `R+1`.  Its determinant
is a nonzero product of factorials and

```text
product_(0<=u<v<B)(v-u)^((R+1)^2).                (1.4)
```

Hence the Taylor matrix is invertible.

### COROLLARY 1.2

The substitution

```text
K[A,Z]/(Z^B) -> K[[A]],       Z -> exp(A)-1        (1.5)
```

is injective on every amplitude box `deg_A<=R`.  Thus truncating the powers
`0<=U<B` introduces no internal characteristic-zero relation.

## 2. The mixed lower-chart frequencies

On the lower chart the two centered exponential factors expand into the
frequency packet

```text
exp((u s^2+av)z),       0<=u,v<B.                 (2.1)
```

### THEOREM 2.1 -- MIXED FREQUENCY SEPARATION

Over `K(s)`, all frequencies

```text
mu_(u,v)=u s^2+av                                      (2.2)
```

are distinct.  Consequently the functions

```text
z^r exp(mu_(u,v)z),
0<=r<=R, 0<=u,v<B                                  (2.3)
```

form a perfect confluent exponential system.

### Proof

If two values in (2.2) agree, then

```text
(u-u')s^2+a(v-v')=0
```

as a polynomial in the transcendental chart parameter `s`.  Since `a` is
nonzero, both coefficient differences vanish.  The standard confluent
Vandermonde determinant then proves perfectness of (2.3).

This theorem is used only for strictness and absence of hidden relations.
Using the full annihilator of degree `B^2` would destroy the desired
quadratic block slope; the efficient resolution retains the `s^(2U)`
filtration and the degree-`B` annihilator in `v`.

## 3. Compatibility with the boundary filtration

The exact expansion

```text
(exp(s^2z)-1)^U
 =s^(2U)z^U times a unit in K[[s^2z]]             (3.1)
```

has diagonal coefficient one.  Hence the `U`-box filtration by the least
`s`-order is strict: its associated graded is the monomial box

```text
s^(2U)z^U,       0<=U<B.                          (3.2)
```

### REDUCTION 3.1 -- INTERNAL FINITE-BOX STRICTNESS

On every fixed finite amplitude range, applying (3.1) to the `U` box alone
preserves its characteristic-zero associated-graded rank.  Thus no relation
can be supported solely inside the frequency box.

### Proof

The substitution matrix from (3.2) to (3.1) is triangular with diagonal
one in increasing `s`-order.  Thus a nonzero relation supported only in the
box would survive in the associated graded, contradicting Theorems 1.1--2.1.

This argument does **not** prove that tensoring the cone complex with the
box preserves exactness.  The symbol `s^2z` is already a cone coordinate,
so the box is not an independent flat tensor factor.  Mixed Tor classes can
involve both the cone differential and the `U` cutoff without being
supported solely in either factor.

### BARRIER 3.2 -- SHARED-COORDINATE TOR

Internal perfectness of the `U` box does not exclude mixed homology in the
derived tensor product with the Weyl--Veronese complex.  Proving that its
only mixed classes are the known odd Veronese and vertex Koszul classes is
exactly `FILTERED-PRODUCT-STRICTNESS` from note 82, equivalently the
`CENTRAL-INTERVAL-STRICTNESS` target of note 84.

## 4. Arithmetic determinant

The determinant (1.4) is an explicit integer.  Its logarithm is bounded by

```text
O(R^2 B^2 log B)                                   (4.1)
```

for a full mixed-frequency determinant and by `O_R(B^2 log B)` for fixed
amplitude order.  The triangular form (3.1) itself has unit diagonal.

For the final arithmetic proof one should not insert the full determinant
into every block.  Instead, use it as a saturation certificate and retain
the divided-power CRT lattice of note 69 for the actual height estimate.

## 5. Consequence

The finite box is internally perfect over characteristic zero.  Combining
notes 72--76 establishes:

```text
local normal ordering,
frequency-box internal strictness,
punctured-cone gluing,
vertex Koszul correction.
```

The remaining unpointed steps are to control the shared-coordinate derived
tensor product and then the finite source saturation.  They are formulated
as `CENTRAL-INTERVAL-STRICTNESS` and `KERNEL-BUNDLE-BALANCEDNESS` in notes
84 and 83.  The remaining pointed step is the base-point-free lowest-weight
projection of note 80.
