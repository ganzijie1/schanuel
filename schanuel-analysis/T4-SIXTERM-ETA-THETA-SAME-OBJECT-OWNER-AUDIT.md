# T4 eta-to-theta same-object owner audit

> **Same-lattice refinement.**
> `T4-SIXTERM-TSYM-COMMONROY-SAME-LATTICE-AUDIT.md` proves that the
> bivariate Hasse coefficient consumer is the perfect integral dual
> `Sym^h(V^*)` of `TSym^h(V)`.  Hence Hasse evaluation itself has comparison
> index one and matrix `TSym^h(C)^T`.  The index in (0.2) is required only
> when converting to the ordinary symmetric owner or when the tensor
> polarization is used to identify `TSym^h(V)` with its own dual.  The
> actual vector-valued attachment to the selected Common--Roy endpoint
> remains open.

## 0. Verdict

Let

```text
V = R^1 pi_* Z(1)(1) = R^1 pi_* Z(2)
```

on the smooth punctured base of the elliptic pencil, and let `E_eta` be the
admissible normal-function extension defined by the corrected elliptic
`K2` class

```text
eta = 3{U,V}+7{t,U/V}.
```

The rational Hodge realization has a canonical same-object theta lift:
take `Sym^h(E_eta)` with its filtration by the number of `V` factors.  Its
top graded piece is `Sym^h(V)`.  If `e` is the framed local lift of `1` and

```text
D = gr_V(nabla e): T_B -> V,
```

then the order-`h` principal symbol satisfies

```text
gr_top(nabla^h(e^h)) = h! Sym^h(D).                    (0.1)
```

Equivalently, in Hasse/divided-power normalization the factor `h!`
disappears.  At `(A,b)=(8,3)`, after the primitive circuit comparison, this
is exactly the previously computed matrix `Sym^h(C)`, where

```text
C=[[-16,8],[3,9]],  SNF(C)=(1,168).
```

Thus the **rational principal-symbol same-object gate is closed**.  This is
stronger than a bare Smith calculation: the symbol is realized by the
filtered tensor construction on the actual eta normal function.

It does not close the integral motivic/syntomic or Common--Roy gates.  The
natural integral coefficient lattice for moments is `TSym^h(V)` (symmetric
tensors/invariants, or divided powers), while the polynomial lattice in the
existing Smith audit is `Sym^h(V)` (coinvariants).  For rank two the natural
comparison has diagonal factors

```text
binom(h,0), binom(h,1), ..., binom(h,h),
```

and hence index

```text
I_h = product_(i=0)^h binom(h,i)
    = (h!)^(h+1) / (product_(i=0)^h i!)^2.             (0.2)
```

No inverse exists integrally at primes at most `h`.  Working throughout in
`TSym` avoids applying this comparison.  The abstract Hasse consumer on the
perfect integral dual has now been constructed, but the current scalar
Common--Roy endpoint has not been enlarged to the required rank-`h+1`
vector Hasse endpoint on the same object key.

Finally, the higher Eisenstein classes supplied by the elliptic
polylogarithm are not powers of `eta`.  Their coefficient object, twist and
cohomological degree are different.  Consequently the elliptic-polylogarithm
moment maps provide genuine motivic and syntomic `TSym^h` owners, but do not
prove the required evaluation identity with `Sym^h(D)`.

## 1. The filtered tensor realization

The regulator of `eta` gives, over the smooth punctured base, an admissible
extension

```text
0 -> V -> E_eta -> Z(0) -> 0,                          (1.1)
```

after the already declared localization away from two-primary torsion.  Its
weight-minus-three kernel has types `(-1,-2),(-2,-1)` and the elliptic cup
pairing `V tensor V -> Z(3)`.

The tensor category of admissible variations is closed under symmetric
powers.  Filter `Sym^h(E_eta)` by the number of factors from `V`.  Then

```text
gr^k Sym^h(E_eta) = Sym^k(V),       0<=k<=h.            (1.2)
```

This is a length-`h` mixed variation.  It must not be relabelled as a single
extension

```text
Ext^1(Z(0),Sym^h(V)).
```

Choose the framing of (1.1) and a local lift `e` of `1`.  The top symbol of
one derivative is `D`.  Applying the connection `h` times to `e^h`, every
term reaching `gr^h` must differentiate each of the `h` factors exactly
once.  There are `h!` orders, proving (0.1).  Derivatives landing twice on
one factor remain in lower filtered degree and disappear from the principal
symbol.  Therefore the polarized Hasse operator gives

```text
gr_top((1/h!) nabla^h(e^h)) = Sym^h(D)                 (1.3)
```

over `Q`.  In a divided-power principal-parts construction (1.3) is the
integral formula, provided both source and target are kept in their divided
power lattices.

For the six-term owner, `D` in primitive circuit coordinates is `C`.
Consequently (1.3) recovers the exact top matrix and the all-order Smith
factors

```text
SNF(Sym^h C)=(1,168,...,168^h).                        (1.4)
```

This proves a same-normal-function origin for (1.4), not merely an analogy
with multiplicity lifting.

## 2. Weight and polarization audit

Put `H=R^1 pi_* Z(1)`, of weight `-1` and Hodge types `(0,-1),(-1,0)`.
Then `V=H(1)`.  Hence

```text
weight Sym^h(V) = -3h,
types = (-h-i,-2h+i),             0<=i<=h,
pairing Sym^h(V) tensor Sym^h(V) -> Z(3h).             (2.1)
```

The last pairing is symmetric for even `h` and alternating for odd `h`.
It is not integrally unimodular on the naive monomial lattice.  If
`x^[h-i]y^[i]` is the divided symmetric basis, its natural comparison with
the polynomial monomial `x^(h-i)y^i` is

```text
x^[h-i]y^[i] |-> binom(h,i) x^(h-i)y^i.               (2.2)
```

Equation (0.2) follows.  Its logarithm has leading order

```text
log I_h = h^2/2 + O(h log h).                           (2.3)
```

Thus this missing lattice comparison has the same quadratic scale as the
`168^(h(h+1)/2)` Smith cost.  At `h=N^(33/50+o(1))` it does not change the
power exponent `33/25`, but it is not a fixed constant and cannot be omitted
from an all-place return.

The ordinary normalization (0.1) adds only `log(h!)=O(h log h)`.  It can be
removed by Hasse normalization away from primes at most `h`, or avoided by
using divided powers from the start.  Neither observation supplies a
primitive comparison to the existing endpoint lattice.

## 3. Why the elliptic Eisenstein hierarchy does not prove the identity

The elliptic polylogarithm does provide genuine higher coefficient classes.
With the convention above, its weight-`h` Eisenstein specialization has the
form

```text
Eis^h in H^1(Y_1(3), TSym^h(H)(1)).                   (3.1)
```

Motivic, de Rham and (on the appropriate ordinary locus) syntomic
realizations of these classes are known.  Integral p-adic constructions use
`TSym` and moment maps

```text
mom^h : Lambda(H_Zp) -> TSym^h(H_Zp),  x |-> x^[h].    (3.2)
```

This is valuable infrastructure, but (3.1) is not `Sym^h(E_eta)` and is not
the `h`-fold power of the first Eisenstein class:

1. `TSym^h(H)(1)` has weight `-h-2`, whereas `Sym^h(V)=Sym^h(H)(h)` has
   weight `-3h`.  A Tate twist by `h-1` aligns weights but does not identify
   the classes.
2. `Eis^h` remains in cohomological degree one.  The `h`-fold cup of a
   degree-one class lies in degree `h` (and on a curve vanishes for large
   `h`); it cannot equal (3.1).
3. Moment maps are linear moments of one Eisenstein--Iwasawa distribution.
   In general `mom^h(mu)` is not the divided power of `mom^1(mu)`; that
   identity would require a Dirac distribution.  The Eisenstein measure is
   not Dirac.
4. In de Rham realization, the different moments are represented by
   Eisenstein series of different weights.  The polylogarithm compatibility
   maps do not state that the weight-`h` series is the `h`th power of the
   first one.

Therefore the known motivic/syntomic Eisenstein classes solve the existence
of higher `TSym` coefficient objects, but not the **same eta evaluation**
required here.  The only proved same-object statement is the filtered
principal-symbol identity (0.1)--(1.3).

Primary references:

- J. Sprang, *The algebraic de Rham realization of the elliptic
  polylogarithm via the Poincare bundle*, especially the logarithm sheaves
  and Eisenstein specializations, <https://arxiv.org/abs/1802.04996>;
- J. Sprang, *The syntomic realization of the elliptic polylogarithm via
  the Poincare bundle*, <https://arxiv.org/abs/1802.04999>;
- G. Kings, D. Loeffler and S. L. Zerbes, *Rankin--Eisenstein classes and
  explicit reciprocity laws*, Section 4.4 on integral `TSym` moment maps,
  <https://arxiv.org/abs/1503.02888>.

## 4. The remaining integral obstruction is geometric as well

Even before the comparison (2.2), `eta` is not a global motivic class on the
compact regular pencil.  Its explicit `I_21` boundary is the nonzero winding

```text
partial_0(eta)=+/-7 Phi_1.
```

Hence `E_eta` is an admissible logarithmic normal function on the punctured
base, with nonzero singularity, rather than a nonsingular integral extension
over the compact base.  Symmetric powers retain and amplify this monodromy;
they do not cancel it.  The syntomic elliptic-polylogarithm formulas on the
ordinary modular locus likewise do not furnish integral realizations at all
bad places of this pencil, notably the level prime `3` and the `I_21` cusp.

A complete owner would have to do all of the following on one lattice:

```text
(a) cancel or incorporate the I21 singularity in a global log-motivic owner;
(b) choose TSym/divided-power lattices at every prime, including p<=h;
(c) prove Betti--de Rham--syntomic compatibility for that growing owner;
(d) construct the CommonRoy consumer on the same TSym lattice;
(e) prove its distinguished evaluation equals the Hasse symbol (1.3),
    including all lower filtration and boundary terms.
```

No cited elliptic-polylogarithm coproduct theorem supplies (d)--(e).

## 5. Gate status

```text
ETA_FILTERED_SYMMETRIC_VMHS_OWNER:              YES ON THE PUNCTURED BASE
TOP_PRINCIPAL_SYMBOL_FROM_THE_SAME_ETA:          h! Sym^h(D)
DIVIDED_HASSE_TOP_SYMBOL:                        Sym^h(D)
TARGET_TOP_MATRIX:                               Sym^h(C)
RATIONAL_SAME_OBJECT_THETA_SYMBOL:               PROVED
OWNER_TYPE:                                      LENGTH-h MIXED VARIATION
OWNER_IS_A_SINGLE_EXT1_BY_SYM_H:                  FALSE
NATURAL_INTEGRAL_MOMENT_LATTICE:                 TSym^h
TSYM_TO_SYM_INDEX:                               product_i binom(h,i)
HIGHER_EISENSTEIN_CLASSES_EXIST:                 YES
EIS_H_EQUALS_POWER_OF_ETA:                       FALSE / TYPE-INCOMPATIBLE
GLOBAL_INTEGRAL_MOTIVIC_OWNER:                   OPEN (I21 BOUNDARY)
ALL_PLACE_SYNTOMIC_OWNER:                        OPEN
ABSTRACT_HASSE_DUAL_EVALUATION:                  PROVED, INDEX ONE
COMMONROY_VECTOR_HASSE_ENDPOINT_ATTACHMENT:      OPEN
SCHANUEL_PROVED:                                 FALSE
```

## 6. Reproducibility

Run

```text
python computations/check_t4_sixterm_eta_theta_same_object_owner.py
```

The checker verifies the Hodge weights and types, the ordinary-versus-Hasse
factorial, the exact `TSym -> Sym` comparison index, its quadratic growth,
the symmetric-power Smith factors of `C`, and the degree/weight mismatch of
the higher Eisenstein moments.
