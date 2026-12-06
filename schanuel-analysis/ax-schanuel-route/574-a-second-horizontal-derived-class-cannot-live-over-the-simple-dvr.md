# A second horizontal derived class cannot live over the simple DVR

## Status

`COMPLETE DVR CLASSIFICATION / EXT2 NO-GO / THETA--KUMMER COMPOSITE AUDIT`.

Let

\[
                         A=\mathbb C[[t]],\qquad I_{\exp}=(t).       \tag{0.1}
\]

This is the one-dimensional local model supplied by the simple ternary
wedge, and it is also the restriction of the full simple-circuit identity
`I_exp=m` to a smooth curve.  The question is whether a minimal perfect
complex, an `Ext^2` class, or a Massey differential can produce

\[
 \operatorname {length}_\mathbb C
 A/(I_{\exp}+\operatorname {Fitt}_0H)\ge2                 \tag{0.2}
\]

without merely replacing `(t)` by the Rees power `(t^2)`.

The answer over `A` is **no**.  There is no missing complex to find:

1. every perfect complex over the DVR splits into elementary two-term
   `t^e` blocks and free shifts;
2. `Ext_A^i(k,k)=0` for `i>=2`;
3. every ordinary cross-Fitting quotient with `I_exp=(t)` has length zero
   or one; and
4. a theta Bockstein and a Kummer class can form a nonzero `Ext^2` only
   before the vertical parameter is removed.  Their composite is
   vertical--horizontal, not a second horizontal incidence.

## 1. Exact necessary-and-sufficient cross-Fitting criterion

Let `H` be a finite `A`-module and put `J=Fitt_0(H)`.  Since every ideal of
`A` is principal, write `J=(t^e)` for `e>=0`, with `e=0` meaning `J=A`, or
write `J=0`.

### Theorem 1.1

\[
 \operatorname {length}_\mathbb C A/(J+(t))
 =\begin{cases}
 0,&H=0,\\
 1,&H\ne0.
 \end{cases}                                             \tag{1.1}
\]

In particular, (0.2) is impossible for every finite `A`-module.

### Proof

Fitting ideals commute with base change.  Hence

\[
 \frac{J+(t)}{(t)}
 =\operatorname {Fitt}_{0,k}(H\otimes_Ak),
 \qquad k=A/(t)=\mathbb C.                               \tag{1.2}
\]

The zeroth Fitting ideal of a finite-dimensional `k`-vector space is `k`
when the vector space is zero and is zero otherwise.  Thus the quotient of
`k` by (1.2) has dimension zero or one.  This proves (1.1). `QED`

The general necessary-and-sufficient statement is equally short.  For a
Noetherian local ring `B`, an ideal `I`, and a finite module `H`, put
`S=B/I` and `bar J=Fitt_0(H)S`.  Then

\[
 \boxed{
 \operatorname {length}_B B/(I+\operatorname {Fitt}_0H)\ge2
 \iff
 \operatorname {length}_S S/\bar J\ge2.}                \tag{1.3}
\]

For the actual circuit, `S=A/I_exp=k`, so the right side cannot occur.
Any proposed construction claiming (0.2) must therefore have changed the
base, changed `I_exp`, or failed strict base change.

## 2. Every perfect complex over the DVR is elementary

The ring `A` is a PID and a regular local ring of global dimension one.
Smith reduction of every differential, followed by cancellation of unit
pivots, gives the following classification.

### Theorem 2.1

Every bounded perfect complex over `A` is isomorphic in `D^b(A)` to a finite
direct sum of shifts of

\[
 A,\qquad
 K(e)=[A\mathbin{\mathop{\longrightarrow}^{t^e}}A],\quad e\ge1.   \tag{2.1}
\]

The only torsion cohomology blocks are `A/(t^e)`.  Consequently every
Fitting factor produced from cohomology is a power of `(t)`.

This completely separates the possible appearances of the number two.

* Two copies of `A/(t)` have total fibre dimension two, but
  `Fitt_0((A/(t))^2)=(t^2)` and the cross quotient is still `A/(t)`.
* One block `A/(t^2)` has length two, but it is exactly the Rees thickening
  `(t^2)` and again gives cross length one after adding `I_exp`.
* A higher Fitting ideal can recover `(t)`, but then it discards the repeated
  multiplicity and still has cross length one.

Thus neither amplitude, repeated summands, nor a longer Smith block creates
a second horizontal incidence.

## 3. There is no `Ext^2` or Massey escape over `A`

The residue field has the length-one free resolution

\[
                         0\longrightarrow A
                 \mathbin{\mathop{\longrightarrow}^{t}}A
                 \longrightarrow k\longrightarrow0.     \tag{3.1}
\]

Therefore

\[
 \operatorname {Ext}_A^0(k,k)=k,\qquad
 \operatorname {Ext}_A^1(k,k)=k,\qquad
 \operatorname {Ext}_A^i(k,k)=0\quad(i\ge2).             \tag{3.2}
\]

The Yoneda square of the unique horizontal `Ext^1` direction is zero.  A
triple Massey product of degree-one classes would land in `Ext^2`, so it is
also zero whenever defined.  More generally, the derived endomorphism
algebra of `k` over a regular local ring is the exterior algebra on the
cotangent space; here that cotangent space has dimension one.

It is important not to confuse derived fibre size with (0.2).  For example,

\[
 A/(t)\otimes_A^{\mathbf L}k
 \simeq k\oplus k[1]                                    \tag{3.3}
\]

has total Betti dimension two.  Nevertheless its support ideal is `(t)` and
its cross-Fitting quotient has length one.  Counting both terms of (3.3) as
two horizontal incidences would count the same equation and its Tor shadow
twice.

## 4. What a genuinely larger base can and cannot do

The smallest regular local ring admitting a nonzero `Ext^2` of the residue
field is

\[
                         B=\mathbb C[[t,u]].              \tag{4.1}
\]

Here

\[
 \operatorname {Ext}_B^*(k,k)
 \simeq\bigwedge^*\langle dt^*,du^*\rangle,\qquad
 \operatorname {Ext}_B^2(k,k)=k(dt^*\wedge du^*).        \tag{4.2}
\]

For degree-one classes `a,b`, their Yoneda product is nonzero if and only if
their cotangent symbols are linearly independent.  The minimal perfect
complex carrying it is the length-two Koszul complex

\[
 K_B(t,u):\quad
 0\longrightarrow B
 \mathbin{\mathop{\longrightarrow}^{(-u,t)}}B^2
 \mathbin{\mathop{\longrightarrow}^{(t,u)}}B
 \longrightarrow0.                                      \tag{4.3}
\]

This nonzero `Ext^2` still does **not** give cross length two.  Two independent
reduced incidences meet transversely:

\[
                         \operatorname {length}B/(t,u)=1. \tag{4.4}
\]

If `I=(t)` and `J=(g)`, then

\[
 \operatorname {length}B/(I+J)\ge2
 \iff
 2\le\operatorname {ord}_u g(0,u)<\infty.                \tag{4.5}
\]

Thus length at least two means tangency or a nonreduced second incidence,
not merely an independent `Ext^1` direction.  The model `J=(u^2)` achieves
length two.  Its minimal perfect realization is `K_B(t,u^2)`, but the first
cotangent symbol of `u^2` is zero.  It is a genuine
second-coordinate thickening only if `u` survives in the actual horizontal
base; after a map `B->A` sending `u` to a multiple of `t`, it becomes zero,
`(t)`, or a Rees power `(t^e)`.

Equations (4.2)--(4.5) give the precise two separate requirements for a
derived proposal over a larger comparison base:

1. **depth two:** two extension symbols survive independently in the
   horizontal cotangent space; and
2. **cross multiplicity two:** after quotienting by `I_exp`, the returned
   second equation has order at least two in a surviving horizontal
   parameter.

Depth two is neither necessary nor sufficient for the second condition.
Over the actual `A`, neither condition can hold.

## 5. Arithmetic theta Bockstein times Kummer

Before passage to the complex horizontal fibre, the natural arithmetic
local model is

\[
                         \Lambda=\mathcal O[[t]],
 \qquad \mathfrak n=(p,t).                               \tag{5.1}
\]

Modulo `(p,t)`, one has

\[
 \operatorname {Ext}_\Lambda^1(k,k)
       =k\langle\beta_p,\kappa_t\rangle,\qquad
 \operatorname {Ext}_\Lambda^2(k,k)
       =k\langle\beta_p\wedge\kappa_t\rangle.           \tag{5.2}
\]

The theta Bockstein may supply the vertical symbol `beta_p`, while the
Kummer residual supplies the horizontal symbol `kappa_t`.  Their Yoneda
product can therefore be nonzero in the arithmetic closed fibre.  However,

\[
                         \beta_p\wedge\kappa_t            \tag{5.3}
\]

is a vertical--horizontal intersection supported on `(p,t)`.  After
inverting `p`, or after strictly removing the vertical torsion cone and
base-changing to `A=C[[t]]`, `beta_p` vanishes and (5.3) maps to
`Ext_A^2(k,k)=0`.

There are only three possible variants.

### 5.1 The theta class is purely vertical

Then (5.3) may be a valid arithmetic `p^2` or Bockstein block, but its second
direction is lost in the characteristic-zero horizontal quotient.  It
cannot contribute to (0.2).

### 5.2 The theta class returns to the same horizontal residual

Its cotangent symbol is a scalar multiple of `kappa_t`.  The wedge of the
two symbols is zero.  Repeating the block gives `(t^2)` or two copies of
`A/(t)`, exactly the two cases of Section 2.

### 5.3 The theta class uses an external horizontal parameter

Call that parameter `u`.  A nonzero horizontal `Ext^2` requires a strict
coefficient correspondence whose cotangent map sends `du` to a direction
independent of `dt`.  No such direction exists in `A`.  Under every map to
the actual circuit DVR, `du` becomes proportional to `dt`, so the `Ext^2`
class dies.  Retaining `u` changes the base and no longer proves a statement
about the original circuit ring.

Thus theta Bockstein plus the Kummer class supplies at most a mixed
vertical--horizontal `Ext^2`, not the required second horizontal incidence.

## 6. A Massey correction does not repair the return

One might try to let the first Yoneda product vanish and use a triple Massey
product to record a secondary horizontal class.  This fails in both natural
targets.

1. Over `A`, the target group `Ext_A^2(k,k)` is zero.
2. Over the regular two-parameter ring `B`, the Koszul endomorphism algebra
   is formal.  Its higher Massey products carry no information beyond the
   exterior products in (4.2).

A nonzero secondary Massey class therefore requires a nonregular or
nonformal depth-two mixed extension.  Even if such an auxiliary object is
constructed, a strict return to `A` sends its degree-two horizontal symbol
to zero.  If the return remembers only a quadratic scalar equation, that
equation is a power `(t^e)` and falls back into the Rees classification of
Section 2.

## 7. Exact criterion for any proposed escape

Let `B` be an auxiliary arithmetic or theta base, let `P_B` be a filtered
perfect complex, and let `H_B` be its declared horizontal subquotient.  A
comparison with the circuit is strict only if, after removing vertical and
scalar comparison cones,

\[
 H_A\simeq H_B\otimes_B^{\mathbf L}A
 \quad\text{is concentrated in degree zero, and}\quad
 \operatorname {Fitt}_{0,A}(H_A)
   =\operatorname {Fitt}_{0,B}(H_B)A.                    \tag{7.1}
\]

Put `J_A=Fitt_(0,A)(H_A)`.  The exact necessary-and-sufficient condition for
success on the actual circuit is

\[
 \boxed{
 \operatorname {length}_\mathbb C A/((t)+J_A)\ge2.}      \tag{7.2}
\]

By Theorem 1.1, no `H_A` satisfying (7.1) can satisfy (7.2).  This is the
complete answer; an auxiliary length or an auxiliary `Ext^2` class is not a
substitute for (7.2).

If one deliberately changes the horizontal target to
`B=C[[t,u]]`, the corresponding necessary-and-sufficient numerical condition
for `I=(t)` and a principal returned incidence `J=(g)` is (4.5):

\[
 2\le\operatorname {ord}_u g(0,u)<\infty.                \tag{7.3}
\]

To exclude a disguised Rees power, one must additionally verify that `u`
is an actual second horizontal coordinate and that `g(0,u)` is not obtained
by substituting `u=t^a` into a power of the original residual.  A strict map
back to `A` cannot preserve two independent cotangent directions because

\[
                         \dim_\mathbb C\mathfrak m_A/\mathfrak m_A^2=1. \tag{7.4}
\]

Therefore a claimed success must change or contradict the already proved
identity `I_exp=(t)`, rather than refine its derived intersection.

## 8. Verdict

`PROVED`: no perfect complex over `C[[t]]` can give ordinary cross-Fitting
length at least two against `I_exp=(t)`.  Every torsion block is `A/(t^e)`,
and every repeated construction is a fixed simple factor or a Rees power.

`PROVED`: `Ext_A^2(k,k)=0`; derived fibre dimension two and ordinary
cross-length two are different invariants.  A nonzero depth-two Koszul class
requires two horizontal parameters, and a transverse pair still has
intersection length one.

`PROVED`: theta Bockstein and Kummer can form a nonzero arithmetic
vertical--horizontal `Ext^2` over `O[[t]]`, but it vanishes after the strict
horizontal characteristic-zero return.  Returning theta to the same
horizontal direction gives zero exterior product or `(t^2)` Rees content.

`OPEN ONLY AFTER CHANGING THE TARGET`: a nonformal depth-two object with an
extra horizontal parameter and a strict coefficient correspondence that
does not collapse on the actual circuit.  The present simple circuit has no
room for that parameter.
