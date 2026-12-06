# The n=2 cofactor curve still has an isolated transcendental fibre

## Status

`LOWEST-UNKNOWN-RANK / COFACTOR CURVE REDUCTION / RLI-CURVE OR RLI-ROTUND`.

The ternary matched cylinder is not hiding an easier first step. Let

\[
 W\subset\mathbb G_a^2\times\mathbb G_m^2,
 \qquad p=(a,e^a),
 \qquad a_1,a_2\ \mathbb Q\text{-linearly independent},\tag{0.1}
\]

be a `Qbar`-generic point of an irreducible defect-one curve with

\[
              \operatorname{trdeg}_{\mathbb Q}\mathbb Q(a,e^a)=1.
\tag{0.2}
\]

On the normalization `C` of `W`, put

\[
                 \omega_i=d\log y_i-dx_i.\tag{0.3}
\]

If the two forms are not both zero in the function field, the cofactor map
is the nonconstant rational map

\[
                 \kappa:C\dashrightarrow\mathbf P^1,
 \qquad [\omega_1:\omega_2].\tag{0.4}
\]

Nonconstancy of `kappa` is the full differential content available in rank
two. It does not make the selected parameter algebraic or arithmetic.

## 1. Rotundity splits into two cases

For a primitive integer row `r=(r_1,r_2)`, proper-rank rotundity says that

\[
             r\cdot x,\qquad y^r\tag{1.1}
\]

are not simultaneously constant on `W`. There are two possibilities.

### Case A: a constant character

If `y^r=q in Qbar*` on `W`, then rotundity forces `r dot x` to be nonconstant.
After choosing `s=r dot x` as a finite parameter on `C`, the selected point
satisfies

\[
                              s_0=\log q.\tag{1.2}
\]

The missing assertion is a relative logarithm theorem over the function
field of this character curve (`RLI-curve`).

### Case B: multiplicative freeness

If no such `r` exists, `W` is multiplicatively free. Every rank-one toric
projection has dimension two, so the curve is the rank-two free/strictly
rotund equality case. A cofactor parameter `s` is still transcendental at
the selected point; the missing assertion is that an algebraic logarithm
cannot be algebraic over the generic two-variable exponential field
(`RLI-rotund`).

The second statement is exactly the RLI-2 target isolated in Notes 595 and
596 after peeling off the matched character in the ternary presentation.

## 2. Why the cofactor map does not supply a period value

Integrating (0.3) on a simply connected analytic chart gives logarithm
branches, but only at the selected point do we know

\[
                              \log y_i(p)=a_i.\tag{2.1}
\]

The parameter `s_0` is an isolated transcendental fibre of an algebraic
map. Functional Ax--Schanuel controls a varying analytic family and gives
the dimension of its generic graph intersection; it does not control this
one fibre. Restriction of scalars changes the algebraic curve but does not
produce conjugate exponential values, and a norm leaves the local germ
through `p` unchanged.

Conversely, forcing `s_0` to be algebraic would make the relevant additive
coordinates algebraic on the chosen branch. Lindemann--Weierstrass then
rules out a nonzero algebraic additive coordinate whose exponential is
algebraic. Thus the obvious arithmetic specialization points in the wrong
direction.

## 3. Theta/interpolation at rank two

One may form local residuals

\[
                     F_i(s)=\log y_i(s)-x_i(s)\tag{3.1}
\]

and build theta- or Hermite--Padé-weighted jet determinants. A nonzero
cofactor derivative guarantees that some Wronskian is nonzero, so these
determinants can control multiplicity on a fixed algebraic parameter disc.
They do not convert the value `s_0` in (1.2) into an algebraic point. An
algebraic specialization would be excluded by Lindemann, while the actual
transcendental specialization has no height/Galois orbit to which the
determinant estimate can be applied.

Therefore a uniform determinant lower bound at every logarithmic fibre
`s=log q` would itself be a relative Schanuel theorem, not a consequence of
the cofactor map.

## 4. Degenerate differential gate

If both `omega_1` and `omega_2` vanish identically, the generic function
point lies on an analytic exponential leaf. This is a separate functional
degeneracy and is incompatible with the minimal defect-one circuit after
the usual Ax--Schanuel predimension reduction. The nondegenerate case
(0.4) is therefore the relevant one, but its cofactor variation is still
insufficient for arithmetic specialization.

## 5. Verdict

`PROVED`: the lowest unknown rank already contains the same isolated
transcendental-fibre obstruction as the higher-rank matched cylinder.

`PROVED`: theta/jet interpolation can control local multiplicity but cannot
provide the missing height or Galois orbit.

`NEXT TARGET`: prove RLI-curve/RLI-rotund by an arithmetic period realization
or a new selected-fibre specialization theorem; Ax--Schanuel alone does not
close rank two.

