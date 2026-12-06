# Multilevel theta boundaries cannot create residual rank two

## Status

`LOCAL THEOREM / STRUCTURAL NO-GO / CORRECTED TARGET`.  Note 538 isolated a
putative residual-incidence monomorphism from a rank-two finite-flat theta
object into the actual circuit cross quotient.  At a simple minimal circuit
the latter has complex length at most one.  This note tests whether a
multilevel theta/Frobenius filtration, a connecting morphism, Bockstein,
`Tor`, `Ext`, a conormal or normal-cone construction, or a derived
intersection can nevertheless manufacture the monomorphism.

They cannot do so formally.  Bocksteins and connecting maps produce
extension or associated-graded data, not injections of their middle objects
into degree-zero cohomology.  The conormal and `Tor_1` spaces may have rank
at least two, but their natural maps to the residual quotient vanish or
lower rank.  Most decisively, the simple-circuit derived zero fibre has
exactly

\[
 H_0=k,\qquad H_1=k,
\]

and no other homology.  Its apparent total dimension two places the second
line in homological degree one, so it gives neither an underived rank-two
algebra nor a length-two submodule of `H_0`.

The only viable positive structure is therefore an independently proved,
strict filtered comparison whose associated-graded map is injective into
the actual cross quotient.  Since the target has total length one, proving
that comparison is already the final contradiction; it is not a consequence
of any standard multilevel operation.

## 1. The absolute rank obstruction

Let

\[
 R=\mathbf C[[t_1,\ldots,t_d]],\qquad \mathfrak m=(t_1,\ldots,t_d)
\]

be the completed local ring of the selected minimal circuit.  By Note 531,
the exponential residual ideal is `I_exp=m`.  For every finite
`R_N=R/m^(N+1)`-module `H_N`, put

\[
 B_N=R_N/(\operatorname {Fitt}_0(H_N)+I_N).
\]

Then `length_C(B_N)<=1`.

### Theorem 1.1 (residual rank obstruction)

Let `S` be a domain with a map to `C`, and let `Q` be finite flat of rank
two over `S`.  There is no monomorphism

\[
 Q\otimes_S\mathbf C\lhook\joinrel\longrightarrow B_N.  \tag{1.1}
\]

More generally, if `B` is a finite `S`-module whose generic rank is at most
one, there is no `S`-linear injection `Q -> B`.

### Proof

The source of (1.1) has complex dimension two and the target has dimension
at most one.  In the relative statement, tensor a hypothetical injection
with the fraction field of `S`; flatness of `Q` makes its generic dimension
two, while that of `B` is at most one. \(\square\)

Thus no local construction can produce (1.1) while all hypotheses of the
minimal-counterexample circuit remain true.  A global arithmetic theorem
may force (1.1), thereby proving the contradiction, but the injectivity must
be its substantive conclusion.

## 2. Connecting morphisms produce thickenings, not subobjects

The minimal algebraic model of two filtration levels is

\[
 A=k[[u]],\qquad Q=A/(u^2),\qquad B=A/(u).                \tag{2.1}
\]

The filtration `0 subset uQ subset Q` has

\[
 \operatorname {gr}Q\simeq k\oplus k,
\]

and the nonsplit sequence

\[
 0\longrightarrow k\mathbin{\mathop{\longrightarrow}^{u}}Q
 \longrightarrow k\longrightarrow0                     \tag{2.2}
\]

is the primitive generator of `Ext^1_A(k,k)`.  Nevertheless the natural
residual map is the surjection

\[
 Q\longrightarrow B,
\]

whose kernel is `uQ`.  There is no injection `Q -> B`: multiplication by
`u` is nonzero on `Q` and zero on `B`.

This is exactly the shape of a connecting morphism.  A short exact sequence
of filtered complexes gives a boundary between cohomology groups in adjacent
degrees.  It records the failure of a lift and may recover the class of
(2.2), but it supplies no reverse embedding of the middle module into its
residue.  For `k=F_p`, the coefficient Bockstein

\[
 0\longrightarrow k\longrightarrow \mathbf Z/p^2
 \longrightarrow k\longrightarrow0                     \tag{2.3}
\]

has the same defect: the second layer is the kernel of reduction, not a
second vector in the reduced target.

### Proposition 2.1 (strict associated-graded test)

Let `F` be a finite separated filtration on `Q` and `B`.  If a strict
filtered map `Q -> B` induces an injection on associated gradeds, then it is
injective and

\[
 \operatorname {length}Q\le \operatorname {length}B.     \tag{2.4}
\]

Consequently no strict two-level theta comparison can inject into the
simple-circuit cross quotient.

### Proof

For a nonzero kernel element choose its first nonzero associated-graded
class; graded injectivity gives a contradiction.  Summing the lengths of
the graded pieces gives (2.4). \(\square\)

This proposition identifies the only useful role of a multilevel
filtration: if one independently proves strict graded injectivity, the
contradiction is immediate.  The existence of connecting maps alone does
not prove that injectivity.

## 3. Two Yoneda classes do not fit in one length-two middle object

Let `(R,m,k)` be local.  Every extension

\[
 0\longrightarrow k\longrightarrow E\longrightarrow k
 \longrightarrow0                                        \tag{3.1}
\]

has length two but represents **one** vector in `Ext^1_R(k,k)`.  Even when

\[
 \operatorname {Ext}^1_R(k,k)\simeq
 (\mathfrak m/\mathfrak m^2)^*                            \tag{3.2}
\]

has dimension at least two, choosing a length-two `E` chooses only one
linear combination of those directions.

To package two independent classes in one extension one must instead use,
for example,

\[
 0\longrightarrow k^2\longrightarrow E\longrightarrow k
 \longrightarrow0
 \quad\text{or}\quad
 0\longrightarrow k\longrightarrow E\longrightarrow k^2
 \longrightarrow0,                                       \tag{3.3}
\]

and then `length(E)=3`.  Keeping two separate extensions by direct sum gives
length four.  Baer addition returns a length-two extension but replaces the
ordered pair by one sum and loses independence.

For `R=k[[u]]`, the nonzero class has `E=R/(u^2)`, so (2.1) is already the
smallest counterexample.  Any `R`-linear map `E -> k` factors through
`E/mE`, which is one-dimensional; it kills the socle
`mE`.  Thus an Ext construction can create the desired first-order
thickening, but cannot embed it in the reduced residual point.

This also corrects the interpretation of a rank-two spectral algebra `Q`.
Its two horizontal sheets are not automatically two Yoneda classes in one
length-two middle module.  A separate framing must attach the classes to the
sheets, and that framing still does not give residual incidence.

## 4. Theta/Frobenius filtrations stop at the same boundary

Katz's theta operator and the ordinary unit-root splitting, and Howe's
formal-torus action integrating theta, provide genuine coherent operations
on ordinary p-adic modular forms.  Frobenius cones and Hasse filtrations can
likewise produce exact triangles and Bockstein maps between successive
pages.  These are real theorems on the theta side.

They do not provide a theorem of type (1.1):

1. `U_p theta=p theta U_p` moves theta out of a fixed ordinary slope line;
2. a Hasse or augmentation filtration has associated gradeds supported on
   the special divisor, as in (2.1), while reduction forgets the upper
   layer;
3. a Bockstein induced by an exact triangle has codomain in the next
   cohomological degree or in `P/P^2`; it is not a monomorphism of its
   extension middle object into degree-zero residual functions; and
4. none of the cited theta/Frobenius constructions has the exponential
   circuit ring, its ideal `I_exp`, or its cross quotient as codomain.

Burns--Kurihara--Sano provide a useful model of the correct typing: their
Iwasawa Bockstein is induced by an exact triangle and lands in
`H^1(C_E) tensor P/P^2`.  It records a first augmentation derivative.  It
does not assert that the two-term extension object embeds into `H^0(C_E)`.
The current theta filtration would need an analogous construction first,
and then an additional circuit comparison; the Bockstein formalism itself
does not supply the latter.

Hence multilevel theta lifting may certify two arithmetic graded layers or
two first derivatives.  Interpreting those layers as two elements of the
actual circuit cross quotient is precisely the unsupported step.

## 5. Tor and derived intersection put the extra line in degree one

For the regular pair `(p,mu)` of Note 508,

\[
 \operatorname {Tor}_1^A(A/(p),A/(\mu))=0,
\]

although the primitive Yoneda class is nonzero.  Tor therefore misses the
known transmitter.

At the circuit point one has instead

\[
 \operatorname {Tor}_1^R(k,k)\simeq\mathfrak m/\mathfrak m^2, \tag{5.1}
\]

which can contain two independent tangent directions.  But the derived
self-intersection has

\[
 H_0(k\otimes_R^{\mathbf L}k)=k,
\]

and the natural augmentation to the ordinary intersection kills all
positive homological degrees.  Choosing a functional
`m/m^2 -> k` has rank at most one and is neither canonical
nor an injection on a two-dimensional subspace.

For the actual `d+1` circuit residuals, Note 516 gives the stronger exact
normal form

\[
 K_R(f_1,\ldots,f_{d+1})\simeq
 K_R(t_1,\ldots,t_d)\otimes_R K_R(0).                     \tag{5.2}
\]

Therefore

\[
 H_i(K_R(f))=
 \begin{cases}
 k,&i=0,1,\\
 0,&i\ne0,1.
 \end{cases}                                               \tag{5.3}
\]

The unique excess `H_1` line may receive one combination of theta classes.
It cannot receive two independent classes, and it is not a second copy
inside `H_0`.  Forgetting homological degree turns (5.3) into a misleading
two-dimensional vector space.  Taking the Euler characteristic cancels the
two lengths rather than proving `length(H_0)>=2`.

Thus a derived map from a rank-two source can hit `H_0 \oplus H_1`.
Only a t-exact map into `H_0` could prove the residual lower bound, and
Theorem 1.1 rules that out.

## 6. Conormal and normal-cone directions vanish under augmentation

For `I_exp=m`, the conormal space is

\[
 I_{\exp}/I_{\exp}^2=\mathfrak m/\mathfrak m^2.           \tag{6.1}
\]

It may contain the two independent initial forms requested in Note 537.
The conormal exact sequence is nevertheless a sequence of differentials;
it does not embed (6.1) into `R/m`.  Every element of
`m/m^2` maps to zero as a residual function.

Likewise the normal cone has coordinate algebra

\[
 \operatorname {gr}_{\mathfrak m}R
 \simeq\operatorname {Sym}_k(\mathfrak m/\mathfrak m^2). \tag{6.2}
\]

Its augmentation to the residual point is projection to degree zero and
kills every positive-degree conormal direction.  Truncating at degree one
produces the square-zero thickening
`k \oplus m/m^2`; it enlarges the target rather than
injecting that thickening into `k`.

This is the normal-cone version of (2.1).  Keeping the full Rees family can
remember a filtration and its specialization.  Taking the normal cone or
its augmentation cannot provide residual incidence.

## 7. The only viable positive criterion

Let `S` be a common arithmetic base and let `Q` be the rank-two finite-flat
horizontal algebra supplied by two theta sheets.  Let `B_S` be a coherent
candidate whose complex fibre is the actual cross quotient.  A sufficient
comparison theorem would consist of:

1. a finite separated filtration on `Q` and `B_S`;
2. an `S`-linear filtered morphism `rho:Q -> B_S`;
3. after base change to `C`, strictness of `rho_C` and injectivity of every
   `gr^i(rho_C)` (integrally, flat graded cokernels are one sufficient way
   to make injectivity survive base change); and
4. identification after complex base change of `B_S` with
   `R_N/(Fitt_0(H_N)+I_N)`.

By Proposition 2.1, clauses 1--3 make `rho_C` injective.  Clause 4 and Note
531 then contradict Theorem 1.1.  This is a correct conditional proof.

It is also the sharp boundary of the standard methods.  A connecting map or
Bockstein might propose the graded components in clause 1.  An integral
theta/Frobenius theory might construct `Q`.  A conormal or derived model
might name possible target directions.  None proves clause 3, and the local
counterexamples above show that clause 3 is false for the canonical
reduction, augmentation, truncation, and derived-to-underived maps.

One can avoid the no-go only by changing the geometric endpoint: for a
nonsimple circuit the actual residual quotient may have length at least two,
or an arithmetic deformation may have a rank-two fibre before specializing
to the simple complex point.  Flat conservation of rank across that final
specialization would itself contradict simplicity.  It cannot be assumed.

## 8. Verdict for the Ax route

`NO-GO FOR FORMAL MULTILEVEL INCIDENCE`.  Multilevel theta lifting can
retain arithmetic layers, and Bockstein or Ext classes can prove that those
layers are nonsplit.  Tor, conormal, and normal-cone constructions can expose
several tangent directions.  Derived intersection can retain one additional
simple-circuit excess line.  None converts those data into a rank-two
subobject of the actual degree-zero cross quotient.

The next legal target is not another local boundary operation.  It is a
global, integral, strict comparison theorem satisfying the four clauses of
Section 7.  Its graded injectivity must come from independent arithmetic or
motivic structure, not from the existence of the filtration.  Proving it
would already contradict the reduced minimal circuit and close the Ax step.
