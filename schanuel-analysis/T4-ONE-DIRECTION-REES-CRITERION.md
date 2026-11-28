# T4: one-direction orbit--jet Rees criterion

## 1. Minimal actual setting

Let `p_Q subset Q[X_1,...,X_ell]` be prime and use the saturated filtered
coordinate lattices

```text
R_n^sat=V_n intersect R_Z^tf
```

from `T4-HIGHER-DIMENSION-CERTIFICATE-QUOTIENT.md`.  Fix one orbit direction
`L`, its allowed ordinary or Euler jets `q_0,...,q_K`, and a downward-closed
multiplier window.  The Macaulay map is

```text
Phi: direct_sum_(k=0)^K R_E^sat -> R_T^sat,
(b_k) |-> sum b_k q_k.                                (1)
```

The certificate target is the primitive constant line `C=Z*1`.  The relation
variety may have any dimension `d`; the certificate quotient is still rank
one when `rank(A)=rank(B)+1`.

The question is when the two maps `A=Phi` and `B=pi_C Phi` satisfy the three
Rees conditions of `T4-REES-FILTERED-ADJACENT-LEMMA.md`.

## 2. Strictness as a standard-basis statement

Let `F` be the chosen additive/orbit filtration and let

```text
J=(q_0,...,q_K) subset R.
```

The image filtration of (1) is strict precisely when every filtered element
of `J` has a representation with no increase of filtration.  Equivalently,

```text
in_F(J)=(in_F(q_0),...,in_F(q_K))                     (2)
```

with the same assertion for the truncated multiplier module.  Thus the
orbit jets must be a filtered standard basis, not merely generators of the
same ideal over the fraction field.

In Rees language, homogenize the `q_k` to `q_k^h`.  A concrete sufficient
condition for (2) is:

```text
the q_k^h have a monic module Groebner basis over O[z]
and its standard monomials are O[z]-free.             (3)
```

Then `coker Rees(Phi)` is `z`-torsion-free, so `Phi` is strict.  For
`B=pi_C Phi`, the same conclusion holds if deleting the constant standard
monomial leaves a monic reduction system and every reduction into `C` is
confined to the declared certificate boundary.  This is the exact place
where rank-one adjacency enters; strictness of `A` alone does not imply
strictness of `B`.

Condition (3) is checkable by Buchberger reductions of the symbolic orbit
relations.  It does not require maximal-minor enumeration.

## 3. Filtered Noether chart

To make (3) dimension-independent, impose the following structural
hypothesis after inverting one fixed integer `D_p`.

**(N1) Monic filtered Noether position.**  There are transverse parameters
`Y_1,...,Y_d` and a finite set of standard monomials `e_1,...,e_mu` such
that

```text
gr_F R[D_p^(-1)]
 = direct_sum_(a=1)^mu O[D_p^(-1)][Y_1,...,Y_d] e_a,  (4)
```

and the multiplication/reduction tables have coefficients integral over
`O[D_p^(-1)]`.  Equivalently, the defining Rees algebra has a monic basis
over the Noether-normalization polynomial ring.

**(N2) Noncharacteristic orbit symbol.**  On (4), the leading orbit operator
acts over the transverse polynomial ring: it fixes the `Y`-monomials and
acts by one fixed finite matrix on the `e_a`/orbit-degree factor.  Its needed
leading minors are units after inverting `D_p`.

**(N3) One-direction standard basis.**  The initial orbit jets form a monic
standard basis in that finite orbit factor, and their syzygy reductions use
the same pivot order before and after projecting away the constant line.

**(N4) Endpoint-compatible truncation.**  The multiplier and jet windows are
order ideals.  Multiplication and reduction can leave them only through the
top multiplier, top jet, or constant-certificate bands.

These assumptions are stronger than primeness but weaker than requiring a
global curve reduction.  They are intrinsic to the filtered coordinate ring
and the selected orbit direction.

## 4. Common unit bulk

Under (N1)--(N4), order the associated-graded bases first by transverse
monomial `Y^alpha` and then by `e_a` and orbit degree.  The interior part of
the Macaulay map becomes

```text
direct_sum_(alpha) H_orbit,                            (5)
```

where every `H_orbit` is the same one-direction Toeplitz/Krylov block.  By
(N2)--(N3), its interior pivots are units and use the same source columns for
`A` and `B`.  Hence (5) supplies the common blocks `U_i` of the Rees-strict
adjacent lemma.  Tensoring with more transverse monomials increases their
rank but not their determinant-line cost: all copies are the same
contractible unit complex.

The only noncommon pieces are:

```text
constant certificate,
top multiplier boundary,
last jet/orbit boundary,
nonunit transition blocks supported on D_p.           (6)
```

Condition (3) proves `z`-saturation, while (N4) shows that no interior hole
creates another endpoint.  Thus the adjacent primitive-Pluecker ratio is
represented by the boundary complex (6), independently of the Hilbert bulk
`Theta(T^d)`.

This proves the following conditional statement.

> **One-direction Rees criterion.**  If a prime relation ideal and orbit
> direction satisfy (N1)--(N4), then the rank-one orbit--jet Macaulay pair
> satisfies the common-bulk and Rees-strict hypotheses of the filtered
> adjacent cancellation lemma after inverting `D_p`.  Its finite and
> archimedean determinant-line anomaly is supported on (6), with `D_p`
> charged once.

The proof is the monic standard-basis decomposition (4)--(5), followed by
the common Schur elimination of the previous lemma.

## 5. What primeness does not provide

Primeness of `p_Q` implies that `R_Q` is a domain, but it does not imply any
of (N1)--(N3) for a chosen filtration.

For example, the prime ideal

```text
p=(X-Y^2)
```

defines a domain.  With the ordinary total-degree degeneration whose leading
term is `Y^2`, however,

```text
gr R=Q[X,Y]/(Y^2),                                    (7)
```

which has a nilpotent orbit symbol.  Multiplication by `Y` is then not a
regular bulk pivot.  Thus a prime generic fibre can have a nonreduced
associated graded ring.

Additional failures are possible:

1. a leading coefficient of the Groebner basis can become nonunit at a
   finite prime; these primes must enter `D_p`;
2. the orbit symbol can lie in an associated prime of `gr R`, violating
   (N2);
3. orbit-jet `S`-polynomials can create new initial generators, violating
   (2)--(3);
4. the orbit operator can mix transverse parameters in leading degree, so
   (5) is not a tensor family of identical blocks;
5. a non-order-ideal truncation can turn an interior reduction into an
   uncontrolled boundary.

Accordingly, the extra properties required of `p` are a flat monic Rees
degeneration and noncharacteristic Noether position relative to the chosen
orbit direction.  Cohen--Macaulayness or normality of `R_Q` alone is not
enough; the property is filtration- and direction-dependent.

## 6. A weaker verifiable variant

Full freeness (4) can be replaced by a finite affine cover of the associated
graded module if all charts use one structural denominator and their
transition maps are unimodular on the common bulk.  More generally it is
enough to exhibit directly:

```text
an integral filtered contraction
h H_orbit+H_orbit h=1-pi_boundary                    (8)
```

which is linear over the transverse standard-monomial module.  Equation (8)
implies the common unit bulk without requiring `gr R` itself to be a domain.
One must still prove the Rees image saturation (7); a contraction only on
the associated graded does not rule out hidden `z`-torsion.

This weaker form is likely the smallest useful verification target for the
actual orbit packet: construct the one-direction contraction, then check
the module-colon equality for the finitely many endpoint relations.

## 7. Status

The standard-basis equivalence (2), the monic Rees sufficient condition (3),
and the conditional implication (N1)--(N4) to common-bulk cancellation are
proved filtered algebra.  No claim is made that an arbitrary prime relation
ideal satisfies (N1)--(N4), or that the current full orbit packet has already
been placed in such a chart.  This remains a T4 toolchain criterion, not a
Schanuel proof.
