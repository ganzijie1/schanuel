# Note 2090. The Ceresa derivative has no symplectic scalar character

## 1. The missing map in CCR

Note 2089 isolates a nowhere-vanishing transverse Ceresa line on the
genus-three hyperelliptic divisor. To compare it with

\[
 \theta=d\log z-dt,
\]

one needs an algebraic scalar realization of that line.

The Ceresa normal function takes values in the intermediate Jacobian of

\[
 V=\Lambda^3_0H,
\]

where \(H\) is the standard rank-six symplectic local system. A scalar
logarithm direction would require, before evaluating at one point, a
monodromy-equivariant morphism

\[
 V\longrightarrow\mathbf Q(1)                         \tag{1.1}
\]

or an equivalent invariant scalar quotient of the residual variation.

## 2. The central involution kills every such map

The element

\[
 -I\in\operatorname{Sp}(H)
\]

acts on \(\Lambda^3H\), and hence on \(\Lambda^3_0H\), by

\[
 (-1)^3=-1.
\]

Geometric monodromy acts trivially on the constant Tate line
\(\mathbf Q(1)\). Therefore an equivariant map \(\phi\) as in (1.1) would
satisfy

\[
 \phi(-v)=\phi(v).
\]

By linearity,

\[
 \phi(-v)=-\phi(v),
\]

so

\[
 \boxed{\phi=0.}                                      \tag{2.1}
\]

Equivalently,

\[
 \operatorname{Hom}_{\operatorname{Sp}_6}
 (\Lambda^3_0H,\mathbf Q(1))=0.                       \tag{2.2}
\]

Passing to an ordinary finite level structure does not repair this.
Its monodromy subgroup is still Zariski dense in \(\operatorname{Sp}_6\),
so every rational equivariant morphism extends to the Zariski closure and
again vanishes.

## 3. Consequence for Note 2089

The pointwise nonzero Ceresa derivative cannot be sent canonically to the
scalar class

\[
 [\theta_E]\in E/L
\]

over the full hyperelliptic locus. Choosing a linear functional only at one
fiber is not enough: it is not horizontal, does not define an algebraic
variation morphism, and cannot be used to build the marked algebraic
incidence required by CCR.

Thus the universal CCR theorem stated as an open target in Note 2089 is
false without additional symmetry-breaking data.

This does not invalidate Hain's nonvanishing theorem. It says that the
nonzero class lives in a genuinely higher-rank symplectic representation,
whereas the exponential rank-one normal form needs a scalar character.

## 4. Why one plumbing parameter still collapses

For a one-node degeneration with plumbing parameter \(q\), the nilpotent
orbit has the local form

\[
 \Phi(q)=
 \exp\!\left(\frac{\log q}{2\pi i}N\right)
 \exp\Gamma(q)F_\infty.
\]

The canonical logarithmic period coordinate is

\[
 T=\frac{\log q}{2\pi i}.
\]

If the toric coordinate is the algebraic smoothing coordinate \(z=q\),
then the leading residual is identically

\[
 d\log z-2\pi i\,dT=0.                                \tag{4.1}
\]

The holomorphic correction \(\Gamma(q)\) has no logarithmic residue. Hence
the ordinary one-node smoothing coordinate reproduces the
Kodaira--Spencer cancellation of Notes 2069 and 2085; it does not
scalarize the Ceresa derivative.

## 5. The symmetry-breaking replacement

A scalar quotient can appear after restricting monodromy to a subgroup
that fixes an integral covector or an isotropic flag. This is not supplied
by finite level structure. It must come from the boundary geometry itself,
for example from several ordered vanishing cycles.

There are two possible architectures.

### 5.1 Use the \(H\)-component of a pointed residual normal function

Hain's boundary formula for pointed curves contains, besides the primitive
Ceresa component, normal functions \(\kappa_p,\kappa_q\) valued in \(H\).
If the boundary monodromy fixes a nonzero covector

\[
 \ell\in H^\vee,
\]

then

\[
 \ell(\kappa_p-\kappa_q)
\]

is a scalar normal function. Its derivative is a candidate for
\(d\log z-dt\) modulo the old line.

### 5.2 Contract the primitive component with a fixed flag

To obtain a scalar from \(\Lambda^3_0H\), one can contract against a
monodromy-fixed three-vector. This requires a sufficiently large ordered
isotropic/symplectic flag of vanishing cycles. A single node supplies only
one distinguished cycle and is insufficient.

Both mechanisms require a multilevel degeneration.

## 6. The revised boundary target

Replace CCR by the following.

> **Flagged quotient realization (FQR).** Construct a defect-neutral
> algebraic boundary incidence with an ordered monodromy-invariant flag
> such that:
>
> 1. the old excess line is a constant Tate/Hodge subvariation;
> 2. the flag defines a horizontal scalar quotient of the residual normal
>    function;
> 3. the quotient derivative is nonzero at the selected point;
> 4. its conormal realization is
>    \([d\log z-dt]\in E/L\).

FQR is compatible with the “multilevel theta lift past multiplicity”
proposal: each additional level must add genuine invariant flag data, not
repeat the same nilpotent operator.

The first calculation for FQR is now representation-theoretic and finite:
decompose the residual normal-function representation under the parabolic
stabilizer of the proposed vanishing-cycle flag and locate a one-dimensional
quotient not equal to the old Tate line.

## Source

* R. Hain, *The Rank of the Normal Functions of the Ceresa and Gross--Schoen
  Cycles*, <https://arxiv.org/abs/2408.07809>, especially the boundary
  decomposition in Part V.

