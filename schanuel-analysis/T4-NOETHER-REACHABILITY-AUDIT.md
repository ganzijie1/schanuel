# T4: reachability of a noncharacteristic Noether chart

## 1. Question

The one-direction Rees criterion assumes a monic filtered Noether chart in
which the fixed Roy orbit direction is noncharacteristic.  This note audits
whether such a chart can be chosen for an arbitrary prime relation ideal by
changing only the weight/Groebner filtration and transverse coordinates.
The Roy orbit direction itself is held fixed.

The answer is conditional, not automatic.  A favorable chart exists under a
geometric condition at infinity plus a flatness condition.  There are prime
relation ideals for which no admissible positive filtration can make one
fixed direction a Noether parameter.

## 2. Geometric criterion with a fixed direction

Let `X=Spec(R_Q)` have dimension `d`, let `bar X` be its projective closure,
and let `L` be the fixed linear orbit coordinate.  We seek transverse linear
forms `Y_2,...,Y_d`, without changing `L`, such that

```text
Q[L,Y_2,...,Y_d] -> R_Q                              (1)
```

is finite.  Geometrically, the corresponding linear projection must have no
center on `bar X` at infinity.  A sufficient fixed-direction condition is:

```text
no top-dimensional component of X_infinity is contained in L=0,
and generic Y_i in the allowed transverse space cut
X_infinity intersect V(L) to the empty set.           (2)
```

If the orbit derivation is a vector `v`, preserving the Roy direction asks
for

```text
v(L) is nonzero,          v(Y_i)=0.                   (3)
```

Thus the generic choices in (2) must exist inside the constrained linear
space `v^perp`, not in the space of all coordinate changes.  When this
constrained open set is nonempty, it contains rational points.  Clearing
denominators gives integer `Y_i` whose coefficients depend only on the fixed
prime `p`, so their logarithmic height is `O_p(1)` as the Roy parameter
grows.  This is subcritical and does not alter the orbit direction.

Ordinary Noether normalization alone does not prove this constrained
statement: its coordinate change may move `L` or mix the orbit and
transverse variables.  The standard theorem only guarantees some finite
polynomial subalgebra, not one containing a prescribed element.  See the
general Noether-normalization formulation in Stacks Project, Tags `00OW` and
`0CBG`.

## 3. When the Noether module is monic and free

Finiteness of (1) is not yet (N1).  The one-direction tensor decomposition
requires the associated graded coordinate ring to be free, or at least to
have a controlled common resolution, over

```text
S=Q[L,Y_2,...,Y_d].                                  (4)
```

A clean sufficient package is:

1. the chosen weight degeneration is flat and `gr R_Q` is equidimensional;
2. `L,Y_2,...,Y_d` form a homogeneous system of parameters for `gr R_Q`;
3. `gr R_Q` is Cohen--Macaulay;
4. the orbit symbol fixes the `Y_i` and acts only in the `L`/finite-fibre
   factor.

Then `gr R_Q` is a maximal Cohen--Macaulay module over the regular polynomial
ring `S`, hence is finite free.  After selecting a rational homogeneous
basis, one fixed integer `D_p` clears its multiplication tables.  The
resulting monic chart has structural height `O_p(1)`.  The freeness step uses
the standard fact that maximal Cohen--Macaulay modules over a regular local
ring are free (Stacks Project, Tag `00NT`); generic freeness alone only gives
freeness after localizing on a base polynomial and is not enough for a
global Macaulay window (Tag `051R`).

For a non-Cohen--Macaulay prime, one may retain a finite free resolution over
`S`, but its higher syzygy terms enter the adjacent mapping cone.  They must
be shown common to `A` and `B`; primeness by itself supplies no such
cancellation.

## 4. Explicit one-direction obstruction

Take the prime ideal

```text
p=(XY-1) subset Q[X,Y],
R_Q=Q[X,Y]/(XY-1)=Q[X,X^(-1)],                        (5)
```

and fix the orbit coordinate `L=X`.  The element `X` is transcendental and
nonzero in the domain, but

```text
Q[X] -> Q[X,X^(-1)]                                  (6)
```

is not finite: `X^(-1)` is not integral over `Q[X]`.  Since `d=1`, there are
no transverse linear forms which can repair (6) while keeping `L` fixed.

The obstruction is also visible in every admissible weight degeneration.
If the filtered pieces are finite-dimensional, both variable weights must be
positive.  The initial relation is then `XY`, so

```text
gr R_Q=Q[X,Y]/(XY).                                   (7)
```

The fixed orbit symbol `X` is a zero divisor.  A monomial order cannot choose
the constant `1` as the leading term of `XY-1`, so changing the Groebner
order does not help.  A weight with `wt(X)+wt(Y)=0` can retain `XY-1`, but it
requires a nonpositive weight and does not give finite-dimensional growing
Macaulay pieces.

This example proves that `(N1)--(N2)` are not reachable for every prime while
the Roy direction is fixed.  It also explains the geometry: the projective
closure of `XY=1` has a point at infinity on `X=0`, so the map defined by `X`
is not finite.

The obstruction persists in arbitrary dimension after taking a product with
affine space:

```text
Q[X,X^(-1),Z_2,...,Z_d].                              (8)
```

Hence it is not a peculiarity of curves.

## 5. Controlled failure of strictness

The hyperbola also shows why strictness should sometimes be weakened rather
than forced.  With unit weights, the Rees relation is

```text
XY=z^2.                                               (9)
```

Multiplication by the one-direction generator `X` represents the constant
only after multiplication by `Y`, with a filtration delay of two.  The Rees
image is not `z`-saturated, but its saturation defect is killed by a fixed
power of `z` determined by the relation, not by the growing Macaulay rank.

This suggests the bounded-defect replacement

```text
z^delta_p (im Rees(Phi):z^infinity) subset im Rees(Phi),  (10)
```

where `delta_p` depends only on the fixed relation ideal and the selected
filtration.  A uniform Artin--Rees/regularity bound can then place this defect
in the structural endpoint complex.  Condition (10) is insufficient if
`delta_p` grows with the auxiliary degree or with the chosen coefficient
point; the fixed-`p` bound is essential.

## 6. Multi-direction packet

When one fixed symbol is characteristic on some component of `gr R`, use a
finite set of Roy directions with leading symbols `sigma_1,...,sigma_s`.
The correct cover condition is

```text
V_+(in(p),sigma_1,...,sigma_s)=empty,                 (11)
```

or equivalently that their ideal contains a power of the irrelevant ideal
modulo `in(p)`.  More generally, each associated prime of `gr R` outside the
certificate boundary must omit at least one `sigma_a`.

Under (11), the Koszul/Čech complex of the `sigma_a` is exact on the
projective bulk.  Its homology is supported at the irrelevant/certificate
boundary.  Tensoring this fixed complex with the transverse multiplier
module gives a common resolution for `A` and `B`; the Hilbert bulk cancels in
the adjacent determinant line just as the unit blocks did in the
one-direction lemma.  The residual cost is controlled by:

```text
number and heights of the directions,
Koszul overlap maps,
the bounded Rees-saturation exponent delta_p,
orbit/jet truncation endpoints.                       (12)
```

For (5)--(7), the two symbols `X,Y` cover the two projective branches of
`XY=0`; their only common zero is the irrelevant origin.  Relation (9)
becomes one bounded cross-direction endpoint rather than an uncontrolled
bulk defect.

This does not follow from a one-direction Roy construction.  The analytic
packet must actually provide small orbit jets in enough directions to meet
(11).  If it does, coordinate directions have fixed height and do not require
curve cutting.  If it does not, the hyperbola example is a genuine obstruction
to the proposed T4 route.

## 7. Reachability conclusion

There are three regimes.

1. **Single-direction favorable.**  The constrained finite projection
   (1)--(3) exists and the associated graded ring is Cohen--Macaulay over its
   parameter ring.  Then (N1)--(N4) are reachable with `O_p(1)` structural
   height and without changing the Roy orbit.
2. **Single-direction bounded defect.**  Strictness fails, but (10) holds
   with fixed `delta_p`.  T4 must enlarge the endpoint complex by this fixed
   Rees defect.
3. **Genuinely multidirectional.**  No fixed-direction finite projection
   exists.  One needs a packet satisfying the projective cover (11) and a
   Koszul/Čech adjacent cancellation theorem.

Primeness alone distinguishes none of these regimes.  The next audit of the
actual Roy packet must list its available direction symbols and test (11)
against the associated primes of the chosen Groebner degeneration.  No curve
cutting is involved, and no Schanuel conclusion follows from this audit.
