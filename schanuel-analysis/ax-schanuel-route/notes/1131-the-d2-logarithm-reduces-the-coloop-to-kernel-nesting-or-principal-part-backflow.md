# The deficit-two logarithm reduces the coloop to kernel nesting or principal-part backflow

## 1. What is unconditional

Let `r_h=(B+h,2)` and let `\widehat C_m` be the source-normalized actual
boundary matrix.  The exact deficit-two chart symbol has `t`-degree at most
one.  The terminal truncated-logarithm vector

\[
 y_0=\sum_{v=1}^{s}{(-1)^{v+1}\over v}e_{B-1,0,0,v}
\]

lies in `ker P` and satisfies, on the complete actual Ferrers boundary,

\[
 \boxed{\widehat C_my_0=
 \sum_{h=0}^{m}b_h(B-1)e_{r_h}.}                 \tag{1}
\]

The truncation error starts at local bidegree `(s+1,2s+2)` and misses the
actual mask: at `h=0` its deficit exceeds `D=2s+1`, while at `h>0` its row
degree exceeds `J`.  Thus (1) is an all-order identity, not a finite
extrapolation.

For every `\lambda\in K_m`, pairing a full lift with (1) gives the one
unconditional same-level equation

\[
 \boxed{
 \sum_{h=0}^{m}b_h(B-1)\lambda_{r_h}=0.}         \tag{2}
\]

At `m=0`, (2) proves `\lambda_(B,2)=0` unconditionally.

## 2. The invalid promotion

The implication

\[
 \lambda\in K_m\Longrightarrow\lambda\in K_h\quad(h<m)      \tag{3}
\]

would turn (2) into an induction proving every `\lambda_(r_m)=0`.
However, (3) is the all-order residual-kernel nesting statement
`K_m subset K_h`.  Note 1084 verifies it only by finite modular
elimination in the displayed charts.

The common lower block `P` does not make (3) formal.  From

\[
 \lambda\widehat C_m\in\operatorname {row}P
\]

one still has to prove

\[
 \lambda(\widehat C_h-\widehat C_m)
 \in\operatorname {row}P.                                  \tag{4}
\]

The difference in (4) is exactly the finite-window endpoint/backflow term.
The actual row mask prevents simply restricting a level-`m` relation to a
lower level.  Consequently the nested-kernel induction of Note 1130 is a
correct conditional theorem, but not yet an unconditional proof.

## 3. The same-level replacement

An unconditional proof can avoid (3) by constructing vectors
`y_(m,0),...,y_(m,m) in ker P` whose deficit-two evaluation matrix on
`r_0,...,r_m` is nonsingular and whose other actual-boundary coordinates
vanish.  Equivalently it suffices to construct the last isolated probe

\[
 \widehat C_my_m=e_{r_m}.                                   \tag{5}
\]

The unshifted logarithm supplies only the first row (2) of this desired
system.  Moving it to source nodes `B-2,B-3,...` is not legitimate by
itself: the omitted logarithm term then enters high-deficit old-wall rows.
Those residues are exactly the corrections that must be cancelled.

## 4. Principal-part formulation of the missing cancellation

Use the all-order inverse-system generators of Note 1094,

\[
 X_{i,k}=\pi_B\left(t^{B+k}G(t)^{-1}e_i\right)\in\ker P.
\]

Their wall values are

\[
 \Lambda_{i,k}(B+j,d)
 =\mathbf1_{j=k}\mathbf1_{d=i}
  -[t^j]e_d^TG(t)Z_{i,k}(t).                    \tag{6}
\]

For the deficit-two coloop, the smallest unconditional target is a
combination `Y_m` of the `X_(i,k)` for which all backflow terms in (6)
cancel except the unit at `(i,k)=(2,m)`:

\[
 \Lambda(Y_m;q,d)=\mathbf1_{(q,d)=r_m}
 \quad\text{on the actual Ferrers boundary}.                 \tag{7}
\]

Thus there are now exactly two honest routes:

1. prove the all-order **column-space** inclusion
   `col(E_h) subset col(E_m)` (equivalently
   `row(E_h^T) subset row(E_m^T)`), hence residual-kernel nesting, and
   apply the conditional logarithm induction;
2. prove the restricted principal-part backflow cancellation (7) directly.

Finite modular checks show (7) is solvable in every audited chart, but do
not give a closed coefficient formula.  Logarithm columns at arbitrary
source nodes can isolate the target in finite boundary computations, yet
they do not generally lie in `ker P`; they therefore cannot replace (7)
without the principal-part correction.

## 5. Current exact frontier

The base coloop `m=0` is proved.  For `m>0`, equation (2) is a uniform new
constraint and Note 1130 proves the desired coloop conditional on kernel
nesting.  The remaining all-order step is (4) or, more narrowly, (7).  No
claim about `d>2` follows even after the deficit-two step is closed; those
layers still require the cross-layer successor mechanism of Note 1128.
