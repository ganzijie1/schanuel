# T4 six-term Gamma/Rees to actual four-face comparison no-go

Date: 2026-11-27

## 0. Verdict

There is a canonical based chain comparison from the homotopy-corrected
Gamma carrier with depth coefficients to the reduced
relation/conormal/four-face endpoint.  It is, however, exactly the reduction
to the constant normal layer and cannot preserve the synchronized packet.

Write

```text
Q_H=Z[x]/(x^H),       h=H-1,
rho_H:Q_H -> Z,       sum a_i x^i |-> a_0.             (0.1)
```

Let `pi_Gamma:C^Gamma(q)->Z^2[0]` be the literal top readout and let
`i_red:Z^2[0]->E_red(q,h)` select the two reduced production-cokernel
cycles in the constant four-face coordinate.  Then

```text
F_(q,H)=i_red (id_Z2 tensor rho_H)
              (pi_Gamma tensor id_QH)                  (0.2)
```

in degree zero, and zero in positive degrees, is an integral chain map.
It is compatible with the corrected Gamma transfer because that transfer
preserves `pi_Gamma`.  On either selected colour its matrix is
`[1,0,...,0]`.

This loss is forced, not a defect of (0.2).  For the smooth principal
relation `p=(x)` and `delta=d/dx`, the evaluated order-`h` Hasse relation
differential has rank `H-1` and one-dimensional rational cokernel.  The
production factor has free cokernel rank two, the complete split four-face
factor has `H_0` rank one, and returned mapping-cylinder/contractible cells
do not change homology.  Hence the complete reduced totalization has
rational free `H_0` rank two, independent of `H`.  The separately computed
literal actual-labelled endpoint has the same free rank two.

Chain-homotopy corrections change representatives by boundaries and induce
the same map on `H_0`.  Therefore no based comparison to this actual reduced
endpoint can retain `H` independent layers per colour.  In particular the
desired claim is impossible for unbounded `H=h+1`.

The minimum local replacement is the relative Rees completion

```text
0 -> (x)/(x^H) -> Q_H -> Z -> 0.                       (0.3)
```

It adjoins exactly the missing `H-1` free layers per colour.  Equivalently,
use the nonreduced relation `x^H` at Hasse cutoff `h=H-1`; its evaluated
Hasse relation differential is zero, so all `H` layers survive.  Reduction
to `x=0` must occur only after the determinant/height consumer has used the
relative layers.  This is a minimal algebraic target replacement, not yet a
global arbitrary-prime, weighted-T2, or Common--Roy theorem.

```text
BASED_GAMMA_REES_TO_REDUCED_ACTUAL_CHAIN_MAP: CONSTRUCTED
COMPARISON_ON_EACH_COLOUR:                    CONSTANT_LAYER_REDUCTION
REDUCED_SMOOTH_PRINCIPAL_FREE_RANK_PER_COLOUR: 1
REDUCED_COMPLETE_ENDPOINT_FREE_RANK:          2
HOMOTOPY_CORRECTION_RESTORES_POSITIVE_LAYERS: FALSE
RETURNED_CONTRACTIBLE_FACES_ADD_FREE_H0:       FALSE
FULL_H_LAYER_SURVIVAL_IN_REDUCED_ENDPOINT:     IMPOSSIBLE_UNBOUNDED_H
MINIMAL_RELATIVE_REES_LAYERS_PER_COLOUR:       H-1
NONREDUCED_XH_LOCAL_FULL_SURVIVAL:             PROVED
GLOBAL_ACTUAL_RELATIVE_REES_ENDPOINT:          OPEN
ACTUAL_WEIGHTED_T2_SAME_COLUMNS_CONSUMER:      OPEN
SCHANUEL_PROVED:                               FALSE
```

## 1. The strongest canonical comparison

The corrected Gamma carrier comes with a chain retraction

```text
pi_Gamma d_Gamma=0,       pi_Gamma i_Gamma=I_2.        (1.1)
```

The reduced actual endpoint has two literal degree-zero cycles, one for
each production colour, in the constant coordinate of the four-face
complex.  Thus `d i_red=0`.  Equations (1.1) and `d i_red=0` prove that
(0.2), extended by zero in positive chain degrees, is a chain map.  All its
matrices are integral and based; no division or Smith splitting is used.

If `S_q` is the homotopy-corrected adjacent Gamma transfer, its defining
top-channel identities give

```text
pi_(q+1) S_q=pi_q
```

on the selected quotient.  Therefore (0.2) is strictly adjacent-natural at
fixed `H`.  It is also compatible with the projective truncations
`Q_(H+1)->Q_H`.  These facts do not improve its rank: on the normal flag
`1,x,...,x^(H-1)`, its matrix is the constant-row projection.

The arrow in (0.2) is a genuine comparison map.  It is not an assertion
that the earlier external raw-to-top arrow is an actual differential.  The
raw augmentation remains external, while `F_(q,H)` compares its target
carrier with the reduced endpoint.

## 2. Universal smooth-principal obstruction

For `p=(x)` the evaluated Hasse--Koszul differential is

```text
R_H[r,b]=r       if r=b+1,
R_H[r,b]=0       otherwise,       0<=r,b<H.            (2.1)
```

Thus

```text
rank_Q R_H=H-1,
dim_Q coker R_H=1,
ker_Q(R_H^T)=Q e_0.                                    (2.2)
```

A boundary-killing row on the relation-descended endpoint must satisfy
`ell R_H=0`; (2.2) says it is a multiple of constant evaluation.  This
already disproves any theorem claiming `H` descended rows for every
characteristic-zero relation prime.

Now include the other actual factors.  Over `Q`, the production complex has
`dim H_0=2`, the relation complex in (2.1) has `dim H_0=1`, and the complete
split four-face complex deformation retracts to one constant coordinate.
All complexes are nonnegative, so degree-zero homology of their tensor
totalization is the tensor product of their degree-zero cokernels.  Hence

```text
dim_Q H_0(E_red(q,h))=2*1*1=2.                         (2.3)
```

The checker also forms the literal tensor differential, rather than merely
using the dimension formula.  Its cokernel has free rank two throughout the
tested windows and depths.  This agrees with the independent Smith result
for the current actual-labelled endpoint,
`Z^2 direct-sum (Z/3)^(4q+5) direct-sum Z/6`.

## 3. Why returned faces and homotopies cannot help

A returned conormal face implemented as a mapping cylinder adds a based
contractible pair

```text
K --I_K--> K.                                           (3.1)
```

Direct sum with (3.1), or an integral triangular change of basis coupling
it to the old complex, is a chain-homotopy equivalence and leaves (2.3)
unchanged.  This is the correct role of a returned face: it records
non-tangency and makes a square commute; it is not a new homology channel.

Likewise, if two comparison maps differ by a chain homotopy,

```text
F'-F=dK+Kd,                                             (3.2)

```

then they induce the same map on homology.  Consequently no choice of
homotopy correction can turn the rank-one map per colour in (0.2) into a
rank-`H` map.  An enlargement which really supplies those classes is not a
homotopy correction of the reduced endpoint; it changes its homology.

This distinction also separates an external arrow from an actual
differential.  Declaring `Gamma tensor Q_H ->` a free zero row can create a
new augmentation.  If multiplication by `x` is then restored as the actual
relation differential (2.1), all positive rows become boundary-sensitive.

## 4. Minimal replacement and its exact cost

The kernel of reduction in (0.3) has the based flag

```text
x,x^2,...,x^(H-1)
```

and rank `H-1`.  Joining it to the reduced constant layer gives the full
basis of `Q_H`.  Rank-nullity proves minimality: any target receiving a
primitive rank-`H` flag and still surjecting to the one-dimensional reduced
layer needs at least `H-1` additional rational homology directions.

There are two equivalent local presentations:

1. retain `Q_H` as a nonreduced coefficient object and include its relative
   ideal `(x)/(x^H)` in the actual endpoint;
2. replace the reduced relation differential by the order-`h` Hasse
   differential of `x^H`.

For the second presentation the only possible nonzero subdiagonal has
offset `H`; at cutoff `h=H-1` it lies outside the matrix.  Therefore the
matrix is zero and its cokernel has rank `H`.  The reduction map back to the
old endpoint is exactly (0.1), with relative kernel rank `H-1`.

The first presentation is preferable globally because it records what must
be retained through conormal and returned-face comparisons.  A valid next
theorem must construct a labelled relative complex

```text
E_rel(q,H) -> E_thick(q,H) -> E_red(q,h)               (4.1)
```

whose local model is (0.3), prove that returned-face couplings preserve the
relative flag, and put the weighted T2/determinant consumer on `E_thick`
before applying reduction.  Merely tensoring a reduced endpoint with a
degree-zero `Q_H` and declaring an external zero-row arrow does not prove
(4.1).

## 5. Exact scope

Closed here:

- a based, integral and adjacent-compatible comparison to the reduced
  actual endpoint;
- its exact constant-layer formula;
- a universal smooth-principal no-go for full-layer survival;
- invariance of that no-go under returned contractible faces and chain
  homotopy;
- the exact local minimum of `H-1` relative Rees layers and full survival
  for the nonreduced `x^H` model.

Still open:

- a global labelled relative-Rees comparison for an arbitrary relation
  prime and all conormal syzygies;
- saturation and denominator control at exceptional primes;
- an actual weighted T2 metric and Common--Roy determinant on those same
  relative coordinates;
- Gate I and Schanuel's conjecture.

## 6. Reproduction

Run

```text
python computations/check_t4_sixterm_gamma_rees_actual_fourface_comparison_nogo.py
```

The checker verifies (2.1)--(2.3), forms complete finite tensor
differentials with the literal production and four-face matrices, adds
contractible returned pairs, checks the constant-layer comparison, and
proves the exact relative-Rees rank and minimality through depth eight.

