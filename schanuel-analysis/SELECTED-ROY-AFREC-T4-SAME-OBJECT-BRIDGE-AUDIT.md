# Selected-Roy/AFREC to T4 same-object bridge audit

Date: 2026-11-27

## 0. Verdict

There is no typed direct map from the existing AFREC `53 -> 22` exterior
chart packet to the T4 conormal-totalized endpoint.  The two displayed
objects occur on opposite sides of exteriorization:

```text
AFREC packet:
  free module on 4-fold Pluecker charts
    -> coefficient monomials of their polynomial chart values;

T4 endpoint:
  production labels tensor conormal/four-face roles
    -> totalized relation-coordinate rows.
```

After a coefficient vector `p_N` is selected, evaluation of the AFREC chart
polynomials gives only a row of chart values.  It does not reconstruct a
column map from the multiplier/orbit-jet source to a saturated relation
lattice.  Exterior powers are covariant in an already constructed linear
map; they cannot be used backwards to manufacture that missing map.

The viable order of operations is therefore

```text
emit T_N and the based saturated endpoint;
contract T_N with the selected p_N to obtain M_N(p_N);
split off its labelled primitive constant row;
prove the adjacent rank jump and construct the returned vector;
only then take the adjacent exterior map.                  (0.1)
```

A bridge to T4 must be supplied before the final exterior operation by
explicit source and target comparison maps.  No such comparison is emitted
by the current corpus.  The earliest missing field is the arbitrary-prime
based tensor endpoint itself, including its integral normal-form map
`rho_N`; the next missing field is the source/target chain comparison with
the T4 totalization.

## 1. The three source spaces

The coefficient-functorial Roy compiler has the type

```text
T_N in Hom_Z(F_N, Hom_Z(S_N^Roy,L_N^sat)),
M_N(p_N)=T_N(p_N):S_N^Roy -> L_N^sat.                    (1.1)
```

Here `F_N` is the coefficient box, `S_N^Roy` has labelled
multiplier/orbit-jet/four-face columns, and `L_N^sat` is the actual saturated
relation-coordinate lattice.  These are three distinct modules.

The small AFREC exterior packet instead starts with a `4 x 8` coherent
matrix whose entries are linear forms in four coefficient variables.  Its
53 nonzero maximal-minor charts are degree-four polynomials.  Expanding them
in the 22 occurring coefficient monomials gives

```text
Phi_chart:Z^53 -> Z^22,       rank(Phi_chart)=18.         (1.2)
```

For a selected coefficient vector `p`, the only functorial specialization
of (1.2) is

```text
ev_p Phi_chart:Z^53 -> Z.                                (1.3)
```

It is a functional of chart values, not the contraction (1.1).  The source
`Z^53` is a chart-index lattice and is not `S_N^Roy`; the target `Z^22` is a
coefficient-monomial lattice and is not `L_N^sat`.

The T4 source has yet another type.  At window `q` it is the degree-one
source of a signed totalization built from production labels `(s,m,k)` and
conormal/four-face role labels.  At `q=0` its endpoint is already

```text
M_T4,0:Z^420 -> Z^72,
rank M_T4,0=70,       rank B_T4,0=69,                    (1.4)
```

where `B_T4,0` deletes the labelled constant target row.  At `q=2` the
corresponding shape is `Z^1164 -> Z^144` with ranks `142 -> 141`.

No one of these source modules may be identified with another by matching
the words "Roy", "chart", or "production".

## 2. Fixed-packet impossibility

The obstruction is stronger than a dimension mismatch.  Every one of the
22 labelled coordinate deletions in (1.2) leaves rank 18.  Thus the packet
has no labelled target coordinate `c` for which

```text
rank Phi_chart = rank(delete_c Phi_chart)+1.              (2.1)
```

The T4 endpoint has exactly such a labelled primitive constant row.  Hence
there is no label-preserving same-object identification which carries the
AFREC packet to the T4 adjacent endpoint, preserves the constant line, and
intertwines row deletion.  A zero map or an arbitrary rank-collapsing map
exists abstractly but is not an endpoint comparison and loses the
determinant-line consumer.

There is also no direct top-exterior identification.  The AFREC charts are
four-fold minors of an eight-column matrix.  The smallest T4 endpoint has
top augmented degree 70.  A map into its determinant line would require 66
additional based stabilizing directions and a chosen primitive exterior
volume.  Neither the directions nor their metric, lowering action, and
finite index are present in the AFREC packet.

An arbitrary target basis change could manufacture an unlabelled rank-drop
row from a rank-18 matrix.  That does not repair (2.1): the primitive
constant is a declared coordinate in the actual saturated relation lattice,
not a row chosen after inspecting ranks.

## 3. Minimal conditional bridge

First supply (1.1), with a labelled splitting

```text
L_N^sat=Z*1 direct_sum R_N,
M_N=[c_N;B_N],
rank M_N=rank B_N+1.                                     (3.1)
```

Let `e_N` be the primitive returned vector with

```text
B_N e_N=0,       c_N(e_N)=a_N>0,
S_N^Roy=Z e_N direct_sum S_N^0.                          (3.2)
```

Then, and only then, the selected-Roy adjacent exterior map is well typed:

```text
J_N:Lambda^r S_N^0 -> Lambda^(r+1) S_N^Roy,
J_N(w)=e_N wedge w,        r=rank B_N.                    (3.3)
```

It satisfies the usual adjacent identity after applying exterior powers of
`M_N` and `B_N`.  This construction uses the same selected `p_N`; no
canonical choice of Roy polynomial is required.

A same-object bridge to the T4 totalization must then emit based maps

```text
alpha_N:S_N^Roy -> S_q^T4,
beta_N:L_N^sat -> H_0(Tot_q^T4)                           (3.4)
```

with all of the following literal identities:

```text
beta_N M_N(p_N)=M_T4,q alpha_N;
beta_N(1)=E_q;
alpha_N(e_N)=z_q, or a declared unit multiple;
u_q alpha_N=c_N/a_N when the returned factors agree;
alpha_N G_Roy=G_T4 alpha_N for every declared lowering operator. (3.5)
```

If the boundary ranks differ, (3.4)--(3.5) must additionally include a
based common complement and its primitive exterior volume.  Wedge with that
volume is the required stabilization; silently changing exterior degree is
not allowed.

Finally, `beta_N` is an actual-coordinate map only after the canonical
saturated-H0 criterion is checked.  Writing `rho` for the augmentation from
the totalized degree-zero lattice, one must prove

```text
ker_Z(rho)=B^sat,
rho(C_0)=L_N^sat,                                        (3.6)
```

equivalently rational kernel exactness plus unit Smith factors for the
coordinate-image comparison.  Otherwise `beta_N` is only a controlled
isogeny and its finite cokernel must remain in the ledger.

## 4. Earliest missing fields

The dependencies are ordered, not interchangeable:

```text
1. selected coefficient vector p_N under the production object key;
2. Roy source labels and actual saturated target basis;
3. integral normal-form map rho_N and tensor T_N;
4. contraction M_N(p_N)=T_N(p_N), with labelled constant row;
5. adjacent rank, primitive return and lowering-stable complement;
6. pre-exterior maps alpha_N,beta_N satisfying (3.5);
7. saturated-H0 kernel/image or controlled-isogeny witness (3.6);
8. exteriorization, plus a based stabilizing volume if ranks differ.
```

Items 2--3 are the first currently absent fields for an arbitrary relation
prime.  In particular, constructing a map between the already exteriorized
packets cannot bypass them.

The existing principal T4 family is a useful supplier candidate: it has
`a_q=3`, `Dopt_q=1`, fixed vectors `z_q,u_q`, and an inclusion-natural common
bulk.  It is not yet parameterized by the selected Roy coefficient vector
or the arbitrary relation prime, so these facts do not instantiate
`alpha_N,beta_N`.

## 5. Status

```text
AFREC 53->22 object is a coefficient-chart map             PROVED;
selected-p specialization is a chart-value functional      PROVED;
fixed packet has labelled adjacent constant row             FALSE;
direct fixed-packet AFREC -> T4 same-object bridge       IMPOSSIBLE;
contract T_N with p_N before taking exterior          REQUIRED ORDER;
arbitrary-prime integral rho_N and T_N                      OPEN;
pre-exterior source map alpha_N                              OPEN;
saturated target/H0 map beta_N                               OPEN;
lowering and metric transport                                OPEN;
general selected-Roy AFREC/T4 identification                 OPEN;
Masullo 940-page material                    EXCLUDED_FALSE_PROOF;
Schanuel                                             NOT CLAIMED.
```

Run

```powershell
python computations/check_selected_roy_afrec_t4_same_object_bridge_audit.py
```

The checker reconstructs the small AFREC chart map, specializes all chart
polynomials at a selected coefficient vector, verifies the absence of every
labelled coordinate rank drop, and checks the smallest T4 adjacent endpoint.

