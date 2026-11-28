# Paired-defect all-q Smith theorem: CRC-1 / CommonRoy integration draft

Date: 2026-11-26

## 1. Verdict

For the fixed production subfamily

```text
M=2, E=3, R=B=1,
```

the translated relations form an integral basis of the actual old-face
kernel, and the combined colour/ordinary-jet readout on that same kernel is
the lower block-Toeplitz map

```text
J_q: K_q=Z^(2q) -> E_q=E_col,q direct-sum E_jet,q=Z^(4q),
SNF(J_q)=diag(1^q,2^q).                              (1.1)
```

The coordinate generator from
`T4-PAIRED-DEFECT-COORDINATE-ROW-LATTICE.md` is integral, has fixed bandwidth,
and satisfies

```text
Q_q J_q=direct_sum_(s<q) diag(2,1),                  (1.2)
```

with row and column bounds independent of `q`.  Therefore the torsion
exponent of this **actual fixed-subfamily kernel readout** is exactly `2`; it is
not `24^q`, `4^q`, or `2^q`.

This is a real finite-owner and local-contraction result, but only for the
typed fixed-subfamily object `(ker_Z A_q,E_q,J_q)` in (1.1).  It does not yet
identify `J_q` with a subblock of the arbitrary-prime all-window endpoint

```text
D_N=[P_N C_N; 0 R_N],                                (1.3)
```

and it emits no entry of `C_N`.  Hence it does not close `CRC-1`,
`ADJACENT-BULK`, `H_change`, CommonRoy Gate I, or Schanuel.

## 2. What (1.1) closes on its own object

### 2.1 Paired-face finite cost

The two separate selected minors have determinants `24^q` and `(-4)^q`.
Those numbers measure separate projections of the same translated kernel and
must not be multiplied when the two target faces are retained jointly.
Equations (1.1)--(1.2) prove instead

```text
exp(coker(J_q)_tors)=2.                               (2.1)
```

Thus, on this object, the correct finite-place owner is the single typed
owner

```text
OWNER_PAIRED_TARGET_FACE=(object=J_q, cost=2).        (2.2)
```

The owner is paid once for the whole translated packet.  The torsion rank
`q` affects the order of the torsion group but not the denominator needed by
a controlled isogeny or contraction.

### 2.2 Fixed-height local contraction

Equation (1.2) is stronger than an abstract Smith-exponent statement: it is
a labelled, fixed-bandwidth, fixed-height native-coordinate generator.  A
separate fixed-height `2`-left inverse is also available.  If `J_q` is
literally installed as an isolated differential block of the actual
nonconstant endpoint, then this block has a constructive homotopy with

```text
log(1+||L_q||_1)=O(1)=o(N^u).                        (2.3)
```

This is the exact kind of local certificate sought by the labelled
contraction-height audit.  The conclusion is conditional on literal
installation; an abstractly isomorphic copy is not enough.

## 3. Required same-object embedding into P_N,C_N,R_N

To use (1.1) in the actual endpoint, a supplier must emit, for every full
object key `(ell,z,p,theta,N,P_N)` and its selected window, an integer
`q=q_N` and based maps

```text
i_K,N: K_(q_N) -> X_ext,N,
i_E,N: E_(q_N) -> Y_ext,N,
p_K,N: X_ext,N -> K_(q_N),
p_E,N: Y_ext,N -> E_(q_N),                           (3.1)
```

with `p_K i_K=id`, `p_E i_E=id`, and the literal identity

```text
p_E,N R_N i_K,N = J_(q_N).                          (3.2)
```

It must also display every off-diagonal leakage block created by the
decompositions (3.1).  For example, the useful ideal case is

```text
R_N = [J_(q_N)  A_N; 0 R_rest,N]                    (3.3)
```

in actual based coordinates.  If the lower-left block is nonzero, (1.2)
does not define a contraction of the `J_q` summand; the extra paths must be
included in the perturbation series and bounded.  If (3.2) holds only after
a rational change of basis, its denominator and bidirectional height are new
data and cannot be hidden under (2.2).

The roles of the three blocks in (1.3) are then:

```text
P_N: active raw Roy/T2 orbit--jet block.
     J_q supplies no part of P_N and no weighted leverage estimate.

R_N: complete nonconstant relation/Euler/four-face endpoint.
     J_q may supply one paired target-face subblock only after (3.1)--(3.3).

C_N: coupling from extension sources to raw target rows.
     J_q supplies no entries, vanishing, or height estimate for C_N.       (3.4)
```

In particular, `q` must be derived from the actual `N`-window labels.  A
free-standing all-`q` theorem does not itself prove that the arbitrary-prime
endpoint contains the required translated cells.

## 4. FINITE_OWNER integration

If (3.1)--(3.3) are proved in the original endpoint bases, the global owner
DAG may include the edge

```text
paired colour/jet target-face subblock J_(q_N)
  -> exponent 2
  -> one factor of the already recorded endpoint exponent D_fin(N).       (4.1)
```

The consequences are exact:

1. the separate `24^q` and `4^q` diagnostics are retired as charges;
2. the `q` copies of `Z/2` do not contribute `2^q` to the annihilating
   exponent;
3. the factor `2` is not charged again when (1.2) is used at infinity;
4. the original image generator `a_N` is still computed on the complete
   integral endpoint, not on `J_q`;
5. other relation, saturation, Euler, literal-repair, and returned-face
   factors remain separately typed until a theorem identifies them.

This closes `FINITE_OWNER` only for the node (2.2).  Global `FINITE_OWNER`
remains open because the complete actual endpoint DAG and all identifications
in (3.1)--(3.3) have not been emitted.

The distinction from the literal repair is essential.  The genuine
production-label repair uses the matrices `S_f,q`, has common clearing
denominator `96`, and lives on a larger source complex.  The abstract
`J_q` exponent `2` neither owns nor removes that `96` unless an explicit
based comparison proves so.  Numerically sharing a prime is not an ownership
theorem.

## 5. ADJACENT_BULK integration

The paired theorem improves the adjacent-window analysis in one precise
way: it shows that the colour and jet target tails are two readings of one
translated relation-cell family and that their joint rational clearance is
uniform in the window length.  Thus the target-face portion is a
`2`-controlled isogeny rather than a determinant cost growing with `q`.

It does **not** prove a common based chain summand.  `ADJACENT-BULK` still
requires:

```text
the actual mode-growth and Euler-order-growth faces;
all corner and total-complex signs;
the literal production/relation source attachment;
the returned block R_i in [d_i R_i;0 h_i];
a cancellation or controlled homotopy preserving constant and evaluation;
compatibility with saturation and the actual endpoint metric.             (5.1)
```

Equation `L_qJ_q=2I` acts on the relation-cell domain.  It does not imply
that the coordinate projection between nested forward closures is a chain
map, and it does not make the returned block `R_i` vanish.  Therefore the
status is

```text
paired target-face controlled isogeny                         CLOSED;
literal four-face square on the enlarged fixed subfamily       CLOSED
  (with its separately recorded denominator 96);
actual arbitrary-prime returned-face cancellation              OPEN;
CRC-1 ADJACENT_BULK                                            OPEN.       (5.2)
```

## 6. H_change integration

The missing augmented equation is

```text
d_N C_N=P_N X'_N+Y'_N R_N,
d_N | D_fin(N),                                      (6.1)
lambda_raw Y'_N+d_N lambda_ext=0,                    (6.2)
log(1+||X'_N||_1)+log(1+||Y'_N||_1)=o(N^u).          (6.3)
```

On a literally isolated `J_q` subblock, (1.2) can supply the corresponding
piece of a labelled contraction with denominator `2` and `O(1)` logarithmic
height.  If the coupling column landing in that block is `C_J`, then the
formal local candidate is obtained by composing `C_J` with `L_q`; its norm
is controlled by the norm of `C_J` because `||L_q||_1` is uniform.

This is only a conditional local contribution.  The current theorem does
not supply:

```text
C_J or the full C_N;
the decomposition (3.3) and perturbation/leakage terms;
the rest of the contraction of R_N;
the augmentation identity (6.2);
the same change in the weighted Gram coordinates.              (6.4)
```

Consequently it removes possible `q log 2`, `q log 4`, or `q log 24`
growth from this one paired-face contraction, but it does not prove
`H_change=o(N^u)`.  The remaining leading obligation is still to emit the
actual all-window `P_N,C_N,R_N` and a complete subcritical-height augmented
null-homotopy in their original forward-closed bases.

## 7. Object-drift audit

The following substitutions are invalid without new interfaces:

| Available object | Required object | Drift that remains |
|---|---|---|
| actual `ker_Z(A_q)` basis in the fixed subfamily | arbitrary-prime relation source and full endpoint kernel | no universal based embedding or cutoff map `q_N` |
| fixed subfamily `M=2,E=3,R=B=1` | arbitrary fixed relation prime and Roy window | no universal quantifier or cutoff map `q_N` |
| joint readout rows `E_col,q direct-sum E_jet,q` | actual saturated `Y_ext,N` rows | no injections/projections or saturation comparison |
| `J_q` alone | complete signed `R_N` | mode/Euler faces, corners, relation resolution, and leakage absent |
| left inverse `L_q` | augmented null-homotopy for `(P_N,C_N,R_N)` | `C_N`, evaluation constraint, and rest contraction absent |
| standard coefficient norm | T2 weighted/falling Gram | no same-object pullback |
| exponent `2` | complete `D_fin(N)` and image generator `a_N` | only one typed subblock owner is known |
| kernel readout `J_q` | literal missing-face repair `96S_f,q` | different role, enlarged source, denominator, and metric |

The finite `q=2` endpoint cannot bridge these gaps: it has a factor-three
controlled isogeny on common production labels, lacks the 38 enlarged
literal source labels, and has incompatible cokernel data for a direct
summand.  A nonzero actual coupling/cone is mandatory.

## 8. Integration status

```text
all-q SNF(J_q)=diag(1^q,2^q)                         CLOSED;
K_q=ker_Z(A_q) in the fixed production subfamily     CLOSED;
uniform labelled 2-left inverse on J_q               CLOSED;
local paired-face finite owner                        CLOSED;
embedding J_(q_N) into actual R_N                     OPEN;
actual all-window P_N,C_N,R_N                         OPEN;
global FINITE_OWNER DAG                               OPEN;
actual returned-face ADJACENT_BULK                    OPEN;
complete augmented H_change=o(N^u)                    OPEN;
same-object weighted Gram                             OPEN;
CRC-1 / CommonRoy / Gate I / Schanuel                 OPEN.
```

The correct mathematical gain is therefore narrow but useful: the paired
target faces admit a window-uniform, once-paid `2`-isogeny with a bounded
labelled inverse.  The next admissible use is as one local block in the
actual `R_N` contraction, after the same-object embedding (3.1)--(3.3) is
constructed; it is not a replacement for constructing that endpoint.
