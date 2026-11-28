# T4/B=5 sheared extension-direction absorption audit

Date: 2026-11-27

## 1. Verdict

The successful top shear from the actual integral comparison can be absorbed
as a new fixed-`B=5` extension direction, provided all source and target
lines are written in their saturated normalizations.

Let `tau_5^prim` be an actual rational full-defect preimage of
`p_5^prim`, let `sigma_5^q` be the normalized preimage of `q_*`, and define

```text
sigma_tilde = sigma_5^q - tau_5^prim,
q_tilde     = q_* - p_5^prim.                         (1.1)
```

Then the literal full-defect operator satisfies

```text
D_5 sigma_tilde = q_tilde.                            (1.2)
```

The target pair `[p_5^prim,q_tilde]` is primitive, its actual local weighted
Gram is positive definite, and the unchanged literal row `beta_5` still
gives the first bottom return row.  In this new top basis the previously
successful shear becomes the identity label dictionary

```text
E_0 -> tau_5^prim,
E_1 -> sigma_tilde.                                   (1.3)
```

Thus a label-preserving **fixed-packet integral diagram** is constructed.
It remains a controlled-isogeny extension of the original top source, not an
integral line already emitted by the old cap.

The exact standard-source denominator of the displayed `sigma_tilde` is

```text
197192 = 2^3 * 157^2 = lcm(8,49298).                  (1.4)
```

Relative to the old normalized `sigma` direction, whose denominator is
`49298=2*157^2`, the additional once-paid cost is only `4`.  The enormous
post-frame content `g_5` is not charged again.

```text
SHEARED_FULL_DEFECT_PREIMAGE: CONSTRUCTED
SHEARED_TARGET_PAIR_SMITH: (1,1)
SHEARED_STANDARD_SOURCE_DENOMINATOR: 197192
INCREMENTAL_DENOMINATOR_OVER_SIGMA: 4
SHEARED_ACTUAL_WEIGHTED_GRAM: POSITIVE_DEFINITE
SHEARED_LITERAL_BETA5_RETURN: PRESERVED
SHEARED_LITERAL_RETURN_SMITH: (1,72)
SHEARED_T4_RELATIVE_COMPARISON_SMITH: (1,24)
E0_TO_TAU5_PRIM_E1_TO_SIGMA_TILDE_DICTIONARY: CONSTRUCTED
FIXED_PACKET_LABEL_PRESERVING_CHAIN_DIAGRAM: CONSTRUCTED
OLD_CAP_CONTAINS_SIGMA_TILDE_INTEGRALLY: FALSE
GLOBAL_STABILIZED_T4_T2_CHAIN: NOT_CONSTRUCTED
SCHANUEL_PROVED: FALSE
```

## 2. Raw and primitive `p_5` are different scales

The old post-frame packet emits the integral Pluecker vector

```text
p_5^raw = g_5 p_5^prim,
g_5=2450378146600784085576833106186448422904424.       (2.1)
```

Its factorization is

```text
g_5=2^3*11*23*167*7591*29474254757
        *32401439638021247105869.                      (2.2)
```

To verify source ownership rather than only target membership, use the
actual incoming pre-defect four-plane `U_5` from `boundary_data(5)` and put
`tau_0=wedge^4 U_5`.  Direct computation with the actual full-defect matrix
gives

```text
D_5 tau_0 = p_5^raw/H,

H=66286506271971919271706600456615903702172916708602566578778911224773380520190530000.
                                                               (2.3)
```

Hence

```text
tau_5^raw  = H tau_0,        D_5 tau_5^raw=p_5^raw,
tau_5^prim = tau_5^raw/g_5,  D_5 tau_5^prim=p_5^prim. (2.4)
```

Although division by `g_5` appears in (2.4), the entries of `tau_5^raw`
already contain every odd prime factor of `g_5`.  After cancellation, the
exact entrywise denominator of this displayed `tau_5^prim` is only

```text
den(tau_5^prim)=8.                                    (2.5)
```

This is why replacing `p_5^raw` by `p_5^prim` must not be modelled by
blindly adding the full integer `g_5` to the new direction's ledger.

## 3. The three possible shears

Let

```text
D_5 sigma_raw=q_raw,
q_*=Q q_raw,              Q=11439000,
sigma_5^q=Q sigma_raw.                                    (3.1)
```

The exact denominator of `sigma_5^q` in the displayed standard exterior
lattice is `49298`.

There are three different expressions that can informally be called
“sigma minus tau.”  They must not be conflated:

| source direction | target direction | exact displayed denominator |
|---|---|---:|
| `Q(sigma_raw-tau_5^raw)` | `q_*-Q g_5 p_5^prim` | `49298` |
| `sigma_5^q-tau_5^raw` | `q_*-g_5 p_5^prim` | `49298` |
| `sigma_5^q-tau_5^prim` | `q_*-p_5^prim` | `197192` |

Only the last row realizes the coefficient `-1` shear used by the actual
T4/T2 comparison on the primitive target basis.  The first two rows are
valid full-defect directions but produce shears by `-Q g_5` and `-g_5`,
respectively.

For the desired direction, no coordinate cancellation lowers the common
denominator:

```text
den(sigma_5^q-tau_5^prim)
 =lcm(49298,8)
 =197192=8*157^2.                                     (3.2)
```

This is an exact denominator for the explicit actual preimage (1.1), not a
claim that no different affine-kernel preimage could have smaller height.
It is sufficient for the controlled-isogeny construction.

## 4. Primitive target and actual weighted Gram

Let

```text
P=[p_5^prim,q_*],
A=[1 -1;0 1],
P_tilde=P A=[p_5^prim,q_*-p_5^prim].                  (4.1)
```

Since `A` is unimodular and `P` has Smith form `(1,1)`, exact maximal-minor
calculation gives

```text
SNF(P_tilde)=(1,1).                                   (4.2)
```

Thus absorbing the shear creates no target saturation cost.

If `G_wt` is the actual transported weighted Gram from the fixed B=5 defect
packet, the new Gram is

```text
G_wt_tilde=A^T G_wt A.                                (4.3)
```

Congruence by a unimodular matrix preserves positivity and determinant.  The
checker also constructs the weighted columns directly and verifies

```text
G_wt_tilde[0,0]>0,
det G_wt_tilde=det G_wt>0.                            (4.4)
```

This is the actual local transported metric, not merely the standard
Euclidean Gram.

## 5. Literal `beta_5` is preserved

No bottom row is saturated or replaced in this construction.  Let

```text
R=[beta_5;ell_*]P,
R_tilde=[beta_5;ell_*]P_tilde=R A.                    (5.1)
```

The first row in (5.1) is the restriction of the same literal ambient
`beta_5`.  Since `A` is unimodular,

```text
det R_tilde=72,
SNF(R_tilde)=(1,72).                                  (5.2)
```

This differs decisively from the earlier bottom-saturation repair:
`beta_5^sat` is not used here.  Literal ownership is preserved, and the
once-paid bottom owner remains exactly 72.

## 6. Rewritten label dictionary and commuting diagram

On production grades and toric node labels retain

```text
C=[1 3;1 6]: Z<E_0,E_1> -> Z<t_3,t_6>.               (6.1)
```

Use the new top dictionary (1.3), so the left vertical map is the identity
in the bases `(E_0,E_1)` and `(tau_5^prim,sigma_tilde)`.  Then

```text
B=R_tilde C^(-1)
```

is integral and has Smith form `(1,24)`.  Therefore

```text
 Z<E_0,E_1>              --C-->       Z<t_3,t_6>
      | identity                          | B
      v                                   v
 Z<tau_5^prim,sigma_tilde> --R_tilde--> Z<beta_5,ell_*>

                       R_tilde=B C                         (6.2)
```

is an actual integral commuting diagram.  The former non-label-preserving
shear has been absorbed into the definition of the new extension line, so
(6.2) is label-preserving for the rewritten dictionary.

The determinant ledger remains

```text
72=3*24.                                              (6.3)
```

Thus neither the change of extension direction nor its denominator creates
a new copy of the bottom 72, node 3, or relative 24.

## 7. Scope of the construction

Constructed at the actual fixed `B=5` packet:

- a rational full-defect preimage of `q_*-p_5^prim`;
- a primitive rank-two target and positive actual weighted Gram;
- the literal `beta_5` rank-two return;
- the rewritten label-preserving integral endpoint diagram.

Still not constructed:

- inclusion of `sigma_tilde` in the old cap's integral source lattice;
- a canonical reason, beyond this controlled extension, that production
  grade `E_1` owns this particular rational exterior line;
- a stabilized all-`B` changing-mode chain and global T4/T2 weighted
  consumer.

At `B=5` there is no intermediate post-defect changing-mode step, so these
remaining global issues do not invalidate the fixed-packet diagram (6.2),
but they prevent promoting it to a Schanuel proof.

## 8. Reproduction

Run:

```powershell
python computations/check_t4_b5_sheared_extension_direction_absorption.py
```

The checker reconstructs the actual full-defect operator and incoming
four-plane, all source denominators, raw/primitive scales, the primitive
target pair, direct weighted Gram, unchanged literal return, and the final
commuting diagram.

