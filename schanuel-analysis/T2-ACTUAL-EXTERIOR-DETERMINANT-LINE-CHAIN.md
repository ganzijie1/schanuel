# T2 actual exterior determinant-line chain and metric potential

Date: 2026-11-26

## 1. Verdict

There is a canonical same-object chain at the correct exterior level:

```text
det S_top(B) -> wedge^4 X_pre
 ->[D_B] wedge^2 X_post
 ->[wedge^2 R_0] ... ->[wedge^2 R_(n-1)] wedge^2 X_4
 ->[beta_B] Q.                                      (1.1)
```

Every arrow in (1.1) is an actual map already present in the Q-initial
chain: the top determinant inclusion, the completed central defect, the true
changing-mode compounds, and the exterior bottom covector.  No 45-dimensional
fibre is treated as a linear observation of the raw coefficient source.

Restricting positive exterior Grams to the successive image lines gives an
exact varying metric potential.  All intermediate line-operator norms
telescope.  This removes multiplication of ambient `45 x 45` operator norms
from the determinant-line calculation.

Two nonvanishing statements remain open and are not supplied by this
construction:

```text
D_B does not annihilate the actual top determinant generator;
beta_B does not annihilate its transported post-defect line.          (1.2)
```

The second condition is exactly the bottom closure.  The first is the actual
central transversality determinant, not a consequence of `rank D_B=28`.
Thus (1.1) is an unconditional chain of linear maps, while its interpretation
as a chain of nonzero lines is conditional on the first statement in (1.2).

## 2. Based objects

Let

```text
S_top(B) subset Q^10
```

be the projected four-dimensional kernel of the actual `34 x 38` top cap.
The all-parameter top-minor theorem proves that this projection is injective
for every `B>=4`.  Saturate its rational lattice and choose its primitive
oriented determinant generator

```text
tau_B in det S_top(B) subset wedge^4 Q^10.           (2.1)
```

At the unique deficient relation use the actual exterior map

```text
D_B=(wedge^2 T_B) i_(K_B,2)i_(K_B,1):
       wedge^4 Q^10 -> wedge^2 Q^10,                 (2.2)
```

including mandatory recovery when `B` is even.  Put

```text
v_0=D_B tau_B.                                       (2.3)
```

The all-`B` attachment theorem proves `rank D_B=28` and polynomial local
height.  It does not imply `v_0!=0`, because a rank-28 map may kill one
specified line in its 210-dimensional source.  Existing exact central
transversality checks are finite-window evidence only.

For every subsequent regular cell let `R_k:Q^10->Q^10` be the calibrated
vector-state transfer, including its changing-mode and colour factors, and
define

```text
C_k=wedge^2 R_k,
v_(k+1)=C_k v_k.                                     (2.4)
```

Every regular `R_k` is invertible, so if `v_0!=0`, all `v_k` are nonzero.
The bottom theorem supplies two explicit covectors

```text
c_B:Q^10 -> Q^2.
```

Their exterior covector is

```text
beta_B=wedge^2 c_B in (wedge^2 Q^10)^*,              (2.5)
```

and the actual closure scalar is

```text
Delta_B=beta_B(v_n).                                 (2.6)
```

Equation (2.6) is the same primitive Pluecker pairing computed by the
Q-initial transfer, up to the separately recorded primitive contents of the
top, defect and bottom based generators.

## 3. Natural exterior Grams

Let `g_pre` be the chosen positive vector Gram before the defect and let
`g_k` be the positive vector Gram at the `k`-th post-defect fibre.  They
induce compound Grams

```text
g_pre^[4] on wedge^4 Q^10,
g_k^[2]   on wedge^2 Q^10.                           (3.1)
```

For a column frame `U` of a four-plane and a column frame `Y` of a
two-plane, their squared determinant-line norms are the Gram determinants

```text
||wedge^4 U||^2_(g_pre^[4])=det(U^T g_pre U),
||wedge^2 Y||^2_(g_k^[2])=det(Y^T g_k Y).            (3.2)
```

Set

```text
q_top=tau_B^T g_pre^[4] tau_B,
q_k=v_k^T g_k^[2] v_k.                               (3.3)
```

These are positive whenever the corresponding generator is nonzero.  The
top cap has fixed size and a proved polynomial nonzero pivot, so primitive
normalization of `tau_B` and `q_top` has polynomial height.  The local map
`D_B` likewise has polynomial height.  No polynomial assertion is made for
the full transported `v_n`; that is the global energy problem.

The dual compound norm of the bottom functional is

```text
||beta_B||_*^2=det(c_B g_n^(-1)c_B^T).               (3.4)
```

In the standard weight-orthonormal coordinates, put `t=B-1`.  Substitution
of the explicit all-`B` bottom covectors gives the exact identity

```text
||beta_B||_*^2
 =4(378770t^8+48897t^6+50193t^4+50193t^2+36081)/59049.              (3.5)
```

Thus the ambient bottom dual norm is positive for every `B>=5` and is
`Theta(B^8)` in squared norm.  This is an upper-scale statement.  It does
not bound the angle between `beta_B` and the actual transported line.

## 4. Varying determinant-line metric potential

Assume `v_0!=0` and let

```text
L_top=Q tau_B,       L_k=Q v_k.                      (4.1)
```

Give each line the metric obtained by restricting its ambient exterior
Gram.  The squared norm of the central line map and each regular line map is

```text
||D_B|L_top||^2=q_0/q_top,
||C_k|L_k||^2=q_(k+1)/q_k.                           (4.2)
```

Consequently, with

```text
Phi_top=(1/2)log q_top,       Phi_k=(1/2)log q_k,     (4.3)
```

the logarithmic charges are exact potential differences:

```text
log||D_B|L_top||=Phi_0-Phi_top,
log||C_k|L_k||=Phi_(k+1)-Phi_k.                      (4.4)
```

Therefore

```text
||C_(n-1)...C_0 D_B|L_top||^2=q_n/q_top,            (4.5)
```

with no product of ambient operator-norm bounds.  This is a genuine
determinant-line telescope on one sequence of actual image lines.

The bottom restriction has squared norm

```text
||beta_B|L_n||^2=|Delta_B|^2/q_n.                   (4.6)
```

Multiplying (4.5) and (4.6) cancels every intermediate metric:

```text
||beta_B C_(n-1)...C_0 D_B|L_top||^2
 =|Delta_B|^2/q_top.                                (4.7)
```

Thus the complete exterior-chain norm depends only on the primitive closure
scalar and the top determinant-line Gram.  Formula (4.7) is the once-paid
same-line identity sought by the metric program.

It is not yet a lower bound.  Proving one requires a reciprocal-height bound
for `Delta_B`, equivalently a lower bound for the bottom angle

```text
a_B=|Delta_B|/(||beta_B||_* sqrt(q_n)).              (4.8)
```

The exact ambient norm (3.5) controls only the denominator of this angle,
not its nonvanishing.

## 5. Relation to metric defects

For the ambient local Grams define

```text
E_k=g_k^[2]-C_k^T g_(k+1)^[2] C_k.                  (5.1)
```

Along the actual line,

```text
q_(k+1)=q_k-v_k^T E_k v_k.                          (5.2)
```

Hence (4.3) can also be written as the exact scalar recurrence

```text
Phi_(k+1)-Phi_k
 =(1/2)log(1-v_k^T E_k v_k/q_k).                    (5.3)
```

The preceding source-typing audit proves that `E_k` has a negative ambient
direction at every legal changing-mode step.  This does not determine the
sign of its restriction to `L_k`.  Equation (5.3) isolates the only sign
that matters: the Rayleigh defect on the actual Pluecker orbit.  An ambient
Loewner estimate is sufficient but not necessary.

One may instead define the transported ambient metric

```text
gtilde_(k+1)^[2]=C_k^(-T) gtilde_k^[2] C_k^(-1).     (5.4)
```

Then every regular step is an exact isometry.  This is a legitimate varying
metric, but it merely moves the problem into comparing `gtilde_k` with the
canonical local `g_k`.  Without a polynomial comparison, (5.4) is not an
energy bound.  The scalar potential (4.3) is weaker but exact on the only
line consumed by the closure.

## 6. Separation from the full raw source

The chain (1.1) is based on `det S_top(B)` and its successive exterior
images.  It has no transverse raw coefficient directions.  Therefore:

```text
closed here:  typed exterior chain, natural line Grams, exact telescope,
              exact all-B ambient bottom dual norm;

not closed:   a positive Gram on F_raw(B), a transverse kernel complement,
              central transversality, bottom closure nonvanishing,
              a weighted bridge to the actual T4 source.              (6.1)
```

No full-source determinant is inferred from (4.7).  A future transverse
complement must be attached on the actual raw/stabilized source and then
shown to induce the same determinant-line metric `q_top`; it is a separate
provider.

## 7. Checker

Run

```text
python computations/t2_actual_exterior_determinant_line.py
```

The checker verifies compound Gram identities, the central/bulk/bottom norm
telescope on independent exact rational data, formula (3.5) from the actual
all-`B` bottom covectors, positivity and degree, and all strict scope anchors.
It uses no finite sample as a uniform theorem and forms no growing chain.
