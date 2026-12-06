# Generic radial differential powers are curvilinear complete intersections

## 1. The radial differential-power ideal

Let `A` be the coordinate ring of a smooth affine open in
`G=G_a^m x G_m^m`, let `I=I(W)`, and define

```text
I_T^R={f in A:R^j f in I for 0<=j<T}.           (1.1)
```

Leibniz's rule shows that this is an ideal.  The formal flow pullback is

```text
Flow_R^*(f)=sum_(j>=0) R^j(f) s^j/j!            (1.2)
```

in `O_W[[s]]`.  Hence

```text
I_T^R=ker(A -> O_W[[s]]/(s^T)).                 (1.3)
```

This gives an intrinsic description independent of coordinates.

## 2. Generic curvilinear structure

Let `eta` be the generic point of the smooth support `W`, put

```text
F=Qbar(W),
B=completion of O_(G,eta).                      (2.1)
```

Then `B` is a regular complete local `F`-algebra of dimension `m+1`.
The normal section `nu_R` of note 159 is nonzero at `eta`.

### THEOREM 2.1 -- CURVILINEAR RADIAL THICKENING

For every `T>=1`,

```text
B/(I_T^R B) isomorphic to F[[s]]/(s^T).         (2.2)
```

After a regular change of formal parameters
`u_1,...,u_(m+1)` in `B`,

```text
I_T^R B=(u_2,...,u_(m+1),u_1^T).               (2.3)
```

In particular the generic radial thickening is a length-`T` curvilinear
complete intersection.

### Proof

The flow map (1.2), localized at `eta` and reduced modulo `s^T`, has target
`F[[s]]/(s^T)`.  Since `nu_R(eta)` is nonzero, there is a normal parameter
`u in I B` such that

```text
R(u) mod I !=0.
```

After multiplying `u` by an element of `F^*`, its flow expansion begins

```text
Flow_R^*(u)=s+O(s^2).                            (2.4)
```

Formal inversion of (2.4) shows that the image contains `s`, hence the map
to `F[[s]]/(s^T)` is surjective.  Its kernel is `I_T^R B` by (1.3), proving
(2.2).

The quotient in (2.2) has embedding dimension one.  Lift its parameter `s`
to a regular parameter `u_1` of the regular local ring `B`; complete it to
a regular system `u_1,...,u_(m+1)`.  The formal smooth curve defined by the
flow has ideal generated, after a formal coordinate change, by
`u_2,...,u_(m+1)`.  Truncation at order `T` adds `u_1^T`, giving (2.3).

## 3. Gorenstein duality and the terminal class

### COROLLARY 3.1

The generic quotient `B/I_T^R B` is Artinian Gorenstein.  Its socle is

```text
F u_1^(T-1),                                    (3.1)
```

and multiplication induces the perfect pairing

```text
u_1^j times u_1^(T-1-j) -> u_1^(T-1).           (3.2)
```

The Koszul resolution of (2.3) is a free resolution of length `m+1` and is
self-dual up to the usual determinant twist.

Thus the canonical-module pairing required in notes 71, 157, and 158 is
not conjectural on the generic smooth transverse locus: it is the ordinary
socle pairing of a curvilinear complete intersection.

## 4. Rank consequence

The coherent `O_G`-module

```text
O_G/I_T^R                                      (4.1)
```

has generic length `T` along `W`, by Theorem 2.1.  Consequently its Hilbert
polynomial has leading coefficient `T` times the leading coefficient of
`W`.  After completion at the generic point, its flow-parameter filtration
has `T` one-dimensional graded pieces.  With the degree shifts contributed
by the iterates of `R`, this recovers the leading sum of support Hilbert
terms used in the radial rank estimate:

```text
sum_(j=0)^(T-1) h_W(L+j).                       (4.2)
```

For the explicitly displayed direct sum of jet targets, the components
supported on the tangency and singular loci have one-lower-dimensional
Hilbert rank, as in note 158.  This does not by itself give a uniform
regularity theorem for the family of ideals `I_T^R`; globalization of the
socle remains the separate target below.

## 5. What remains globally

Theorem 2.1 proves the generic local algebra and the perfect terminal
pairing.  It does not by itself prove that a bounded multidegree global
section in the kernel has nonzero value at the rational anchor.  That is a
global generation/base-locus question for the differential-power ideals.

The remaining theorem can now be stated sharply.

### TARGET CURVILINEAR-SOCLE GLOBALIZATION

For the fixed-margin multigraded spaces in note 51, prove that the global
kernel maps onto the generic socle line (3.1), or else that its base locus
contains an algebraic `R`-stable closure of the formal flowout of dimension
at most `m`.

The first alternative supplies the nonzero terminal anchor class and,
after the rational identity normalization, the auxiliary section required
by note 45.  The second is impossible by the radial Ax dimension gap of
note 157.

This is strictly narrower than constructing a general normal-cone
resolution: the local resolution, Gorenstein property, and terminal pairing
are now proved.  Only global low-degree generation of its socle line remains.

## 6. Multiple centers

Because `R phi_k=phi_k R`, the same theorem applies to every dilation image
`[k]W`.  Away from their pairwise intersections and tangency loci, the
multicenter quotient is the direct sum of the corresponding rank-`T`
curvilinear thickenings.  Intersections form the relative CRT correction;
their support is lower dimensional unless two dilation images coincide.
Coincident images must be separated as a stabilizer/endomorphism stratum,
the analogue of the frequency-primary decomposition in the rank-two model.
