# Single-prime weighted-halo literal package audit

Date: 2026-11-28

## 0. Verdict

The repository does not currently contain a literal
`SinglePrimeWeightedHaloBridge` triple

```text
S_0:E_0 -> F_T2,N,p,   S_H:H_hp -> F_T2,N,p,
G_T2,N,p>0 on F_T2,N,p.                              (0.1)
```

It contains two executable matrix packages on different objects:

```text
finite raw coefficient package:  P_raw S_raw=A_actual,
                                  G_raw=I,
single-prime Hasse package:       U_p U_(-p)=I,
                                  det U_p=1.           (0.2)
```

There is no based map from the old-plus-halo Hasse source into the raw
coefficient source, the exterior seven-layer source, or a growing weighted
assembly source.  Consequently the symbols `S_0^t G_T2 S_H` and

```text
Q_H=S_H^tG_T2S_H
    -(S_0^tG_T2S_H)^t(S_0^tG_T2S_0)^(-1)(S_0^tG_T2S_H)       (0.3)
```

cannot yet be evaluated.  This is a missing-object result, not a failed
condition-number estimate.

```text
FINITE RAW S_raw AND G_raw=I:                         EXTRACTED
SINGLE-PRIME U_p AND BOUNDARY HASSE MATRIX:           EXTRACTED
RAW G_raw IS THE GROWING WEIGHTED G_T2:               FALSE
OLD HASSE MAP S_0 INTO ONE T2 SOURCE:                 MISSING
HALO HASSE MAP S_H INTO THE SAME T2 SOURCE:           MISSING
GLOBAL POSITIVE WEIGHTED G_T2 ON THAT SOURCE:         MISSING
LITERAL CROSS BLOCK S_0^t G_T2 S_H:                  NOT TYPED
SINGLEPRIME WEIGHTED HALO BRIDGE:                     OPEN
```

### Post-audit update

The missing-object verdict applies to extraction of the requested triple on
the pre-existing full raw source.  A subsequent restricted construction is
recorded in
`T4-SINGLE-PRIME-REPEATED-T2-LINE-WEIGHTED-HALO-BRIDGE-AUDIT.md`:
it replaces the absent raw source by a direct sum of actual primitive T2
exterior lines and obtains `G_grade=q_* U_p^t U_p`.  The remaining missing
map is now the high-precision orbit/T4 attachment to this grade source.

## 1. Literal matrices that can be extracted

### 1.1 Finite raw coefficient block

`computations/check_t2_t4_weighted_ski_pullback_cross_terms.py` exports
`raw_window(q)`.  For every checked `q` it constructs

```text
P_raw S_raw=A_actual,
S_raw=diag(U_6,...,U_6),
U_6=
[ 3 -9 0 0 -3 9
  0  1 0 0  0 0
  0  0 1 0  0 0
  0  0 0 1  0 0
  0  0 0 0  1 0
  0  0 0 0  0 1 ].                                  (1.1)
```

At `q=0`, `S_raw` is `36 x 36`; at `q=2`, it is `108 x 108`.  Equipping
the raw coefficient target with its standard Euclidean metric gives the
literal pullback

```text
G_pull,raw=S_raw^t S_raw.                             (1.2)
```

This is a valid finite raw same-object package.  The source file itself
calls it the raw pullback and separately proves that a 45-dimensional local
seven-layer Gram cannot be a positive full-source pullback.  Neither (1.1)
nor (1.2) is the growing falling/Birkhoff weighted `G_T2,N,p`.

### 1.2 Single-prime Hasse block

`computations/check_t4_single_prime_confluent_high_precision_pairing.py`
exports `high_tails`, `hasse_matrix`, and `translation_matrix`.  Its smallest
published sample `(A,B,r,nu)=(2,4,2,8)` selects `p=11` and gives

```text
U_11=
[1 11 121 1331
 0  1  22  363
 0  0   1   33
 0  0   0    1],                                    (1.3)

B_hp=
[1313941728 2467646184
  590189782 1103686174].                             (1.4)
```

Here `U_11` is the complete shared `2r`-halo Hasse return and
`U_11^(-1)=U_(-11)`.  Matrix (1.4) is the cleared rank-two boundary Hasse
witness.  These matrices prove algebraic return and paired rank.  They do
not have rows indexed by a T2 coefficient, exterior, or assembly basis.

## 2. Why the two packages do not compose

The common-looking word "evaluation" does not supply a chain map.  The raw
package has columns indexed by six roles for every production-conormal label.
The halo package has columns indexed by consecutive monomial/Hasse levels.
No source file emits a label dictionary or integer matrix between these
bases.

More seriously, the intended weighted provider is not `G_raw=I`:

* `T2-WEIGHTED-ASSEMBLY-ADJACENT-WINDOW.md` proves the abstract identity
  `G_F=A^t diag(H_i)A+C^tC`, but its executable production test does not
  identify the stabilized source.
* `T2-SEVEN-LAYER-INTEGRAL-LATTICE-BUNDLE-AUDIT.md` gives a genuine local
  rank-45 weighted lattice bundle.  It explicitly says this is not the
  determinant tower's `G_T2,N`.
* `T2-T4-GROWING-WEIGHTED-SKI-ASSEMBLY-AUDIT.md` proves that the displayed
  pair-to-Pluecker state is quadratic, so it is not a linear observation of
  the raw coefficient source.  A new linearized exterior resolution is
  required.

Thus choosing coordinate inclusions for `S_0,S_H` and setting `G_T2=I`
would replace the theorem's metric and source.  It would be an invented toy,
not an extraction from the repository.

## 3. Minimal missing fields and source boundaries

The first complete producer must add the following fields together; none can
be reconstructed from ranks or Smith data.

| Field | Exact required value | Current producer boundary |
|---|---|---|
| `parameter_key` | one `(N,p,q,B_T2,A,B,r,nu)` assignment | no file relates the high-precision sample to a T2 window |
| `F_T2_basis` | ordered integral basis of the growing stabilized source | adjacent-window code has only an abstract source; local seven-layer code has one fibre |
| `A_T2,C_T2` | global assembly and positive kernel-complement factors | `exact_prototype()` constructs toy matrices locally and returns only shapes |
| `G_T2` | `A_T2^t diag(H_i)A_T2+C_T2^tC_T2` in `F_T2_basis` | no production constructor emits it |
| `E_0_basis,H_hp_basis` | old and `2r` halo bases with common Hasse labels | `translation_matrix` emits only the halo coordinate automorphism |
| `S_0` | integral/rational controlled-isogeny map `E_0 -> F_T2` | absent after `raw_window` and after the Hasse checker |
| `S_H` | map `H_hp -> F_T2` in the same rows as `S_0` | absent |
| `T,D_T2` | target map and endpoint with `T M_hp=D_T2[S_0 S_H]` | absent |
| `label_intertwiner` | equality of production labels and `(p,k)` Hasse labels | absent |
| `old_flag` | proof `S_0(E_0)` is the eliminated old subspace | absent |
| `owner_ledger` | finite denominators and Archimedean factors paid once | no joint object exists |

The first code boundary is therefore between
`raw_window(q)` / `translation_matrix(2r,p)` and a new production function,
not inside Schur complementation.  A useful signature is

```text
singleprime_weighted_halo_bridge(key) -> {
  F_T2_basis, A_T2, C_T2, G_T2,
  E_0_basis, H_hp_basis, S_0, S_H,
  T, D_T2, labels, old_flag, owner_ledger
}.                                                       (3.1)
```

The constructor must verify, before any estimate,

```text
G_T2=G_T2^t>0,
T M_hp=D_T2[S_0 S_H],
G_hp=[S_0 S_H]^tG_T2[S_0 S_H],
rank S_0=rank E_0,
rank((I-P_0)S_H)=2r.                                  (3.2)
```

Only after (3.2) is literal may the project bound `det Q_H`, the cross loss,
and the joint frame height.

## 4. Executable boundary certificate

Run

```powershell
python computations/check_t4_singleprime_weighted_halo_literal_package.py
```

The low-memory checker reconstructs the explicit minimal `q=0` source block
published in (1.1), reproduces the published matrices (1.3)--(1.4), checks its Euclidean
pullback and the Hasse inverse, and enforces a field-level refusal
to label either local metric as the global weighted `G_T2`.  A `PASS` means
that the extraction boundary is exact; it does not close the bridge.
