# Specialization preserves the symbol but charges the analytic gain to point height

## 1. The proposed bridge

Note 1371 already proved the qualitative obstruction: trace may kill a
generic cofactor, norm remains a nonconstant function, and a closed-point
specialization leaves the exponential graph.  The new point here is the
quantitative ledger for an algebraic point chosen close enough to preserve
an archimedean small value.

Let `K` be a number field, let `V/K` be an integral variety, and let
`eta in V(C)` be a `K`-generic smooth point.  The object left by Notes
1437--1454 is, after clearing a fixed rational frame, a relative section

\[
 \xi_T\in H^0(U,\mathcal E_T),\qquad
 \mathcal E_T=\mathcal L_D\otimes\operatorname {Sym}^T N^*,       \tag{1.1}
\]

on a smooth open `U subset V`.  In the primitive excess line of Note 1453,
the variable part is `omega_U^(-T)`.  The tempting argument is:

1. spread (1.1) over an arithmetic model of `U`;
2. specialize it at an algebraic closed point `P` outside its zero divisor;
3. apply a closed-point slope or formal-germ theorem there; and
4. transfer the result back to the original exponential point `eta`.

The first two steps are valid.  This note proves a quantitative local
version and records why the third and fourth do not preserve the required
analytic gain for free.

## 2. What ordinary specialization really preserves

After enlarging a finite set `S` of finite places, choose a smooth model
`mathcal U/O_(K,S)` on which `mathcal E_T` is locally free.  Clearing the
horizontal and vertical poles of `xi_T` gives an integral section.  If

\[
                  Z_T=\operatorname {Zero}(\xi_T),                 \tag{2.1}
\]

then generic nonvanishing says only that `Z_T` is a proper closed subset.
Every algebraic point

\[
                  P\in U(\overline K)\setminus Z_T                 \tag{2.2}
\]

has `xi_T(P) ne 0`.  If the lower normal symbols vanish as relative
sections and `xi_T` is the first nonzero symbol, then the exact transverse
order `T` is also preserved outside `Z_T` and the discriminant of the
smooth model.  Thus Noether specialization does preserve:

- polynomial identities;
- nonidentical vanishing after removal of a proper divisor;
- exact jet order on a Zariski open set; and
- the integral principal-parts lattice away from finitely many places.

It does not preserve a norm inequality at a selected complex embedding.
That is not a Zariski-open condition.

There is also no uniform bounded-height form of (2.2).  Fix degree and
height bounds `delta_0,B`.  By Northcott, the corresponding algebraic
points form a finite set `S_(delta_0,B)`.  On an affine chart, a nonzero
regular function can be chosen to vanish at every point of this finite
set.  Hence a moving nonzero section can have

\[
 Z_T\supset S_{\delta_0,B}                              \tag{2.3}
\]

without vanishing generically.  Hilbert irreducibility does not turn
generic nonvanishing into a point of height bounded independently of the
moving divisor.

## 3. A positive quantitative approximation lemma

There is nevertheless a useful local statement.  Shrink around `eta` so
that a Noether normalization

\[
                    \pi:U\longrightarrow\mathbf A^d_K              \tag{3.1}
\]

is etale at `eta`.  Choose the analytic inverse branch through `eta`.
Algebraic grids in `K(i)^d` are dense in the target.  Pulling them back by
the selected branch gives algebraic points `P` with degree over `K`
bounded in terms of `deg pi` and

\[
 h(P)\leq C_U\bigl(\log(1/r)+1\bigr)                  \tag{3.2}
\]

when `dist(P,eta)<=r`.  If one must also avoid a divisor of local degree
`Delta`, take a grid packet of side `Delta+1`; polynomial unisolvence
ensures that one grid point survives.  This changes (3.2) to

\[
 \boxed{h(P)\leq C_U\bigl(\log(1/r)+\log(\Delta+1)+1\bigr).}       \tag{3.3}
\]

Thus bounded *degree* is locally possible, but bounded *height* is not:
as `r to 0`, the constructive height bound grows.  Northcott also shows
qualitatively that an infinite approximating sequence of bounded degree
cannot have bounded height.  There is no universal matching lower rate
for a transcendental `eta` because exceptionally well approximable
transcendental coordinates may occur.

For the Gauss map `gamma:U --> Gr`, regular on this chart, one similarly
gets

\[
 \operatorname {dist}(\gamma(P),\gamma(\eta))
 \leq M_\gamma\operatorname {dist}(P,\eta),\qquad
 h(\gamma(P))\leq \deg(\gamma)h(P)+O(h(\gamma)+1).       \tag{3.4}
\]

This proves that algebraic Gauss directions can approximate the generic
Gauss direction.  It says nothing yet about the exponential incidence or
about a small value of the moving symbol.

## 4. The unavoidable analytic-to-height charge

Work in one scalar chart supplied by the exceptional-divisor packet of
Note 1454.  Write the resulting function as `f_T`.  Suppose at the chosen
embedding

\[
              0<|f_T(\eta)|\leq e^{-W_T},
 \qquad \sup_B\|d f_T\|\leq e^{M_T}.                    \tag{4.1}
\]

To retain the same smallness up to a fixed factor, it is enough to choose

\[
              r_T\leq \tfrac12 e^{-W_T-M_T}.            \tag{4.2}
\]

Equations (3.3) and (4.2) then give a surviving algebraic specialization
with

\[
 \boxed{h(P_T)\leq
 C_U\bigl(W_T+M_T+\log(\Delta_T+1)+1\bigr).}             \tag{4.3}
\]

If `f_T` is represented by polynomials of degree `D_T`, coefficient height
`H_T`, frame cost `A_T`, and packet cost `B_(T,c)`, the standard evaluation
bound is

\[
 h(f_T(P_T))\leq
 H_T+A_T+B_{T,c}+D_T h(P_T)+O_U(D_T).                    \tag{4.4}
\]

At the selected embedding, Liouville therefore permits a lower bound only
at the scale

\[
 -\log|f_T(P_T)|
 \ \ll [K(P_T):\mathbf Q]\,
 \{H_T+A_T+B_{T,c}+D_T h(P_T)+O_U(D_T)\}.               \tag{4.5}
\]

Substitution of (4.3) puts `D_T W_T` on the right.  For `D_T>=1`, the
smallness `W_T` that specialization was meant to exploit has already been
charged to the height of the specializing point, and polynomial evaluation
can multiply that charge by `D_T`.  This is the basic quantitative loss:

\[
 \boxed{\text{analytic gain }W_T
 \quad\rightsquigarrow\quad
 h(P_T)=O(W_T+M_T),\quad
 h(f_T(P_T))=O(D_TW_T+D_TM_T).}                         \tag{4.6}
\]

If stability of a `T`-th symmetric Gauss symbol is required, the local
operator norm can add `T log kappa+log T` to `M_T`, where `kappa` is the
condition number of the chosen conormal chart.  Note 1454 adds separately
the exact scalarization cost

\[
                  B_{T,c}=T\log T+O_c(\log T),           \tag{4.7}
\]

plus the frame-clearing term `A_T`.  None of these terms creates a positive
finite-place gain.

## 5. The finite-place lattice ledger

On `mathcal U`, the relative diagonal has

\[
 I_\Delta^T/I_\Delta^{T+1}\simeq
 \operatorname {Sym}^T\Omega^1_{\mathcal U/O_{K,S}}       \tag{5.1}
\]

on the smooth locus.  Pullback to the closure of `P_T` gives the expected
`O_(K(P_T),S_T)` lattice.  The extra set `S_T` contains:

1. the fixed bad reduction and frame primes;
2. primes in the denominators of `P_T`;
3. ramification/discriminant primes of `K(P_T)/K`; and
4. primes needed to trivialize the selected conormal chart.

The first and fourth costs are the `A_T` ledger of Notes 1453--1454.  The
second and third are controlled by `h(P_T)` and the discriminant of the
specialization; they are not fixed when `P_T` approaches `eta`.  Pulling
back a degree-`D_T` coefficient section produces exactly the
`D_T h(P_T)` term in (4.4).  For a `T`-th cotangent or anticanonical power,
metric comparison can add a further term linear in `T h(P_T)`.  Therefore
specialization does not supply an uncharged integral lattice at the
closed point.

## 6. Why the exponential graph cannot be specialized this way

The decisive obstruction is stronger than a height estimate.  Suppose

\[
       P=(x_1,\ldots,x_n;y_1,\ldots,y_n)\in
       (\mathbf G_a^n\times\mathbf G_m^n)(\overline{\mathbf Q})
                                                                  \tag{6.1}
\]

also lies on the analytic exponential graph, so `y_i=e^(x_i)`.  By the
Lindemann--Weierstrass theorem, an algebraic nonzero `x_i` has
transcendental exponential.  Since `y_i` is algebraic, every `x_i=0` and
every `y_i=1`.  Hence

\[
 \boxed{\Gamma_{\exp}\cap G(\overline{\mathbf Q})=
        \{(0,1)^n\}.}                                  \tag{6.2}
\]

Consequently algebraic points of `V` can approximate its generic Gauss
direction, but they cannot at the same time approximate the nontrivial
generic point *inside the exponential graph*.  Specializing only the
Gauss/conormal data leaves the analytic smallness at `eta` and the
arithmetic lattice at `P_T` in different fibres.  Comparing those fibres
would require a norm-controlled algebraic connection or parallel
transport theorem; no such theorem is supplied by Hilbert or Noether
specialization.

## 7. Relation to Massold and Bost--Herblot

Massold's scalar criterion is naturally evaluated at the original
`K`-generic complex point.  Note 1454 already turns the conormal class into
a finite scalar packet there.  Replacing that point by a closed algebraic
point removes the generic transcendence datum that the conclusion is
designed to detect.

Bost--Herblot slope methods do accept algebraic base points, but their
input is an arithmetic formal germ through that point, with controlled
evaluation morphisms at all orders.  The relative diagonal lattice (5.1)
does not by itself provide an exponential formal leaf contained in `V`.
Equation (6.2) shows why one cannot obtain the needed germ by choosing an
algebraic point on the analytic exponential graph.  Exact order of one
specialized conormal symbol is much weaker than the full compatible tower
of formal-leaf evaluations.

Thus ordinary specialization closes the algebraic typing problem but not
the arithmetic-formal-germ input to Bost--Herblot and not the normed
generic-point input to Massold.

## 8. What singularity theory can and cannot add

Singularity theory is useful here in four precise ways:

1. principalization or resolution can turn the pole, zero, Jacobian and
   Gauss-degeneracy loci into a controlled normal-crossings boundary;
2. polar varieties and conormal spaces describe where the Gauss map drops
   rank;
3. Whitney/Thom stratifications isolate strata on which jet ranks and
   multiplicities are constant; and
4. standard bases can organize the finite atlas in which a surviving
   Pluecker coordinate is selected.

These improve the description of the bad divisor `Z_T` and may bound its
degree `Delta_T`.  They do not remove `log Delta_T` from (3.3), do not
remove `W_T` from (4.3), and do not create algebraic exponential points.
Moreover `eta` is a generic smooth point, so Jacobian and singular
principal-parts Fitting ideals are units there.  As Notes 1429 and 1442
already show, equisingularity can preserve the zero scheme and all local
multiplicities while a selected Pluecker minor crosses zero.

The useful singularity-theoretic target is therefore a **quantitative
conormal stratification with bounded-degree chart changes**, not a direct
transcendence estimate.  Even that target must still be combined with a
new adelic norm theorem.

## 9. Verdict

There is a rigorous partial bridge:

\[
 \text{generic relative symbol}
 \longrightarrow
 \text{nonzero closed-point symbol of the same jet order}.         \tag{9.1}
\]

One may also approximate the generic Gauss direction by bounded-degree
algebraic points.  But the height necessarily escapes, and preserving an
archimedean gain `W_T` by continuity costs

\[
 h(P_T)=O(W_T+M_T+\log\Delta_T),                         \tag{9.2}
\]

which becomes `O(D_TW_T)` after coefficient evaluation.  In addition,
the algebraic specialization cannot lie on a nontrivial exponential
graph.  Therefore the proposed Hilbert/Noether route does not presently
arithmetize the generic anticanonical excess class with a useful surplus.

To make it work one needs one genuinely new statement: a relative adelic
comparison that transports the normed conormal class between the generic
analytic fibre and algebraic fibres with cost `o(W_T)` (and supplies a
compatible arithmetic formal germ), rather than the continuity cost
(4.3).  Singularity theory can control the exceptional locus of such a
theorem, but cannot replace its height estimate.
