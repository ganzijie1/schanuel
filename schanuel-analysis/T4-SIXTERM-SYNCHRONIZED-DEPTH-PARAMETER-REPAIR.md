# T4 six-term synchronized-depth parameter repair

## 0. Verdict

The exact local threshold for preserving the eta Hasse packet is compatible
with the **existing** Roy five-tuple; no global parameter replacement is
needed.  Keep

```text
(t0,t1,s0,s1,u)=(6/5,3/5,32/25,33/50,27/20)
```

and choose the theta/thickening depth by the literal normal cutoff

```text
B_N=floor(N^(3/5)),       h_N=B_N,       nu_N=h_N+1.   (0.1)
```

For a fixed monic normal degree `d`, take instead
`h_N=floor(B_N/d)`; all exponents below are unchanged.  Then the proved
principal-local criterion

```text
dim coker J_h(x^nu)|_0=min(nu,h+1)
```

retains all `h+1` Hasse rows exactly.  At the same time the theta-survival
rank exponent is

```text
min(t0+t1,t0+rho)=9/5 > 2u-1=17/10,                  (0.2)
```

with margin `1/10`, because `rho=t1=3/5>1/2`.

The top symmetric Smith cost and the Roy--Wronskian factorial cost both
drop to exponent

```text
2rho=6/5 < 27/20,                                    (0.3)
```

leaving margin `3/20`.  The full prefix remains forbidden because
`3rho=9/5>27/20`.

This closes the exponent and finite-cutoff synchronization issue.  It does
not construct the required raw-to-Rees augmentation, relation/four-face
chain map, weighted T2 metric or determinant-line descent.

## 1. Why the former maximal depth is unnecessary

The previous convenient choice `rho=33/50` used the full node cutoff
`s1`.  The endpoint-survival theorem only requires

```text
rho>1/2.
```

Thus maximal depth is not a logical requirement.  Taking `rho=t1=3/5`
still gives rank exponent `t0+rho=9/5`, which is already above the
short-space exceptional codimension.  It also fits literally inside the
normal coefficient cutoff, rather than adding a coefficient extension whose
positive layers have no raw source.

The other declared windows remain larger:

```text
rho=3/5 < s1=33/50 < s0=32/25,
rho<t0=6/5.
```

Hence the derivative halo, available node count and additive collar all
contain the synchronized packet.

## 2. Exact finite interpretation

For a monic degree-one local relation, the raw normal monomials

```text
1,x,...,x^B
```

map to the complete Hasse flag in `Z[x]/(x^(B+1))`.  Setting
`nu=B+1` meets the necessary-and-sufficient survival threshold, not merely
its exponent.  For fixed normal degree `d`, the flag

```text
1,f,...,f^h,       h=floor(B/d)
```

has highest normal degree at most `B` and `nu=h+1`; it again has `h+1`
primitive layers.

This repairs the mismatch between a depth `N^(33/50)` and a normal degree
`N^(3/5)`.  It does not identify those layers with the literal moving top
rows of the current T4 endpoint.  The latter is the structural augmentation
problem already isolated by the depth-growing finite-model audit.

## 3. Updated gate boundary

```text
UNCHANGED_ROY_FIVE_TUPLE_ADMISSIBLE:             YES
EXACT_SYNCHRONIZED_DEPTH:                        h=B_N
LOCAL_FULL_HASSE_SURVIVAL:                       YES for nu=h+1
LIFTED_RANK_MARGIN:                              1/10
TOP_SMITH_WRONSKIAN_HEIGHT_MARGIN:               3/20
FULL_SYMMETRIC_PREFIX:                           SUPERCRITICAL
RAW_TO_REES_AUGMENTATION:                        OPEN
ARBITRARY_RELATION_FOUR_FACE_MAP:                OPEN
ACTUAL_DEPTH_GROWING_T2_METRIC:                  OPEN
DETERMINANT_LINE_TO_COMMONROY_INTEGER:           OPEN
SCHANUEL_PROVED:                                 FALSE
```

## 4. Reproduction

Run

```text
python computations/check_t4_sixterm_synchronized_depth_parameter_repair.py
```

The checker uses exact rational arithmetic to verify the unchanged Roy
inequalities, the rank threshold, all margins and the continued failure of
the full-prefix branch.
