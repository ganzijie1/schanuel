# The marked relative `K_2` symbol has the right Leray type but unit Gysin length

## Status

- **THEOREM:** the symbol `{1+mu,z-1}` is a genuinely relative class.  Its
  tame symbol at the marked divisor `z=1` is exactly `1+mu`, and its
  regulator occupies Leray bidegree `(1,1)`.
- **NO-GO:** because the marked divisor is smooth and primitive, its Gysin
  map is a unit.  After Kummer and Airy normalization, the class has only
  simple residual length and no positive Smith gain.
- **TARGET:** a useful relative cycle must have residual-dependent
  degeneration or nontrivial vanishing-cycle multiplicity; a smooth marked
  section is insufficient.

## 1. The canonical relative symbol

Let `B` carry the Kummer residual coordinate `mu`, let

\[
 X=\mathbb A_z^1\times B,
 \qquad D=\{z=1\},
 \qquad U=X\setminus D.
\]

The units `1+mu` and `z-1` on `U` define

\[
 \Xi_{\rm mark}=\{1+\mu,z-1\}\in K_2(U).                 \tag{1.1}
\]

With the convention

\[
 \partial_D\{f,g\}
 =(-1)^{v_D(f)v_D(g)}f^{v_D(g)}g^{-v_D(f)}|_D,
\]

one has

\[
 \boxed{\partial_D\Xi_{\rm mark}=1+\mu.}                 \tag{1.2}
\]

Thus this class really transmits the Kummer residual to the marked Airy
boundary.

## 2. Correct Leray position

Its de Rham regulator has leading logarithmic form

\[
 d\log(1+\mu)\wedge d\log(z-1).                           \tag{2.1}
\]

The first factor is a base one-form and the second a relative fibre
one-form.  Hence (2.1) lies in Leray bidegree `(1,1)`, not `(2,0)`.  It
therefore avoids the type obstruction for pulled-back base symbols in Note
587.  This is the smallest natural relative `K_2` carrier for the marked
cone.

## 3. Unit Gysin calculation

Locally at `D`, put `s=z-1`.  The divisor is cut out by the primitive regular
parameter `s`, so its conormal sequence is

\[
 (s)/(s^2)\simeq\mathcal O_D\,ds.                         \tag{3.1}
\]

The residue map sends

\[
 d\log s\longmapsto1.                                    \tag{3.2}
\]

Thus the localization/Gysin matrix contains a unit pivot.  At every good
finite prime the syntomic boundary of (1.1) is the Kummer class of `1+mu`
multiplied by this unit.

The two remaining normalizations are also units:

1. Note 858 proves that the first divided Kummer coordinate has Jacobian
   one at `mu=0`.
2. Notes 802, 857, and 860 prove that the marked Airy boundary Frobenius,
   transverse second fundamental form, and normalized low-slope return are
   units after their declared slope factors are removed.

Therefore the saturated local cone of (1.1) reduces to

\[
 [R\xrightarrow{\ \mu\ }R]                               \tag{3.3}
\]

up to acyclic unit summands.  Its residual Fitting ideal is `(mu)` and its
intersection length is one.

## 4. Why powers of the marked equation do not help

Replacing `z-1` by `(z-1)^m` gives

\[
 \partial_D\{1+\mu,(z-1)^m\}=(1+\mu)^m.                  \tag{4.1}
\]

For fixed `m`, the linear residual coefficient is `m mu`.  If `m` is a
unit, primitive saturation again gives `(mu)`.  If a prime divides `m`, the
extra factor is a fixed source multiplicity, not level-growing residual
content, and disappears from a uniform adelic argument after the source
divisor is made primitive.

Thus ordinary thickening of the same smooth marked section merely repeats
the Rees-power/fixed-multiplicity obstruction.

## 5. Refined geometric target

To obtain more than (3.3), the fibre divisor itself must acquire
residual-dependent singularity or ramification.  A candidate family

\[
 D_{\mu}=\{g(z,a,\mu)=0\}\subset X                         \tag{5.1}
\]

must satisfy all of the following:

1. its normalization remains algebraic and compatible with the Airy
   exponential twist;
2. the discriminant or vanishing-cycle module is supported on the actual
   Padé residual ideal, not on an external boundary;
3. after primitive saturation its Gysin/nearby-cycle map has a nonzero
   nonunit elementary divisor; and
4. the complex realization remains transverse enough to give the required
   exceptional-intersection contradiction.

This is now a geometric exceptional-intersection problem: construct a
moving relative cycle whose degeneration occurs exactly on the exponential
residual locus.  The fixed smooth marked point `z=1` cannot do it.

