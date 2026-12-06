# Localization transgression does not turn the base K2 class into a pointwise normal function

## Status

`EXACT LOCALIZATION LEDGER / PATH-TORSOR NO-GO`.
Let `j:U->Bbar` be the open cofactor curve, with reduced boundary
`i:D->Bbar`, and let

\[
                 \Xi\in H_{\mathcal M}^2(U,\mathbb Z(2)).          \tag{0.1}
\]

For the rational mixed symbol of Note 577, first clear the denominator `2`;
all conclusions may then be tensored with `Q`.

Motivic localization sends `Xi` to its tame symbols in
`H_M^1(D,Z(1))`. Deligne localization sends its regulator to the logarithms
of the same tame symbols. Killing those boundary classes allows an extension
to `Bbar`; choosing null-homotopies at `D` further gives boundary
rigidification data in `H_D^2(Bbar,D;Z(2))`. Neither operation lowers the
cohomological degree or creates a moving pointwise value.

Integrating a local regulator representative from an arithmetic base point
does lower degree analytically. It gives a path torsor and, after the
correction of Note 577, has derivative `-R nu`. Its monodromy consists of the
periods of the original degree-two Deligne class. Unless all those periods
are Tate-integral, it does not descend to a single-valued
`H_D^1(point,Z(2))`-valued function. If they are all integral, the original
Deligne class is already zero; a null-homotopy then fixes a primitive only up
to its endpoint-independent constant, and its critical value at `b_0` is
still not forced to vanish.

## 1. Motivic localization and the tame symbol

Purity for the codimension-one immersion `i:D->Bbar` gives the localization
triangle

\[
 R\Gamma_{\mathcal M}(Bbar,\mathbb Z(2))
 \longrightarrow R\Gamma_{\mathcal M}(U,\mathbb Z(2))
 \longrightarrow R\Gamma_{\mathcal M}(D,\mathbb Z(1))[-1]
 \overset{+1}{\longrightarrow}.                            \tag{1.1}
\]

In the relevant degrees its long exact sequence is

\[
 0\longrightarrow H_{\mathcal M}^2(Bbar,\mathbb Z(2))
 \longrightarrow H_{\mathcal M}^2(U,\mathbb Z(2))
 \overset{\partial_{\mathcal M}}\longrightarrow
 H_{\mathcal M}^1(D,\mathbb Z(1))
 \longrightarrow H_{\mathcal M}^3(Bbar,\mathbb Z(2)).      \tag{1.2}
\]

Here `H_M^0(D,Z(1))=0` and

\[
 H_{\mathcal M}^1(D,\mathbb Z(1))
       =\bigoplus_{d\in D}\kappa(d)^*.                     \tag{1.3}
\]

For a symbol `{f,g}`, the component at `d` is the tame symbol

\[
 \partial_d\{f,g\}
 =(-1)^{v_d(f)v_d(g)}
   \frac{f^{v_d(g)}}{g^{v_d(f)}}(d).                       \tag{1.4}
\]

Thus `Xi` extends motivically to `Bbar` if and only if its complete tame
symbol class vanishes. A chain-level **motivic** null-homotopy of the boundary
can exist only when (1.3) is zero as a motivic class. Choosing a complex
logarithm of a nontrivial element of `kappa(d)^*` is not such a null-homotopy;
it is only a choice in one realization.

When `partial_M Xi=0`, exactness produces a lift

\[
                 \overline\Xi\in H_{\mathcal M}^2(Bbar,\mathbb Z(2)). \tag{1.5}
\]

The lift is not a degree-one value. It is another degree-two global class.

## 2. Deligne localization has the same degree ledger

Regulator compatibility with localization gives the commutative square

\[
\begin{array}{ccc}
H_{\mathcal M}^2(U,\mathbb Z(2))&\xrightarrow{\partial_{\mathcal M}}&
H_{\mathcal M}^1(D,\mathbb Z(1))\\
\downarrow r_{\mathcal D}&&\downarrow r_{\mathcal D}\\
H_{\mathcal D}^2(U,\mathbb Z(2))&\xrightarrow{\partial_{\mathcal D}}&
H_{\mathcal D}^1(D,\mathbb Z(1)).
\end{array}                                                   \tag{2.1}
\]

Put `Z(q)=(2 pi i)^q Z`. For a point,

\[
 H_{\mathcal D}^1(point,\mathbb Z(q))=\mathbb C/\mathbb Z(q),
 \qquad H_{\mathcal D}^{m}(point,\mathbb Z(q))=0\quad(m\ge2). \tag{2.2}
\]

For the compact connected curve `Bbar`, the Deligne exact sequence gives

\[
\begin{aligned}
H_{\mathcal D}^1(Bbar,\mathbb Z(2))&=\mathbb C/\mathbb Z(2),\\
H_{\mathcal D}^2(Bbar,\mathbb Z(2))
 &=H^1(Bbar,\mathbb C)/H^1(Bbar,\mathbb Z(2)),\\
H_{\mathcal D}^3(Bbar,\mathbb Z(2))&=\mathbb C/\mathbb Z(2).
\end{aligned}                                                   \tag{2.3}
\]

Consequently Deligne localization reads

\[
 0\to H_{\mathcal D}^2(Bbar,\mathbb Z(2))
 \to H_{\mathcal D}^2(U,\mathbb Z(2))
 \overset{\partial_{\mathcal D}}\longrightarrow
 \bigoplus_{d\in D}\mathbb C/\mathbb Z(1)
 \overset{\sum(2\pi i)}\longrightarrow
 \mathbb C/\mathbb Z(2).                                  \tag{2.4}
\]

The component of `partial_D r_D{f,g}` is the `K_1` regulator of (1.4),
namely its logarithm modulo `2 pi i Z`. The last map is the sum of the Gysin
maps; its vanishing is the Deligne form of global reciprocity.

Equation (2.4) confirms that boundary cancellation permits an absolute
degree-two lift. It contains no map to a degree-one value at a moving point.

## 3. The relative pair is boundary rigidification, not a path space

Define relative Deligne cohomology by

\[
 R\Gamma_{\mathcal D}(Bbar,D;\mathbb Z(2))
 :=\operatorname {Cone}\bigl(R\Gamma_{\mathcal D}(Bbar,\mathbb Z(2))
 \to R\Gamma_{\mathcal D}(D,\mathbb Z(2))\bigr)[-1].       \tag{3.1}
\]

Its long exact sequence, together with (2.2)--(2.3), gives the short exact
sequence

\[
 0\longrightarrow
 \frac{(\mathbb C/\mathbb Z(2))^D}{\Delta(\mathbb C/\mathbb Z(2))}
 \longrightarrow H_{\mathcal D}^2(Bbar,D;\mathbb Z(2))
 \longrightarrow H_{\mathcal D}^2(Bbar,\mathbb Z(2))
\longrightarrow0.                                        \tag{3.2}
\]

For nonempty `D`, the adjacent groups are

\[
 H_{\mathcal D}^1(Bbar,D;\mathbb Z(2))=0,
 \qquad
 H_{\mathcal D}^3(Bbar,D;\mathbb Z(2))
       \simeq\mathbb C/\mathbb Z(2).                       \tag{3.3}
\]

Indeed, the map in degree one is the injective diagonal map
`C/Z(2)->(C/Z(2))^D`, while `H_D^2(D,Z(2))` and
`H_D^3(D,Z(2))` vanish. In particular, the relative pair has no hidden
degree-one class available for a moving value.

Thus a relative lift of `r_D(overline Xi)` consists of the absolute class
plus trivializations at the fixed points of `D`, modulo one common constant.
These are boundary rigidifications. The pair `(Bbar,D)` is the compactly
supported geometry of `U`; it is not the moving pair `(U,{b_*,b})` and does
not contain a path from an anchor to a variable endpoint.

This separates two operations that are often conflated:

* localization uses purity and sends a degree-two open class to degree-one
  tame-symbol data with the Tate twist lowered by one;
* relative cohomology of `(Bbar,D)` keeps twist `2` and records choices of
  trivialization on the fixed boundary.

Neither operation is a canonical degree-lowering evaluation at `b`.

## 4. Moving-endpoint transgression gives a path torsor

Now assume all motivic and correction gates have been solved and let `eta`
be a global realization representative whose local expression is

\[
                         \eta=-R\nu.                       \tag{4.1}
\]

Fix an arithmetic point or tangential base point `b_*` and a null-homotopy
there. For a path `gamma:b_*->b`, define

\[
                         s_\gamma(b)=\int_\gamma\eta.       \tag{4.2}
\]

On a simply connected chart,

\[
                         ds_\gamma=\eta=-R\nu.             \tag{4.3}
\]

So localization plus a path construction can reproduce the desired
**derivative**. This is the maximal positive statement.

If `gamma'` is another path, then

\[
 s_{\gamma'}(b)-s_\gamma(b)=\oint_{\gamma'\gamma^{-1}}\eta. \tag{4.4}
\]

The right side is a period of the original class in
`H_D^2(U,Z(2))`. Therefore (4.2) is naturally an affine path torsor with
regulator-period translations. It descends to a single-valued map

\[
                         s:U\to\mathbb C/\mathbb Z(2)       \tag{4.5}
\]

if and only if

\[
                  \oint_\lambda\eta\in\mathbb Z(2)
                  \quad\text{for every }\lambda\in H_1(U,\mathbb Z). \tag{4.6}
\]

For a global one-form representative, (4.6) says precisely that its class
vanishes in

\[
 H_{\mathcal D}^2(U,\mathbb Z(2))
 =H^1(U,\mathbb C)/H^1(U,\mathbb Z(2)).                    \tag{4.7}
\]

Hence a nonzero regulator class cannot be converted into a pointwise
degree-one Deligne value merely by choosing an arithmetic anchor. Its
failure to be single-valued is exactly the original degree-two class.

## 5. A global arithmetic null-homotopy still leaves the critical value

Suppose the stronger condition `r_D(Xi)=0` holds and an arithmetic
null-homotopy supplies a primitive `s` satisfying (4.3). The null-homotopy
and the anchor may now make `s` single-valued. They do not change the local
constant calculation of Note 582.

At `b_0`, choose `t(b_0)=0` and write

\[
                 R=t u(t),\qquad \nu=v(t)dt,\qquad u(0)v(0)\ne0. \tag{5.1}
\]

Then

\[
                 s(t)=s(b_0)-\frac12u(0)v(0)t^2+O(t^3).    \tag{5.2}
\]

The arithmetic null-homotopy determines `s(b_0)` by transport from its
anchor:

\[
                 s(b_0)=s(b_*)-\int_{b_*}^{b_0}R\nu.       \tag{5.3}
\]

The equation `R(b_0)=0` proves only `ds(b_0)=0`. It supplies no reason for
the relative period (5.3) to lie in `Z(2)`. Choosing the null-homotopy at
`b_0` makes the value zero by definition and loses arithmetic descent.

Thus even the strongest possible null-homotopy resolves monodromy, not the
endpoint value theorem required by Note 579.

## 6. Support at b0 cannot be imported from D

Over `C`, one may enlarge the pair by the closed point `{b_0}` and choose a
relative trivialization there. That construction sets the endpoint value by
adding exactly the missing datum. It is not defined over the number field of
the circuit.

Indeed, `b_0` is `Qbar`-generic on the irreducible curve. Its Zariski closure
over `Qbar` is all of `Bbar`, not a codimension-one arithmetic divisor.
Therefore there is no number-field localization term

\[
 H_{\mathcal M,D\cup\{b_0\}}^*(Bbar,\mathbb Z(2))          \tag{6.1}
\]

with `{b_0}` as an additional point support. After base change to `C` such a
term exists, but it encodes the forbidden endpoint framing.

Nor can a fixed boundary class be transgressed algebraically to `{b_0}`. An
arithmetic correspondence in `D x Bbar` that contains `(d,b_0)` contains the
whole component `{d} x Bbar` by genericity. Its output near `b_0` is therefore
zero or generically supported, not the maximal ideal of the selected point.

## 7. Exact conditions for a positive construction

The localization route would produce the desired normal-function value only
after all of the following additional statements.

1. Every tame symbol of `Xi` vanishes motivically, not merely after choosing
   complex logarithms.
2. The algebraic correction of Note 577 belongs to the same motivic/Deligne
   class and preserves localization in every realization.
3. The resulting degree-two Deligne class has Tate-integral periods, or a new
   varying coefficient object absorbs its full monodromy as an admissible
   integral VMHS.
4. An arithmetic, endpoint-independent null-homotopy fixes the path torsor.
5. A separate value theorem proves that its transported value at `b_0` is
   zero or torsion.

Items 1--4 can at best construct and rigidify a value object. Item 5 is still
the endpoint theorem. None follows from localization or from the derivative
identity.

## 8. Verdict

`PROVED`: motivic localization sends `Xi` to the complete packet of tame
symbols; a motivic null-homotopy exists only after that class vanishes.

`PROVED`: `H_D^2(Bbar,D;Z(2))` records an absolute degree-two class plus
fixed-boundary rigidifications. It is not a moving-endpoint path group and
does not create a pointwise degree-one value.

`POSITIVE BUT LOCAL`: path transgression from an arithmetic anchor has
derivative `-R nu`.

`EXCLUDED`: a canonical global `H_D^1(point,Z(2))` value from a nonzero base
regulator. Its path monodromy is exactly the original Deligne class.

`EXCLUDED`: forcing the value to vanish by support or trivialization at
`b_0`; such support is not defined over the arithmetic base field.

`OPEN`: a genuinely new admissible varying-coefficient construction that
absorbs the regulator periods and proves an endpoint value theorem. Standard
localization, residue transgression, and arithmetic boundary null-homotopy do
not provide it.
