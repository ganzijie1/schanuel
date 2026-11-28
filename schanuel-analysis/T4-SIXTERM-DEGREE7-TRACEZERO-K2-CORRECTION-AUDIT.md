# T4 six-term: degree-seven trace-zero K2 correction audit

## 0. Verdict

Let

```text
f:P1_t -> P1_z,       z=f(t)=t^7/c(t)^3,
c(t)=1-8t-3t^2,
V=R^1 pi_* Q(2)
```

and pull the universal `Gamma_1(3)` elliptic family back by `f`.  The
degree-seven map is **not** a cyclic cover.  It has trivial deck group and
geometric monodromy `S_7`.  Thus the local `mu_7` characters at `t=0` do not
define global character summands.  The correct global splitting over `Q` is
the transfer splitting

```text
H^1(U_t,f^*V) = f^*H^1(U_z,V) + ker(Tr_f).             (0.1)
```

The exact dimensions and boundary pieces are

```text
dim H^1(U_t,f^*V)                    = 14,
dim H^1_par(P1_t,j_*f^*V)           =  6,
dim boundary                         =  8,
dim universal-descended H^1          =  2,
dim trace-zero H^1                   = 12,
dim trace-zero boundary              =  6.
```

More precisely, the six trace-zero boundary directions are the differences
among the seven `I_1` fibers.  There is only one point over the universal
`I_3` cusp, with ramification index seven, so its pullback is the `I_21`
fiber and its one-dimensional boundary line is entirely descended.  Hence

```text
pure non-descended/trace-zero class
    => zero I21 boundary coefficient.                 (0.2)
```

It follows rigorously that no class lying purely in the new degree-seven
sector can have boundary `-partial_I21(eta)`.  Every possible correction
with full boundary `-partial(eta)` must instead have the form

```text
delta = -eta + beta,       beta in H^1_par,            (0.3)
```

at the elliptic Leray realization.  The remaining cup equation is therefore

```text
beta cup {t} = eta cup {t}.                            (0.4)
```

The six-dimensional parabolic space proves that (0.3) has cohomological
room; by itself it does **not** prove a motivic `K2` lift or the surjectivity
in (0.4).
Indeed ordinary cohomology on the open base has `H^2(U_t,f^*V)=0`, so the
ordinary Betti cup map cannot see the known higher/motivic class
`eta cup {t}`.  A solution of (0.4) needs an explicit motivic parabolic class
and a regulator/Gersten computation in the two coefficient directions.

The pure-new no-go is not merely a regulator statement.  Quillen/Milnor
transfer commutes with localization.  Hence for a motivic trace-zero class
`gamma`,

```text
partial Tr_f(gamma)=Tr_f partial(gamma)=0.             (0.5)
```

The `I_21` boundary of `eta` is the ramified pullback of the nonzero
universal `I_3` Eisenstein boundary, and its transfer is nonzero rationally.
Therefore even a regulator-kernel phantom in `ker Tr_f` cannot have exact
Gersten boundary `-partial_I21(eta)`.

Thus the degree-seven calculation closes the pure trace-zero boundary
escape and isolates one sharply specified mixed candidate.  The subsequent
audit `T4-SIXTERM-PARABOLIC-K2-MIXED-CORRECTION-NOGO.md` closes that
candidate: full Gersten-zero `beta` extends to the compact surface, whose
rational `H_D^2(-,Q(2))` is zero.

```text
PURE_NEW_SECTOR_I21_CORRECTION:          IMPOSSIBLE
MIXED_CORRECTION_SHAPE:                  -eta + beta_par
PARABOLIC_REALIZATION_DIMENSION:         6
TOPOLOGY_ALONE_DECIDES_REQUIRED_CUP:       NO
MOTIVIC_PARABOLIC_LIFT_WITH_REQUIRED_CUP: IMPOSSIBLE (follow-up audit)
SCHANUEL_PROVED:                          FALSE
```

## 1. Ramification and the absence of deck characters

Logarithmic differentiation gives

```text
f'(t)/f(t) = (7c(t)-3t c'(t))/(t c(t))
            = (7-32t-3t^2)/(t c(t)).                  (1.1)
```

The complete ramification table is

```text
t=0:                    e=7, contribution 6;
the two roots of c:     e=3, contribution 2+2;
the two roots of
  7-32t-3t^2:           e=2, contribution 1+1.
```

The total is `12=2*7-2`, so Riemann--Hurwitz leaves no hidden
ramification.  The two simple critical points have distinct critical
values: eliminating `t` gives the squarefree branch polynomial

```text
25921093824 z^2-24552770112 z-823543.                  (1.2)
```

The local monodromy at zero is a 7-cycle and either simple branch value
gives a transposition.  A transitive subgroup of `S_7` containing a
7-cycle and a transposition is `S_7`: conjugating the transposition by the
cycle gives the edge transpositions of a connected graph on seven letters.

There is also a direct deck-group proof.  A deck transformation must fix the
unique point over `z=0`, namely `t=0`, and the unique unramified point over
`z=infinity`, namely `t=infinity`.  It is therefore `t |-> a t`.  The
identity `f(at)=f(t)` forces

```text
a^7=1,       c(at)^3=c(t)^3.
```

The quotient `c(at)/c(t)` is a constant cube root of unity; comparison of
constant terms makes it one, and comparison of the nonzero linear
coefficient gives `a=1`.  Hence the deck group is trivial.

Locally the seven branches at the totally ramified cusp may be diagonalized
over `Q(zeta_7)`, but the transpositions in the global `S_7` monodromy mix
those eigenspaces.  Calling them global deck-character sectors would be an
incorrect decomposition.

## 2. Fibers, topology and parabolic cohomology

The three special loci of the universal Tate normal form pull back as

```text
I_3 at z=0       -> one I_21 at t=0;
I_1 at z=1/27    -> seven I_1 fibers;
IV* orbifold point at z=infinity
                    -> good fibers at the two e=3 points c=0
                       and one IV* fiber at t=infinity.
```

The degree-seven polynomial `c(t)^3-27t^7` is squarefree.  The fiber Euler
sum is therefore

```text
e(S)=21+7+8=36.
```

For this non-isotrivial elliptic surface over `P1`, `q=0`,
`chi(O_S)=e/12=3`, and hence

```text
p_g=2, b_2=e-2=34, h^(1,1)=30.                        (2.1)
```

The trivial elliptic lattice has rank

```text
2 + rank(A_20) + rank(E_6) = 2+20+6=28.               (2.2)
```

The orthogonal elliptic Leray/parabolic piece consequently has dimension
`34-28=6`, with Hodge numbers

```text
(h^(2,0),h^(1,1)_new,h^(0,2))=(2,2,2).                (2.3)
```

This can be checked without using the surface decomposition.  On the
maximal smooth base

```text
U_t=P1 minus {t=0, seven I1 points, t=infinity}
```

there are nine punctures.  The rank-two local system has no global
invariants, so

```text
chi(U_t,f^*V)=2(2-9)=-14,
dim H^1(U_t,f^*V)=14.                                  (2.4)
```

Each multiplicative fiber contributes one inertia coinvariant and `IV*`
contributes none because its order-three monodromy has no eigenvalue one.
Thus the boundary dimension is `1+7=8`.  Compact-support duality makes the
restriction map onto this boundary space surjective, and its kernel has
dimension `14-8=6`, agreeing with (2.2).

The identification of this kernel with the orthogonal elliptic Leray piece
is the standard parabolic-cohomology description of an elliptic surface.
For the trivial lattice and its orthogonal complement, see Shioda,
*Mordell--Weil lattices and sphere packings*, Section 1:
<https://smf.emath.fr/sites/default/files/2023-08/AST_1992__209__99_0__sample.pdf>.

## 3. Transfer splitting and the exact boundary location

Over `Q`, pullback is split injective because

```text
Tr_f o f^* = 7.                                       (3.1)
```

The universal level-three calculation gives

```text
dim H^1(U_z,V)=2,       H^1_par(U_z,V)=0,
dim boundary_z=2.                                      (3.2)
```

Combining (2.4), (3.1), and (3.2) gives

```text
dim ker(Tr_f on H^1)=14-2=12.
```

On the boundary, the universal `I_1` line pulls back diagonally to the seven
`I_1` lines.  Its trace-zero complement has dimension six.  The universal
`I_3` line pulls back to the single `I_21` line; pullback followed by trace
is multiplication by seven, so there is no trace-zero complement there.
The finite-monodromy `IV*` point contributes no boundary line.  Therefore

```text
0 -> H^1_par (dimension 6)
  -> ker Tr_f (dimension 12)
  -> {seven-I1 differences} (dimension 6) -> 0.        (3.3)
```

The winding `+/-7` of `eta` at `I_21` is the ramified pullback of the
nonzero universal Eisenstein boundary.  It belongs to the descended line,
not to (3.3).  This proves (0.2).

The same conclusion holds before realization.  Transfer is a morphism of
the localization sequences for the finite field extension
`Q(t)/Q(z)`.  If a motivic class in `ker Tr_f` had boundary
`-partial(eta)`, applying transfer would give zero on the left and the
nonzero multiple of the universal Eisenstein boundary on the right.  Thus
the only residual motivic possibility is also mixed: `-eta` plus a class
with zero vertical Gersten boundary.

## 4. What the cup condition still requires

Let `delta` have precisely boundary `-partial(eta)`.  Then
`beta=delta+eta` has zero boundary, so its elliptic Leray realization lies
in `H^1_par`; this is (0.3).  Conversely, every parabolic realization can be
added without changing the boundary.  Thus the boundary problem and the
cup problem are cleanly separated.

No dimension count proves (0.4).  There are three distinct missing arrows:

1. A rational parabolic cohomology class need not be the regulator of a
   class in the required motivic `K2` group.
2. Even a motivic lift must be given over the moving `(A,b)` family, not
   only on the fiber `(A,b)=(8,3)`, to compare with the certified rank-two
   derivative of `eta cup {t}`.
3. Its Gersten residues must vanish at `I_21`, all seven `I_1` fibers and
   `IV*`, while its higher cup regulator must equal that of `eta`.

Ordinary Betti cohomology cannot settle the last condition.  Since `U_t` is
an affine curve and the local system has no invariants,

```text
H^2(U_t,f^*V)=0.                                      (4.1)
```

Thus ordinary cup with the base class `dlog(t)` lands in zero.  The
nonvanishing already detected for `eta cup {t}` is a higher motivic/normal-
function phenomenon in the coefficient family.  Using (4.1) to claim either
existence or nonexistence would erase precisely the invariant that must be
matched.

The next decisive computation was therefore not another modular-form
dimension but the motivic image of the six-dimensional parabolic
realization.  The follow-up audit computes its explicit `F^2` basis and
proves that the compact rational `K2` Deligne-regulator image is zero.  Thus
the mixed candidate isolated here is now impossible.

## 5. Reproducibility

Run

```text
python computations/check_t4_sixterm_degree7_tracezero_k2_correction.py
```

The checker verifies the ramification divisor and branch polynomial,
trivial deck group coefficient equations, `S_7` monodromy criterion,
fiber/Hodge/trivial-lattice data, conductor dimensions, and the descended
versus trace-zero boundary ledger.
