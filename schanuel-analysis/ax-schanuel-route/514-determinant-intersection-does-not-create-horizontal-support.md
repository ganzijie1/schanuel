# Determinant and intersection theory do not create horizontal support

## Status

`THEOREM / NO-GO / CONDITIONAL BRIDGE`.  The legal two-object construction
of Note 511 is well typed, but none of Knudsen--Mumford determinants,
localized Chern characters, arithmetic intersections, Deligne pairings, or
ordinary specialization by itself transmits a primitive vertical valuation
to the support of the horizontal quotient.  The first two factor through an
additive `K`-class and forget the Yoneda class; the next two produce an
intersection number or a line on the arithmetic base; specialization has no
inverse lifting theorem.  A bridge is possible only after constructing a
comparison which identifies all local valuations with one fixed global
section, or with every generator of one fixed Fitting ideal.

## 1. A determinant line is not module support

Let `X` be an integral normal Noetherian scheme and let `C` be a bounded
perfect complex which is acyclic at the generic point.  Its
Knudsen--Mumford determinant is the invertible sheaf

\[
 \lambda(C)=\bigotimes_i\det(C^i)^{(-1)^i}.                 \tag{1.1}
\]

Generic acyclicity supplies a rational trivialization `tau_C`.  The actual
codimension-one torsion information is the divisor of this rational
section, not the support of the invertible sheaf:

\[
 \operatorname {ord}_\xi(\tau_C)
   =\sum_i(-1)^i\operatorname {length}_{\mathcal O_{X,\xi}}
                    H^i(C)_\xi .                            \tag{1.2}
\]

Locally `lambda(C)` may be free of rank one even when (1.2) is nonzero.
Thus “the determinant line has vertical support” must mean that its
**distinguished rational section has a vertical divisor**.  An invertible
module itself has support all of `X`.

For an exact triangle `C' -> C -> C''`, determinant multiplicativity gives

\[
 (\lambda(C),\tau_C)\simeq
 (\lambda(C'),\tau_{C'})\otimes
 (\lambda(C''),\tau_{C''}),\qquad
 \operatorname {div}(\tau_C)=
 \operatorname {div}(\tau_{C'})+\operatorname {div}(\tau_{C''}). \tag{1.3}
\]

This is additive information.  It cannot record which extension class made
the triangle.

## 2. The universal local counterexample

Let `A` be a regular local domain and let `(p,mu)` be a regular sequence.
Put `J=A/(p)` and `P=A/(mu)`.  The primitive and split extensions are

\[
 0\longrightarrow J\xrightarrow{\,\mu\,}A/(p\mu)
   \longrightarrow P\longrightarrow0,                     \tag{2.1}
\]

and

\[
 0\longrightarrow J\longrightarrow J\oplus P
   \longrightarrow P\longrightarrow0.                     \tag{2.2}
\]

They have different Yoneda classes and different first Fitting ideals,

\[
 \operatorname {Fitt}_1(A/(p\mu))=A,
 \qquad
 \operatorname {Fitt}_1(J\oplus P)=(p,\mu),                \tag{2.3}
\]

but the same additive class, zeroth Fitting ideal, determinant divisor, and
support:

\[
 [M]=[J]+[P],\qquad
 \operatorname {Fitt}_0(M)=(p\mu),\qquad
 \operatorname {div}(\tau_M)=V(p)+V(\mu).                  \tag{2.4}
\]

Consequently every construction which factors through `K_0` or `G_0`, and
every additive characteristic class derived from it, gives the same answer
for (2.1) and (2.2).  No additive determinant/Chern formalism can detect the
primitive transmitter.

The legal two-object workaround of Note 511 is therefore

\[
 \bigl(P=A/(\mu),\; (\lambda(J),\tau_J)\bigr),              \tag{2.5}
\]

not a module carrying two supports.  Formula (1.3) reconstructs the
determinant pair of either middle module from (2.5), so it cannot decide
whether the extension is primitive.

## 3. Localized Chern classes do not move support

Let `C` be perfect and exact outside a closed set `Z`.  Its localized Chern
character takes values in the Chow group with support in `Z` and is
additive in exact triangles.  Applied to (2.1), its codimension-one term is

\[
 \operatorname {ch}^{X}_{V(p)\cup V(\mu)}(M)_{(1)}
     =[V(p)]+[V(\mu)],                                     \tag{3.1}
\]

exactly as for the split extension.  It does not transfer the coefficient
of `[V(p)]` into a larger scheme structure on `V(mu)`.

Tensoring the Cartier complexes for `p` and `mu` gives instead a localized
class supported on

\[
 V(p)\cap V(\mu)=V(p,\mu),                                 \tag{3.2}
\]

whose leading term is `[V(p)] dot [V(mu)]`.  It has codimension two.  It may
prove a nonzero intersection multiplicity, but it neither retains the two
height-one divisors nor proves that a fixed horizontal Fitting scheme has
positive dimension.  This is the Chow-theory form of Note 511's Koszul
warning.

On an affine regular UFD, the divisors of `p` and `mu` are principal and
vanish in the ordinary class group, although their rational determinant
sections and localized lengths are nontrivial.  Passing to the first Chern
class of the underlying line loses still more information.

### Proposition 3.1 (localized-support no-go)

Let `I subset A`, and let `C` be perfect with `I^aH^i(C)=0` for all `i`.
Then every localized Chern class of `C` can be represented with support in
`V(I)`.  At a height-one prime `q` not containing `I`, both its localized
codimension-one multiplicity and the order of its determinant section are
zero.  Hence a transverse vertical `p`-term cannot survive after replacing
the complex by one whose cohomology is uniformly `I_exp`-supported.

A double complex does not repair this: localized Chern character is
additive under totalization, while determinant order is the Euler length.
Vertical terms which become acyclic disappear; equal terms in adjacent
degrees cancel.

## 4. Deligne pairing returns a base valuation

Let `f:X -> S` be flat and projective of pure relative dimension `n`.
For line bundles `L_0,...,L_n`, the Deligne pairing is a line on `S` with

\[
 c_1\langle L_0,\ldots,L_n\rangle
   =f_*\bigl(c_1(L_0)\cdots c_1(L_n)\bigr).                 \tag{4.1}
\]

For a relative curve and a vertical Cartier divisor pulled back from the
base, the projection formula gives

\[
 \langle f^*N,L\rangle\simeq N^{\deg(L/S)}.                \tag{4.2}
\]

Taking `N=O_S(p)` records the `p`-adic intersection of the special fibre
with a horizontal divisor.  The output is a line/divisor on `S`, supported
at `p`; it does not alter the support or Fitting ideals of the horizontal
sheaf on `X`.  Arithmetic intersection theory adds metrics and an
archimedean term, producing a height or real number, but has no canonical
map from that number back to a coherent ideal on `X`.

Thus Deligne pairing is useful for the adelic **estimate** side of (2.5),
not for support transmission.  Its multilinearity also makes it
insensitive to (2.1) versus (2.2) unless the primitive extension first
supplies an additional non-additive regulator.

## 5. Specialization is one-way

For a flat family over a DVR, specialization closes a generic cycle and
intersects it with the special fibre.  This can turn a horizontal cycle
into a special-fibre cycle.  There is no general inverse assertion saying
that a vertical cycle, even one with large multiplicity, comes from a
horizontal component.  Vertical cycles can exist only in one special
fibre, and distinct horizontal cycles can have the same specialization.

In the local model, `V(p,mu)` says only that the fixed horizontal divisor
meets the `p`-fibre.  Repeating this at varying primes with varying theta
data does not produce one horizontal cycle.  Specialization becomes
relevant only after all fibres are proved to come from one fixed global
section, extension, or coherent ideal.  That is precisely the compatibility
missing in Notes 510--513.

## 6. The exact conditional bridge

### Proposition 6.1 (fixed-lattice transmission)

Let `Lambda` be a finite free `Z`-module and let `s in Lambda` be fixed.  If

\[
 s\in p\Lambda                                             \tag{6.1}
\]

for infinitely many distinct primes `p`, then `s=0`.

### Proof

Choose a basis.  Every integer coordinate of `s` is divisible by
infinitely many primes, hence every coordinate is zero. `square`

This gives the following genuine, but conditional, route.

### Target 6.2 (regulator/Fitting comparison)

Construct one global finite lattice `Lambda`, one fixed horizontal section
`s`, and comparison maps from the primitive theta extension such that:

1. each local primitive determinant valuation implies `s in p Lambda`,
   with bounded denominators independent of `p`;
2. the same `s` is used at every prime and level, rather than a varying
   section `s_(Q,p)`;
3. vanishing of `s` forces the desired horizontal Fitting statement.

Then Proposition 6.1 transmits infinitely many local divisibilities to a
global vanishing.  An adelic norm/product formula can replace “infinitely
many primes” by a quantitative inequality, but it still requires the same
fixed section and a controlled archimedean norm.

For Note 506 the scalar version is generally too weak.  A determinant
controls one maximal minor and normally defines a hypersurface.  To force a
fixed ideal `J` and positive-dimensional formal support inside `V(I_exp)`,
the comparison must transmit estimates to a finite set of generators of
one coherent Fitting ideal, compatibly through all adic truncations, and
separately prove

\[
 I_{\exp}^aH_N=0,
 \qquad
 \operatorname {length} A/(\operatorname {Fitt}_0(H_N)+
                               \mathfrak m^{N+1})\longrightarrow\infty.
                                                               \tag{6.2}
\]

A valuation of an external determinant line supplies neither assertion.

## 7. Verdict for rank-one extraction

Extracting `A/(p mu)` isolates the only nonsplit direction and removes
growing theta rank.  But its determinant pair is the product of the pairs
for `A/(p)` and `A/(mu)`, exactly as in the split case.  Localized Chern
classes, Deligne pairings, and specialization therefore do not recover its
primitivity.  Passing horizontally to `A/(mu)` forgets the extension;
intersecting with `p` produces only `V(p,mu)`; pushing that class to the
arithmetic base produces a `p`-adic number or divisor.

The two-object workaround is consistent but incomplete:

\[
 \boxed{
 \text{primitive filtered extension with a metrized determinant pair}
 \quad+\quad
 \text{fixed horizontal coherent system}
 \quad+\quad
 \text{a non-additive regulator/Fitting comparison}.}       \tag{7.1}
\]

The third term is indispensable.  It must remember the Yoneda class and
identify all local estimates with one fixed global Fitting datum.  Neither
determinant multiplicativity nor intersection theory constructs it.

## References used

- F. Knudsen and D. Mumford, *The projectivity of the moduli space of
  stable curves I: preliminaries on det and Div*, Math. Scand. 39 (1976),
  19--55.
- W. Fulton, *Intersection Theory*, second edition, Chapter 18.
- P. Deligne, *Le determinant de la cohomologie*, in *Current Trends in
  Arithmetical Algebraic Geometry* (1987).
- D. Eriksson and G. Freixas i Montplet, *Deligne--Riemann--Roch and
  intersection bundles*, J. Ecole polytechnique Math. 11 (2024), 247--361.
