# T4 six-term eta at I21: logarithmic extension and height-jump audit

## 0. Verdict

For the higher normal function attached on the punctured disk to

```text
eta = 3{U,V}+7{t,U/V} in CH^2(E_t,2),
```

admissibility gives a regular-singular VMHS.  After the usual unipotent
reduction, its flat bundle and Hodge filtration therefore have a Deligne
logarithmic extension.  This is an extension of the **VMHS/connection**.  It
is not an extension of `eta` as a motivic class on the regular surface, and
the winding `+/-7` is not enough to specify the limiting Hodge filtration or
a metrized height line.

None of the available height-jump positivity theorems turns this logarithmic
extension into a positive local quadratic form:

1. Schnell's analytic Neron model, Brosnan--Pearlstein's asymptotic height
   pairing, and Burgos Gil--Holmes--de Jong's effectiveness theorem all start
   with a polarized variation of weight `-1`.  The kernel here is
   `H^1(E)(2)`, of weight `-3` and types `(-1,-2),(-2,-1)`.
2. Tate twisting does not repair the hypothesis.  Twisting the whole
   extension changes

   ```text
   Ext^1(Q(0),H^1(E)(2))
   ```

   into `Ext^1(Q(-1),H^1(E)(1))`, not into
   `Ext^1(Q(0),H^1(E)(1))`.
3. The 2026 higher-cycle construction applies pointwise to a pair of
   `CH^2(E,2)` cycles, but its first height is identically zero in this type
   and its second height has no positivity or degeneration/height-jump
   theorem.  It is only an archimedean component of a not-yet-constructed
   global height.
4. Over a one-boundary punctured disk, a homogeneous degree-one asymptotic
   function is linear.  Hence the strict height jump (the failure of the
   asymptotic coefficient to be the sum of its divisorial coefficients) is
   zero.  A possibly nonzero coefficient of `log|t|` is not itself a height
   jump.

Two positive graph numbers can nevertheless be written down.  With unit
edge convention on the `I_21` cycle they are

```text
harmonic-flow energy for winding w=7:       w^2/21 = 7/3,
Neron component correction for k=7:        k(21-k)/21 = 14/3.
```

They are different invariants.  The first is the minimum energy of a
one-cochain with period seven; the second is the effective resistance between
vertices separated by seven edges and is the familiar point-section/Neron
correction.  No cited theorem identifies either number with the logarithmic
coefficient or a height of `eta`.  Even if one provisionally assigned either
constant to the cusp, it is independent of `(A,b)` and gives the zero `2 x 2`
coefficient Hessian.  It cannot supply the required positive rank-two Gram.

```text
ETA_LOG_VMHS_ON_PUNCTURED_DISK:             ADMISSIBLE
DELIGNE_LOG_CONNECTION_EXTENSION:           EXISTS_FORMALLY
MOTIVIC_EXTENSION_ACROSS_I21:               NO
NONZERO_NORMAL_FUNCTION_SECTION_EXTENSION:  NOT_OBTAINED
CLASSICAL_WEIGHT_MINUS1_HEIGHT_THEORY:       NOT_APPLICABLE
ONE_BOUNDARY_HEIGHT_JUMP:                    ZERO_IF_DEFINED
I21_WINDING_ENERGY_CANDIDATE:                7/3, UNAUTHORIZED
I21_COMPONENT_CORRECTION_CANDIDATE:          14/3, DIFFERENT_AND_UNAUTHORIZED
BGGP_HT1_FOR_CH2_E2_PAIR:                    ZERO
BGGP_HT2_POSITIVITY_OR_JUMP_THEOREM:         NOT_SUPPLIED
I21_BOUNDARY_GRAM_IN_A_B_DIRECTIONS:         ZERO
STRICT_POSITIVE_RANK2_LOCAL_GRAM:            NOT_OBTAINED
SCHANUEL_PROVED:                             FALSE
```

## 1. What admissibility extends

Let `V=H^1(E)(2)`.  The regulator extension has the form

```text
0 -> V -> E_eta -> Q(0) -> 0.                         (1.1)
```

At the split multiplicative fiber the geometric monodromy is unipotent.
For an admissible VMHS the corresponding flat bundle is regular singular.
If `N_eta` is the logarithm of its monodromy, a multivalued flat frame `v`
is converted into a single-valued logarithmic frame by

```text
v_tilde = exp(-(log t)/(2*pi*i) N_eta) v.              (1.2)
```

The connection in this frame has a logarithmic pole with residue
`-N_eta/(2*pi*i)`, and admissibility controls the extension of the Hodge
filtration.  Formula (1.2) is the Deligne canonical-extension mechanism.

The number `7` computed by the tame-symbol audit records a nonzero motivic
boundary in the winding quotient.  It does not determine all entries of
`N_eta`, the limiting Hodge filtration, or the real splitting of (1.1).
Consequently it does not by itself give an explicit height.

Three notions must remain separate:

```text
Deligne extension of the logarithmic connection:       yes;
extension as a nonsingular Jacobian/Neron section:      not proved, and the
                                                        singularity obstructs
                                                        the identity component;
extension of eta in K2 of the regular total space:      no, by tame residues.
```

Schnell proves graph closure for any admissible normal function in his
analytic model, while its horizontal holomorphic sections correspond to
normal functions without singularities.  His stated construction assumes a
weight-`-1` variation.  It is therefore evidence for the distinction above,
not a theorem that supplies a Neron model or height line for (1.1).

## 2. Exact weight obstruction

The Hodge types and weights are

```text
H^1(E):       (1,0),(0,1),       weight  1;
H^1(E)(2):   (-1,-2),(-2,-1),    weight -3.            (2.1)
```

Brosnan--Pearlstein begin with a torsion-free polarizable variation `H` of
weight `-1`; their biextension pairs normal functions in `H` and
`H^vee=H^*(1)`.  Their nonnegative asymptotic pairing and extension of the
biextension line are proved in that category.  Burgos Gil--Holmes--de Jong's
Theorem 1.5 makes the still stronger assumption that the variation has type
`(-1,0),(0,-1)`.  Schnell's Neron-model paper likewise states weight `-1` in
its main setup.

Although

```text
H^1(E)(2) ~= H^1(E)(2)^vee(3),
```

this is a `Q(3)`-valued self-duality, not the `Q(1)`-valued duality in the
classical biextension line.  Twisting (1.1) by `Q(-1)` gives

```text
0 -> H^1(E)(1) -> E_eta(-1) -> Q(-1) -> 0,             (2.2)
```

so the top endpoint is wrong for an ordinary normal function.  Dropping that
endpoint change is not a legal Tate twist.

It follows that the classical positivity theorem gives no sign and no
normalization for a putative weight-`-3` height coefficient.  The alternating
polarization on the middle lattice alone is not a positive quadratic form on
extension classes.

## 3. Height coefficient versus height jump

For a normal-crossing boundary with local parameters `q_1,...,q_r`, the
weight-`-1` biextension theory has an asymptotic coefficient

```text
f(x_1,...,x_r),       f(lambda*x)=lambda*f(x),          (3.1)
```

and the height jump along a test curve of multiplicities `m_i` is, up to the
paper's sign convention,

```text
J(m)=sum_i m_i f(e_i)-f(m).                             (3.2)
```

When `r=1`, homogeneity forces `f(m)=m f(1)`, hence

```text
J(m)=0.                                                 (3.3)
```

This does **not** force `f(1)=0`; it only says that there is no nonlinear
crossing defect at a smooth point of a single boundary divisor.  Thus a
statement such as `height ~ a log|t|+O(1)` concerns the Lear/Deligne
divisorial coefficient `a`, not a positive height jump.  In the present
weight-`-3` setting even the existence and value of `a` for a canonical
higher height remain unproved.

## 4. The two graph numbers are not interchangeable

Let `C_N` be the cycle graph with unit edge resistances.

### 4.1 Harmonic winding energy

Among real edge one-cochains `j_i` with period

```text
sum_(i=1)^N j_i = w,
```

Cauchy--Schwarz shows that `sum j_i^2` is minimized by the constant flow
`j_i=w/N`.  Therefore

```text
E_flow(w)=N*(w/N)^2=w^2/N.                             (4.1)
```

For `(N,w)=(21,7)`, this is `7/3`.

### 4.2 Component-group/Neron correction

The effective resistance between two vertices at cyclic distance `k` is the
parallel combination of paths of lengths `k` and `N-k`:

```text
R_eff(k)=1/(1/k+1/(N-k))=k(N-k)/N.                    (4.2)
```

For `(N,k)=(21,7)`, this is `14/3`.  It is the graph correction naturally
associated with a point section meeting component `k`; here the visible
three-torsion section meets component `7` or `14`.  The K2 winding is instead
a boundary function on every component.  Equality of the integer labels
does not identify (4.1) with (4.2).

Factors of `1/2` and an overall sign can also change with energy and
`-log||.||` conventions.  Since no weight-`-3` comparison theorem selects a
convention or identifies the motivic winding with either graph problem, both
numbers are only diagnostic candidates.

## 5. Failure to make the coefficient Gram

For the two-parameter family

```text
c(t)=1-A t-b t^2,       z=t^7/c(t)^3,
```

the local modular derivatives are

```text
partial_A log z = 3t/c(t),
partial_b log z = 3t^2/c(t).                           (5.1)
```

In particular, at the cusp

```text
ord_t(z)=7,
partial_A ord_t(z)=partial_b ord_t(z)=0.               (5.2)
```

The same is true of the already computed winding: it is `+/-7` throughout
the coefficient family as long as the `I_21` combinatorial type persists.
Hence any local leading term depending only on that winding,

```text
q(7) log|t|,
```

has zero first and second derivatives in `(A,b)`.  Its coefficient Gram is
the zero matrix, regardless of whether one inserts `q(7)=7/3`, `14/3`, or
another scalar normalization.

The functions in (5.1) are independent as functions of `t`, so integrating
regular, non-cusp contributions over a region containing more than one
`t`-value can produce an SPD analytic Gram.  That is the separate integrated
Hodge--Deligne candidate already recorded in the ledger.  It is not produced
by the `I_21` winding or by a one-divisor height jump.

## 6. The 2026 higher-cycle theory

Burgos Gil--Goswami--Pearlstein attach two archimedean heights to a pair of
properly intersecting refined cycles

```text
Z in Z^p(X,n)_00, W in Z^q(X,n)_00,
p+q=dim(X)+n+1.
```

For `X=E`, `p=q=n=2`, the dimension condition is satisfied.  Proposition
5.20 gives

```text
ht_1(Z,W)=0, because p=q=2>dim(E)=1.                  (6.1)
```

The paper explicitly leaves the global height to future understanding and
does not prove positivity of `ht_2`.  Its construction is pointwise on a
smooth projective `X`; it contains no theorem calculating a Lear extension
or a height jump for this degenerating elliptic family.  Thus it neither
assigns (4.1)/(4.2) to `eta` nor turns the two coefficient directions into a
positive Gram.

## 7. Consequence for the proof program

The `I_21` logarithmic singularity can be retained as legitimate
admissibility data, but it cannot be booked as positive arithmetic gain.  A
successful continuation needs at least one of the following genuinely new
inputs:

1. a weight-`-3`, `Q(3)`-valued biextension/height-jump theorem with an
   explicit comparison from the K2 boundary;
2. a computation of the second framed height `ht_2` for a dual pair and a
   proof of its positivity and degeneration law; or
3. a boundary-cancelling generic K2 owner, followed by a global all-place
   height whose regular part realizes the integrated rank-two Gram.

The local winding alone cannot close the Common--Roy terminal.

## 8. Primary sources

- P. Brosnan and G. Pearlstein, *Jumps in the Archimedean Height*, especially
  the weight-`-1` setup, Corollary 11, Theorem 20 and Sections 5.4, 7 and 13:
  <https://terpconnect.umd.edu/~pbrosnan/Papers/j3.pdf>.
- C. Schnell, *Complex-analytic Neron models for arbitrary families of
  intermediate Jacobians*: <https://arxiv.org/abs/0910.0662>.
- J. I. Burgos Gil, D. Holmes and R. de Jong, *Singularities of the
  Biextension Metric for Families of Abelian Varieties*, Theorem 1.5 and the
  homogeneous recession function controlling height jump:
  <https://arxiv.org/abs/1604.00686>.
- J. I. Burgos Gil, D. Holmes and R. de Jong, *Positivity of the Height Jump
  Divisor*: <https://arxiv.org/abs/1701.00370>.
- J. I. Burgos Gil, S. Goswami and G. Pearlstein, *Height Pairing on Higher
  Cycles and Mixed Hodge Structures II*, Proposition 5.20 and the discussion
  of the missing global height: <https://arxiv.org/abs/2410.17167>.

## 9. Reproducibility

Run

```text
python computations/check_t4_sixterm_eta_i21_log_height_jump.py
```

The checker verifies the weight and Hodge types, the illegal endpoint change
under Tate twist, the vanishing of a one-variable homogeneous height jump,
the two distinct graph numbers, the coefficient-independence of the winding,
the zero boundary Gram, and the higher-cycle `ht_1` vanishing criterion.
