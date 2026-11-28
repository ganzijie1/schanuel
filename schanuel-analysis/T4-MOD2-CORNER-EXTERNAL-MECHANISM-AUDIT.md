# External homological mechanisms for the persistent mod-two corner class

Date: 2026-11-26

## Verdict

There is one standard mechanism which is algebraically strong enough and is
more structured than adjoining an arbitrary unit column:

```text
take the mapping cone of 3 id on the evaluation-kernel complex.       (0.1)
```

Equivalently, tensor that kernel with the one-generator Koszul complex

```text
K(3) = [Z --3--> Z].                                                   (0.2)
```

Multiplication by `3` is an automorphism on every finite two-primary group.
The cone exact sequence therefore removes the whole two-primary homology,
including the transition-persistent `Z/2` jet class.  This construction has
an explicit integral differential, is basis-free, commutes strictly with all
chain maps, and is automatically window-natural.  It also gives an explicit
boundary when the class has order two.

This is a **candidate supplier, not yet a completed production corner**.  The
current emitted endpoint has no fifth `K(3)` face on the literal evaluation
kernel.  Applying (0.1) to the whole evaluated object would also act on the
retained `Cone(3)_consumer` and is inadmissible.  Applying it to a larger
kernel can create new three-primary homology from free or three-primary
pieces, so its determinant and unique-owner charge must be computed.  The
cone is a derived reduction modulo three, not a stabilization or a
quasi-isomorphic replacement of the original integral complex.  It kills
two-primary information precisely because it discards all information away
from the prime three.  Therefore the final arithmetic consumer must be proved
to factor through this derived-mod-three endpoint; that factorization cannot
be inferred from the homological calculation alone.  The
remaining exact obligation is thus sharply typed:

```text
literal evaluation-kernel embedding                         OPEN;
emitted scalar-three corner label on precisely that kernel  OPEN;
three-primary owner/Fitting ledger for its cone             OPEN;
final-consumer factorization through derived mod three      OPEN;
two-primary killing, conditional on those data              PROVED.    (0.3)
```

The other standard mechanisms considered below either only detect the class,
preserve it, or kill it only by restating the missing attaching map.

## 1. Exact algebraic supplier: the odd Koszul cone

Let `C` be a chain complex of free abelian groups and let

```text
M_m(C) = Cone(m id_C).
```

With the homological cone convention

```text
M_m(C)_n = C_(n-1) direct-sum C_n,
D(a,b)=(-d a, d b + m a),                             (1.1)
```

one has `D^2=0` entrywise.  The cone long exact sequence contains

```text
H_n(C) --m--> H_n(C) -> H_n(M_m(C))
       -> H_(n-1)(C) --m--> H_(n-1)(C).               (1.2)
```

Consequently a primary summand on which multiplication by `m` is an
automorphism contributes neither a cokernel nor a kernel to the cone.  In
particular, if `m` is odd, every finite two-primary summand disappears.

For the exact-order-two representative occurring in the top collar, write

```text
d b = 2 y.
```

Then in `M_3(C)` the class has the literal integral filler

```text
D(y,-b)=3y-2y=y.                                      (1.3)
```

Thus (0.1) does not appeal to an abstract vanishing theorem: its incidence is
the block matrix

```text
D = [ -d   0 ]
    [  3I  d ],                                      (1.4)
```

up to the chosen cone ordering and signs.  For every chain map `T:C->C'`,
`diag(T,T)` commutes with (1.4).  Hence the already established identity
transition on the active jet-two class causes no naturality problem.

This is the standard cone/Koszul construction: the Stacks Project defines
cones and their distinguished triangles in
[Cones and distinguished triangles, Tag 09P1](https://stacks.math.columbia.edu/tag/09P1),
and identifies adjoining one Koszul generator with a cone of multiplication
in [The Koszul complex, Tag 0621](https://stacks.math.columbia.edu/tag/0621).

### 1.1 Why `K(2)` fails and `K(3)` works

Tensoring with `K(2)` does not remove a `Z/2` class: multiplication by two is
zero on that class, so (1.2) produces cokernel and possibly adjacent kernel
terms.  Bockstein/Moore constructions at the same prime therefore expose or
move the obstruction rather than eliminate it.

For `K(3)`, multiplication by three is the identity on `Z/2` and an
automorphism on every `2^r`-primary group.  This is the precise reason the
existing arithmetic scalar `a=3` is relevant.  The argument is not special
to three: any odd `m` works on the two-primary part, but `3` is the only odd
scalar already owned by the present CommonRoy architecture.

### 1.2 Scope correction to the product-face no-go

`T4-LITERAL-FIVE-DIRECTION-HIGHER-FACE-NOGO.md` proves that the **existing**
four-face factor deformation-retracts to its constant coordinate.  Tensoring
with that contractible-to-`Z` factor preserves the defect.  It does not imply
that every product factor preserves the defect.  The noncontractible factor
`K(3)` changes homology by (1.2) and kills the two-primary summand.

Therefore the correct dichotomy is:

```text
existing split four-face product                         cannot kill;
new non-product twist inside those four faces            may kill;
new fifth arithmetic product face K(3)                   kills 2-primary;
whether that fifth face belongs to the actual endpoint   OPEN.          (1.5)
```

## 2. Evaluation and ownership conditions

The scalar-three cone must not be applied to the retained evaluated consumer.
On `Cone(3)_consumer`, multiplication by three is zero on its `Z/3`
homology, so a second cone produces additional three-primary kernel/cokernel
rather than an invisible correction.

The admissible form is instead

```text
E = Cone(3)_consumer direct-sum K_eval,
E_new = Cone(3)_consumer direct-sum Cone(3 id_K_eval).  (2.1)
```

The second summand is `K_eval tensor^L Z/3` up to the conventional shift.
Thus (2.1) is a deliberate change of endpoint, not the addition of a
contractible pair.  A proof may use it only after an exact same-object theorem
shows that the CommonRoy evaluation/finite-divisor argument factors through
this derived reduction.

Here `K_eval` must be an actual, window-natural integral subcomplex, not just
the rational kernel of an evaluation row.  The matched cones have such a
canonical splitting by the labelled constant coordinate, as proved in
`T4-EVALUATED-RELATIVE-CONSUMER-SPLITTING-AUDIT.md`.  It has not yet been
emitted for the complete literal/four-face endpoint containing the five
collar directions.

Even after that embedding, (1.2) shows a cost boundary:

* finite two-primary homology of `K_eval` is removed;
* a free summand `Z^r` contributes `(Z/3)^r` to the cone;
* existing three-primary homology can contribute both kernel and cokernel of
  multiplication by three;
* homology at primes other than three is removed whenever three acts
  invertibly there.

The window telescope already contracts the three ephemeral free collar
classes.  The economical order is therefore

```text
window telescope first -> isolate persistent primary defect
                       -> scalar-three Koszul cone second.               (2.2)
```

It remains necessary to prove that no other free directions survive in the
precise evaluation-kernel subquotient used in (2.2).  Otherwise (0.1) trades
the one mod-two obstruction for a possibly large three-primary determinant.
The existing budget audit shows that even `O(q)` many factors of three are
asymptotically subcritical, but semantic ownership and no-double-charge are
still required.

## 3. Bockstein: detector and exponent witness, not a killer

For a torsion-free complex the coefficient sequence

```text
0 -> C --2--> C -> C tensor F_2 -> 0                 (3.1)
```

produces the Bockstein exact couple.  At chain level, a mod-two cycle lifted
to `c` with `d c=2e` is sent to the class of `e` modulo two.  This is the
standard construction described in McCleary,
[A User's Guide to Spectral Sequences](https://people.math.rochester.edu/faculty/doug/otherpapers/McCleary-UGSS.pdf),
Chapter 10, and already appears in Browder's explicit chain formulation in
[Torsion in H-spaces](https://www.maths.ed.ac.uk/~v1ranick/papers/browdertor.pdf).

The construction is functorial and can certify two-primary exponent data.
It supplies `d b=2y` when the relevant integral lifting hypotheses are met.
It does **not** supply an odd coefficient into `y`; equation (1.3) still needs
the independent `3 id` face.  Repeated Bocksteins refine the order of a
two-primary class but do not turn multiplication by two into a unit.

Verdict:

```text
detects/persists/exponent-bounds the class       YES;
emits an odd integral corner incidence           NO.                    (3.2)
```

## 4. Mapping telescope: exact preservation under the actual transition

The algebraic telescope of `C_0 -> C_1 -> ...` is the cone of `I-shift` on
the direct sum.  Its homology is the direct limit under the usual degreewise
free hypotheses.  A standard topological formulation, including
`H_*(Tel)=colim H_*`, is used in Hatcher's
[A short exposition of the Madsen-Weiss theorem](https://pi.math.cornell.edu/~hatcher/Papers/MW.pdf).

The current active jet-two transition is the identity.  Therefore

```text
colim(Z/2 --id--> Z/2 --id--> ...) = Z/2.            (4.1)
```

Changing signs does not help because `-id=id` on `Z/2`.  A telescope would
kill the class only after replacing the established transition by a map
which is eventually zero on it; that would violate the literal window
naturality already checked.  The telescope remains useful for the three
structural-zero classes because their transition is zero, exactly as the
existing audit proves.

## 5. Ordinary cone and Koszul--Tate attachment: tautologically sufficient

For any chosen integral cycle representative `y`, the map

```text
Z[0] -> C,   1 |-> y                                (5.1)
```

and its cone attach a generator `u` with `d u=y`.  This kills `[y]` by
definition.  Tate's acyclic-closure method repeatedly makes precisely this
kind of attachment to kill selected homology classes; see John Tate,
[Homology of Noetherian rings and local rings](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-1/issue-1/Homology-of-Noetherian-rings-and-local-rings/10.1215/ijm/1255378502.full),
and the modern summary [Tate resolutions, Stacks Project](https://stacks.math.columbia.edu/tag/09PF).

This gives a concrete unit column, not merely an existence theorem.  But its
new label is "the generator introduced to kill this class".  Unless `y` is
shown to be an actual relation/syzygy in a production DGA and the Tate
generator is one of the permitted endpoint cells, (5.1) is exactly the
arbitrary appended column excluded by the supplier contract.  It also gives
no unique-owner reason why this alteration represents the original
transcendence endpoint.

The scalar-three cone is stronger for the present purpose: its map is the
canonical natural endomorphism `3 id`, not a choice of a generator for each
class.  It still needs an emitted arithmetic face, but it does not require a
Smith basis or a choice of the mod-two class.

## 6. Cubes, twisted complexes, and homotopy-coherent corners

An ordinary double/cubical complex provides alternating signs and commuting
face maps; its total differential is explicit.  See
[Total complexes, Stacks Project, Tag 012Z](https://stacks.math.columbia.edu/tag/012Z).
These signs prove square-zero but do not choose the face coefficients.  The
existing four-face cube is split and hence preserves the defect.

A genuinely twisted corner can include higher off-diagonal maps.  In the
language of Bondal--Kapranov twisted complexes, those maps must satisfy the
Maurer--Cartan equations

```text
d q_ij + sum_k q_kj q_ik = 0.                        (6.1)
```

See Bondal and Kapranov,
[Enhanced triangulated categories](https://ncatlab.org/nlab/files/bondalKaprEnhTRiangCat.pdf).
Equation (6.1) is exactly the correct framework for the missing anti-commuting
corner and its higher coherence.  It is a validation schema, not a supplier:
it does not manufacture an odd `q_ij` from the existing even jet row.

For the proposed fifth `K(3)` face no higher correction is needed at the
abstract complex level: scalar multiplication commutes strictly with every
face, and the Koszul sign gives the anticommutation in the totalization.
Production typing still requires an actual label and owner for that face.

## 7. Steenrod and quadratic mechanisms

Steenrod squares are natural mod-two cohomology operations
`Sq^i:H^n(-;F_2)->H^(n+i)(-;F_2)`; `Sq^0` is the identity and `Sq^1` is a
Bockstein.  The standard reference is Steenrod--Epstein,
[Cohomology Operations](https://www.jstor.org/stable/j.ctt1b7x52h).
They can distinguish or constrain a mod-two class, but they do not provide an
integral degree-one source with odd boundary onto the literal target row.
Moreover the present obstruction is in chain homology/cokernel, with no
emitted cup product or diagonal needed to evaluate higher squares.

Quadratic complexes and algebraic surgery add a duality map and quadratic
refinement; their basic acyclicity condition is again expressed by an
algebraic mapping cone.  See Ranicki,
[Algebraic L-theory and topological manifolds](https://www.maths.ed.ac.uk/~v1ranick/homology/topman.pdf).
No such quadratic structure canonically chooses an attaching map for an
arbitrary two-torsion class.  In the current endpoint the required integral
self-duality is already ruled out by the Euler-class audit
`T4-SELF-DUALITY-EXT-REVERSAL-NOGO.md`.  Thus quadratic/L-theoretic language
does not close the typed incidence gap.

Matrix factorizations have the same boundary.  A factorization of `2`
provides maps whose composites are `2 id`; modulo two those composites are
zero, not invertible.  It can encode the two-primary obstruction or a
two-periodic resolution, but cannot remove it without one factor already
acting oddly/invertibly on the class.  In that case the odd factor is the
actual supplier, just as `3 id` is in (0.1).

## 8. Transfer table

| mechanism | natural in windows | explicit integral incidence | kills persistent `Z/2` | present production typing |
|---|---:|---:|---:|---:|
| Bockstein | yes | `d b=2y` only | no | diagnostic only |
| actual `I-T` telescope | yes | yes | no, identity colimit | emitted |
| arbitrary mapping cone on `y` | if representatives are chosen naturally | yes, unit | yes | absent/tautological |
| Koszul `K(2)` / Moore face | yes | yes | no | not useful |
| Koszul `K(3)=Cone(3 id)` | yes, strictly | yes, `3I` | yes on all 2-primary homology | **candidate; not emitted** |
| existing split four-face cube | yes | yes | no | emitted |
| twisted/homotopy-coherent cube | conditional | only after all `q_ij` are supplied | can | missing odd `q_ij` |
| Koszul--Tate generator | conditional | yes, unit | yes | requires a genuine production syzygy |
| Steenrod operations | yes mod two | no integral boundary | no | no cup/diagonal data |
| quadratic/L-theory package | conditional on duality | cone after structure supplied | not canonically | self-duality unavailable |

## 9. Minimal next theorem

The most economical positive target is now:

> **Scalar-three evaluation-kernel corner theorem.**  After the window
> telescope, the literal evaluated endpoint admits a based, integral,
> window-natural splitting into the retained consumer and a kernel
> `K_eval`.  The actual production/corner index category contains a scalar
> face whose incidence on `K_eval` is `3 id`, whose incidence on the retained
> consumer is absent, and whose totalization is (2.1).  The remaining
> homology and Fitting factors of `Cone(3 id_K_eval)` have an explicit unique
> owner and subcritical cost.

Once its hypotheses are emitted, equations (1.1)--(1.3) prove the mod-two
part automatically and uniformly; no class-by-class basis choice is needed.
At present the theorem's incidence source and owner clauses are open, so it
does not close the actual four-face embedding, `CRC-1`, Gate I, or Schanuel's
conjecture.

## Status

```text
Bockstein/telescope/Steenrod non-supplier boundaries      PROVED;
odd-Koszul cone kills finite two-primary homology          PROVED;
explicit filler D(y,-b)=y for exact order two              PROVED;
strict chain/window naturality of Cone(3 id)               PROVED;
compatibility with existing split four-face maps abstractly PROVED;
literal evaluation-kernel subcomplex after telescope       OPEN;
actual production label for the scalar-three face          OPEN;
three-primary determinant and unique-owner audit           OPEN;
final consumer factors through the derived-mod-three cone   OPEN;
typed corner eliminating the class in the actual endpoint  OPEN;
Schanuel conjecture                                         OPEN.
```
