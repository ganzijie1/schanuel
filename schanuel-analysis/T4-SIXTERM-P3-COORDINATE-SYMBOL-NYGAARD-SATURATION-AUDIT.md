# T4 six-term prime-three coordinate-symbol Nygaard saturation audit

## 0. Verdict

The source-side ambiguity left by the preceding two audits can be resolved
for the decomposable coordinate symbol.  It is essential not to use the
vanishing Bloch--Gabber--Kato differential as the reason.

On the open torus, and equally on the logarithmic semistable model, each of
`X,Y,Z` gives an integral weight-one Kummer/syntomic Chern class.  Absolute
(log) prismatic cohomology is a filtered `E_infinity` ring and its Nygaard
filtration is multiplicative.  Consequently

```text
c1_syn(X) in N^{>=1}, c1_syn(Y) in N^{>=1}, c1_syn(Z) in N^{>=1}

reg_syn{X,Y,Z}
  = c1_syn(X) cup c1_syn(Y) cup c1_syn(Z) in N^{>=3}.
```

Thus the canonical product representative already belongs to the saturated
third Nygaard source.  Its coordinate in the rank-one quotient
`F^3_naive/N^{>=3} = F_3` displayed by the general `gamma_3` test is zero.
The factorial defect applies to the third divided power of one conormal/PD
generator; it cannot be transferred to a product of three independently
integral weight-one symbol classes.

There are two different mod-three statements:

1. `dlog X wedge dlog Y wedge dlog Z=0` on every special-fibre surface, so
   the BGK image is zero.
2. The syntomic symbol is the reduction of an integral product class, so its
   coefficient Bockstein is zero.

The first statement does not imply the second.  The second follows from the
integral, multiplicative symbol construction.  The mod-three syntomic class
may still be a nonzero element in the kernel of the BGK/differential-symbol
map; this audit does not assert that the entire syntomic class vanishes.

An independent chain-level check reaches the same first obstruction.  With
canonical toric Frobenius, the Frobenius defect of the hypersurface equation
has zero class in the saturated logarithmic Jacobian algebra.  This removes
the first conormal/Fermat-quotient candidate for a hidden Bockstein, but is
not used as a substitute for the multiplicative Nygaard argument.

```text
COORDINATE_SYMBOL_NYGAARD3_PRODUCT_REPRESENTATIVE: SATURATED
NAIVE_PD_F3_QUOTIENT_COORDINATE_OF_XYZ: ZERO
COORDINATE_SYMBOL_MOD3_BGK_CLASS: ZERO
BGK_ZERO_IMPLIES_BOCKSTEIN_ZERO: FALSE
COORDINATE_SYMBOL_SYN_MOD3_COEFFICIENT_BOCKSTEIN: ZERO_BY_INTEGRAL_LIFT
FIRST_CONORMAL_FROBENIUS_DEFECT_CLASS: ZERO
FULL_SYNTHOMIC_CLASS_MOD3: NOT_ASSERTED_ZERO
GLOBAL_PERIOD_TO_INTEGRAL_SYNTHOMIC_LATTICE: NOT_COMPUTED
SCHANUEL_PROVED: FALSE
```

## 1. Why the general `gamma_3` obstruction does not hit this symbol

The previous weight-spectral audit correctly exhibited a rank-one naive PD
direction with

```text
phi(x)=3u,                    u a unit,
phi(gamma_3(x))/27=u^3/6,
N^{>=3} intersection Z_3 gamma_3(x)=3 Z_3 gamma_3(x).
```

Hence the inclusion of the saturated source in the naive source has matrix
`[3]` on that particular direction.  This is a valid warning against using
the naive Fontaine--Messing complex at `p=r=3`.  It is not a calculation of
the coordinate symbol.

The correct integral construction starts in weight one.  For a log unit
`u`, its Kummer/first Chern class has a prismatic logarithm in the first
Nygaard step.  The filtered multiplication has

```text
N^{>=i} Delta{i} tensor N^{>=j} Delta{j}
                    -> N^{>=i+j} Delta{i+j}.             (1.1)
```

Applying (1.1) twice gives an honest source element in `N^{>=3}`.  Product
compatibility of logarithmic syntomic Chern classes identifies this product
with the Milnor symbol `{X,Y,Z}`.  Naturality allows construction first on
the three-dimensional torus and restriction to the hypersurface; the
restriction remains in the filtered third step.  On the compactified log
model, `X,Y,Z` are sections of the groupified log structure, so the same log
Chern construction applies.  The previously found facet residues have
exponent dividing two and introduce no three-primary correction.

Therefore, if `q` denotes the quotient map from the naive third step to its
index-three defect line,

```text
q(reg_source{X,Y,Z})=0 in F_3.                            (1.2)
```

This is an existence statement for the canonical filtered product
representative, not a claim that every cochain representing the same
rational class has zero naive coordinate.

## 2. BGK vanishing versus Bockstein vanishing

Let `bar_xi_syn` be the reduction modulo three of the integral syntomic
product `xi_syn`.  The earlier dimension argument gives

```text
dlog_BGK(bar_xi_syn)
  = dlog X wedge dlog Y wedge dlog Z
  = 0,
```

because a special-fibre component has p-rank two.  This only locates
`bar_xi_syn` in the kernel of the differential-symbol realization.

On the other hand, the coefficient connecting map is calculated from

```text
0 -> Z/3(3) -> Z/9(3) -> Z/3(3) -> 0.
```

The class `bar_xi_syn` lifts to the reduction modulo nine of the same
integral cup product.  Exactness therefore gives

```text
beta_coeff(bar_xi_syn)=0.                                 (2.1)
```

Equation (2.1) is not inferred from BGK.  A hypothetical class in the kernel
of `dlog_BGK` with no `Z/9` lift could have nonzero Bockstein.  Here the lift
is supplied before reduction by the integral syntomic Chern classes.

This also explains what remains possible: `bar_xi_syn` itself can be nonzero
in a lower/conormal or extension layer even though both its BGK image and its
coefficient Bockstein vanish.  Saturation and nonvanishing are separate
questions.

## 3. Independent Frobenius-conormal calculation

At `A=8,b=3`, use

```text
P = 8 Z + 3 Y Z^2 - 1 - X Y^4 Z^7 + X^-1 - Y^-1.
```

Let `phi` fix `Z_3` and send each torus coordinate to its cube.  The integral
Fermat quotient

```text
Q_phi(P)=(phi(P)-P^3)/3
```

measures the failure of this ambient Frobenius lift to preserve the
hypersurface equation.  Work over `F_3` in the Laurent ring and form the
logarithmic Jacobian ideal

```text
J=(P, theta_X P, theta_Y P, theta_Z P).
```

After clearing `X^-1,Y^-1` and saturating by `XYZ` with the variable `T`, an
exact Groebner basis is

```text
(T-1, Z+1, Y-1, X+1).
```

Thus the toric logarithmic critical algebra is the reduced length-one node
at `(X,Y,Z)=(-1,1,-1)`.  Exact reduction gives

```text
X^2 Y^2 Q_phi(P) mod (J, TXYZ-1) = 0.                    (3.1)
```

In particular `Q_phi(P)` has zero class in the local Tjurina/Jacobian line;
equivalently its value at the unique node is zero.  In a chain model where
the first secondary conormal invariant is the class of `Q_phi(P)`, (3.1)
kills it.  This calculation is useful corroboration, but the identification
of an arbitrary PD quotient with that Jacobian line requires a choice of
embedding and null-homotopy.  The canonical conclusion (1.2) instead follows
from filtered multiplicativity and is independent of those choices.

## 4. Minimal source-side diagram

The part needed for this audit is the following filtered diagram:

```text
(N^1 Delta{1})^tensor3  ------------->  N^3 Delta{3}
       | triple c1                           | inclusion
       v                                     v
{X,Y,Z} --------------------------->  F^3_naive Delta{3}
                                                   |
                                                   v q
                                                  F_3.
```

The upper arrow is filtered multiplication, so the composite with `q` is
zero.  The smallest matrix recording the old general defect and the present
symbol coordinate is

```text
N^3_badline -> F^3_naive_badline : [3],
coordinate(reg_source{X,Y,Z}) in coker[3] : [0].          (4.1)
```

No full global Nygaard matrix is needed to determine this one quotient
coordinate.  A full matrix is still needed for primitivity, regulator
nonvanishing, comparison with the complex Gauss--Manin period lattice, and
the desired rank-two height owner.

## 5. Scope and remaining gates

Closed here:

```text
source-side p=r=3 saturation of the decomposable coordinate symbol;
its coordinate in the displayed naive-PD F_3 defect quotient;
its coefficient Bockstein after mod-three reduction;
the first toric conormal Frobenius-defect test.
```

Not closed here:

```text
nonvanishing or primitivity of the integral syntomic class;
all global Nygaard/Hyodo--Kato Smith factors;
integral comparison with the selected complex period/height lattice;
a second independent motivic class;
the rank-two all-place inequality required by the Schanuel route.
```

Framework references:

- Bhatt--Morrow--Scholze, *Topological Hochschild homology and integral
  p-adic Hodge theory*, especially the filtered `E_infinity` structure,
  multiplicative Nygaard filtration, and integral syntomic complexes:
  <https://arxiv.org/abs/1802.03261>.
- Bhatt--Scholze, *Prisms and prismatic cohomology*, Remark 9.5 and Lemma
  9.6 for the prismatic logarithm, weight-one Kummer class, and
  multiplicativity used to pass to higher twists:
  <https://arxiv.org/abs/1905.08229>.
- Niziol, *On syntomic regulators I: constructions*, for logarithmic
  syntomic Chern classes and compatibility with products and Gysin maps:
  <https://arxiv.org/abs/1607.04975>.
- Binda--Lundemo--Merici--Park, *Logarithmic prismatic cohomology, motivic
  sheaves, and comparison theorems*, for multiplicative filtered log
  prismatic/syntomic realizations:
  <https://arxiv.org/abs/2312.13129>.

## 6. Reproducibility

Run

```text
python computations/check_t4_sixterm_p3_coordinate_symbol_nygaard_saturation.py
```

The checker verifies the index-three general PD model, the multiplicative
weight ledger, the zero quotient coordinate, the logical separation of BGK
and Bockstein, the mod-nine lift test, the exact Fermat quotient, the
saturated toric Jacobian Groebner basis, and the zero conormal remainder.

