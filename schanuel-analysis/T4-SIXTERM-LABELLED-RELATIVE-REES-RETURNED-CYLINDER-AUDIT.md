# T4 six-term labelled relative-Rees returned-cylinder audit

Date: 2026-11-27

## 0. Verdict

For every fixed monic principal relation

```text
f in R[U],       deg_U(f)=d,       Q_H=R[U]/(f^H),      (0.1)
```

there is a based labelled relative-Rees endpoint which retains all `H`
normal layers and contains the non-tangent returned coupling as an actual
mapping-cylinder differential.  No division by `f`, its discriminant, or a
Smith transformation is needed.

Polynomial division gives the global `f`-adic basis

```text
B_H={U^r f^a:0<=r<d, 0<=a<H}.                          (0.2)
```

Let `Q_1=R[U]/(f)`, `I_H=(f)/(f^H)`, with labels `(a,r)`, and split

```text
Q_H=Q_1 direct-sum I_H                as based R-modules. (0.3)
```

For the fixed normal derivation `partial=d/dU`, differentiate the canonical
representative in (0.2).  Split the resulting based operator as

```text
D_H=N_H+R_H,
N_H(U^r f^a)=f^a partial(U^r),
R_H(U^r f^a)=a U^r f^(a-1) partial(f).                 (0.4)
```

Thus `N_H` preserves every normal layer, while `R_H` is the explicitly
labelled returned face and factors through `I_H`.  Put the coefficient map
`R_H:I_H->Q_H` into its based mapping cylinder.  At degree zero its new
boundary columns are

```text
I_H -> Q_H direct-sum I_H,       z |-> (-R_H z,z).      (0.5)
```

The unit collar in the second coordinate makes every column primitive.
The cylinder deformation retracts to `Q_H`; hence (0.5) records the returned
coupling without killing any Rees layer.  Tensoring this construction with
the homotopy-corrected Gamma complex and the complete four-face complex
gives the desired labelled endpoint.  Since all coefficient maps commute
with the corrected adjacent transfer, fixed-`H` window naturality is
strict.

The integral cost is exact.  The relative inclusion and cylinder collar
have only unit Smith factors.  If `M_f` is multiplication by `partial f` on
`Q_1`, a square minor of the returned map is

```text
prod_(a=1)^(H-1) a M_f,
abs(det)=((H-1)!)^d abs(Res(f,partial f))^(H-1).         (0.6)
```

For fixed `f`, its logarithm is `O_f(H log H)`, while the maximum returned
coefficient has logarithmic height `O_f(log H)`.  With synchronized
`H=B_N+1` and `B_N=N^(3/5+o(1))`, the determinant-cost exponent is `3/5`,
strictly below `u=27/20`; the corrected Gamma window cost remains `6/5`,
also below `u`.

The construction is global for a fixed monic univariate presentation.  It
does not yet prove that an arbitrary multivariate relation prime admits a
Roy-axis monic presentation with uniformly controlled localization, nor
does it supply the weighted T2/Common--Roy consumer.  Also, reduction
`Q_H->Q_1` still kills the relative layers, so it must occur only after that
consumer.

```text
LABELLED_RELATIVE_REES_OBJECT_FOR_MONIC_F:       CONSTRUCTED
RELATIVE_FREE_LAYERS_PER_RESIDUE_AND_COLOUR:     H-1
RETURNED_FACE_AS_ACTUAL_CYLINDER_DIFFERENTIAL:   CONSTRUCTED
RETURNED_CYLINDER_DEFORMATION_RETRACT_TO_QH:     PROVED
RETURNED_CYLINDER_NEW_SMITH_FACTORS:             ALL_UNITS
FIXED_H_CORRECTED_GAMMA_ADJACENT_NATURALITY:     STRICT
COMPLETE_FOUR_FACE_TENSOR_COMPATIBILITY:          STRICT
RETURNED_CHARGED_MINOR:                           FORMULA_0_6
FIXED_F_RETURNED_HEIGHT_EXPONENT:                 3/5
COMBINED_GAMMA_WINDOW_HEIGHT_EXPONENT:            6/5
FULL_GAMMA_REPEATED_CHARGED_MINOR_EXPONENT:       9/5_SUPERCRITICAL_NOT_USED
CROSS_H_ACTUAL_DERIVATIVE_NATURALITY:              FALSE
ARBITRARY_PRIME_CONTROLLED_MONICIZATION:           OPEN
ACTUAL_WEIGHTED_T2_SAME_COLUMNS_CONSUMER:          OPEN
SCHANUEL_PROVED:                                   FALSE
```

## 1. The global based Rees splitting

Because `f` is monic, the elements (0.2) form an `R`-basis.  Indeed their
transition matrix to `1,U,...,U^(dH-1)` is triangular with diagonal one when
ordered by `da+r`.  Reduction modulo `f` and inclusion of the relative ideal
are therefore the based matrices

```text
rho_H=[I_d,0,...,0],
j_H=[0,I_(d(H-1))]^T.                                  (1.1)
```

They give a split exact sequence of `R`-modules

```text
0 -> I_H --j_H--> Q_H --rho_H--> Q_1 -> 0.             (1.2)
```

After tensoring with either Gamma colour, (1.2) supplies exactly `H-1`
relative copies of `Q_1`.  This meets the rank lower bound from the reduced
endpoint no-go and is therefore minimal.

The splitting is a based module splitting, not an `R[U]`-algebra splitting.
No forward quotient-ring map `Q_H->Q_(H+1)` is asserted.

## 2. Returned non-tangency in labelled coordinates

Equation (0.4) is the ordinary Leibniz identity.  It makes the role of the
returned face literal:

```text
shifted derivative = layer-preserving derivative + returned derivative.
                                                               (2.1)
```

For `a=0`, `R_H` is zero, so it factors uniquely through `I_H`.  Multiplying
`U^r partial f` and dividing once by the monic `f` shows that a returned
column from layer `a` has support only in layers `a-1` and `a`.  Its
bandwidth is one in the normal-layer label and its coefficients are bounded
by

```text
(H-1) C_f,                                             (2.2)
```

where `C_f` is the fixed maximum coefficient of the two multiplication
blocks for `partial f` in the based remainder division.

The projection of `R_H` from layer `a` to layer `a-1` is `a M_f`, where
`M_f` is multiplication by `partial f` modulo `f`.  Selecting all these
lower-layer rows gives the block diagonal minor in (0.6).  If `f` is
squarefree over the fraction field, its resultant is nonzero and the
returned map has full column rank there.  The resultant need not be a unit;
the mapping cylinder below remains primitive without inverting it.

For a general derivation with `partial(U)` and `partial(R)` nontrivial, the
same construction works provided differentiation preserves the chosen
degree-`<d` remainder module.  Otherwise one must first emit the additional
same-layer remainder blocks.  Their existence is formal by monic division,
but a uniform height bound depends on the chosen Roy axis.

## 3. Why the mapping cylinder is the correct returned totalization

Putting `R_H` alone into a cone would quotient by its image.  In the
transverse squarefree case, (0.6) shows that this would kill every relative
layer rationally, reproducing the reduced-endpoint no-go.

Instead use the based cylinder (0.5).  The maps

```text
i:Q_H -> Q_H direct-sum I_H,          b |-> (b,0),
p:Q_H direct-sum I_H -> Q_H,          (b,z) |-> b+R_H z (3.1)
```

satisfy `p i=I`, and the unit collar gives the standard contraction of the
kernel.  Elementary row operations replace every column `(-R_H z,z)` by
`(0,z)`.  Therefore the new Smith factors are all one, regardless of the
resultant or the integers `1,...,H-1`, and the cylinder cokernel is based
isomorphic to `Q_H`.

For chain complexes, take the ordinary mapping cylinder of the coefficient
chain map

```text
id_(K_face tensor C_Gamma) tensor R_H.
```

The same unit-collar elimination is degreewise.  It gives a based chain
deformation retract onto

```text
E_thick(q,H)=K_face tensor C_Gamma(q) tensor Q_H.       (3.2)
```

Thus all `H` layers in each free Gamma colour survive.  Here `R_H` really
occurs in the total differential, but paired with its collar.  It is not an
external arrow and is not confused with the raw Roy augmentation into the
top Gamma channel.

## 4. Corrected Gamma and four-face naturality

Let `S_q:C_Gamma(q)->C_Gamma(q+1)` be the corrected adjacent chain map.
Since `R_H`, `j_H`, and `rho_H` act only on coefficient labels,

```text
(S_q tensor id_QH) (id tensor R_H)
  =(id tensor R_H) (S_q tensor id_IH).                 (4.1)
```

Use `S_q tensor id` on both cylinder coordinates and on the shifted collar.
Equation (4.1) proves a strict based cylinder chain map.  Tensoring with the
identity of the complete four-face complex proves the same assertion for
all its cells and signs.  The constant four-face retraction identifies the
surviving top packet with the one in (3.2).

This is fixed-`H` naturality, which is the synchronization required at each
fixed `N`.  Across depth, the quotient truncation `Q_(H+1)->Q_H` commutes
with `N_H`, but not with the canonical-representative derivative `D_H` or
the returned term.  The witness is the top layer:

```text
partial(f^H)=H f^(H-1) partial f,                       (4.2)
```

which survives after downward truncation although `f^H` first truncates to
zero.  Hence no cross-`H` actual-derivative direct or inverse system is
claimed.  Depth is fixed before varying production windows.

## 5. Smith and height ledger

In the basis (0.2):

1. `j_H` has `d(H-1)` unit Smith factors;
2. `rho_H` has `d` unit Smith factors;
3. every returned cylinder column has a private unit collar, so all its new
   Smith factors are one;
4. tensoring the corrected Gamma transfer repeats, but does not enlarge,
   its maximum coefficient or nonunit Smith data;
5. tensoring the complete four-face contraction likewise adds only units.

The charged returned minor (0.6) is useful for transversality but is not a
Smith denominator of the cylinder.  Its logarithmic size is

```text
d log((H-1)!)+(H-1) log abs(Res(f,partial f))
  =O_f(H log H).                                       (5.1)
```

For a fixed hypothetical algebraic relation, `d`, its coefficients and the
resultant are fixed independently of `N`.  With `H=N^(3/5+o(1))`, (5.1)
has power exponent `3/5`; the entry height (2.2) is only `O_f(log N)`.
For entry height, cylinder Smith reduction, and corrected transfer,
combining this stationary returned block with the existing corrected Gamma
window transport does not add exponents: the maximum is

```text
max(3/5,6/5)=6/5 < 27/20,                              (5.2)
```

with margin `3/20`.

This maximum rule does **not** apply if one takes the charged minor (0.6)
independently on every Gamma cell.  With `O(N^(6/5))` cells, its logarithm
would be

```text
O(N^(6/5) H log H)=N^(9/5+o(1)),                       (5.3)
```

which exceeds `u=27/20` by `9/20`.  Such a full repeated charged exterior
minor is forbidden by the budget.  It is also unnecessary for the cylinder
Smith form: the private unit collars eliminate `R_H` before Smith
exteriorization.  Formula (0.6) may be used only as a local transversality
certificate, or on a bounded number of top quotient channels.  Any future
terminal metric that refuses the unit-collar contraction must separately
solve the supercritical cost (5.3).

If the relation presentation varies with `N`, the term
`(H-1) h(Res(f,partial f))` is no longer fixed and (5.2) does not follow.
The Schanuel contradiction starts from one fixed relation, but a uniform
arbitrary-prime compiler would still have to record this dependence.

## 6. Remaining exact obstruction

This audit constructs the required principal, monic, fixed-relation object.
The next obstruction is no longer local Rees rank or returned-face Smith
content.  It is the simultaneous global presentation problem:

```text
arbitrary relation prime
 -> controlled monic/finite-free Roy-axis chart
 -> compatible conormal syzygy cylinders on chart overlaps
 -> one weighted T2/Common--Roy consumer before reduction. (6.1)
```

A generic projection makes a fixed prime finite after localization, but the
existing project has not constructed based transition cylinders on overlaps
or proved their determinant/height contribution subcritical.  More
decisively, no actual weighted T2 form has yet been pulled back to the
`(a,r)` coordinates of (0.2).  Therefore (3.2) is a genuine algebraic
replacement endpoint, not closure of Gate I.

## 7. Reproduction

Run

```text
python computations/check_t4_sixterm_labelled_relative_rees_returned_cylinder.py
```

The checker uses `f=U^2-U-1`, whose returned lower-layer matrix has
determinant `Res(f,f')=-5`.  Through depth seven it verifies the unit
`f`-adic basis, (0.4), the charged minor (0.6), the exact cylinder
contraction and unit Smith factors, strict corrected-Gamma naturality, the
cross-depth witness (4.2), and the exponent ledger.  The symbolic arguments
above establish the displayed formulas for every fixed monic `f`.
