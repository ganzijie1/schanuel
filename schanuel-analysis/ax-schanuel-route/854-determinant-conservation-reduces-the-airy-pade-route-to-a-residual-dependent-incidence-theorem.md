# Determinant conservation reduces the Airy--Padé route to a residual-dependent incidence theorem

## Status

- **SYNTHESIS:** Notes 834--850 construct a genuine algebraic Padé packet,
  a marked relative Airy extension, its two Smith layers, a same-matrix
  Fitting placement, and nonzero bounded-conjugate algebraic evaluations.
- **CORRECTION:** by the determinant-conservation theorem of Note 556, the
  Airy return slope is a comparison-factor slope.  It cannot by itself give
  growing divisibility of the fixed circuit residual.
- **REDUCTION:** the only live use of the new Padé construction is its exact
  residual-dependent identity `R_L=nu_L+P_L mu`.  A proof now requires a
  congruence or torsion cone acting on this sum before coefficient factors
  are split off.

## 1. The valid accomplishments

Let

\[
 \mu=ye^{-x}-1,
 \qquad \nu_{L,i}=P_{L,i}-yQ_{L,i}.
\]

The three channels satisfy the exact period identity

\[
 \boxed{
 y(e^{-x}P_{L,i}-Q_{L,i})
 =\nu_{L,i}+P_{L,i}\mu.}                                \tag{1.1}
\]

The following facts are unconditional within the stated localizations.

1. The three-channel input has a primitive Airy minor (Notes 841, 845).
2. Its algebraic Pluecker packet is nonzero and Padé-small on the selected
   complex sheet (Note 842).
3. The marked relative Airy object is a nonsplit extension of the exact
   boundary exponential line by the rank-two Airy quotient (Notes 799,
   809, 844).
4. Two consecutive returns expose Smith slopes `1/3,2/3` (Notes 806, 838).
5. The high Fitting ideal occurs in the actual three-channel input matrix
   (Note 849).
6. A congruence-pinned algebraic centre avoiding all packet zeros exists
   with only `O_m(L log L)` height cost (Note 850).

These are reusable structural results.  None alone is a Schanuel
contradiction.

## 2. Why the apparent Airy surplus cancels

Suppose a bordered determinant has the same-minor factorization

\[
 \Delta_{L,T}=u_{L,T}M_I,                                \tag{2.1}
\]

where `M_I` is the fixed nonzero logarithmic circuit minor.  Every insertion,
Frobenius iterate, return row, Smith selector, and Fitting generator used to
transport the Airy block belongs to `u_(L,T)`.  Therefore

\[
 v(\Delta_{L,T})-v(u_{L,T})=v(M_I)                       \tag{2.2}
\]

at a fixed place, and globally

\[
 \operatorname{div}(\Delta_{L,T})
 -\operatorname{div}(u_{L,T})=operatorname{div}(M_I).   \tag{2.3}
\]

The `2T/3` finite layer and the `T/2` quotient metric are both data of
`u_(L,T)`.  Notes 847 and 851--852 exhibit the same cancellation as a
`T/6` selector/Arakelov-degree cost.  Thus choosing `T` larger cannot force
`M_I=0` unless a separate theorem proves residual-dependent divisibility.

This also corrects the conditional implication stated in Note 843: a
metrized Fitting placement is insufficient if its growing factor occurs
only in the coefficient multiplying the residual minor.

## 3. The new information in the Padé identity

Equation (1.1) is not merely `u_T mu`.  It is an affine residual-dependent
sum

\[
 \mathcal R_L=\nu_L+P_L\mu.                              \tag{3.1}
\]

At the selected complex point `mu=0`, `nu_L` is the Padé-small row.  At a
finite realization, a useful theorem would have to show that the **same
sum** (3.1), or a generically acyclic cone built from all three components,
acquires growing torsion after every coefficient-only divisor has been
saturated.

It is not enough to prove that `P_L`, an Airy return matrix, or a theta
operator is highly divisible.  Those are comparison coefficients.  The
finite theorem must involve both terms of (3.1) and change when `mu` changes.

## 4. Residual-dependent incidence target

### Target RDI

Construct, over one flat integral framed-period algebra `A`, a perfect
complex `K_(L,N)(mu)` and a declared scalar/minor `delta_(L,N)(mu)` with:

1. **Typing:** its complex realization sends `mu` to `ye^(-x)-1`, and its
   finite realization uses the same marked Dwork boundary coefficient;
2. **Residual dependence:** after primitive saturation,
   `delta_(L,N)(mu)` is not of the form `u_(L,N) mu` with all growing
   divisibility contained in `u_(L,N)`;
3. **Finite strictness:** for a fixed good place, its residual Fitting
   support or normalized valuation grows with `N`;
4. **Same-minor condition:** the first nonzero complex initial form is the
   fixed cofactor/logarithmic minor `M_I`, not a Cartier-changed minor;
5. **Archimedean control:** the three-channel Padé row (3.1) supplies the
   selected smallness while all other realizations have the charged height
   bound; and
6. **Coherence:** transition in `N` preserves one residual support rather
   than producing unrelated Rees powers.

Target RDI is stronger than a primitive Ext class `A/(p^a mu)`: its
determinant still factors as a comparison coefficient times `mu`.  It must
create residual-dependent torsion in a cone or a direct congruence on the
residual minor itself, as required by Note 556.

## 5. Finite-base normalization caveat

The formulas in Notes 841 and 845 at `(x,y)=(0,1)` describe the normalized
local Airy/Kummer frame.  They do not assert that the arithmetic circuit
`W` contains a global point with those literal coordinates.  At a good
finite point with `x=0` and `y` a unit, a Kummer gauge can normalize the
boundary scalar to one at fixed cost.  Producing a centre with

\[
 ye^{-x}-1\equiv0\pmod{\mathfrak p^N}                   \tag{5.1}
\]

for unbounded `N`, however, is a new residual-incidence assertion; it
cannot be imposed by Minkowski approximation unless the corresponding
finite arc on `W` is first proved to exist.

The closed-point Fermat dilation of Note 30 maps finite points to `(0,1)`
to high jet order, but it moves the complex circuit to `[N]W`; Note 614
explains why this does not automatically yield one fixed arithmetic orbit.

## 6. Consequence

Further Airy Frobenius levels, theta Smith computations, or quotient-metric
refinements do not address Target RDI unless they produce a displayed
relation involving (3.1) or `M_I` itself.  The next useful calculation is
therefore a finite-place analysis of the full affine Padé residual
`nu_L+P_L mu`, with every coefficient-only factor divided out before its
Fitting support is measured.

