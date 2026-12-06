# A simple Mahler root cannot supply the final cross-length two

## Status

`STRUCTURAL NO-GO / REDESIGNED TARGET`.  Note 531 reduces the final
Ax--Schanuel contradiction for a minimal circuit to one strict horizontal
cross-Fitting quotient of length at least two.  The Mahler certificate of
Note 524 was designed to prove that the normalized determinant has a
**simple** root.  These two facts are incompatible as a proof mechanism:
after vertical saturation, a simple root supplies a horizontal cover of
rank one.  The additional `p` in `A/(pD)` is vertical and disappears on the
generic or complex fibre.

Thus completing the genuine `B_0,C_1` computation with a unit slope would
certify a coherent Katz branch, but it would not finish the Ax bridge.  A
final proof needs either a genuine characteristic-zero multiple root or at
least two independent horizontal branches proved to map strictly to the
same circuit germ.

## 1. Horizontal rank of a determinant branch

Let `O` be a complete DVR with fraction field `L`, uniformizer `pi`, and let

\[
 A=O[[s]],\qquad M=A/(\pi^aD(s)).                           \tag{1.1}
\]

The horizontal saturation of the zeroth Fitting ideal is

\[
 (\pi^aD:\pi^\infty)=(D),
 \qquad M_{hor}=A/(D).                                     \tag{1.2}
\]

Suppose `alpha in O` is a root and in the completed local ring at `alpha`

\[
 D(s)=u(s)(s-\alpha)^m,qquad u(\alpha)\in O^\times.       \tag{1.3}
\]

Then `M_hor` is finite free of rank `m` over `O` in that local branch.  In
particular its generic and complex fibres both have length `m`.

### Proposition 1.1

A single determinant branch can supply the finite-flat cross-length lower
bound of Notes 530--531 only if its horizontal multiplicity satisfies
`m>=2`.

### Proof

By (1.2), all powers of `pi` are removed before horizontal comparison.  By
(1.3), multiplication by the unit `u` does not change the quotient, and

\[
 O[[s-\alpha]]/((s-\alpha)^m)
\]

has basis `1,s-alpha,...,(s-alpha)^(m-1)` over `O`.  Hence its horizontal
rank is exactly `m`.  Rank one cannot yield a strictly conserved fibre
length at least two. \(\square\)

This is a rank statement, not merely a determinant valuation statement.
The primitive Yoneda filtration is needed to identify (1.2), but it cannot
increase its rank after `pi` is inverted.

## 2. The Note 524 unit-slope condition forces rank one

For the desired Katz packet, Note 524 writes

\[
 \det B(s)=59D(s),
 \qquad
 D(s)\bmod59=d_0+\eta s.                                  \tag{2.1}
\]

Its certificate requires `eta` to be a unit.  Hensel's lemma then gives a
unique root `alpha` in the residue disc and

\[
 D'(\alpha)\in\mathbf Z_{59}^\times.                       \tag{2.2}
\]

Consequently `m=1` in (1.3).  The horizontal quotient is

\[
 \mathbf Z_{59}[[s-\alpha]]/(D)
 \simeq\mathbf Z_{59},                                    \tag{2.3}
\]

while the unsaturated primitive module is locally of the form

\[
 \mathbf Z_{59}[[s-\alpha]]/(59(s-\alpha)).               \tag{2.4}
\]

The special diagonal specialization `s-alpha=59` can exhibit a `59^2`
elementary divisor.  Equation (2.3) shows that only one horizontal layer
caused it; the second digit is the transverse vertical factor.  Note 530's
model `A/(p\mu)` is exactly (2.4).

Therefore the two desired conclusions

```text
eta is a unit (simple Mahler root)
horizontal cross-length is at least two
```

cannot be obtained from the same local determinant branch.

## 3. Why confluent jets do not repair a simple root

Hasse derivatives correctly test an actual factor `(s-alpha)^m`.  They do
not turn `m=1` into `m=2`.  Appending confluent evaluation rows to a cyclic
module with unit first derivative either:

1. performs an invertible change of presentation; or
2. creates additional vertical/factorial torsion which is removed by
   horizontal saturation.

This is the final-Ax interpretation of Note 525.  Multilevel theta lifting
is useful only if it proves one of the genuinely horizontal alternatives:

\[
 D(\alpha)=D'(\alpha)=0                                   \tag{3.1}
\]

in characteristic zero, or two independent primitive factors vanish at
the same horizontal point.

A repeated root modulo 59 is insufficient.  It may split over
`Q_59`, or its apparent multiplicity may be carried by a vertical factor.
One needs an all-order Weierstrass factor or an exact symmetry forcing
(3.1).

## 4. Two branches help only with a common strict target

Suppose two primitive theta complexes have horizontally saturated local
factors `D_1,D_2`.  Their direct sum has

\[
 \operatorname {Fitt}_0(M_1\oplus M_2)=(D_1D_2).          \tag{4.1}
\]

If both have a simple zero at the same `alpha`, (4.1) has multiplicity two
and gives a rank-two horizontal cover.  If their roots lie in different
residue discs, the completion at either root still has rank one.  Merely
counting both global roots does not create length two in one circuit germ.

Even a common root is not enough without strictness.  The comparison must
identify both primitive quotient lines with the same actual circuit
truncation and preserve their independence after vertical saturation.  A
trace, norm, or scalar product can merge their determinants while forgetting
whether the two Yoneda directions remain independent.

The two current weight branches `K_0=4,32` have no proved common Katz root.
The old residues and digits were computed in the nonanalytic raw lattice and
cannot be used for (4.1).

## 5. Revised computational certificate

The genuine `B_0,C_1` calculation of Note 526 remains necessary, but its
interpretation changes.

1. If the certified slope is a unit, record a genuine simple Katz branch;
   it verifies normalization and the primitive source, but contributes only
   horizontal rank one.
2. If the slope vanishes modulo 59, compute `C_2` and higher Mahler
   coefficients, and test whether an all-order distinguished factor of
   degree at least two exists.  Finite congruence multiplicity alone is not
   a certificate.
3. Compute both `K_0` branches in one normalized Katz lattice and test for a
   symmetry or resultant forcing a common root.  Accidental proximity is
   insufficient.
4. Retain `Fitt_1` and the filtered Yoneda lines until their strict map to
   the circuit quotient is established; only then use the product (4.1).

The revised local target is therefore not merely a unit Mahler slope.  It is

\[
 \boxed{\text{horizontal Weierstrass degree at least two on one strictly
 compared circuit germ}.}                                 \tag{5.1}
\]

## 6. Consequence for the Schanuel route

The result prevents a false closure of the program.  A genuine simple
Hensel root, a primitive `59^2` diagonal block, and a valid Katz
normalization can all hold simultaneously without contradicting the simple
minimal circuit: after horizontal saturation they account for one layer,
which is exactly the maximum permitted by Note 531.

To cross the Ax boundary, the arithmetic construction must now demonstrate
one extra **horizontal** layer.  This focuses future theta searches on
multiple roots, symmetry-locked independent branches, or a rank-two
finite-flat spectral cover, and rules out further refinement of a lone
simple-root certificate as a complete proof strategy.
