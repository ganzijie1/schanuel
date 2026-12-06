# Cartier, Artin--Hasse, and Dwork do not amplify the same circuit minor

## Status

`FIXED-PLACE AUDIT / EXACT FORMULAS / NATURAL-OPERATION NO-GO`.

Let a minimal circuit be spread out on a normal arithmetic model and let
`M_I` be one fixed maximal minor of its logarithmic differential matrix

\[
 \omega_i=d\log y_i-dx_i.                                \tag{0.1}
\]

At a good height-one place above `p`, the standard Cartier,
de Rham--Witt, Artin--Hasse, and rank-one Dwork operations do not produce a
family

\[
 \Delta_N=u_NM_I,
 \qquad \sup_N v_p(u_N)<\infty,
 \qquad v_p(\Delta_N)\longrightarrow\infty.              \tag{0.2}
\]

There are exactly three natural outcomes in the calculations below.

1. Normalized Cartier/Witt Frobenius and multiplicative splitting gauges
   act by units on the relevant logarithmic determinant line.
2. Unnormalized Frobenius supplies `p^(Nd)`, but this is precisely the
   degree-`d` Tate factor and appears inside `u_N`; its valuation is not
   bounded.
3. A connection gauge adds a logarithmic gauge term. It generally changes
   `M_I` into a different minor rather than multiplying the same one.

Thus these operations can detect reduction rank, provide a coefficient
object, or change a presentation. They do not give the fixed-minor
amplification required by Note 543. This is a no-go for the standard
rank-one operations, not for every possible positive-slope crystalline or
higher-extension construction.

## 1. Arithmetic model and the correctly typed target

Let `A` be a normal finitely generated domain over `Z`, let `v` be a
height-one valuation above `p`, and shrink the smooth locus of an
irreducible model `W/A`. Write `d=dim(W/A)` and choose a local frame
`eta_1,...,eta_d` of `Omega^1_(W/A)`. For `I={i_1,...,i_d}`, define

\[
 \omega_{i_1}\wedge\cdots\wedge\omega_{i_d}
 =M_I\,\eta_1\wedge\cdots\wedge\eta_d.                 \tag{1.1}
\]

Changing the frame multiplies `M_I` by a unit. Hence its divisorial
valuation is well defined once the differential lattice is fixed.

The fixed-place alternative of Note 543 needs all levels to measure this
same element in this same lattice. An identity

\[
 \Delta_N=p^{a_N}M_I,\qquad a_N\to\infty               \tag{1.2}
\]

does not satisfy that criterion: the whole growth is already in the
comparison factor. Likewise, a determinant made from transformed forms
`omega_i+dh_i` is not a transform of `M_I` unless a separate identity proves
that its wedge is a bounded unit times (1.1).

## 2. Cartier removes the additive differential

Reduce on the smooth special fibre `W_k`, with `k` perfect of
characteristic `p`. On closed one-forms the Cartier operator satisfies

\[
 C(df)=0,\qquad C(d\log g)=d\log g,\qquad
 C(\alpha\wedge\beta)=C(\alpha)\wedge C(\beta),         \tag{2.1}
\]

with the usual inverse-Frobenius semilinearity and Frobenius-twist typing.
Since every form in (0.1) is closed,

\[
 \boxed{C(\bar\omega_i)=d\log\bar y_i}.                 \tag{2.2}
\]

Consequently Cartier sends a circuit wedge to the toric wedge

\[
 C(\bar\omega_{i_1}\wedge\cdots\wedge\bar\omega_{i_d})
 =d\log\bar y_{i_1}\wedge\cdots\wedge d\log\bar y_{i_d}.
                                                               \tag{2.3}
\]

This is generally not a scalar multiple of the original wedge: the terms
containing one or more `dx_i` have been deleted. The useful identity
`C(dlog y)=dlog y` is therefore not an amplification identity for
`dlog y-dx`.

### Small model 2.4 (Cartier can destroy divisibility)

Over `Z_p`, let `W=A^1` with parameter `t` and

\[
 x=(1+p)t,\qquad y=1+t.
\]

At `t=0`,

\[
 \omega=\left(\frac1{1+t}-(1+p)\right)dt,\qquad
 M=\omega(\partial_t)|_0=-p.                             \tag{2.4}
\]

After reduction,

\[
 \bar\omega=d\log(1+t)-dt=-\frac{t}{1+t}dt,\qquad
 C(\bar\omega)=d\log(1+t),                              \tag{2.5}
\]

whose coefficient at the origin is `1`. Cartier changes a `p`-divisible
minor into a unit. In particular, it neither preserves the valuation of
`M` nor produces `uM` for a canonical scalar `u`.

Replacing `1+p` by any `c` gives `M=1-c` but the Cartier value remains `1`.
This one-parameter family rules out a universal scalar relation even before
iteration.

## 3. Frobenius gives only the Tate factor

For a Frobenius lift `Phi`, geometric pullback in degree one is divisible by
`p`. On a Teichmuller logarithm,

\[
 \Phi^*(d\log y)=d\log(y^p)=p\,d\log y.                 \tag{3.1}
\]

The normalized de Rham--Witt Frobenius divides out this degree-one factor:

\[
 F(d\log[y])=d\log[y],\qquad \Phi=pF
 \quad\hbox{in degree one}.                              \tag{3.2}
\]

On a `d`-fold wedge the unnormalized factor is `p^d`. Thus, whenever a
Frobenius-stable cofactor line really is identified with itself,

\[
 \Phi^{N*}(M_I\eta)=p^{Nd}F^N(M_I\eta).                 \tag{3.3}
\]

The normalized factor is a unit on an ordinary logarithmic line; the
unnormalized factor has valuation `Nd` and belongs entirely to `u_N`.
Neither alternative satisfies (0.2).

### Small model 3.4 (the apparent gain equals the comparison factor)

Let

\[
 x=c t,\qquad y=1+t,\qquad
 \phi(t)=(1+t)^p-1.
\]

This is the standard Frobenius lift in the multiplicative coordinate. At
the origin `M=1-c`, while

\[
 (\phi^{N})^*\omega|_0=p^N(1-c)dt.                      \tag{3.4}
\]

Hence `Delta_N=p^N M` exactly. The valuation grows only because
`u_N=p^N`; after divided Frobenius it is constant. Taking products of `d`
such coordinates gives exactly `p^(Nd)M_I`.

Verschiebung does not repair this: after inverting `p`, `V^N=p^NF^{-N}`.
Its apparent gain is the index of the rescaled Witt lattice.

## 4. Artin--Hasse is an integral unit-root coordinate

The Artin--Hasse exponential is

\[
 E_p(T)=\exp\left(\sum_{r\ge0}\frac{T^{p^r}}{p^r}\right)
 \in1+T\mathbb Z_p[[T]],                                 \tag{4.1}
\]

and satisfies

\[
 \frac{E_p(T)^p}{E_p(T^p)}=\exp(pT).                    \tag{4.2}
\]

Its logarithmic differential is

\[
 d\log E_p(T)=\sum_{r\ge0}T^{p^r-1}dT.                 \tag{4.3}
\]

Modulo `p`, Cartier deletes the first exact term `dT` and shifts all
remaining terms down one Frobenius level. Equivalently, by (2.1),

\[
 C(d\log\bar E_p(T))=d\log\bar E_p(T).                  \tag{4.4}
\]

Thus the Artin--Hasse logarithm is itself a unit-root direction. It does not
carry growing positive slope.

There are two possible ways to insert it into the circuit calculation, and
neither gives (0.2).

1. Multiplying a residual equation `f_i` by a unit `E_p(h)` leaves its
   differential at a zero equal to `E_p(h(p))df_i`. Maximal minors change by
   units only.
2. Gauging a rank-one connection by `E_p(h)` changes its connection form by
   `dlog E_p(h)`. This is an additive logarithmic gauge change of the rows and generally
   produces a different minor.

For example, on `A^1`, adding `dlog E_p(t)` changes the coefficient of
`(dlog(1+t)-c dt)|_0` from `1-c` to `2-c`. By varying `c`, no scalar
independent of the circuit can relate the two coefficients.

## 5. Dwork splitting multipliers are units, not minor amplifiers

Fix `pi` with `pi^(p-1)=-p`. In the elementary rank-one normalization used
in Note 522, the Dwork Frobenius multiplier is

\[
 \theta(T)=\exp\bigl(\pi(T-T^p)\bigr),\qquad \theta(0)=1. \tag{5.1}
\]

Its iterated product telescopes:

\[
 \prod_{j=0}^{N-1}\theta(T^{p^j})
 =\exp\bigl(\pi(T-T^{p^N})\bigr).                        \tag{5.2}
\]

At `T=0` every multiplier is a unit with value `1`, and

\[
 d\log\left(\prod_{j=0}^{N-1}\theta(T^{p^j})\right)\bigg|_{T=0}
 =\pi\,dT,                                                \tag{5.3}
\]

independent of `N`. There is no accumulating `N/(p-1)` valuation.

In the integral Artin--Hasse normalization one chooses

\[
 \theta_\infty(T)=E_p(\gamma T),\qquad
 v_p(\gamma)=\frac1{p-1},                                \tag{5.4}
\]

with the usual Dwork condition on `gamma`. Again `theta_infty` has constant
term one. Products over Frobenius conjugates provide the splitting function
for the additive character and the overconvergent coefficient object, but
they remain multiplicative units. Their coefficient valuations produce
nuclearity estimates, not a scalar identity with the circuit minor.

If the Dwork multiplier is used as a change of frame, a full determinant
changes by a unit. If its logarithmic derivative is inserted as a row, the
row is gauge-dependent and the resulting determinant is not `M_I`. Finally,
the fixed factor `pi` belongs to the chosen ramified coefficient object; it
does not accumulate in (5.2), and changing the Dwork lattice by powers of
`pi` changes the comparison index by the same amount.

## 6. Fixed-place classification

### THEOREM 6.1 (standard rank-one operations do not satisfy `(0.2)`)

Start with the differential lattice and fixed maximal minor (1.1). Build
`Delta_N` using finite compositions of the following standard operations:

- Cartier or normalized de Rham--Witt Frobenius on logarithmic forms;
- geometric Frobenius pullback and Verschiebung with their natural lattices;
- multiplication of residual equations or rank-one frames by
  Artin--Hasse/Dwork splitting units;
- rank-one connection gauges by those units.

If every `Delta_N` is canonically identified with the same cofactor line as
`M_I`, then either

\[
 v_p(\Delta_N)-v_p(M_I)=O(1),                            \tag{6.1}
\]

or the difference is exactly the accumulated Tate, ramification, or lattice
index and therefore equals `v_p(u_N)`. If a connection gauge contributes a
nontrivial logarithmic term, no canonical factorization `Delta_N=u_NM_I` exists in
general.

### Proof

Equations (2.1)--(2.3) classify Cartier: it either preserves a pure
logarithmic unit-root line or changes the circuit wedge by deleting exact
terms. Equations (3.1)--(3.3) classify Frobenius and Verschiebung: all
positive valuation is the degree-wise Tate or lattice factor. Equations
(4.1)--(4.4) show that Artin--Hasse multiplication is by an integral unit and
that its logarithmic differential is unit-root. Equations (5.1)--(5.4) give
the same alternatives for Dwork splitting. Determinants multiply the scalar
comparison factors by their ranks, so no additional source of valuation
remains. \(\square\)

The theorem is deliberately limited to these operations with their standard
lattices. A nontrivial extension, a positive-slope quotient, or a
nonseparable coupling to another arithmetic object is outside its scope.

## 7. Consequence for the Schanuel program

The fixed-place route of Notes 543 and 547 cannot be closed by repeatedly applying
Cartier, Artin--Hasse, or a rank-one Dwork splitting function to the
logarithmic residual rows. The formulas give

\[
 \begin{array}{c|c}
 \text{operation}&\text{effect on the fixed circuit minor}\\ \hline
 C&d\log y-dx\mapsto d\log y\quad\text{(different minor)}\\
 F_{\rm Witt}&\text{unit-root on a preserved }d\log\text{ line}\\
 \Phi^N&p^{Nd}\times\text{normalized transform}\\
 E_p,\theta&\text{unit frame change or logarithmic gauge term}.
 \end{array}                                             \tag{7.1}
\]

A viable fixed-place construction must therefore add an object with all of
the following properties:

1. a canonical integral lattice independent of level;
2. positive slope after the natural Tate normalization;
3. a bounded-unit factorization back to the same `M_I`, not merely to a
   toric, gauge-shifted, or auxiliary determinant;
4. compatibility with the selected complex exponential residual.

No standard rank-one Cartier/Artin--Hasse/Dwork object supplies these four
properties. The smallest remaining possibility is a genuinely nonsplit
higher extension or cross-object operator whose positive slope survives
normalization and whose comparison map is already defined on the circuit
cofactor line.
