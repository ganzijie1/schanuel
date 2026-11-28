# CommonRoy q=2 finite group-ring and character-line audit

## Verdict

The ten-dimensional Walsh active window admits a genuine finite group and
group-ring interpretation.  All finite characters can be evaluated against
one integral group-ring element, and their common kernel on the CommonRoy
source is exactly the known rank-two false kernel.  In fact the ten active
characters already suffice.

The same computation also gives an exact obstruction to the fixed-line part
of `RoyIntegralMeasureLine`: every active character is nontrivial, so the
active window contains no nonzero vector fixed by the full finite central
action.

```text
FINITE ENDPOINT GROUP                                    (Z/4 x Z/2)^5
ONE INTEGRAL GROUP-RING ELEMENT FOR ALL FINITE TWISTS    CLOSED FINITELY
ALL-FINITE-CHARACTER COMMON KERNEL                       rank 2 EXACT
TEN ACTIVE CHARACTERS ALREADY SUFFICE                    YES
DESCENT = PAIRING WITH DEFINING FINITE CHARACTER         CLOSED FINITELY
ACTIVE CENTRAL FIXED LINE                                ABSENT
RANK-ONE CHARACTER PROJECTION DENOMINATOR                32768
ANALYTIC CHARACTER LIFT / RALLIS / LOG LABELS            OPEN
UNIFORM q,N / G1 / SCHANUEL                              OPEN
```

## 1. The actual finite group

For one block, the admissible endpoint is

\[
H=\{(u,v)\in(\mathbb Z/4)^2:u\equiv v\pmod2\}.
\]

It is a subgroup of `(Z/4)^2`, has order eight, and has element-order list

\[
1,2,2,2,4,4,4,4.
\]

Hence `H` is isomorphic to `Z/4 x Z/2`.  The five-block endpoint is the actual
abelian group

\[
G=H^5\cong(\mathbb Z/4\times\mathbb Z/2)^5,
\qquad |G|=8^5=32768.
\]

This group law is the inherited addition on admissible `(u,v)` endpoints.  On
the transversal labels `(x,y)` it is the transported law

\[
(x,y)\star(x',y')=
(x+x'\bmod2,\ y+y'+2xx'\bmod4),
\]

not naive componentwise addition.  This distinction is necessary for the
finite characters to be genuine.

## 2. Complete finite character table

Every local character is the restriction

\[
\chi_{p,q}(u,v)=i^{pu+qv}
\]

of a character of `(Z/4)^2`.  Labels differing by `(2,2)` have the same
restriction, because `(-1)^(u+v)=1` on `H`.  Representatives

\[
(p,q),\qquad p\in\{0,1,2,3\},\quad q\in\{0,1\},
\]

give all eight local characters over `Z[i]`.  Their exact character matrix
`C` satisfies

\[
C^*C=8I_8.
\]

Tensoring five copies gives all 32768 characters of `G`.  The checker uses
this tensor factorization and never builds a dense `32768 x 32768` matrix.

## 3. The ten Walsh windows are genuine characters

The two characters used in each active block are

\[
\chi_{1,1}(u,v)=(-1)^x,
\qquad
\chi_{3,1}(u,v)=(-1)^y,
\]

after pulling back by `(u,v)=(x+y,x-y)`.  Insert either character in one of
the five blocks and use the trivial character in the other four.  This gives
ten distinct order-two characters

\[
\Phi_1,\ldots,\Phi_{10}:G\to\{\pm1\}.
\]

They are precisely the ten Walsh vectors from the coupled-comparison audit,
now equipped with their real group action.  Translation by `h in G` acts on
their lines by the eigenvalues `Phi_j(h)^(-1)`.

## 4. One integral group-ring element for every twist

Let `R: Z^12 -> Z^10` be the primitive active coefficient map.  For a source
vector `z`, define one coefficient function, equivalently one group-ring
element,

\[
\mu_z(g)=\sum_{j=1}^{10}(Rz)_j\Phi_j(g),
\qquad
\mu_z=\sum_{g\in G}\mu_z(g)[g]\in\mathbb Z[G].
\]

Every finite twist evaluates this same object:

\[
\operatorname{ev}_\chi(\mu_z)
=\sum_{g\in G}\mu_z(g)\chi(g).
\]

Character orthogonality gives

\[
\operatorname{ev}_{\Phi_j}(\mu_z)=32768(Rz)_j,
\]

while every other finite character evaluates it to zero.  Thus this is one
integral group-ring element interpolating all fixed-level finite twists, not
a collection of unrelated values.  This closes the finite algebraic core of
the `RoyIntegralMeasureLine` interface.

It does not attach logarithms or exponential labels to those twists.

## 5. Exact all-test kernel

Because the full finite Fourier transform is invertible,

\[
\operatorname{ev}_\chi(\mu_z)=0\quad\text{for every }\chi\in\widehat G
\]

if and only if `mu_z=0`.  Since the ten active characters are linearly
independent, this is equivalent to `Rz=0`.  Exact Smith computation gives

\[
\bigcap_{\chi\in\widehat G}
\ker(\operatorname{ev}_\chi\circ\mu)
=\ker R
=\langle e_0+e_9,e_1+e_{10}\rangle.
\]

The kernel is primitive of rank two.  Moreover the ten selected evaluations
alone give `32768 R`, so they already have the same exact kernel.  Adding the
other 32758 characters introduces no further source relation.

This proves the finite-level statement requested by the false-relation
interface: all finite tests annihilate exactly the previously identified
false kernel.  It says nothing about completeness of analytic period tests.

## 6. Finite CharacterLiftLine interface

For a finite character `chi`, let its defining kernel be the character vector
`k_chi=(chi(g))_g`.  Then the finite descent scalar is literally

\[
d_\chi(z)=\langle\mu_z,k_{\bar\chi}\rangle
=\operatorname{ev}_\chi(\mu_z).
\]

Thus finite descent equals pairing with the same kernel used to define the
character line.  Complex conjugation sends `chi` to `chi^(-1)`.  The ten
active order-two characters are real and hence fixed pointwise by this Galois
action.  These are exact finite analogues of the same-object and conjugation
fields in `RoyCharacterLiftLine`.

There is no theta kernel, local sharp datum, Euler product, Rallis norm, or
analytic nonvanishing statement here.

## 7. Exact fixed-line obstruction

There are two meanings of an invariant line that must be separated:

- Each active character line is stable under the group action and is an
  eigenline.  There are ten such stable lines.
- A line fixed pointwise by the normalized central action must lie in the
  trivial-character space.

All ten active characters are nontrivial and have zero augmentation:

\[
\sum_{g\in G}\Phi_j(g)=0.
\]

Therefore the full central fixed subspace inside the active window has
dimension zero.  The nonzero fixed lift line required by the RH methodology
cannot be obtained from the current ten active modes alone.  One must add a
trivial-character component or weaken “fixed” to “stable eigenline”; those
are materially different contracts.

## 8. Projection denominator

Each primitive character vector has squared norm `|G|=32768`.  Its standard
rank-one orthogonal projection is

\[
P_j={1\over32768}\Phi_j\Phi_j^T,
\]

with exact denominator 32768.  The projection onto all ten active characters
has exact denominator 16384 because every entry is a sum of ten signs and the
common numerator content is two.

The unnormalized group-ring evaluations are integral, but normalized
character projections therefore incur a `2^15` rank-one cost.  This contains
the two Smith ledgers' total `2^5` cost but overpays it by ten additional
2-adic powers.  It does not establish the desired minimal once-paid
rank-one-denominator theorem.

## 9. Boundary

Closed at this finite level:

- a genuine group action on all 32768 endpoints;
- the complete finite character family over `Z[i]`;
- one integral group-ring element evaluated by all finite twists;
- exact equality of the all-test kernel and the rank-two false kernel;
- finite descent as pairing with the defining character kernel;
- Galois stability of the ten real active character lines.

Still open:

- a nonzero centrally fixed line inside an appropriate enlarged comparison;
- a projection normalization paying only the declared Smith costs;
- attachment of general logarithm/exponential labels;
- an adelic character, theta kernel, analytic Rallis identity and
  nonvanishing;
- uniform `q,N`, G1 and Schanuel.

## Reproduction

```powershell
python computations/check_commonroy_q2_finite_group_ring_character_line.py
```
