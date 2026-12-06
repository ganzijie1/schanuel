# The `p*mu` transmitter is a Yoneda extension, not excess Tor

## Status

`THEOREM`: for transverse principal divisors `p` and `mu`, the universal
transmission block is the primitive generator of
`Ext^1(A/(p),A/(mu))`, even though their `Tor_1` is zero.  Its middle module
is the cyclic module `A/(p*mu)`; specializing `mu` to `p` gives the observed
nonsplit `A/(p^2)` block.  `CORRECTION` to Notes 502, 504, and 505: excess
Tor is one possible derived mechanism but is not necessary for same-line
transmission.  The minimal missing arithmetic datum is a canonical primitive
Yoneda extension class carrying the framed period divisor.

## 1. The universal Ext calculation

Let `A` be a commutative ring and let `p in A` be a nonzerodivisor.  The
free resolution

\[
 0\longrightarrow A\mathbin{\mathop{\longrightarrow}^{p}}A
 \longrightarrow A/(p)\longrightarrow0                       \tag{1.1}
\]

gives, for every `mu in A`,

\[
 \boxed{
 \operatorname {Ext}^1_A(A/(p),A/(\mu))
 \simeq A/(p,\mu).}                                           \tag{1.2}
\]

Indeed, applying `Hom_A(-,A/(mu))` makes `Ext^1` the cokernel of
multiplication by `p` on `A/(mu)`.

Assume `(p,mu)` is proper.  The class of `1` in (1.2) is represented by

\[
 0\longrightarrow A/(\mu)
 \mathbin{\mathop{\longrightarrow}^{p}}A/(p\mu)
 \longrightarrow A/(p)\longrightarrow0.                       \tag{1.3}
\]

The first map is injective because `p` is a nonzerodivisor on `A`; its
cokernel is reduction modulo `p`.  The sequence is nonsplit because its
class is `1 notin (p,mu)`.

Thus a transverse pair may have

\[
 \operatorname {Tor}_1^A(A/(p),A/(\mu))=0                     \tag{1.4}
\]

and simultaneously carry the nonzero extension (1.3).  Tor measures excess
intersection; Ext measures how the two torsion quotients are glued.  They
answer different questions.

If `mu` is also a nonzerodivisor, reversing the two Cartier quotients gives
the equally important calculation

\[
 \operatorname {Ext}^1_A(A/(\mu),A/(p))
 \simeq A/(p,\mu).                                             \tag{1.5}
\]

This is the orientation occurring in the exact raw-to-Bockstein sequences:
the Hasse comparison torsion is the submodule and the saturated residual is
the quotient.  The cyclic module `A/(p*mu)` represents the primitive class
in either orientation, through its two natural principal-divisor filtrations.

## 2. The matrix and its Fitting fingerprints

The middle module of the extension class `c mod (p,mu)` has generators
`n,e` and relations `mu*n=0`, `p*e=c*n`.  Thus its directed extension
presentation is

\[
 Q_c=\begin{pmatrix}\mu&-c\\0&p\end{pmatrix}.                  \tag{2.1}
\]

For `c=1`, the unimodular identity of Note 504 gives

\[
 Q_1\simeq
 \begin{pmatrix}p&1\\0&\mu\end{pmatrix}
 \simeq\operatorname {diag}(1,p\mu),
 \qquad\operatorname {coker}(Q_1)\simeq A/(p\mu).             \tag{2.2}
\]

The split extension has presentation `diag(p,mu)` and middle module
`A/(p) direct-sum A/(mu)`.  Both split and nonsplit modules have the same
zeroth Fitting ideal:

\[
 \operatorname {Fitt}_0=(p\mu).                               \tag{2.3}
\]

The determinant therefore cannot distinguish them.  The next Fitting ideal
does:

\[
\begin{array}{c|c}
\text{middle module}&\operatorname {Fitt}_1\\ \hline
A/(p)\oplus A/(\mu)&(p,\mu)\\
A/(p\mu)&A.
\end{array}                                                     \tag{2.4}
\]

More generally `Fitt_1(coker Q_c)=(p,c,mu)`.  In a local ring the extension
is **primitive** when `c mod (p,mu)` is a unit; equivalently, (2.1) has a
unit entry and cancels to the one cyclic line `p*mu`.  The upper-triangular
block used in Note 504 is a convenient unoriented presentation of that same
primitive middle module; (2.1) retains which quotient is the submodule and
which is the quotient.

This explains why determinant-only bookkeeping repeatedly lost the
distinction.  The required datum is the filtered module or extension class,
not only its determinant section.

## 3. Specialization produces the observed `p^2` block

Take the regular universal ring

\[
 A=\mathbf Z_p[[\mu]].                                        \tag{3.1}
\]

The divisors `p=0` and `mu=0` are Tor-independent, while the primitive class
`1 in A/(p,mu)` gives (1.3).  Pull back along the specialization

\[
 A\longrightarrow\mathbf Z_p,
 \qquad\mu\longmapsto p.                                      \tag{3.2}
\]

Then

\[
 A/(p\mu)\otimes_A\mathbf Z_p\simeq\mathbf Z_p/(p^2),         \tag{3.3}
\]

and (2.1) becomes

\[
 \begin{pmatrix}p&1\\0&p\end{pmatrix}
 \simeq\operatorname {diag}(1,p^2).                           \tag{3.4}
\]

This is exactly the nonsplit exponent-two block in Note 500.  The
specialization does not create the extension; it reveals the universal
primitive Ext class on a fibre where the two parameters coincide.

The level-seven controls of Round 27 have no saturated residual module
`A/(mu)` at the tested fibres: their Bockstein matrix is unimodular.  Hence
there is nothing to extend, and only the split Hasse comparison factors
remain.  This matches (1.3) rather than contradicting it.

## 4. Relation with the bordered incidence matrix

Note 505 reduces a general bordered complex to

\[
 \begin{pmatrix}p&a\\b&\mu'\end{pmatrix},
 \qquad\Delta=p\mu'-ab.                                      \tag{4.1}
\]

The Ext transmitter is the triangular case

\[
 a=c,\qquad b=0,                                               \tag{4.2}
\]

with `c` primitive modulo `(p,mu')`.  Then `Delta=p*mu'`, but the unit
off-diagonal entry records that the middle module is cyclic rather than the
split direct sum.

If both `a` and `b` are nonzero, (4.1) is a more general incidence and the
Schur/linking correction `ab` can dominate or cancel `p*mu'`.  Nonzero Tor
may create an excess class in that situation, as Note 505 proves.  It is not
the minimal condition for the favourable triangular transmission.

The exact hierarchy is therefore:

1. `Tor_1 != 0` detects nontransverse derived intersection;
2. `Ext^1 != 0` permits a nonsplit gluing even under transverse
   intersection;
3. a primitive Ext class puts `p` and `mu` on one cyclic line; and
4. an adelic proof must retain that extension filtration, since `Fitt_0`
   alone is identical in the split and nonsplit cases.

## 5. The corrected arithmetic target

Let `J_Q` denote the relative Hasse--Bockstein torsion module retained from
the raw-to-primitive theta comparison, and let `P_exp` denote the sought
integral framed-period torsion module with local equation `mu_exp`.  The
minimal same-line theorem is now:

### Target 5.1 (primitive adelic Yoneda class)

Construct, over one integral framed comparison-period base, an extension in
the orientation of the computed raw-to-Bockstein filtration

\[
 0\longrightarrow J_Q
 \longrightarrow M_Q
 \longrightarrow P_{\exp}\longrightarrow0                    \tag{5.1}
\]

whose local defect-one class maps to a unit in

\[
 \operatorname {Ext}^1(A/(\mu_{\exp}),A/(p))
 \simeq A/(p,\mu_{\exp}),                                     \tag{5.2}
\]

and whose complex realization has `mu_exp=c dot H`.  The construction must
also provide compatible finite lattices and an adelic metric on the filtered
determinant line.

At primes with a higher theta residual `A/(p^a)`, the analogous group is

\[
 \operatorname {Ext}^1_A(A/(p^a),A/(\mu))
 \simeq A/(p^a,\mu),                                          \tag{5.3}
\]

and a primitive class produces `A/(p^a mu)` under the same regularity
hypotheses.

## 6. What this fixes and what remains

This correction removes an unnecessarily strong requirement from the route.
One does not need to force the independent theta and period divisors to
become non-Tor-independent.  One needs a canonical off-diagonal extension
class between their quotient modules.

The hard obstruction remains exactly where Note 502 placed it: the framed
coefficient `y exp(-x)-1` is not presently a morphism with a common integral
adelic lattice.  Note 507 shows that differential jets retain the arbitrary
period constant and cannot supply that morphism.  Note 506 shows that even a
family of local extension modules must be organized into one adic coherent
system with a uniform residual exponent before it yields the final formal
arc contradiction.

The route's next arithmetic question is therefore narrower than the former
"non-Tor incidence" target:

> can the integral Hasse--Bockstein comparison module and the framed
> exponential-period quotient be joined by a canonical primitive Yoneda
> class whose finite and complex realizations are compatible?

The `p=41` block proves that such a class exists after one fixed-fibre
specialization inside the theta lattice.  It does not yet prove that its
universal second quotient is the exponential period module.

## Reproduction

Run

```powershell
python ax-schanuel-route\check-p-mu-yoneda-transmitter.py
```

The checker verifies explicit unimodular reductions of both the directed
extension presentation and the triangular transmission block, compares
their first Fitting generators with the split presentation, and specializes
the universal block to the observed `59^2` fibre.
