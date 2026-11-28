# T4 six-term: universal level-three cuspidal K2 correction audit

## 0. Verdict

Put

```text
E_z : y^2+xy+zy=x^3,
Delta=z^3(1-27z),
V=Sym^1 R^1 pi_* Q(2)
```

over `Y_1(3)`.  The modular signature and the weight-three valence
formula give

```text
[PSL2(Z):bar Gamma_1(3)] = 4,
cusps = {infinity,0},             widths = (1,3),
elliptic points = (e2,e3)=(0,1), genus = 0,
dim S_3(Gamma_1(3)) = 0,
dim M_3(Gamma_1(3)) = dim Eis_3(Gamma_1(3)) = 2.
```

Consequently the parabolic part of the relevant local-system cohomology
vanishes and restriction to the two cusps is an isomorphism:

```text
H^1_par(Y_1(3),V) = 0,
H^1(Y_1(3),V)  --res-->  H^1(boundary,V) = Q^2
is an isomorphism.                                      (0.1)
```

Thus there is no cuspidal/non-Eisenstein cohomological direction at
universal level three, and no nonzero boundary-zero class in the elliptic
Leray piece.  In particular a `K2` owner descending from the universal
`Gamma_1(3)` family cannot be both compact/unramified and retain the
nonzero coordinate normal-function realization of `eta cup {t}`.

This is a strict no-go for the **universal level-three descended sector**.
It is not a computation of all `K2` after the ramified base change

```text
z=t^7/(1-8t-3t^2)^3.
```

That base change has a surface with `p_g=2` and can create new parabolic or
transcendental classes which do not descend from `Y_1(3)`.  Existence of a
boundary-corrected owner in that larger group remains open.

## 1. Signature and the weight-three cusp space

The standard index formula gives

```text
[SL2(Z):Gamma_1(3)] = 3^2(1-3^-2)=8.
```

Since `-I` is not in `Gamma_1(3)`, its image in `PSL2(Z)` has index `4`.
The cusp at infinity has width one because `T` belongs to `Gamma_1(3)`.
At zero,

```text
S T^w S^-1 = [1  0; -w  1]
```

belongs to `Gamma_1(3)` first at `w=3`.  The two widths sum to the PSL
index, so these are all cusps.  The matrix

```text
[1 -1; 3 -2]
```

lies in `Gamma_1(3)` and has order three in `PSL2`; the genus formula then
reads

```text
g=1+4/12-0/4-1/3-2/2=0.                   (1.1)
```

For weight three, the valence total is

```text
k*[PSL2:bar Gamma]/12 = 3*4/12 = 1.        (1.2)
```

A cusp form has local order at least one at each of the two cusps.  Its
cusp contribution to the left side of the valence formula is therefore at
least two, contradicting (1.2), unless it is zero.  Hence

```text
S_3(Gamma_1(3))=0.                         (1.3)
```

There is also a useful odd-weight check.  In the character decomposition

```text
M_3(Gamma_1(3)) = direct_sum_chi M_3(Gamma_0(3),chi),
```

the parity condition is `chi(-1)=(-1)^3=-1`.  Of the two characters modulo
three, only the quadratic character `chi_(-3)` is odd.  The two primitive
Eisenstein pairs

```text
(1,chi_(-3)), (chi_(-3),1)
```

give the two Eisenstein directions, supported independently at the two
cusps.  Thus

```text
dim M_3 = dim Eis_3 = 2,  dim S_3=0.        (1.4)
```

This exact dimension is independently recorded by the LMFDB level-3,
weight-3 space:
<https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/3/3/>.

## 2. Boundary exact sequence

Let `j:Y_1(3)->X_1(3)` and let `V` be the rank-two standard elliptic local
system, with the Tate twist suppressed in dimension counts.  Unipotent
monodromy at each cusp has a one-dimensional invariant/coinvariant line.
The localization sequence contains

```text
0 -> H^1_par(Y,V) -> H^1(Y,V)
  -> direct_sum_(cusp c) H^1(I_c,V) -> H^2_c(Y,V).       (2.1)
```

The standard representation has no `Gamma_1(3)`-invariant vector.
Poincare duality therefore gives `H^2_c(Y,V)=0`.  Eichler--Shimura gives

```text
H^1_par(Y,V)_C
   = S_3(Gamma_1(3)) + conjugate(S_3(Gamma_1(3))) = 0.   (2.2)
```

Each of the two inertia terms in (2.1) has dimension one.  Equations
(2.1)--(2.2) prove (0.1): the entire cohomology is Eisenstein boundary
cohomology and the boundary kernel is zero.

For the motivic interface, Asakura, Theorems 8.1--8.2, proves for the
universal modular elliptic surface that the `dlog` image has rank equal to
the number of cusps; Beilinson's Eisenstein symbols attain that rank and
the boundary map is bijective on their span.  Asakura also identifies

```text
M_3(Gamma) = H^0(Omega^2(log D)),
S_3(Gamma) = H^0(Omega^2).
```

See M. Asakura, *On dlog image of K2 of elliptic surface minus singular
fibers*, Theorems 8.1--8.2 and equation (8.14):
<https://arxiv.org/abs/math/0511190>.

The explicit Eisenstein boundary formula used in the earlier `I21` audit
is N. Schappacher--A. Scholl, *The boundary of the Eisenstein symbol*:
<https://archive.mpim-bonn.mpg.de/id/eprint/3116/>.

## 3. Universal surface check

For Tate normal form `a1=1,a3=z`, one has

```text
c4=1-24z,
c6=-1+36z-216z^2,
Delta=z^3(1-27z).
```

The singular fibers are

```text
z=0:       I3,
z=1/27:    I1,
z=infinity: IV*.
```

At infinity the minimal valuations are `(ord c4,ord c6,ord Delta)=(3,4,8)`.
The Euler sum is `3+1+8=12`, so the resolved total space is a rational
elliptic surface.  This is consistent with the absence of holomorphic
two-forms and of weight-three cusp forms.  It is only a consistency check;
the no-go in Section 2 comes from the exact boundary/cohomology calculation.

## 4. Consequence for a corrected owner

Suppose a proposed class `lambda_univ` descends from the universal
level-three family, is horizontally and vertically unramified, and after
pullback to the `t`-line satisfies

```text
lambda_univ cup {t} = eta cup {t}.                       (4.1)
```

Compactness places the elliptic Leray realization of `lambda_univ` in the
kernel of the boundary map (0.1), hence that realization is zero.  Regulator
multiplicativity then makes the corresponding elliptic realization of the
left side of (4.1) zero.  The right side is not zero: its coordinate normal
function has the previously verified rank-two derivative `diag(8,3)`.
Therefore (4.1) is impossible.

Equivalently, if `delta=lambda_univ-eta`, then `delta cup {t}=0` would need
to cancel the nonzero Eisenstein boundary of `eta`.  At level three there is
no parabolic class with which to change the regulator independently of the
boundary: restriction is injective on all of `H^1(Y_1(3),V)`, not merely on
the previously inspected odd divisor line.

The scope is essential:

```text
universal Gamma_1(3) cuspidal sector:       ZERO                 PROVED
universal cohomological boundary kernel:    ZERO                 PROVED
universal descended compact owner (4.1):    IMPOSSIBLE           PROVED
motivic regulator-kernel phantom:           not detected by (0.1)
                                             but cannot satisfy (4.1)
                                             after realization   PROVED
non-descended class after degree-7 basechange:                    OPEN
full K2 of the original t-surface:                                OPEN
SCHANUEL_PROVED:                                                   FALSE
```

The last two lines are not weakened by the universal calculation.  Ramified
base change can and here does create holomorphic two-forms; a future
candidate must be searched in that new sector and must provide an explicit
Gersten residue table, not just a vanishing universal boundary coefficient.

## 5. Reproducibility

Run

```text
python computations/check_t4_sixterm_level3_cuspidal_k2_correction.py
```

The checker verifies the group signature, cusp widths, genus, valence
obstruction, odd-character Eisenstein count, local-system boundary ranks,
universal Weierstrass invariants and Kodaira/Euler data.

