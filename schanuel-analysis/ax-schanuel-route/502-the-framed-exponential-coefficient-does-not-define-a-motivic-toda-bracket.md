# The framed exponential coefficient does not define a motivic Toda bracket

## Status

`THEOREM`: the de Rham frame `(y_i,-1)` in
`M_i=E^(-x_i) direct-sum 1` is not a connection or motive morphism on the
circuit base. `CORRECTION` to Note 501: `beta P_Q^(-1) alpha` is a localized
torsion-linking pairing once its module maps are given, but the specified
exponential frame does not supply those maps in any of the existing motivic,
connection, filtered-D-module, or Dwork categories. `LOCAL CONSTRUCTION` over
a chosen analytic, formal, or convergent p-adic exponential ring. `TARGET`:
replace the nonexistent motivic Toda bracket by a derived incidence problem
on an integral framed period torsor.

## 1. The frame is a period coordinate, not a morphism

Let `S` be the circuit base, and let `e_i` denote the de Rham generator of
the exponential line with comparison coefficient `exp(-x_i)`. Put

\[
 M_i=E^{-x_i}\oplus\mathbf 1,
 \qquad m_i=(y_i e_i,-1),
 \qquad b_i=(1,1).
\]

The framed comparison coefficient is

\[
 F_i=\langle b_i,\operatorname {comp}(m_i)\rangle
     =y_i e^{-x_i}-1.                                           \tag{1.1}
\]

Choose the connection sign so that differentiation of this coefficient is
controlled by

\[
 \omega_i=d\log y_i-dx_i.
\]

Then, up to the harmless dual sign convention,

\[
 \nabla m_i=(y_i\omega_i e_i,0),
 \qquad
 dF_i=e^{-x_i}y_i\omega_i.                                     \tag{1.2}
\]

A morphism `1 -> M_i` in the category of algebraic connections must be a
horizontal section. Formula (1.2) shows that `m_i` is not such a morphism on
`S`: the circuit identity is only

\[
 \sum_i c_i\omega_i=0,                                         \tag{1.3}
\]

not `omega_i=0` for every `i`. Likewise, an arbitrary Betti covector is a
frame of the fibre functor, not automatically a morphism `M_i -> 1` in the
Tannakian category. Thus (1.1) is a matrix coordinate of a comparison
isomorphism, exactly as Note 489 states; it is not the period of a supplied
morphism.

On the exponential graph all `omega_i` vanish and the restricted frame may
be horizontal, but then `F_i=0` identically. Its transverse first jet, which
is the information needed in the interpolation argument, lives on the first
infinitesimal neighbourhood where (1.2) is nonzero. Restriction to the graph
therefore does not repair the missing morphism.

## 2. The exact Toda test

Write the primitive theta complex in degrees `(-1,0)` as

\[
 \Theta_Q=[E_Q\mathbin{\mathop{\longrightarrow}^{T_Q}}F_Q].     \tag{2.1}
\]

If actual module maps

\[
 \alpha:{\cal L}_0\longrightarrow F_Q,
 \qquad
 \beta:E_Q\longrightarrow{\cal L}_2                            \tag{2.2}
\]

are supplied, they define chain maps

\[
 \alpha:{\cal L}_0\longrightarrow\Theta_Q,
 \qquad
 \beta:\Theta_Q\longrightarrow{\cal L}_2[1].                  \tag{2.3}
\]

Let `R` be a domain and `K=Frac(R)`. If `T_Q` is invertible over `K`, then
`Theta_Q tensor K` is contractible with contraction

\[
 h=T_Q^{-1}:F_Q\otimes K\longrightarrow E_Q\otimes K.
\]

The two required nullhomotopies are precisely

\[
 \alpha_K\simeq0,
 \qquad
 \beta_K\simeq0,                                               \tag{2.4}
\]

both induced by `h`. Their overlap is

\[
 \tau_Q=\beta h\alpha=\beta T_Q^{-1}\alpha,
 \qquad
 [\tau_Q]\in
 \operatorname {Hom}({\cal L}_0,{\cal L}_2)\otimes(K/R).       \tag{2.5}
\]

Changing an integral lift or contraction changes (2.5) by an integral map.
This is a legitimate localized torsion-linking pairing, and it can be
presented as a secondary composition in the enhanced category of perfect
`R`-complexes equipped with specified `K`-nullhomotopies.

It is not, from the displayed arrows alone, an ordinary triple Toda bracket
`<c,b,a>` in a motivic triangulated category. Such a bracket starts with
composable arrows `A -> B -> C -> D` and specified nullhomotopies of the two
adjacent composites. Here the raw maps have the crossed directions in
(2.2); the nullhomotopies arise only after passing to `K` and contracting the
whole theta complex. More importantly, (1.1) has not supplied the first map
`alpha` as a categorical morphism. Therefore the notation
`<lambda_c,P_Q^(-1)nu_exp>_Toda` in Note 501 is a target for an enriched
integral category, not a construction in the currently available one.

### 2.1 The minimal `p`--`mu` transfer model

The smallest literal model in which the two zero composites are visible is
the Koszul complex over a commutative integral ring `A` containing both
scalars:

\[
 0\longrightarrow A
 \mathbin{\mathop{\longrightarrow}^{(-\mu,p)^t}}A^2
 \mathbin{\mathop{\longrightarrow}^{(p,\mu)}}A
 \longrightarrow0.                                             \tag{2.6}
\]

The nontrivial adjacent composition vanishes because `-p mu+mu p=0` (the
composites with the displayed zero end terms vanish tautologically). A square bordered
version has differential

\[
 B=\begin{pmatrix}p&a\\ b&\mu\end{pmatrix},
 \qquad \det B=p\mu-ab,                                        \tag{2.7}
\]

and the nonsplit transfer is exactly the failure of the off-diagonal
incidence `ab` to be removed by integral row and column operations.

Equations (2.6)--(2.7) expose the categorical requirement. Both `p` and
`mu` must be endomorphisms of the same integral unit object, and `a,b` must
be actual arrows in that category. In a rational motive category
`End(1)=Q` (or the algebraic coefficient field); the selected period
coordinate `mu=c dot log(1+F)` is not such an endomorphism. In a connection
or D-module category, multiplication by `mu` is a morphism only if it is
horizontal. Thus the first category in which the model is even well typed is

\[
 \operatorname {Perf}(A_{\rm per}^{\rm int}),                  \tag{2.8}
\]

where `A_per^int` is a hypothesized integral framed-period coordinate algebra
containing `mu`, equipped with a map from the primitive theta coefficient
ring and with chosen comparison sections. Merely adjoining `mu` analytically
also defines (2.6), but supplies neither an adelic integral model nor a
product formula.

Finally, the diagonal/Koszul model by itself is only the split presentation
of the two Cartier quotients.  After saturation it has exactly the
split-product defect of Notes 490--501.  By Note 508, the desired transfer
requires the bordered incidence in (2.7), or its higher-rank analogue (4.3),
to carry a primitive nonsplit Yoneda class in `Perf(A_per^int)`; failure of
Tor independence is sufficient for an excess mechanism but is not required.

## 3. Audit of the four available categories

### 3.1 Ordinary algebraic connections

The object `M_i` exists, but (1.2) prevents the frame from defining
`1 -> M_i`. Multiplication by `F_i` is also not a horizontal endomorphism:
for a local section `s`,

\[
 \nabla(F_i s)-F_i\nabla s=dF_i\otimes s.                       \tag{3.1}
\]

Adjoining the logarithmic extension whose connection form is `omega`
recovers the length-three connection of Note 488. The algebraic gauge with
top-middle block `-c` splits it using (1.3), so its ordinary secondary class
is zero. Failure occurs before (2.4): no residual-sensitive `alpha` exists as
a connection morphism.

### 3.2 Irregular connections and exponential motives

Exponential motives supply `E^(-x_i)`, rational Betti/de Rham realizations,
and the comparison matrix containing (1.1). But realization functors carry
objects and morphisms; they do not promote a chosen vector and covector of
two fibre functors to a morphism merely because their matrix coefficient is
distinguished or vanishes at one complex point. A zero matrix coefficient
of an invertible comparison matrix gives no submotive and no cone.

Hence the exponential-motive category supplies the scalar needed to write a
complex analytic `alpha`, but not `alpha` itself. It also has no canonical
integral lattice whose finite Fitting length can be paired with `P_Q`.
Failure is simultaneously at the first categorical arrow and at the
integral realization required after (2.5).

### 3.3 Filtered D-modules

For left `D_S`-modules, multiplication by a function `f` is `D_S`-linear
only when `df=0`, since

\[
 [\partial,m_f]=m_{\partial f}.                                 \tag{3.2}
\]

Taking `f=F_i` and using (1.2) rules out the desired cone as a coherent
`D_S`-module morphism. Regular filtered Hodge modules do not contain the
arbitrary exponential twist in the first place; irregular Hodge filtrations
can filter the exponential object but do not change (3.2), turn the frame
into a morphism, or provide an adelic integral lattice. The Spencer or jet
module records `dF_i`, but this is the horizontal-intersection jet of Note
501, not a nonsplit theta--residual extension.

### 3.4 The p-adic Dwork category

The Dwork line has connection and Frobenius of the form

\[
 \nabla e=\pi e\,dx,
 \qquad
 \Phi(e)=\exp(\pi(x-x^q))e.                                    \tag{3.3}
\]

Thus its proposed frame has derivative `dy_i+pi y_i dx_i` (up to the dual
sign), which is not killed by the complex graph relation
`dlog y_i=dx_i`. Its Frobenius coefficient realizes a finite-field additive
character, not `exp(-x_i)`. Therefore neither the frame nor its vanishing is
transported to Dwork theory. Finally, an overconvergent `F`-isocrystal is
rational: rescaling a stable lattice changes all Fitting lengths while
leaving the isocrystal unchanged, as proved in Note 492.

One may still obtain (2.5) after making a prime-dependent choice of Dwork or
convergent exponential scalar and a lattice. That is a local module
calculation, not a realization of (1.1), and its valuation is not canonical.

## 4. What can actually be constructed locally

Let `A` be any domain in which chosen scalars

\[
 f_i=y_i\exp(-x_i)-1                                             \tag{4.1}
\]

exist: for example analytic functions on a simply connected complex chart,
a formal/PD completion along the exponential graph, or a p-adic convergence
disc with `v_p(x_i)>1/(p-1)`. Choose an `A`-linear interpolation map `j` from
the residual vector `(f_i)` to `F_Q`, and set

\[
 \alpha=j(f),\qquad
 \tau_Q=\beta T_Q^{-1}j(f).                                     \tag{4.2}
\]

Then (2.4)--(2.5) give a genuine relative secondary class in `Frac(A)/A`.
Equivalently, it is the obstruction to solving the incidence equations

\[
 T_Q u=j(f),\qquad \beta u=0.                                  \tag{4.3}
\]

This construction is useful and falsifiable by the Smith tests of Note 501.
It has three unavoidable choices: the exponential branch or p-adic disc,
the interpolation map `j`, and an integral lattice. It has no common
number-field base, no compatible comparison section at all places, and no
product formula. It therefore cannot yet enter the global height ledger.

## 5. Minimal no-go theorem

**Theorem 5.1.** In each of the following categories:

1. algebraic connections generated by the Kummer/logarithm objects;
2. rational exponential motives or irregular connections;
3. regular or irregular filtered coherent D-modules; and
4. overconvergent Dwork `F`-isocrystals,

the data `M_i`, the frame `(y_i,-1)`, the cofactor line `C`, and the primitive
theta complex `P_Q` do not define the integral secondary morphism claimed in
Note 501.

**Proof.** In the first and third categories, (1.2) and (3.2) show that the
frame coefficient is not a morphism, so `alpha` and hence the first
nullhomotopy in (2.4) are absent. In exponential motives it is only a framed
comparison coordinate, not a motivic arrow, and no integral realization
exists for (2.5). In Dwork theory both the exponential and horizontality
condition differ, and the rational category forgets lattice length. The
cofactor line and `P_Q` cannot repair a missing source arrow; tensoring them
with any of these objects gives only a split external product. QED.

The theorem is deliberately minimal. It does not rule out a new category of
integral framed exponential periods. It proves that such a category, plus
extra extension data, is necessary rather than already implicit in the
objects listed above.

## 6. The next candidate: a derived incidence locus on the period torsor

The matrix coefficient (1.1) is a regular coordinate where it naturally
lives: on the framed comparison torsor

\[
 \mathcal P_{\exp}
 =\operatorname {Isom}^{\otimes}(\omega_{dR},\omega_B)
\]

of the Tannakian subcategory generated by the `M_i`. After fixing the two
frames, let `F=(F_i)` be its coordinate vector. Instead of asking `F` to be a
motive morphism, form on `P_exp` the derived incidence locus

\[
 \mathfrak I_Q=
 \{(g,u):T_Q u=j(F(g)),\ \beta u=0\}^{\mathbf R}.               \tag{6.1}
\]

Over any chart where `T_Q` is rationally invertible, its obstruction
coordinate is exactly `beta T_Q^(-1)j(F)`. Thus (6.1) globalizes the valid
local calculation (4.2) without falsely converting a period coordinate into
a categorical arrow.

The new precise target is an integral model of this framed period torsor and
incidence locus with:

1. the selected complex comparison point and its transverse exponential
   jet;
2. compatible finite-place comparison points and a canonical lattice;
3. primitive theta/Katz pullback before saturation; and
4. a primitive nonsplit Yoneda incidence class whose local obstruction is
   (2.5), or a stronger excess-Tor realization of such a class.

This target is still unproved, but it is categorically well typed.  Note 508
corrects one overrestriction in this paragraph: failure of Tor independence
is not necessary.  Even for transverse divisors, a primitive class in
`Ext^1(A/(p),A/(mu))` gives the cyclic transmitter `A/(p*mu)`.  The necessary
gain is therefore a genuinely integral nonsplit Yoneda extension (or a more
general excess incidence), not a Toda bracket already present in the known
motive or D-module categories.
