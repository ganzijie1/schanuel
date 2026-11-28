# T4 six-term: parabolic K2 mixed-correction no-go

## 0. Verdict

Let `S` be the smooth regular elliptic surface

```text
Y^2+c(t)XY+t^7Y=X^3,       c(t)=1-8t-3t^2,
```

with fibers `I_21+7I_1+IV*`.  The preceding transfer audit showed that any
class correcting the full vertical Gersten boundary of `eta` and satisfying
the desired cup equation would have to be

```text
delta=-eta+beta,
partial_D(beta)=0 for every horizontal and vertical divisor D,
beta cup {t}=eta cup {t}.                              (0.1)
```

The last remaining mixed candidate is impossible rationally.

Indeed the first two conditions make `beta` an unramified class

```text
beta in H^0(S,K_2) tensor Q = H_M^2(S,Q(2)).           (0.2)
```

The surface has `q(S)=0`.  Its parabolic Hodge piece is

```text
H^2_par(S,C) = H^(2,0) + H^(1,1)_par + H^(0,2),
dimensions                         (2,2,2),
```

and an explicit basis of `F^2=H^(2,0)` is

```text
Omega_0 = dt wedge dX/(2Y+cX+t^7),
Omega_1 = t dt wedge dX/(2Y+cX+t^7).                  (0.3)
```

The Deligne regulator exact sequence is

```text
0 -> H^1(S,C)/(F^2 H^1+H^1(S,Q(2)))
  -> H_D^2(S,Q(2))
  -> H^2(S,Q(2)) intersection F^2 H^2(S,C) -> 0.      (0.4)
```

The left term is zero because `H^1(S)=0`.  The right term is zero because a
rational class in `F^2=H^(2,0)` is fixed by complex conjugation and hence
also lies in `H^(0,2)`; the two Hodge summands have zero intersection.
Consequently

```text
H_D^2(S,Q(2))=0,
r_D(beta)=0.                                           (0.5)
```

Regulators are multiplicative.  On any common open set where `t` is a
unit, (0.5) gives

```text
r_D(beta cup {t})=r_D(beta) cup r_D({t})=0.            (0.6)
```

But `eta cup {t}=147{x,y,z}` has the already certified nonzero rank-two
coordinate normal-function derivative `diag(8,3)`.  Its Deligne regulator is
therefore nonzero.  Equations (0.1) and (0.6) contradict one another.

Thus all boundary-cancellation routes inside the full rational unramified
`K2` group are closed, not only the earlier coordinate-symbol or universal
Eisenstein subgroups:

```text
PURE_TRACEZERO_I21_CORRECTION:           IMPOSSIBLE
MIXED_-ETA_PLUS_COMPACT_K2_CORRECTION:   IMPOSSIBLE
FULL_RATIONAL_K2_BOUNDARY_CANCELLATION:  IMPOSSIBLE
RETAIN_LOGARITHMIC_ETA_INSTEAD:          STILL POSSIBLE
SCHANUEL_PROVED:                          FALSE
```

The conclusion does not say that the six-dimensional parabolic cohomology
vanishes.  It says that it is not hit by the rational Deligne regulator of
an everywhere-unramified `K2` class.  The remaining proof program must keep
the logarithmic singularity of `eta` and construct a weight-three higher
height with that singularity, or change the motivic degree/object; it cannot
remove the singularity by a hidden parabolic `K2` correction.

## 1. Explicit parabolic Hodge basis

For a relatively minimal elliptic surface over `P1` with fundamental line
bundle `L`, the canonical bundle formula gives

```text
K_S = pi^*(K_P1 tensor L).
```

Here `deg L=chi(O_S)=e(S)/12=36/12=3`, so

```text
K_S=pi^*O_P1(1),       p_g=h^0(O_P1(1))=2.             (1.1)
```

On the affine `t` chart the invariant relative differential is

```text
omega_E=dX/(2Y+c(t)X+t^7).
```

Multiplying `dt wedge omega_E` by the two sections `1,t` of `O(1)` gives
exactly (0.3).  The canonical bundle formula proves that they extend across
the minimal model, including `IV*`, and form a basis of `H^(2,0)(S)`.

The topological and trivial-lattice calculation is

```text
e(S)=21+7+8=36,
b_2=e-2=34,
rank Triv=2+rank A_20+rank E_6=28.
```

Hence the orthogonal elliptic Leray piece has dimension six.  Since the
trivial lattice is of type `(1,1)`, removing it leaves

```text
h^(2,0)_par=2,
h^(1,1)_par=30-28=2,
h^(0,2)_par=2.                                        (1.2)
```

This is genuine new parabolic/transcendental cohomology.  Dimension alone
does not make it motivic `K2` regulator image.

## 2. Gersten extension of the proposed beta

Let `K=Q(S)`.  For a smooth regular surface, the Gersten complex begins

```text
0 -> H^0(S,K_2) -> K_2(K)
  -> direct_sum_(D in S^(1)) K_1(Q(D)).                (2.1)
```

The generic-fiber `K2` condition already kills residues at every horizontal
divisor.  In (0.1), `beta=delta+eta` has zero residue at every vertical
component because `delta` was required to have exactly `-partial(eta)`, not
merely the same total winding integer.  Thus every component of the last
map in (2.1) vanishes and (0.2) follows.

This full-residue hypothesis is essential.  A class whose Asakura boundary
integer is zero but whose componentwise tame functions are nontrivial need
not extend to `S`; the present no-go does not silently identify those two
conditions.  Such a class, however, cannot solve (0.1), which prescribes the
complete Gersten boundary.

## 3. Why no part of the Deligne regulator survives

For the present surface, the base is `P1` and the fibration is
non-isotrivial.  The Leray spectral sequence gives `q(S)=0`, hence

```text
H^1(S,Q)=0.                                            (3.1)
```

The left term of (0.4), which would contain secondary regulator classes
with zero `dlog`, therefore vanishes.

For the right term, let

```text
alpha in H^2(S,Q(2)) intersection F^2 H^2(S,C).
```

After forgetting the Tate normalization, `F^2H^2=H^(2,0)`.  Rationality
implies `bar(alpha)=alpha`, while conjugation sends `H^(2,0)` to
`H^(0,2)`.  Thus

```text
alpha in H^(2,0) intersection H^(0,2)=0.              (3.2)
```

This proves (0.5).  In particular neither the two holomorphic forms in
(0.3), nor the two middle `(1,1)` parabolic directions, can be the Deligne
regulator of an everywhere-unramified rational `K2` class: the former fail
rational Hodge symmetry and the latter do not lie in `F^2`.

Asakura's local calculation gives the compatible open-surface statement:
the `dlog` image of `K2` on an elliptic surface minus multiplicative fibers
injects under the logarithmic boundary map, so a class with zero boundary
has zero `dlog`.  See Lemma 2.3 and equations (2.15)--(2.18) of
M. Asakura, *On dlog image of K2 of elliptic surface minus singular
fibers*: <https://arxiv.org/abs/math/0511190>.  Equation (0.4) and `q=0`
add the necessary fact that no lower, `dlog`-invisible Deligne regulator
remains on the compact surface.

## 4. The cup contradiction

Choose the common open surface obtained by deleting the zero and pole
divisors of `t` and all singular fibers needed to define both symbols.
Restriction preserves (0.5).  The Deligne regulator is a graded ring map,
so

```text
r_D(beta cup {t})=0.                                   (4.1)
```

On the other hand the exact motivic factorization already proved

```text
eta cup {t}=147{x,y,z}       over Q.                   (4.2)
```

The coordinate normal function of the right side has coefficient derivative

```text
nabla AJ({x,y,z}) = 8 du tensor omega_p
                    +3 dv tensor omega_q,
```

with rank two.  A zero Deligne-regulator class has zero normal function and
zero derivative, so (4.1) cannot equal (4.2).

This argument does not require surjectivity conjectures for the regulator,
the Mordell--Weil rank, or a choice of basis for the middle `(1,1)` plane.
It uses only full Gersten unramifiedness, the canonical bundle/Hodge numbers,
the Deligne exact sequence, regulator multiplicativity, and the previously
verified nonzero coordinate normal function.

## 5. Consequence for the Schanuel route

The correction search now has the following exhaustive rational ledger:

```text
coordinate/base-symbol correction:             no-go;
universal level-three cuspidal correction:      no-go;
pure degree-seven trace-zero I21 correction:    no-go;
mixed -eta + parabolic compact-K2 correction:   no-go.
```

Therefore a compact `K2` owner with the same cup class does not exist in
this elliptic fibration.  The viable branch is the logarithmic admissible
higher normal function already constructed from `eta`.  Its nonzero
`I_21` singularity must be included in a genuine weight-`-3` all-place
height; it cannot be canceled first and then treated by compact theory.

## 6. Reproducibility

Run

```text
python computations/check_t4_sixterm_parabolic_k2_mixed_correction_nogo.py
```

The checker verifies the canonical-bundle basis count, surface and
parabolic Hodge ledger, the rational-Hodge intersection, the two terms in
the Deligne exact sequence, and the regulator/cup contradiction interface.
