# A rotund irrational cylinder can retain a transverse algebraic pole

## Status

`EXPLICIT GEOMETRIC MODEL / POLYNOMIAL-DESCENT NOT FORCED / SELECTED INCIDENCE STILL OPEN`.

Note 598 shows that ordinary G-function interpolation needs polynomial
descent from a two-point Kummer cover.  This note checks whether the known
minimal-circuit geometry already forces that descent.  It does not.

Work over `F=Qbar` and choose `alpha=sqrt(2)`.  On the affine `s`-line set

\[
 V=(0,1,\alpha),
 \qquad
 A(s)=\left(s,\frac1{s-4},0\right),
 \qquad
 Y(s)=(2,s-2,s-3),                                      \tag{0.1}
\]

and define the ruled surface

\[
                 x=A(s)+tV,
 \qquad y=Y(s).                                          \tag{0.2}
\]

The matched character is `m=e_1`.  Then

\[
       Y^m=2,
       \qquad m\cdot V=0,
       \qquad m\cdot A=s,                                \tag{0.3}
\]

and `[V]=[0:1:sqrt(2)]` is a constant algebraic irrational ruling.  The
transverse functional

\[
                  \ell=(0,-\alpha,1),\qquad \ell\cdot V=0,              \tag{0.4}
\]

has

\[
                  \ell\cdot A(s)=-\frac{\alpha}{s-4}.                    \tag{0.5}
\]

The pole at the nonzero algebraic point `s=4` cannot be removed by a ruling
reparametrization `t -> t+g(s)`, because `ell` kills the ruling direction.
Thus Note 597 condition (5.1) fails intrinsically.

## 1. Proper-rank rotundity

Let `a=(a_1,a_2,a_3) in Z^3` be nonzero.  If

\[
                              a\cdot V=a_2+\alpha a_3\ne0,                \tag{1.1}
\]

then `a dot x` varies with `t`, so the rank-one image has dimension at least
one.  If `a dot V=0`, irrationality of `alpha` gives `a_2=a_3=0`; hence
`a` is a multiple of `e_1` and `a dot x=a_1s` is nonconstant.  Therefore
every rank-one integer projection has dimension at least one.  This also
proves additive freeness.

Now let `M` have rank two.  Its rational kernel is a rational line.  Since
`[V]` is algebraic irrational, `MV` cannot vanish, so the `t`-direction is
visible.  At least one row of `M` is not a multiple of `e_1`; for that row,

\[
                 (s-2)^{M_{i2}}(s-3)^{M_{i3}}                       \tag{1.2}
\]

is nonconstant because the divisors at `2` and `3` are independent.  Thus
the toric output varies with `s`, independently of the visible `t`
direction.  Consequently every rank-two projection has dimension two,
which is exactly proper-rank rotundity for this surface.

The constant multiplicative-character lattice is precisely `Z e_1`: a
relation among `2,s-2,s-3` must have zero exponents at the distinct points
`2` and `3`.  Hence the matched character is the only constant unit
character, while the remaining character directions are not matched to the
ruling.

## 2. Cofactor and residual checks

The two tangent rows are

\[
 r_s=d\log Y/ds-A'(s),
 \qquad r_t=-V.                                          \tag{2.1}
\]

Their first coordinates are `-1` and `0`, so they have rank two generically.
The cofactor vector `c=r_s x V` has constant second and third coordinates
`alpha` and `-1`, while its first coordinate is

\[
              c_1=\alpha\left(\frac1{s-2}+\frac1{(s-4)^2}\right)
                    -\frac1{s-3},                       \tag{2.2}
\]

which is nonconstant.  Thus the cofactor curve moves along the fixed dual
line while the ruling remains algebraic irrational, exactly as in the
rank-one Kummer exception of Note 594.

## 3. What the model does and does not prove

This model satisfies the algebraic consequences currently extracted from a
minimal circuit: proper-rank rotundity, additive freeness, a unique matched
constant character, nonconstant cofactor motion, and a genuine transverse
nonzero algebraic pole.  It therefore proves that those consequences do not
imply polynomial descent or condition (5.1) of Note 597.

It is not a Schanuel counterexample.  At `s=log 2`, the remaining incidence
equations would require a single `t` to satisfy

\[
 e^{t+1/(\log2-4)}=\log2-2,
 \qquad
 e^{\alpha t}=\log2-3,                                  \tag{3.1}
\]

and no theorem currently supplies such a generic selected point.  Thus any
proof that the actual minimal counterexample cannot have a transverse pole
must use a new arithmetic specialization theorem for the selected
exponential incidence, not a stronger rotundity lemma.

## 4. Verdict

`PROVED`: the algebraic shadow of the minimal circuit does not force the
G-function-compatible coefficient restriction.

`PROVED`: the obstruction can be transverse to the ruling and hence cannot
be removed by changing the ruling parameter.

`OPEN`: exploit the selected exponential point itself to exclude this model
or prove a new arithmetic descent statement.

