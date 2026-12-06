# The excess line maps to Fermat--Koszul `H^1` through the `p`-Spencer obstruction

## 1. Outcome

There is a genuine positive interface between the derived excess line and
the ambient Fermat--Koszul cohomology of Note 1499.  It is not obtained by
identifying two abstract one-dimensional spaces.  At every good prime it is
the canonical composite

\[
 L_{\rm exc}
 \xrightarrow{\ \psi_{p,V}^{\vee}\ }
 \mathcal D^{*(1)}
 \xrightarrow{\ C^{-1}\ }
 H^1K(\bar Q_1,\ldots,\bar Q_d;P_{<p}),                 \tag{1.1}
\]

where `psi_{p,V}` is projected `p`-curvature, `C^{-1}` is the
Cartier/divided-power class, `P_{<p}` is the `p`-truncated leaf
principal-part module, and

\[
                         \bar Q_i=\delta_i^p-\delta_i.   \tag{1.2}
\]

For the exponential distribution

\[
 \delta_i=\partial_{x_i}+y_i\partial_{y_i},
 \qquad
 \delta_i^p=y_i\partial_{y_i},
 \qquad
 \bar Q_i=-\partial_{x_i}                               \tag{1.3}
\]

in characteristic `p`.  Therefore (1.1) sends an excess conormal `dF` to

\[
             \bigl((\delta_i^p-\delta_i)F|_V\bigr)_i
             =\bigl(dF(-\partial_{x_i})\bigr)_i.         \tag{1.4}
\]

These are exactly the cofactor logarithmic Gauss coordinates.  The map is
nonzero on both the split leaf and a curved model.

The arithmetic ledger has two sharply different layers.

1. The projected `p`-curvature map has a primitive integral lift.  Its
   cofactor output is a unit modulo `p`, not a multiple of `p`.
2. Extending a primitive characteristic-zero excess representative from
   contact `p` to contact `p+1` has exact denominator `p`.  This is the
   `p`-Spencer obstruction represented by (1.1).  Its Cartier cycle has
   coefficient contact exactly `p-1` and Koszul degree one, hence internal
   order `p`.

Thus a real connecting morphism exists, but its first integral realization
already has degree `p` and factorial lattice height.  Twisting it to the
outlying frequencies which carry Note 1499's ambient `p`-torsion introduces
the Fermat quotient `lambda^p-lambda`, with exponential archimedean size.
The interface is mathematically positive; it does not yet give a favorable
slope.

## 2. Clean derived excess theorem and its hypotheses

Let `R` be smooth over a characteristic-zero field or a good discrete
valuation base, let `I` be a regular ideal defining a smooth local complete
intersection `V`, and let `D` be a rank-`d` regular distribution.  Suppose

\[
 \rho:I/I^2\longrightarrow\mathcal D^*|_V,
 \qquad [f]\longmapsto(X\mapsto Xf|_V)                  \tag{2.1}
\]

is surjective and has locally free rank-one kernel `L_exc`.

The conormal rank statement alone is not enough for the claimed derived
formula.  We also assume the clean-LCI conditions:

1. a formal leaf through the intersection is regular of dimension `d`;
2. after restriction to that leaf, `d` of the `d+1` equations form a
   regular sequence defining the classical intersection `Z`; and
3. the rank of (2.1) is constant near `Z`, so the relation line is locally
   free and base change preserves it.

Choose equations `f_1,...,f_d,f_{d+1}`.  Cleanliness allows an invertible
change of Koszul generators over the local ring which sends their leaf
restrictions to

\[
                         (t_1,\ldots,t_d,0),             \tag{2.2}
\]

where `t_1,...,t_d` is a regular sequence.  Hence

\[
 K(f_1,\ldots,f_{d+1})
 \simeq K(t_1,\ldots,t_d)\otimes K(0).                  \tag{2.3}
\]

The first factor resolves `O_Z`; the second is the exterior algebra on the
relation line with zero differential.  Invariantly,

\[
 \boxed{
 H_j\bigl(\mathcal O_V\otimes_R^{\mathbf L}
                 \mathcal O_{\rm leaf}\bigr)
 \simeq \bigwedge^jL_{\rm exc}\otimes\mathcal O_Z.}     \tag{2.4}
\]

For rank-one excess only `H_0=O_Z` and `H_1=L_exc` survive.  At singular,
non-LCI, or non-clean points (2.4) must be replaced by the cotangent complex;
the argument below does not silently assume those cases away.

For `d=2`, the exact split Koszul matrices for `(z_1,z_2,0)` are

\[
 d_1=\begin{pmatrix}z_1&z_2&0\end{pmatrix},\quad
 d_2=\begin{pmatrix}-z_2&0&0\\z_1&0&0\\0&z_1&z_2\end{pmatrix},\quad
 d_3=\begin{pmatrix}0\\-z_2\\z_1\end{pmatrix}.         \tag{2.5}
\]

They have only the residue-field `H_0` and the class of the third Koszul
generator in `H_1`.

## 3. The intrinsic `p`-Spencer obstruction group

In characteristic zero an involutive distribution is formally flattened
and the excess class lifts through every finite restricted differential
power.  Reduction modulo `p` changes the problem: an involutive
distribution need not be `p`-closed.  If `F` represents `ell in L_exc`,
then `delta_iF|_V=0`, but

\[
                         \delta_i^pF|_V=dF(\delta_i^p)    \tag{3.1}
\]

need not vanish.  Because `delta_i^p` is a derivation in characteristic
`p`, (3.1) depends only on the conormal class, not on the chosen equation.

Put

\[
 \mathcal E=T_G/(T_V+\mathcal D),\qquad
 \mathcal E^*=L_{\rm exc}.                              \tag{3.2}
\]

The `p`-curvature map followed by the quotient is

\[
 \psi_{p,V}:\mathcal D^{(1)}\longrightarrow\mathcal E.  \tag{3.3}
\]

Its dual is precisely (3.1).  The first obstruction group for lifting an
excess class across order `p` is therefore

\[
 \boxed{
 \mathfrak {Ob}_p
 =\operatorname {Hom}(L_{\rm exc},\mathcal D^{*(1)})
 \simeq L_{\rm exc}^{-1}\otimes
      H^1K(-N_1,\ldots,-N_d;P_{<p}).}                   \tag{3.4}
\]

The actual obstruction is the section `C^{-1} psi_{p,V}^vee` of (3.4).
This is the explicit obstruction group missing from a purely
characteristic-zero Spencer analysis.

For the exponential distribution, (1.3) makes `psi_{p,V}` surjective at
every good transverse point.  In defect one, (1.1) is consequently nonzero.

## 4. Cartier realization inside the Fermat--Koszul complex

Let `P_{<p}` have divided-power basis

\[
 \gamma_a(z)={z_1^{a_1}\cdots z_d^{a_d}\over a_1!\cdots a_d!},
 \qquad 0\le a_i<p.                                     \tag{4.1}
\]

Writing `N_i gamma_a=gamma_{a-e_i}`, the mod-`p` Fermat operators are
`-N_i`.  The inverse Cartier classes are

\[
 \chi_i=\gamma_{(p-1)e_i}\,\varepsilon_i
 \in H^1K(-N_1,\ldots,-N_d;P_{<p}),                    \tag{4.2}
\]

and give

\[
                         H^1\simeq\mathcal D^{*(1)}.     \tag{4.3}
\]

If the cofactor coordinates of an excess class are `(b_1,...,b_d)`, the
chain representative of (1.1) is

\[
                              c_F=\sum_i b_i\chi_i.      \tag{4.4}
\]

It is a cycle and is non-boundary modulo `p`.  Its coefficient vectors have
total contact exactly `p-1`; adding the Koszul degree gives internal order
`p`.  Thus (4.4) is an obstruction to lifting a contact-`p` excess class,
not a degree-zero vector in the high-contact source of Note 1499.

More explicitly, let `Z_T^1` denote cycles all of whose coefficient vectors
belong to `K_T`.  The filtered comparison obstruction is

\[
 \mathfrak C_T=operatorname {coker}
 \left(Z_T^1\longrightarrow H^1K(-N;P_{<p})\right).      \tag{4.5}
\]

The Cartier residue extracting the coefficients of (4.2) kills boundaries.
It shows

\[
 \mathfrak C_T=0\quad(T\le p-1),\qquad
 \mathfrak C_T=H^1\quad(T\ge p).                        \tag{4.6}
\]

This is the precise sense in which the class does not come from `K_p`, even
though it is the canonical degree-one obstruction to extending the excess
lift beyond contact `p`.

## 5. Split leaf: exact matrices and exact denominator `p`

Take

\[
 V_0:(x_1,x_2,y_1,y_2)=(u,u,1,1)                       \tag{5.1}
\]

and defining equations

\[
 f_1=x_2-x_1,\qquad f_2=y_1-1,\qquad f_3=y_2-1.         \tag{5.2}
\]

Along `V_0`, the conormal-to-distribution matrix is

\[
 \rho_0=
 \begin{pmatrix}-1&1&0\\1&0&1\end{pmatrix}.            \tag{5.3}
\]

Its kernel is generated by `(-1,-1,1)`.  The corresponding excess equation

\[
                         F_0=x_1-x_2-y_1+y_2             \tag{5.4}
\]

satisfies

\[
 ((\delta_1^p-\delta_1)F_0,
   (\delta_2^p-\delta_2)F_0)|_{V_0}=(-1,1)              \tag{5.5}
\]

integrally for every `p>=2`.  This is simultaneously the cofactor Gauss
vector and the projected `p`-curvature vector.  It is primitive: (5.5) has
no `p`-divisibility.

The exact one-step integral obstruction appears after constructing the
contact-`p` lift.  Let

\[
 E_{p-1}(-x)=\sum_{j=0}^{p-1}{(-x)^j\over j!},
\quad
 H_{p-1}=(p-1)!\bigl(y_1E_{p-1}(-x_1)
                    -y_2E_{p-1}(-x_2)\bigr).            \tag{5.6}
\]

This is integral, its excess conormal is `(p-1)!` times the primitive one
and hence remains a `p`-unit, and it has leaf contact exactly `p`.  The
unique leading correction which raises contact to `p+1` is

\[
              -{1\over p}y_1x_1^p+{1\over p}y_2x_2^p.  \tag{5.7}
\]

Therefore the primitive integral contact-`p` line maps to the next contact
lattice with exact cokernel

\[
                              \boxed{\mathbf Z/p\mathbf Z}.             \tag{5.8}
\]

Multiplying the excess class by `p` makes (5.7) integral; no `p`-local unit
multiple does.  This is the integral realization of (3.4).

The cost is already visible: (5.6) has ambient degree `p`, differential
order `p`, and coefficient height `(p-1)!`, hence logarithmic height
`p log p+O(p)`.  The single finite gain `log p` cannot be separated from
this factorial comparison cost in the ordinary polynomial lattice.

## 6. Curved model: the same nonzero obstruction

Take the quadratic bend

\[
 V_\kappa:(x_1,x_2,y_1,y_2)=(u,u,1,1+\kappa u^2).       \tag{6.1}
\]

With

\[
 f_1=x_2-x_1,\quad f_2=y_1-1,
 \quad f_3=y_2-1-\kappa x_1^2,                           \tag{6.2}
\]

the exact conormal matrix is

\[
 \rho_\kappa(u)=
 \begin{pmatrix}
 -1&1&-2\kappa u\\
 1&0&1+\kappa u^2
 \end{pmatrix}.                                         \tag{6.3}
\]

Its kernel is generated by

\[
 c_\kappa=(-1-\kappa u^2,
            -1+2\kappa u-\kappa u^2,1).                 \tag{6.4}
\]

Extending `u` by `x_1`, the resulting exact excess equation is

\[
\begin{aligned}
 F_\kappa={}&\kappa x_1^3-\kappa x_1^2x_2
 -\kappa x_1^2y_1+2\kappa x_1y_1-2\kappa x_1\\
 &+x_1-x_2-y_1+y_2.                                    \tag{6.5}
\end{aligned}
\]

It vanishes on `V_kappa` and both first leaf derivatives vanish there.  Its
cofactor vector is

\[
 b_\kappa(u)=
 (-\kappa u^2+2\kappa u-1,\ \kappa u^2+1).              \tag{6.6}
\]

For every prime `p>=5`, direct iteration gives the exact integral formula

\[
\begin{aligned}
 (\delta_1^p-\delta_1)F_\kappa|_{V_\kappa}
   &=b_{\kappa,1}(u)+p\kappa(3-p-2u),\\
 (\delta_2^p-\delta_2)F_\kappa|_{V_\kappa}
   &=b_{\kappa,2}(u).                                   \tag{6.7}
\end{aligned}
\]

Thus (6.7) reduces exactly to the cofactor Gauss section.  At `u=0` it is

\[
                         (-1+p\kappa(3-p),1),            \tag{6.8}
\]

which is primitive and reduces to `(-1,1)` for every `kappa`.  Curvature
does not kill or `p`-divide the connecting class.  It raises the displayed
algebraic representative from degree one to degree three and contributes
height `O(1+h(kappa))`; the later order-`p` PD lift retains the factorial
cost of Section 5.

For `p=5`, (6.7) reads

\[
 QF_\kappa-b_\kappa=5(-2\kappa(u+1),0),                 \tag{6.9}
\]

which is checked symbolically, not numerically.

## 7. Relation to Note 1499's ambient `p`-content

The natural PD/Cartier module is untwisted, or carries frequencies zero and
one coming from the basic coordinates.  On those blocks

\[
                         \lambda^p-\lambda=0             \tag{7.1}
\]

integrally.  The Cartier cycle (4.4) has zero integral Koszul boundary, so
the primitive projected `p`-curvature map itself contributes no Smith
valuation.  This recovers the unit-lift theorem of Note 41 at chain level.

To hit the ambient torsion blocks of Note 1499, tensor by a character of
integer frequency `lambda>=2`.  Modulo `p` the same Cartier class survives,
but an integral lift has boundary proportional to

\[
                         q_p(\lambda)=\lambda^p-\lambda.  \tag{7.2}
\]

For `d=2`, equal frequency `lambda`, and split cofactor `(-1,1)`, the
degree-one cycle has boundary

\[
                         q_p(\lambda)(\chi_1+\chi_2).     \tag{7.3}
\]

It is divisible by `p`; it is exactly divisible by `p` when the Fermat
quotient `(lambda^p-lambda)/p` is nonzero modulo `p`.  For `p=5` and
`lambda=2`, (7.3) has coefficient `30` and valuation one.

This does connect the excess line to the ambient higher `p`-content, but
the twist is additional data, not selected by `L_exc`.  Its coefficient
height is at least `lambda^p-lambda`, of logarithmic size
`p log lambda+O(1)`, and the Cartier representative still has divided-power
degree `p-1`.  Frequencies zero or one are canonical and gain-free;
outlying frequencies carry `p`-content and return it as exponential height.

## 8. Contact, degree, and height ledger

| object | nonzero? | contact/order | degree | integral/height cost |
|---|---:|---:|---:|---:|
| derived excess `H_1` | yes | first conormal | 1 | primitive |
| projected `p`-curvature/cofactor | yes | operator order `p` | split 1, curved 3 | primitive `p`-unit |
| Cartier cycle `sum b_i chi_i` | yes | coefficient contact `p-1`, total degree `p` | `p-1` PD | `(p-1)!` in ordinary lattice |
| contact `p -> p+1` lift | obstructed | one step | leaf degree `p`, ambient degree `p+1` | exact denominator `p` |
| outlying-frequency Koszul lift | yes mod `p` | same Cartier order | plus character degree | boundary `lambda^p-lambda` |

The positive conclusion is that the geometric excess class and the
Fermat--Koszul `H^1` class are the same `p`-Spencer obstruction under
projected `p`-curvature and Cartier.  The negative quantitative conclusion
is narrower: the canonical comparison is a unit, while the first actual
`p` factor appears only at an order-`p` divided-power extension whose
ordinary height is already factorial.  Any successful use must keep the PD
lattice globally and avoid paying that comparison cost, or couple the class
to a two-radius analytic gain larger than it.

## 9. Reproducibility

`tools/check-excess-to-fermat-koszul-interface.py` verifies exactly:

- the matrices (2.5) and `H_0=Z`, `H_1=L_exc`;
- the split and curved conormal kernels;
- the split cofactor vector `(-1,1)` from `delta_i^p-delta_i`;
- the curved identity (6.9) and primitivity at the base point;
- the exact denominator five in the contact `5 -> 6` lift;
- nonvanishing of the cofactor Cartier class in ambient mod-5 `H^1`;
- zero integral boundary at frequency one and exact valuation one at
  frequency two (`2^5-2=30`); and
- exact coefficient contact four, not five, of the Cartier representative.

The checker uses `p=5` for the integral matrices.  Equations (3.1),
(5.6)--(5.8), (6.7), and (7.2)--(7.3) prove the parameter statements.
