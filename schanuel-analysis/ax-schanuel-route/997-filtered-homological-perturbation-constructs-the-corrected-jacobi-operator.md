# Filtered homological perturbation constructs the corrected Jacobi operator

Status: THEOREM for the filtered transfer; REDUCTION for the missing global
Jacobi intertwiner of Notes 221--222.

## 1. Why the raw edge map fails and what replaces it

Note 994 proves that the canonical restriction of the actual terminal
kernel to one amplitude edge is not invariant under the transported Jacobi
operator.  Notes 996--997 nevertheless show that the difference between
the native internal top-layer map and its principal symbol is a strictly
filtered, explicitly computable perturbation.  There is no outgoing
leakage after the source/target degree shifts are respected.

The correct response is therefore to transfer the Jacobi action through a
contraction of filtered complexes.  It is not necessary, and in small rank
is impossible, to demand that the raw coordinate restriction itself be an
intertwiner.

## 2. Finite filtered perturbation theorem

Let `(C,d_0)` be a finite filtered complex over a characteristic-zero
field.  Suppose it has a strong deformation retract onto `(H,d_H)`:

```text
p i=1_H,
d_0 h+h d_0=1_C-i p,                                    (2.1)
```

with the usual side conditions `ph=hi=h^2=0`.  Let `delta` strictly lower
the finite filtration, suppose `(d_0+delta)^2=0`, and put

```text
Sigma=(1+delta h)^(-1)delta
     =delta(1+h delta)^(-1).                              (2.2)
```

Both inverses in (2.2) are finite geometric series.

### THEOREM 2.1 -- FILTERED HOMOLOGICAL TRANSFER

Define

```text
d_H'=d_H+p Sigma i,
i'=i-h Sigma i,
p'=p-p Sigma h,
h'=h-h Sigma h.                                           (2.3)
```

Then `(i',p',h')` is a strong deformation retract from
`(C,d_0+delta)` onto `(H,d_H')`.

If `d_H'=d_H` and `J` is a chain endomorphism of `(H,d_H)`, then

```text
J_actual=i' J p'                                          (2.4)
```

commutes with `d_0+delta` and induces exactly `J` on homology under the
identification `p'`.  Formula (2.4) is the required corrected Jacobi
operator.  Its difference from the raw principal lift is a finite sum of
terms containing the literal leakage `delta`.

### Proof

Equations (2.2)--(2.3) are the basic perturbation identities.  Directly
expanding, using (2.1), `(d_0+delta)^2=0`, and
`(1+delta h)Sigma=delta`, proves the retract identities.  When the
transferred differential is unchanged, `i'` and `p'` are chain maps to and
from the same model complex.  Hence

```text
(d_0+delta)i'Jp'=i'd_HJp'=i'Jd_Hp'=i'Jp'(d_0+delta),
```

and `p'i'=1_H` shows that the induced action is `J`. QED.

## 3. Adelic height ledger

If the filtration has `r` layers, then `(delta h)^r=(h delta)^r=0`.
At a finite place the ultrametric operator norm of every series in (2.2)
is bounded by the largest norm of its terms.  At an infinite place it is
bounded by `r` times that maximum.  Consequently

```text
log^+||i'||_v, log^+||p'||_v, log^+||h'||_v
 <= O(r(log^+||delta||_v+log^+||h||_v
          +log^+||i||_v+log^+||p||_v)+log r).             (3.1)
```

Thus an `O(L)`-layer contraction whose native matrices have per-layer
height `O(log L)` has total height `O(L log L)`.  This is the same favorable
scale found by the literal leakage calculation, and it depends on
filtration length rather than on the quartic ambient row count.

## 4. Exact repair target for the rank-two route

Let `C_L^model` be the character-projected checkerboard/Koszul complex and
`C_L^actual` the literal Appell coefficient complex with its shifted radial
cutoffs.  The principal-symbol comparison supplies `d_0`; Notes 996--997
supply the internal shift-one correction in `delta`.  The remaining global
datum is the chart-chain map `kappa_L` whose cone defines the reduced
endpoint complex.

The missing global theorem is now the following finite collection of
identities.

### TARGET 4.1 -- INTEGRAL FILTERED JACOBI RETRACT

Construct native matrices `(i_L,p_L,h_L)` satisfying (2.1) for the complete
model complex, including both charts, four A3/Koszul boundary classes, and
the quota rows.  Then prove:

1. the full literal comparison is `d_0+delta` with `delta` strictly lowering
   the chosen `O(L)`-step filtration;
2. the transferred differential `p_L Sigma_L i_L` vanishes on the claimed
   surviving Jacobi band;
3. the transferred endpoint functional is the first anchor moment;
4. all matrices and finite series obey the adelic bound (3.1) after the
   listed factorial, collision, and frequency saturations.

If these hold, (2.4) gives the previously missing global Jacobi
intertwiner.  The maximal leakage observed for raw edge restriction is then
the first correction term of the finite perturbation series, not a fatal
obstruction.

This target is stronger and more precise than the former phrase
`EDGE SPECTRAL-BAND IDENTIFICATION`: it supplies an explicit construction
and a height mechanism.

## 5. Connection to the Ax exit

The transferred endpoint line still has to map to the full circuit
Macaulay inverse system.  Note 995's pointed Macaulay--Hermite theorem says
that the necessary second chain map is

```text
Psi_N:E_N -> D_N^top,                                     (5.1)
```

intertwining the transferred endpoint transition with dual contraction.
Thus the proof architecture has two consecutive, testable chain maps:

```text
actual Appell/Koszul complex
  --filtered perturbation transfer--> Jacobi/Hermite endpoint
  --Psi_N--> full circuit Macaulay dual.                   (5.2)
```

The first controls the arithmetic endpoint and its height; the second
turns it into a positive-dimensional exponential germ.  Ax--Schanuel then
applies only after both maps are proved.

## 6. Verification

`tools/check_filtered_homological_perturbation.py` verifies (2.2)--(2.4)
on exact two-term rational complexes, including nontrivial perturbations
for which the raw coordinate inclusion leaks while the corrected inclusion
is a chain map.
