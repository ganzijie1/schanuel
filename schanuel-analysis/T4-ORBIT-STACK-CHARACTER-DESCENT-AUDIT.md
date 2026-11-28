# Signed-permutation orbit-stack character descent audit

Date: 2026-11-27

## 1. Verdict

Finite-group Fourier channels can reorganize the relabelled orbit stack and
retain the Hadamard `sqrt(r)` recovery.  They do not descend it to the fixed
labelled integral owner for free.

For the clean Walsh case `r=2^q`, let

```text
A=(Z/2Z)^q,                 |A|=r,
Lambda_orb=Z[A] tensor Lambda,                              (1.1)
```

where `Lambda` is the rank-`n=r+1` branch realization.  The minimal induced
stack has rank

```text
rank Lambda_orb=r(r+1).                                    (1.2)
```

Using the hyperbolic completion doubles this to `2r(r+1)`.

The Walsh character matrix `H` satisfies

```text
H^T H=rI,
H^(-1)=H^T/r,
|det H|=r^(r/2).                                           (1.3)
```

Every rational character projector is

```text
e_chi=(1/r) chi chi^T.                                     (1.4)
```

Its denominator is exactly `r`.  The integral Fourier map has Smith factors

```text
2^j with multiplicity binom(q,j),          0<=j<=q.        (1.5)
```

Hence its image has index `r^(r/2)` and its cokernel exponent is exactly
`r`.  On the full rank-`n` orbit lattice, the Fourier image index is

```text
r^(rn/2).                                                  (1.6)
```

The Hadamard label channel from the random-frame audit survives:

```text
z=H L,
L=(1/r)H^T z.                                              (1.7)
```

Equivalently, for the normalized channel `mu=z/r`,

```text
L=H^T mu,                  ||H^T||=sqrt(r).                (1.8)
```

Thus `sqrt(r)` recovery is real.  Its integral cost has three equivalent
locations:

```text
normalized character projector:       denominator r;
integral sum channel:                  inverse denominator r;
Fourier image lattice:                 index r^(r/2), exponent r. (1.9)
```

Keeping all `r` Fourier channels avoids projection loss but keeps the full
rank-`r(r+1)` orbit stack.  Selecting one channel reduces rational rank but
pays (1.9).  There is no fourth uncharged option.

The elementary diagonal/trace identities make the obstruction independent
of Hadamard coordinates.  If

```text
Delta:Lambda -> Lambda^r,
Tr:Lambda^r -> Lambda
```

are diagonal inclusion and channel sum, then

```text
Tr o Delta=r id_Lambda.                                    (1.10)
```

The invariant lattice `Delta Lambda` is integral.  But the equivariant
projection of arbitrary orbit data onto it is

```text
(1/r) Delta o Tr.                                          (1.11)
```

An integral equivariant splitting therefore requires inverting `r`.
Choosing one channel gives an integral nonequivariant retraction, but breaks
the orbit symmetry and simply chooses the fixed label externally.

This is a genuine descent distinction:

1. For a true finite Galois or geometric symmetry equipped with a semilinear
   cocycle, invariant objects can descend integrally without writing an
   averaging projector.  However, an individual labelled branch is not
   invariant.  Recovering it after descent requires base change and a
   resolvent/idempotent, reintroducing group-order or discriminant cost.
2. For generic Kummer labels there is no such symmetry.  The orbit stack is
   only a direct sum of renamed/inverted copies.  Its channel permutation is
   an artificial regular action, not Galois descent of the original point.

For the full signed permutation group

```text
W_r=(Z/2Z)^r semidirect S_r,
|W_r|=2^r r!,                                               (1.12)
```

the trivial invariant projector has exact denominator `2^r r!`.  The
canonical central-idempotent formula for the natural degree-`r`
representation has prefactor

```text
r/|W_r|=1/(2^r (r-1)!).                                    (1.13)
```

Thus using the full generic orbit replaces the Walsh cost `r` by an
exponential-factorial scale and introduces every prime at most `r`.

Fourier transformation commutes with graded F/V on the channel stack:

```text
F_stack V_stack=pI,
(H tensor I)F_stack=F_stack(H tensor I).                  (1.14)
```

Each character channel retains the same `p` return, and the middle exterior
still returns `p^(r+1)`.  At primes dividing `r`, (1.4) is not integral; away
from those primes it is etale but gives no new p-adic gain.

Therefore:

> The Walsh orbit stack supplies a legitimate rational `sqrt(r)` Fourier
> candidate.  Descent to a fixed labelled integral owner necessarily pays
> denominator `r`, Fourier-image exponent `r`, or keeps all `r` channels.
> For the full generic signed-permutation orbit the canonical projector cost
> is exponential-factorial.  No same-owner geometric descent datum is
> currently present.

```text
MINIMAL_WALSH_ORBIT_STACK_RANK: r(r+1)
HYPERBOLIC_WALSH_ORBIT_STACK_RANK: 2r(r+1)
WALSH_CHARACTER_PROJECTOR_DENOMINATOR: r
WALSH_FOURIER_IMAGE_INDEX_LABEL_SECTOR: r^(r/2)
WALSH_FOURIER_COKERNEL_EXPONENT: r
FULL_STACK_FOURIER_IMAGE_INDEX: r^(r(r+1)/2)
HADAMARD_LINEAR_RECOVERY_NORM: sqrt(r)
HADAMARD_RECOVERY_PRESERVED_RATIONALLY: TRUE
HADAMARD_RECOVERY_PRESERVED_INTEGRALLY_WITHOUT_INDEX: FALSE
KEEP_ALL_CHANNELS_RANK_FACTOR: r
GENERIC_SIGNED_ORBIT_SIZE: 2^r r!
FULL_TRIVIAL_PROJECTOR_DENOMINATOR: 2^r r!
NATURAL_CENTRAL_IDEMPOTENT_PREFACTOR_DENOMINATOR: 2^r(r-1)!
GENUINE_GALOIS_DESCENT_DATUM_PRESENT: FALSE_GENERICALLY
EXTERNAL_RENAMING_EQUALS_GALOIS_DESCENT: FALSE
F_V_RETURN_CHANGED_BY_FOURIER: FALSE
SAME_OWNER_SQRT_r_INTEGRAL_TERMINAL: NOT_CONSTRUCTED
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not read, cited, mined, or used.

## 2. Minimal induced lattice

Let `A` index the `r` signed-permutation channels in the sharp Hadamard
family.  The induced channel lattice is

```text
Lambda_orb=direct_sum_(a in A) Lambda_a
          =Z[A] tensor Lambda.                              (2.1)
```

Every `Lambda_a` is integrally isomorphic to `Lambda`, but carries a
permuted/inverted branch label.  The regular action shifts channel indices.
This proves (1.2).

Over `Q`, the regular representation decomposes into the `r` one-dimensional
Walsh characters:

```text
Q[A]=direct_sum_(chi in A^) Q e_chi.                       (2.2)
```

Over `Z`, (2.2) is not an integral direct sum.  The obstruction is exactly
the Smith data (1.5).  Thus rational character rank counting cannot be used
as integral owner rank counting without the Fourier index.

If all `r` character channels are retained, `H tensor I_n` is an integral
map on the stack and

```text
(H tensor I_n)^T(H tensor I_n)=rI_(rn).                   (2.3)
```

It is a tight integral frame of bound `r`, not an integral automorphism.  Its
determinant gives (1.6).

## 3. Character projectors

For a Walsh character vector `chi in {+1,-1}^r`,

```text
e_chi=(1/r)chi chi^T,
e_chi^2=e_chi,
sum_chi e_chi=I.                                          (3.1)
```

Because every entry of `chi chi^T` is a unit, the denominator `r` in (3.1)
is reduced and exact.  At a prime `p|r`, `e_chi` is not an endomorphism of
`Z_p[A]`.  There is no integral direct summand carrying that character.

One can instead use the integral character sum

```text
s_chi=chi chi^T.                                          (3.2)
```

But `s_chi^2=r s_chi`; it is not an idempotent.  Calling (3.2) a projector
without dividing by `r` would count an `r`-fold scaling as descent.

For a cyclic group `C_r`, the complex Fourier matrix has the same inverse
factor `1/r`, now over `Z[zeta_r]`.  In addition to the factor `r`, the
coefficient field has discriminant

```text
|Disc Q(zeta_r)|
 =r^phi(r)/product_(p|r) p^(phi(r)/(p-1)).                (3.3)
```

The Walsh group is therefore the cleanest candidate: all character values
are rational signs, yet the denominator `r` still remains.

## 4. Exact Smith and height ledger

For `r=2^q`, the Sylvester matrix has Smith form

```text
SNF(H)=
  2^0 repeated binom(q,0),
  2^1 repeated binom(q,1),
  ...,
  2^q repeated binom(q,q).                                (4.1)
```

Multiplying the factors gives

```text
log [Z^r:H Z^r]=(r/2)log r.                              (4.2)
```

The largest factor is `r`, proving the exponent assertion.  Tensoring with
a rank-`n` lattice repeats every factor `n` times and gives

```text
log [Lambda_orb:(H tensor I_n)Lambda_orb]
 =(rn/2)log r.                                            (4.3)
```

The matrix entries of `H` have height zero, but its lattice index is large.
Normalizing by `1/sqrt(r)` makes the transform Euclidean unitary and
nonintegral.  Normalizing by `1/r` gives the rational inverse and denominator
`r`.  Neither normalization removes (4.2)--(4.3).

The minimum height ledger for the Walsh descent is therefore

```text
channel metadata:                  log r;
linear recovery operator norm:     (1/2)log r;
projector/inverse denominator:      log r;
label Fourier index:                (r/2)log r;
full-stack Fourier index:           (r(r+1)/2)log r.
```

Only the fields actually used should be charged, but at least one of the
denominator/index/rank charges is unavoidable.

## 5. Hadamard label channel

In the sharp random-frame construction, the signed permutation matrices
`S_a` satisfy

```text
sum_a S_a=H.                                              (5.1)
```

The trivial channel sum of the relabelled logarithm vectors is therefore

```text
z=sum_a S_a L=H L.                                        (5.2)
```

Unlike a generic trivial-character sum, (5.2) still encodes every component
of `L`.  This is why the `sqrt(r)` candidate survives rationally.

There are two equivalent reconstructions:

```text
from the integral sum z:       L=(1/r)H^T z;
from the normalized mean mu:   L=H^T mu,  mu=z/r.         (5.3)
```

The first has denominator `r`; the second places that denominator in the
mean projector.  If the descended lattice is declared to be `H Z^r`, then
the inverse is integral as a map from that abstract image lattice, but the
image is nonsaturated of index `r^(r/2)` in the fixed label lattice.  This is
exactly the trichotomy (1.9).

The frame operator of the integral Fourier map is

```text
H^T H=rI,                                                 (5.4)
```

so its condition is one and its frame bound is `r`.  The normalized mean
map `H/r` has all singular values `1/sqrt(r)`; its inverse has norm
`sqrt(r)`.  Fourier descent preserves the random-frame conditioning result,
but does not improve its arithmetic normalization.

## 6. Diagonal descent no-go

For any finite channel set of size `m`, not just Walsh groups, define

```text
Delta(x)=(x,...,x),
Tr(x_1,...,x_m)=sum_i x_i.                                (6.1)
```

Then `Tr Delta=m id`.  The invariant lattice `Delta Lambda` is primitive in
the sense that it is visibly isomorphic to `Lambda`, and no denominator is
needed to describe an already invariant vector.

The issue is projecting noninvariant orbit data.  The unique permutation-
equivariant projection onto the diagonal over `Q` is

```text
e_triv=(1/m)Delta Tr.                                     (6.2)
```

It has exact denominator `m`.  A retraction that selects the first channel
is integral, but not permutation-equivariant.  It is an external choice of
the fixed label and is not descent.

Hence an assertion that “finite descent makes the stack one copy again” is
valid only for invariant input.  The branch-labelled Hadamard vector is not
invariant; its informative part must pass through (6.2) or a nontrivial
character analogue.

## 7. Genuine Galois descent versus renaming

Genuine descent begins with:

```text
a finite extension/cover K/k;
a geometric object O over K;
isomorphisms phi_g:g^*O -> O;
the cocycle identity phi_(gh)=phi_g o g^*(phi_h).          (7.1)
```

Faithfully flat descent can construct an object over `k` without averaging
by `1/|G|`.  This does not contradict section 6: the input already carries a
semilinear cocycle, and descent retains only the invariant geometric object.

An individual complex embedding, ordered conjugate, or logarithm branch is
not usually defined over `k`.  Recovering that component requires base
change and an idempotent/resolvent.  Integral resolvents are controlled by
the extension discriminant and ramified primes; they are not free character
projectors.

The present signed-permutation stack has no field extension or cocycle
relating generic nodes `c_i`.  Its copies are created by the formal rules
`c_i -> c_(pi(i))^epsilon_i`.  This is a useful analytic orbit, but only a
renaming direct sum.  Calling its channel permutation “Galois” would add
geometric data that has not been constructed.

## 8. Full signed-permutation orbit

For generic ordered labels with no reciprocal coincidences, the `W_r` orbit
has size (1.12).  The regular trivial projector is

```text
e_triv=(1/(2^r r!))sum_(g in W_r) g.                      (8.1)
```

Its denominator is exact.  The central idempotent for an irreducible
character `chi` of degree `d` is

```text
e_chi=(d/|W_r|)sum_g chi(g^(-1))g.                        (8.2)
```

For the natural degree `r`, (8.2) has the prefactor (1.13).  Character-value
gcds can reduce individual coefficients in special ranks, but the canonical
scale remains exponential-factorial; the trivial fixed-label channel already
has the exact full denominator.

Every prime `p<=r` divides `r!`, and `p=2` also occurs exponentially.  Thus
the full orbit projector is nonintegral simultaneously at all small primes.
It is strictly worse than the selected Walsh design.

## 9. F/V and exterior return

On the orbit stack,

```text
F_stack=I_r tensor F,
V_stack=I_r tensor V.                                    (9.1)
```

Therefore

```text
F_stack V_stack=pI,
(H tensor I)F_stack=F_stack(H tensor I),
(H tensor I)V_stack=V_stack(H tensor I).                 (9.2)
```

Fourier reorganization creates no new slopes.  Over `Z[1/r]`, every
character channel inherits `FV=p`.  Over `Z_p` with `p|r`, the projector is
not integral and the character channel is not a direct summand.

For the branch motive exterior terminal, each retained channel still has
return `p^(r+1)`.  Keeping `r` channels multiplies forward and return rank by
`r`; selecting one pays the projector or lattice-index cost.  No net
Frobenius gain appears.

## 10. Smallest surviving geometric candidate

The rational Walsh candidate is:

```text
group:                 A=(Z/2Z)^q, |A|=r;
orbit stack:           Z[A] tensor Lambda;
Fourier transform:     H tensor I;
informative channel:   z=H L;
recovery:              L=(1/r)H^T z;
analytic condition:    one;
linear recovery norm:  sqrt(r).
```

To become a genuine same-object geometric terminal it needs:

```text
geometric_cover:
  a finite etale/Galois cover whose actual deck group is A;

descent_cocycle:
  phi_a:a^*O_c -> O_c satisfying the cocycle identity;

branch_equivariance:
  compatible transported logarithm paths, including monodromy;

fixed_label_section:
  a geometric reason the desired ordered branch can be recovered after
  descent rather than selected externally;

integral_character_lattice:
  saturation or an explicit charge for the r-torsion Fourier cokernel;

ramified_local_models:
  integral treatment at primes dividing r and the cover discriminant;

certificate_equivariance:
  the actual CommonRoy returned certificate mapped into the same induced
  object with its A-action;

height_discriminant_budget:
  Fourier index, projector denominator, cover discriminant, and branch
  resolvent height;

typed_FV_return:
  characterwise F/V and the full p^(r+1) exterior return;

nonvanishing_and_net_gain:
  proof that the informative character channel survives and beats every
  index, height, Vandermonde, and return cost.
```

None of the first four geometric fields exists for generic independent
Kummer labels in the current construction.  The `sqrt(r)` candidate is
therefore a rational orbit-stack mechanism, not a descended same-owner
terminal.

## 11. Reproduction

Run

```text
python computations/check_t4_orbit_stack_character_descent.py
```

The low-memory checker verifies:

```text
Walsh orthogonality, inverse, determinant, and Smith factors;
exact denominator r of every rank-one character projector;
Tr o Delta=r id and the equivariant diagonal projector;
Hadamard label recovery in normalized and integral-sum forms;
orbit-stack and Fourier ranks;
commutation with graded F/V and unchanged return;
the full signed-group natural central-idempotent prefactor.
```
