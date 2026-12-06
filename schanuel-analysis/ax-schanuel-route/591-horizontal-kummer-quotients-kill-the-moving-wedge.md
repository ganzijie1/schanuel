# Horizontal Kummer quotients kill the moving wedge

## Status

`COMPLETE LOW-RANK LINEAR-SYSTEM TEST / GENERIC NO-GO / DEGENERATE AFFINE
EXCEPTION`.

Note 588 leaves a precise branch-overlap question.  The primitive wedge

\[
 R_{ij}=V_i(\ell_j-A_j)-V_j(\ell_i-A_i)
\]

changes additively under a Kummer branch translation.  Could a horizontal
algebraic quotient kill that additive term while retaining `R_ij` as a
nonzero line-valued Pearlstein--Schnell infinitesimal section?

For a generic two-dimensional Kummer branch, the answer is no.  Killing the
branch translations kills the whole logarithmic wedge direction.  The
algebraic `V wedge A` correction may remain, but the strict coefficient
`R_ij` does not.  A rank-two affine-line extension survives only in the
degenerate case where the projected branch cocycles span one constant
direction; for full projected monodromy this forces `V_i/V_j` to be
constant.  That affine extension is a Kummer torsor with no distinguished
zero, so it does not provide the coherent line section required by Note 588.

## 1. Algebraic Kummer system and branch law

Let `K=Qbar(B)` and work on an open subset on which all data are regular.
Put

\[
 h_k=\ell_k-A_k,
 \qquad
 \beta_k=d\log Y_k-dA_k.                                  \tag{1.1}
\]

The shifted Kummer solution column

\[
                         H=(1,h_1,h_2,h_3)^{\mathsf T}     \tag{1.2}
\]

satisfies

\[
 dH=
 \begin{pmatrix}
 0&0&0&0\\
 \beta_1&0&0&0\\
 \beta_2&0&0&0\\
 \beta_3&0&0&0
 \end{pmatrix}H.                                          \tag{1.3}
\]

Let `M subset Q^3` be the rational span of the Kummer monodromy vectors.
For `m in M`, branch continuation gives

\[
                         h\longmapsto h+\tau m,
 \qquad \tau=2\pi i.                                      \tag{1.4}
\]

For a fixed pair `i != j`, define the moving row

\[
 w=V_i e_j^*-V_j e_i^*,
 \qquad R_{ij}=w(h).                                      \tag{1.5}
\]

Its exact branch change is

\[
                         \Delta_mR_{ij}=\tau w(m)
                         =\tau(V_i m_j-V_jm_i).             \tag{1.6}
\]

The algebraic shift by `A` changes the origin and the lower-left forms
`beta_k`.  It does not change `M`, `w`, or (1.6).

## 2. Classification of horizontal maps to a line

Let `L` be an algebraic line with connection written in one rational frame
as

\[
                              dy=\omega y.                  \tag{2.1}
\]

Every algebraic linear contraction of (1.2) has the form

\[
                              y=q_0+q\cdot h,
 \qquad q_0\in K,\quad q\in K^3.                          \tag{2.2}
\]

It is horizontal if and only if coefficient comparison in `dy=omega y`
gives

\[
                              dq=\omega q,                  \tag{2.3}
\]

\[
                              dq_0+q\cdot\beta=\omega q_0.  \tag{2.4}
\]

These two equations classify all algebraic maps from the rank-four Kummer
system to a line.

If `q` is nonzero, (2.3) says that all nonzero coordinate ratios of `q` are
constant.  Hence

\[
                              q=f c,
 \qquad c\in\overline{\mathbf Q}^{3},\qquad
 \omega=d\log f.                                          \tag{2.5}
\]

Writing `q_0=fa`, equation (2.4) becomes

\[
                              da=-c\cdot\beta.              \tag{2.6}
\]

Conversely, (2.5)--(2.6) produce every horizontal line map.  Thus there are
only two possibilities:

1. `q=0`, giving a map through the algebraic constant coordinate; or
2. a fixed constant projective logarithmic direction `c`, with the exactness
   condition (2.6).

The desired moving row `w` can occur only if

\[
                         [V_i:-V_j]\in\mathbf P^1
                         \quad\hbox{is constant}.           \tag{2.7}
\]

Even then, if the contraction itself is horizontal, (2.6) makes it a
solution of a homogeneous rank-one equation.  A nonzero horizontal line
solution cannot have an isolated zero.  It therefore cannot equal the
simple residual `R_ij` of Note 564.

## 3. Strict branch descent to a coherent line kills the coefficient

The Pearlstein--Schnell quotient in Note 588 need not make `R_ij` a
horizontal solution.  It must nevertheless be a single-valued algebraic
coherent section.  Suppose on one logarithmic chart it satisfies the strict
coefficient identity

\[
                              q_{PS}=R_{ij}u,                \tag{3.1}
\]

where `u` is nonzero in a generically locally free algebraic line quotient.
On a Kummer overlap the left side is unchanged.  An algebraic line frame
changes multiplicatively, while (1.6) is additive.  Consequently (3.1) on
both branches forces

\[
                              w(m)u=0\qquad(m\in M).         \tag{3.2}
\]

Allowing a rank-one monodromy character does not alter this conclusion. The
source monodromy is unipotent, and a nonzero equivariant map to a line can
meet only the eigenvalue-one part of that line. Thus the target character is
trivial on the nonzero image.

At the generic point the line is torsion-free and `u != 0`, so

\[
                              w|_M=0.                        \tag{3.3}
\]

One cannot compensate (1.6) by a multiplicative frame change: the required
factor would be `R_ij/(R_ij+Delta_mR_ij)`, which depends on logarithms, has
singularities at the residual zero, and is not an algebraic horizontal
transition function.

Let `M_ij` be the projection of `M` to the `(i,j)` coordinates.

### Full projected monodromy

If `dim M_ij=2`, equation (3.3) gives

\[
                              V_i=V_j=0,                    \tag{3.4}
\]

which is incompatible with the nonzero primitive wedge row.  Equivalently,
any linear quotient which kills the full branch subspace kills both
logarithmic coordinates and hence the complete logarithmic part
`V_i ell_j-V_j ell_i`.  It may retain the algebraic correction
`-(V_iA_j-V_jA_i)`, but that is not `R_ij`.

### Rank-one projected monodromy

If `M_ij` is generated by `(a,b) != 0`, then (3.3) is

\[
                              V_i b-V_j a=0.                \tag{3.5}
\]

Thus `[V_i:V_j]=[a:b]` is constant.  Choose a constant row `c` annihilating
`M_ij` and write `w=fc`.  Here `M` is the span of the monodromy vectors for
all loops in `U`, not only the local loops around the boundary.  Therefore
the single-valued function `c dot ell` has differential `c dot dlog Y` with
zero periods.  Its logarithmic residues also vanish, so it extends to a
holomorphic function on the compactification; that function is constant.
Consequently

\[
                              c\cdot\ell=C                  \tag{3.6}
\]

is a flat Kummer constant, and

\[
                              R_{ij}=f(C-c\cdot A).          \tag{3.7}
\]

This is the only surviving logarithmic expression.  It is affine in a flat
period constant, not an algebraic line section with a canonical origin.

## 4. Complete rank-two affine-extension test

An affine line torsor modeled on `(L,nabla_L)` has a rank-two linearization

\[
                         0\longrightarrow L\longrightarrow E
                         \longrightarrow\mathcal O\longrightarrow0.        \tag{4.1}
\]

In a local affine coordinate its branch law is

\[
                              r\longmapsto r+c_m,           \tag{4.2}
\]

where every `c_m` must be a horizontal section of `L`.  To absorb (1.6), one
needs

\[
                              c_m=\tau w(m).                 \tag{4.3}
\]

If `dy=omega y` trivializes `L`, horizontality is

\[
                              dc_m=\omega c_m               \tag{4.4}
\]

for every `m`.  Hence all nonzero ratios `c_m/c_n` are constants.  We obtain
the exact criterion

\[
 \boxed{
 \dim_{\overline{\mathbf Q}}
 \operatorname {span}\{w(m):m\in M\}\le1.}                \tag{4.5}
\]

For `dim M_ij=2`, the functions in (4.5) span the same constant vector space
as `V_i,V_j`; thus (4.5) is equivalent to

\[
                              d(V_i/V_j)=0.                 \tag{4.6}
\]

when both entries are nonzero.  A genuinely moving projective ruling fails
(4.6), so even an affine line cannot absorb all branch changes horizontally.

When (4.6) holds, choose `f` spanning the common function line and equip
`L` with `omega=dlog f`.  Then (4.3) defines a legitimate affine Kummer
extension, and (3.7) is its local affine coordinate.  This is a real
exception, but it does not close the route:

1. the torsor has no distinguished zero section;
2. choosing one amounts to choosing the period constant `C`;
3. an invariant algebraic map from a nontrivial translated affine line to a
   vector line is constant; and
4. the infinitesimal invariant of `R_ij/f` is `-d(c dot A)`, not
   automatically `-R_ij nu`.

Thus the affine exception preserves a Kummer value torsor, not the strict
Pearlstein--Schnell coefficient section.

## 5. Rank three can store the translations but has no scalar return

If (4.5) fails with two independent translation functions, one can place
them in a rank-two vector carrier `L_i op L_j`, with separate
connections `dlog V_i` and `dlog V_j`.  Its affine linearization has rank
three and stores

\[
                         m\longmapsto(m_jV_i,-m_iV_j).       \tag{5.1}
\]

However the summation map which would recover
`V_i m_j-V_jm_i` in one line is horizontal only when the two line
connections agree, which is exactly (4.6).  Otherwise rank three stores the
branch vector but cannot return it to the scalar residual.

The moving algebraic vector `A` can change the affine origin in this carrier.
It does not make the scalar return horizontal.  Any chosen nonhorizontal
summation produces the extra derivative term already isolated in Note 587.

## 6. Relation with the depth-two classification of Note 572

The preceding calculation is the degree-one version of Note 572's
augmentation argument.  A line target has trivial unipotent monodromy, so a
horizontal map to it kills the relevant image of `JE`.  Note 572 proves the
stronger depth-two statement that every return to the primitive square-zero
Kummer module kills `J^2E`.

Adding the rank-three chain or either rank-four abelian Loewy type from Note
572 does not change Sections 2--5:

1. the degree-two bottom is killed by every return to the primitive module;
2. the degree-one branch translations must still satisfy (3.3) for a line
   quotient;
3. a map between associated-graded trivial lines is an extra frame; and
4. moving `V,A` give a generic unit, an identically zero map, or a
   residual-dependent contraction.

The rank-two affine exception is an `Ext^1` torsor, not a hidden surviving
`J^2` class.  A Heisenberg or polylogarithmic extension may carry new central
data, but Note 572 shows that its ordinary equivariant return also kills the
central layer.  It would need a new coefficient morphism rather than a
different low-rank gauge of the Kummer system.

## 7. Consequence for the PS infinitesimal route

For a generically locally free line quotient in Note 588, the strict formula
`q_PS=R_ij u` can pass the branch test only if `w|_M=0`.  Therefore:

1. with full projected Kummer monodromy it is impossible;
2. with rank-one projected monodromy it reduces to the affine constant form
   (3.7);
3. that affine form has no canonical algebraic zero and its derivative has
   the wrong coefficient in general; and
4. increasing the low rank stores more branch coordinates but supplies no
   horizontal scalar return.

A viable PS construction must therefore use a genuinely relative filtered
extension whose canonical coherent quotient is already branch invariant and
whose algebraic section has wedge zero locus intrinsically.  It cannot be
obtained by applying a horizontal low-rank quotient to the Kummer solution
and then declaring one logarithmic branch to be the scalar coefficient.

## 8. Verdict

`CLASSIFIED`: equations (2.3)--(2.6) give all algebraic horizontal maps from
the shifted rank-four Kummer system to a line.  Their logarithmic direction
is projectively constant.

`PROVED`: for full `(i,j)` Kummer monodromy, killing `Delta R_ij` in a
torsion-free line quotient kills the logarithmic wedge direction and makes
the strict coefficient identity impossible.

`CLASSIFIED`: a rank-two affine line absorbs the branch law exactly when the
functions `{w(m)}` span at most one constant direction.  Under full
projected monodromy this is equivalent to constant `V_i/V_j`.

`SURVIVING BUT INSUFFICIENT`: in that degenerate case
`R_ij=f(C-c dot A)` survives as an affine Kummer coordinate.  The missing
choice of `C` is precisely a rigidification/period choice, and the affine
torsor has no canonical zero section.

`OPEN`: a genuinely relative arithmetic filtered extension with an
intrinsic branch-invariant coherent quotient whose infinitesimal section is
strictly `R_ij` times a generic unit.
