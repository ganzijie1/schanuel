# Note 2071. Standard theta, Kummer, and geometric Zilber--Pink do not create PNRC

## 1. Result

Note 2070 reduces the geometric route to a paired normal-residue collision
(PNRC): two non-gauge-equivalent monodromy lifts of the same marked
order-one divisor must have equal normal residue and distinct rational
horizontal labels.  This note audits the three most natural sources.

The verdict is uniform.

1. Tate theta deck transformations change the horizontal label and the
   normal Kodaira--Spencer class by opposite directional derivatives.
2. Kummer/Hecke pullback and ramification scale the normal class and the
   monodromy logarithm by the same factor.
3. A finite norm which remains order one has exactly one vanishing factor,
   hence only one genuine branch label.  Two vanishing branches force
   multiplicity at least two.
4. Geometric Zilber--Pink and period-torsor finiteness control monodromy
   groups, weakly special families, or group orbits.  They do not identify
   the scalar residue on a specified marked normal line.

Consequently none of these standard operations manufactures a nontrivial
PNRC.  The smallest surviving input is a **marked logarithmic
correspondence** preserving the primitive boundary parameter and acting as
the identity on the marked normal quotient.

## 2. Gauge covariance of the normal identity

Let a divisor family have special fibre `F=0` and normal identity

\[
 \kappa_H+\tau[D_\ell F]+\rho_H=0.                   \tag{2.1}
\]

Change logarithm chart by

\[
 X'=X+Tk,qquad H'(X',T)=H(X'-Tk,T).                 \tag{2.2}
\]

Then

\[
 \kappa_{H'}=\kappa_H-[D_kF],qquad
 \ell'=\ell+k,                                       \tag{2.3}
\]

so

\[
 \kappa_{H'}+[D_{\ell'}F]
 =\kappa_H+[D_\ell F].                               \tag{2.4}
\]

Thus a changed deck label is not a second lift: it is a gauge change whose
normal class changes by the exact compensating amount.  The model

\[
 H_1=F(X),\qquad H_2=F(X-Tk)                         \tag{2.5}
\]

has the same special fibre, support, multiplicity, and conormal fibre, but

\[
 \kappa_1=0,qquad\kappa_2=-[D_kF].                  \tag{2.6}
\]

Their normal classes collide only if the desired conclusion `D_kF=0` is
already true.

For Tate theta this is exactly the quasi-periodic change

\[
 \Theta(q^ku,q)
 =(-1)^kq^{-k(k-1)/2}u^{-k}\Theta(u,q).              \tag{2.7}
\]

On the punctured disk the prefactor is a unit and (2.7) describes one
Cartier divisor in adjacent logarithm charts.  Across the boundary, powers
of `q` alter the vertical component; they do not produce a second lift in
the same marked boundary chart.

## 3. Pullback, ramification, and Hecke covariance

Let `phi_i:Y_i -> X` be a finite level map, let `T=c_iS`, and suppose an
unramified marked factor satisfies

\[
 \phi_i^*F=u_iF_i                                    \tag{3.1}
\]

with multiplicity one.  If the lift moves with velocity `v_i`, the chain
rule in the identified normal line gives

\[
 \kappa_i=c_i\phi_i^*\kappa+[D_{v_i}F],qquad
 K_i=d\phi_i(k_i).                                    \tag{3.2}
\]

After normalizing the base tangent,

\[
 {\kappa_i\over c_i}
 =\kappa+\left[D_{v_i/c_i}F\right],qquad
 \overline K_i={d\phi_i(k_i)\over c_i}.              \tag{3.3}
\]

Changing the horizontal splitting by `w_i` changes `v_i` and `k_i` in
opposite ways, leaving

\[
 \kappa_i+\tau[D_{K_i}F]                             \tag{3.4}

invariant.  For a Kummer map `d phi_i=m_i I`; for a Hecke/isogeny map it is
an integral or rational tangent matrix.  Polarization and similitude
normalizations multiply both terms by the same scalar.  Therefore distinct
level labels do not survive normalization as independent PNRC directions.

The exact extra condition which would suffice is

\[
 \left[D_{v_1/c_1-v_2/c_2}F\right]
 +\left({\rho_1\over c_1}-{\rho_2\over c_2}\right)=0, \tag{3.5}
\]

while `Kbar_1 != Kbar_2`.  This is a level-independent splitting/residue
theorem, not a consequence of the finite correspondence alone.

## 4. The order-one norm dichotomy

In a local DVR, write a finite norm as

\[
 \operatorname {Nm}(h)=\prod_{j=1}^d h_j.            \tag{4.1}
\]

Then

\[
 \operatorname {ord}\operatorname {Nm}(h)
 =\sum_j\operatorname {ord}(h_j).                    \tag{4.2}
\]

If the norm has marked order one, exactly one factor vanishes simply and
all other factors are units.  Its conormal is that of the unique vanishing
factor, multiplied by a unit.  Hence there is only one branch label.

If two distinct branch factors vanish, the norm has order at least two and
is not the marked order-one factor required by PNRC.  Dividing a formal
`F^d` multiplicity after the fact does not recover two independent normal
lines; the ordinary first normal restriction of `F^d` vanishes for `d>1`.

The theta multiplication formula

\[
 \prod_{\zeta^m=1}\Theta(\zeta u,q)=\Theta(u^m,q^m) \tag{4.3}
\]

falls on the unique-factor side at `u=1`: only `zeta=1` vanishes.  Different
levels scale the unique normal derivative and monodromy together.  Thus
multi-level theta multiplication does not cross the multiplicity barrier.

## 5. Why geometric Zilber--Pink and period torsors stop earlier

The flat-connection framework of geometric Zilber--Pink places
monodromically atypical weakly special loci in finitely many algebraic
families and stratifies by algebraic monodromy group.  PNRC asks for more:
equality of two specified scalars on a specified order-one normal quotient.
Monodromy group equality does not determine that scalar.

A period torsor similarly says that two lifts differ by some group element
`g`.  On the normal line one obtains in general

\[
 \rho_2=g\rho_1,                                     \tag{5.1}
\]

not `rho_2=rho_1`.  Equality requires

\[
 g\in\operatorname {Stab}(F),qquad
 g|_{N_{F,a}}=1.                                     \tag{5.2}
\]

Neither simple transitivity of the torsor nor finiteness of monodromy data
implies (5.2).

A local countermodel is

\[
 H=x+y,qquad
 \mathcal N_c=\partial_T+c\partial_x-c\partial_y.    \tag{5.3}
\]

For every rational `c`, `N_c(H)=0`; all connections are flat and gauge
equivalent to the trivial one, and the marked special-fibre divisor is the
same.  Yet splitting the horizontal term as `c partial_x` leaves auxiliary
normal residue `-c`.  Equal monodromy and equal marked support therefore do
not determine the PNRC residue.

## 6. The surviving marked logarithmic correspondence

Deligne canonical extension is functorial for regular-singular flat
bundles.  Hence a connection isomorphism intertwines residues.  It yields
PNRC if, in addition, it satisfies all of:

1. it preserves a primitive, unramified base logarithm generator;
2. it preserves the marked order-one Cartier factor;
3. it acts as the identity, not merely a nonzero scalar, on its normal
   generator;
4. the auxiliary class in Note 2070 is the induced connection residue on
   that normal quotient.

Under these hypotheses residue functoriality gives

\[
 \rho_1(a)=\rho_2(a),                                \tag{6.1}
\]

and distinct horizontal labels give the PNRC contradiction.

This **marked logarithmic correspondence lemma** is the narrowest surviving
geometric target found in the audit.  Standard theta identities,
Kummer/Hecke correspondences, geometric Zilber--Pink finiteness, and period
torsor orbit equality each omit at least one of the four markings above.

