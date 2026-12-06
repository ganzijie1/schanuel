# Airy pushforwards have slope but no circuit return channel

## Status

`CONCRETE HIGHER-RANK CANDIDATE / SLOPE GATE PASSED / COEFFICIENT GATE
FAILED`. This note tests Target ICI of Note 551 against the most explicit
irregular `p`-adic pushforward presently available: relative Dwork cohomology
of the Airy family

\[
                 f_a(z)=z^3+az.
\]

The answer separates cleanly into two parts.

* Relative Dwork cohomology and arithmetic Fourier transform really do
  produce higher-rank coefficient objects with a nonconstant Frobenius slope
  polygon. After removal of any common scalar slope, a positive slope gap
  remains. Thus Note 549's rank-one no-go does not extend to all pushforwards.
* The standard pushforward has no coefficient channel which both remembers
  the framed circuit forms `dlog y_i-dx_i` and returns their fixed maximal
  minor. Projection formula only makes the circuit object an external tensor
  factor. Moreover, any Frobenius-equivariant map into and back out of the
  pushforward sees only the same-slope summand; the positive-slope summand is
  killed on return.

Thus the Airy construction passes item 2 of Target ICI, but not items 1, 3,
or 4. This is a failure of the presently available coefficient maps, not a
no-go theorem for every possible irregular correspondence.

## 1. What arithmetic Fourier transform actually supplies

Let `K` contain a Dwork element `pi` with

\[
                       \pi^{p-1}=-p.
\]

The Dwork module on the affine line is the rank-one overconvergent object
`L_pi` with connection, up to sign convention,

\[
                       \nabla(1)=-\pi\,dt.
\]

Huyghe's arithmetic Fourier kernel on `A^1_x times A^1_a` is the pullback of
this object by `(x,a) mapsto xa`; its connection form is

\[
                     -\pi(x\,da+a\,dx).                 \tag{1.1}
\]

The Fourier transform is a derived pull-push with this kernel. Huyghe's
comparison theorem identifies the versions with and without compact support
in the rational arithmetic `D`-module category. Peigen Li identifies the
Adolphson--Sperber dagger complex with rigid cohomology carrying a pulled-back
Dwork isocrystal. Li--Zhang similarly compare exponentially twisted de Rham
cohomology with Dwork-isocrystal rigid cohomology at a dense open set of
primes.

These are genuine existence and comparison theorems. They are rational
cohomological statements. None declares a framed integral map from an
arbitrary circuit cofactor line into the Fourier kernel, or a contraction
back to that line.

## 2. A concrete positive-slope pushforward

For the projection

\[
 q:\mathbb A^1_z\times\mathbb A^1_a\longrightarrow\mathbb A^1_a,
\]

apply relative Dwork cohomology to `L_(pi f_a)`. The primitive part is the
rank-two Airy `F`-crystal attached to the exponential sums of `z^3+az`.
Haessig constructs this relative cohomology, its connection, and Frobenius
explicitly. His Theorem 3.2 gives, for `p >= 11`, `p = 1 mod 3`, and a
nonzero Teichmuller parameter `a`, the two fibre slopes

\[
                            \frac13,\qquad\frac23.       \tag{2.1}
\]

The difference `1/3` is invariant under every scalar or Tate shift. If one
subtracts the smallest slope numerically, the polygon is `(0,1/3)`; if one
centres by its average, it is `(-1/6,1/6)`. This does **not** assert that
either fractional normalization has a canonical integral lattice. It does
prove that the slopes cannot both be explained by one common comparison
factor. The higher-rank pushforward therefore supplies exactly the intrinsic
slope separation absent from the rank-one constructions of Note 549.

More generally, Adolphson--Sperber's Newton-polyhedron theory gives finite
Dwork cohomology and lower Newton-polygon bounds for nondegenerate
exponential sums. It supplies many further positive-slope pushforwards, but
the cubic Airy family is already enough to test the coefficient problem.

## 3. The first framing mismatch

The circuit row is

\[
                         \omega=d\log y-dx.              \tag{3.1}
\]

There is a small but important normalization issue. Pulling the standard
Dwork object back by `t=x` and tensoring with the algebraic Kummer frame `y`
produces the row

\[
                         d\log y-\pi dx,                 \tag{3.2}
\]

not (3.1). The two corresponding minors are not unit multiples in general.
For example, on the local curve

\[
                  x=(1+p)s,\qquad y=1+s,
\]

at `s=0` one has

\[
 M(1)=1-(1+p)=-p,
 \qquad
 M(\pi)=1-\pi(1+p),                                    \tag{3.3}
\]

and the second quantity is a unit. Thus one cannot silently replace the
Dwork normalization by the circuit normalization.

Over the ramified coefficient field one may instead pull back by
`t=x/pi`. Then `pi dt=dx`, so after the Kummer frame the rational connection
does recover (3.1). This is a legitimate *candidate*, but its lattice is the
one defined by the ramified coordinate `x/pi`, not the original circuit
lattice. An ICI construction must record this comparison and its valuation;
the cited Fourier and rigid-cohomology theorems do not make it canonical.

There is a second, more structural framing loss. As an unframed algebraic
connection, the line with horizontal analytic frame `y exp(-x)` is algebraic-
gauge equivalent, by multiplication with the unit `y`, to the exponential
connection depending only on `x`. Any gauge-invariant pushforward forgets
which `y` supplied the chosen frame. But the declared minor `M_I` depends on
the framed rows (3.1). Hence the irregular object alone is not the typed
cofactor map required by Gate T; the framing must be extra data.

## 4. Projection formula produces only an external factor

Let `E_circ` denote a chosen rank-one framed circuit object on the moving
curve `C`, and let `A` be the Airy pushforward. The most direct attempt is

\[
 P=R^1q_!\bigl(q^*E_{\rm circ}\otimes L_{\pi f_a}\bigr).
\]

Projection formula gives

\[
                         P\simeq E_{\rm circ}\otimes A. \tag{4.1}
\]

Consequently, maps which would insert and recover the circuit line have the
types

\[
 \operatorname{Hom}(E_{\rm circ},P)
   =\operatorname{Hom}(\mathbf1,A),
 \qquad
 \operatorname{Hom}(P,E_{\rm circ})
   =\operatorname{Hom}(A,\mathbf1).                    \tag{4.2}
\]

The pushforward construction itself supplies neither a horizontal invariant
vector nor an invariant covector of `A`. Choosing a basis vector in a fibre
does not solve this problem: it is not a morphism of coefficient objects and
has no controlled integral continuation around the parameter curve.

At the level of connections,

\[
 \nabla_{E\otimes A}=\nabla_E\otimes1+1\otimes\nabla_A. \tag{4.3}
\]

Taking a trace and subtracting the known Airy trace can recover a scalar
multiple of the connection form of `E`. But this operation discards the
traceless, slope-separated Airy part. It recovers the coefficient only by
throwing away the proposed arithmetic surplus; it does not produce a Schur
complement `u_N M_I` fed by the positive-slope quotient.

## 5. Same-slope channel lemma

The obstruction can be stated independently of the Airy example.

### Lemma

Let `E` be a rank-one `F`-isocrystal at a closed point, of slope `lambda`, and
let `P` be any finite-dimensional `F`-isocrystal. If

\[
                       E\xrightarrow{i}P\xrightarrow{r}E
\]

are Frobenius-equivariant maps, then `i` factors through the slope-`lambda`
part of `P`, and `r` vanishes on every slope different from `lambda`.
Therefore `r F^N i` receives no contribution from a strictly larger-slope
quotient of `P`.

### Proof

After extending the residue and coefficient fields, the Dieudonne--Manin
slope decomposition applies. Morphisms of Frobenius modules preserve the
slope decomposition, and there are no nonzero morphisms between pure objects
of distinct slopes. The assertions follow. The same conclusion may be read
from Kedlaya's slope filtration and its functoriality. This fibrewise argument
is unaffected by a globally nonsplit connection extension. `QED`

Apply the lemma to (4.1). If `A` is normalized so that neither Airy slope is
zero, both groups in (4.2) vanish fibrewise. If a scalar shift makes one Airy
slope zero, insertion and contraction can use only that zero-slope part; the
other, positive-slope part is killed on return. Thus a Frobenius-compatible
round trip cannot turn Airy's slope gap into growing divisibility of the same
circuit coefficient.

This lemma does not exclude a deliberately non-Frobenius-equivariant
interpolation functional. Such a functional, however, is additional data,
not a morphism supplied by rigid cohomology or Fourier transform. Its
denominators and its failure to commute with `F^N` then enter the comparison
factor `u_N`, and Gate S must be proved anew.

## 6. Audit against Target ICI

| Target ICI datum | Airy pushforward | Verdict |
|---|---|---|
| higher-rank irregular realization | relative Dwork cohomology of `z^3+az` | proved |
| positive slope after scalar normalization | slope gap `1/3` in (2.1) | proved fibrewise |
| exact framed circuit row | requires `x/pi` and a retained Kummer frame | candidate, no canonical integral comparison |
| insertion and primitive return | equivalent to invariant vector and covector of `A` | not supplied |
| positive slope used by return channel | forbidden for Frobenius-equivariant maps by the lemma | fails |
| Schur complement `u_N M_I` | no displayed pushforward matrix has this complement | open |

The distinction between the last three rows is essential. The existence of
nontrivial slopes is a theorem. The ramified pullback recovering the row is a
constructible rational candidate. A bounded integral return map carrying
that slope to the fixed minor is absent.

## 7. Verdict and next admissible target

`PROVED`: higher-rank irregular pushforward can retain a genuine slope gap;
the cubic Airy family is an explicit example. Hence the intrinsic-slope part
of Target ICI is mathematically realistic.

`PROVED`: a Frobenius-equivariant insertion/return channel from a rank-one
circuit object cannot use a distinct positive-slope quotient. Projection
formula alone therefore cannot amplify the same circuit minor.

`OPEN`: an enhanced, framed correspondence with a non-Frobenius-equivariant
integral functional whose commutator with Frobenius is explicitly controlled
and whose interpolation Schur complement is `u_N M_I` with bounded
`v(u_N)`. This is narrower than Target ICI as stated in Note 551: merely
asking for a nonsplit positive-slope pushforward is insufficient. The next
target must include the return functional and its Frobenius-commutator
estimate as part of the theorem.
