# A fixed-`p` Kummer regulator selects the horizontal class, not the theta vector

## Status

`THEOREM`: at one prime, after choosing an integral PD/prismatic Kummer
coordinate `mu_p` and a primitive theta line

\[
 \iota_Q:A/(p)\longrightarrow J_Q,
\]

there is a canonical pushout of the principal Yoneda extension. Its class
is `iota_Q(1) mod mu_p J_Q`, and its primitivity is an explicit unimodularity
condition. This is the weakest presently constructible fixed-prime version
of the desired transmitter.

`BARRIER`: syntomic or prismatic Kummer theory canonically constructs a
Kummer/regulator class from an **algebraic or formal unit**. It does not
canonically select a vector in the external theta quotient
`J_Q/mu_p J_Q`. The absence is forced by automorphisms of `J_Q`, not merely
by the lack of a formula. Moreover the complex coefficient
`y exp(-x)-1` is a framed exponential-period matrix coefficient, not an
algebraic `K_1` class to which the syntomic regulator can be applied.

## 1. The two Ext groups have different types

Let `S` be a suitable fixed-`p` formal base and let `u in O(S)^times`. The
Kummer construction and its syntomic regulator have the schematic type

\[
 K_1(S)\longrightarrow H^1_{\rm syn}(S,\mathbf Q_p(1))
 \simeq \operatorname {Ext}^1_{\rm syn}
       (\mathbf 1,\mathbf 1(1)).                              \tag{1.1}
\]

For a small unit `u=1+F`, the de Rham coordinate of (1.1) is a normalization
of `log_p(u)`. In the pointwise filtered-Frobenius presentation used in
Note 366, the invariant coordinate is

\[
 r=y-(1-p^{-1}\sigma)x,
 \qquad r_1(u)=-(1-p^{-1})\log_p(u).                          \tag{1.2}
\]

The off-diagonal entry of a chosen Frobenius matrix is gauge-dependent; the
class (1.1), or equivalently the invariant combination (1.2), is canonical.
Prismatic and crystalline first Chern/Kummer classes have the same basic
typing: their input is a unit or line bundle on one `p`-adic formal object,
and their output lies in a Tate-twisted cohomology object.

The theta transmitter sought in Notes 508--510 instead has type

\[
 \epsilon_{p,Q}\in
 \operatorname {Ext}^1_A(A/(\mu_p),J_Q).                     \tag{1.3}
\]

When `mu_p` is a nonzerodivisor,

\[
 \operatorname {Ext}^1_A(A/(\mu_p),J_Q)
       \simeq J_Q/\mu_pJ_Q.                                  \tag{1.4}
\]

Thus (1.1) does not have the codomain (1.3). A comparison requires an
additional coefficient morphism or regulator pairing

\[
 H^1_{\rm syn}(S,\mathbf Q_p(1))\longrightarrow
 J_Q/\mu_pJ_Q,                                                \tag{1.5}
\]

or, more intrinsically, a morphism from the Kummer Tate object to a
syntomic realization of the theta defect module. The current theta/Katz
module is an external integral comparison lattice; no such realization or
morphism has been constructed.

## 2. The weakest positive construction

Let `A` be a `p`-adically complete ring and suppose `mu_p in A` is a
nonzerodivisor. The exact sequence

\[
 e_{p,\mu}:\quad
 0\longrightarrow A/(p)
 \mathbin{\mathop{\longrightarrow}^{\mu_p}}
 A/(p\mu_p)\longrightarrow A/(\mu_p)\longrightarrow0         \tag{2.1}
\]

is canonical once `mu_p` is fixed. Give, in addition, an integral theta
framing

\[
 \iota_Q:A/(p)\longrightarrow J_Q.                           \tag{2.2}
\]

Push out (2.1) along (2.2). This gives a functorial class relative to the
framed data

\[
 \epsilon_{p,Q}(\iota_Q)
 :=(\iota_Q)_*e_{p,\mu}
 \in\operatorname {Ext}^1_A(A/(\mu_p),J_Q).                  \tag{2.3}
\]

Under (1.4), it is exactly

\[
 \epsilon_{p,Q}(\iota_Q)=\iota_Q(1)\pmod {\mu_pJ_Q}.          \tag{2.4}
\]

If `J_Q=(A/(p))^r`, write `v_Q=iota_Q(1)`. The class is primitive precisely
when the coordinates of

\[
 v_Q\in (A/(p,\mu_p))^r                                      \tag{2.5}
\]

generate the unit ideal. Locally a basis then sends it to `(1,0,...,0)`,
and the middle module is

\[
 A/(p\mu_p)\oplus(A/(p))^{r-1}.                              \tag{2.6}
\]

This recovers exactly the normal form behind the level-five `p=41` and
level-seven `p=59` profiles. It is not only an abstract existence result:
once the computed Bockstein defect is retained together with its integral
source and target lattice maps, its primitive defect line supplies (2.2),
after which (2.3) is a completely specified fixed-`p` extension. A Smith
profile without those maps would establish existence but would not itself
canonically orient the line.

The role of Kummer theory in this construction is narrower but genuine.
For formal units `u_i=1+F_i` and horizontal scalar coefficients `c_i`, it
can supply the contracted Kummer class and, on an integral PD/prismatic
chart, the coordinate

\[
 \mu_p=\sum_i c_i\log_{\rm PD}(u_i).                          \tag{2.7}
\]

It supplies the horizontal object in (2.1); the theta computation supplies
the vertical framing (2.2). Equation (2.3) is the minimal legal junction
of those two inputs.

Two qualifications are essential. First, multiplication by moving
functions `c_i` need not preserve Frobenius, filtration, and connection, so
the contraction in a family is defined only when these coefficients act as
morphisms in the chosen realization category. At a fixed point, scalar
coefficients cause no such problem. Second, if `mu_p` is a zerodivisor in
the chosen special fibre, (1.4) must be replaced by the derived cone

\[
 P_{\mu_p}=[A\mathbin{\mathop{\longrightarrow}^{\mu_p}}A].   \tag{2.8}
\]

The pushout class remains defined, but annihilator and Tor terms enter its
cohomology. The clean version above therefore works over the total PD ring
of Note 510, where `mu_PD` is regular, before reduction modulo `p`.

## 3. Why the regulator cannot choose the primitive theta vector

There is a short functorial obstruction. Fix `A`, `mu_p`, and all Kummer
data, and take `J=(A/(p))^r`. Every automorphism of `J` fixes the Kummer
input but acts on the proposed output through

\[
 \operatorname {Aut}_A(J)=\operatorname {GL}_r(A/(p))
 \quad\hbox{on}\quad J/\mu_pJ.                               \tag{3.1}
\]

Any vector selected naturally from the Kummer data alone would have to be
fixed by this full group. Scalar units already force such a vector to be
zero whenever the residue ring contains a unit different from `1`; for
rank at least two, elementary transvections give the same conclusion in
the remaining small cases. Zero is not primitive. Thus, in particular for
the theta ranks and odd primes occurring here:

\[
 \boxed{\text{Kummer data alone select no natural primitive theta vector in }
 J/\mu_pJ.}                                                   \tag{3.2}
\]

This proves that (2.2), or equivalent theta framing data, is logically
necessary. A prismatic logarithm cannot remove this obstruction: it may
improve the integrality of `mu_p`, but it does not break the symmetry
`GL(J)`.

## 4. The exact obstruction at the complex place

To compare a fixed-`p` Kummer class with a complex regulator, one normally
starts with one common motivic class, for example

\[
 [u]\in K_1(X),                                               \tag{4.1}
\]

and applies its complex and `p`-adic realization functors. For the present
problem the desired complex scalar is

\[
 F_\infty=y\exp(-x)-1.                                       \tag{4.2}
\]

As established in Notes 489 and 502, (4.2) is a selected matrix coefficient
of a framed exponential period. The frame is not horizontal, and (4.2) is
not known to be the realization of an algebraic unit (4.1). Therefore it
is not in the domain of the Kummer map (1.1). The known comparison maps in
syntomic/prismatic theory compare realizations of an already supplied
algebraic or motivic class; they do not turn a complex period-coordinate
function into that class.

The type mismatch can be displayed as

\[
 \begin{array}{ccc}
 K_1(X)&\longrightarrow&H^1_{\rm syn}(X,\mathbf Q_p(1))\\
 \downarrow&&\not\downarrow\\
 \text{complex regulator periods}&&J_Q/\mu_pJ_Q,
 \end{array}                                                  \tag{4.3}
\]

where the lower-right arrow is precisely the missing theta realization
(1.5), while no known element of the upper-left corner realizes (4.2).
Exponential motives provide the complex Betti/de Rham matrix coefficient,
but presently no integral crystalline/syntomic lattice and framed morphism
identifies that coefficient with the same Kummer class. Dwork exponential
objects do not repair the diagram: their additive character and integral
lattice are different data.

## 5. A two-legged formal comparison that is actually available

There is one useful but deliberately limited common model. Start with the
free integral PD ring `D_Z` of Note 510 and its universal units `1+F_i`.
The expression

\[
 \mu_{\rm PD}=\sum_i C_i\log_{\rm PD}(1+F_i)                 \tag{5.1}
\]

can be base-changed in two directions:

* to a fixed `p`-adic PD/prismatic chart, producing an integral local
  Kummer coordinate and the extension (2.3) once `iota_Q` is supplied;
* to characteristic zero formal power series, where
  `log_PD(1+F)=log(1+F)` and a **chosen** substitution
  `F=y exp(-x)-1` gives the desired complex formal expression.

This proves compatibility of one universal algebraic formula under two
chosen base changes. It does **not** identify the resulting numerical
complex period with a fixed-`p` regulator value: there is no canonical
continuous map from the `p`-adic fibre to the complex fibre, and the
substitution by (4.2) is exactly the external framed-period datum that the
desired theorem must construct intrinsically.

## 6. Revised target

The fixed-prime problem is now separated into one constructible part and
one genuinely new comparison statement.

`CONSTRUCTION`: choose a regular integral Kummer coordinate `mu_p` and an
explicit primitive Bockstein/theta line `iota_Q`; then form (2.3). This is
already adequate for local tests of the `p*mu` transmitter.

`TARGET`: construct a realization of the theta defect module in the same
syntomic/exponential-motivic category and a morphism (1.5) that sends the
Kummer class of a common algebraic object to the computed primitive line,
while its complex realization is the framed coefficient (4.2).

Without that common source object, fixed-`p` syntomic or prismatic
integrality is valuable local structure but cannot compare
`y exp(-x)-1` to the theta Ext vector. With a supplied theta framing, the
local Yoneda construction itself is complete.

## References

The explicit pointwise syntomic Kummer coordinate is from Yamashita,
Proposition 4.11, in the normalization recorded in `references.md` and
Note 366. The general functorial syntomic comparison framework is
Nekovar--Niziol. The fixed-prime scope of prismatic cohomology is supported
by Bhatt--Scholze. The exponential-motive realization statement and its
present crystalline limitation are recorded from Fresan--Jossen in
`references.md`.
