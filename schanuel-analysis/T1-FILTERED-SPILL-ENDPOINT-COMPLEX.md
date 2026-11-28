# T1 filtered spill: translation endpoint complex

Date: 2026-11-25

## 1. Status

This note sharpens the extension obstruction left by
`T1-GRADED-VECTOR-MODE-PADE-THEOREM.md`.  It proves two exact statements:

1. after the coherent color translation which diagonalizes the Euler
   operator, the failure of the additive raising operator to translate is a
   rank-one top-boundary term in each color;
2. at one color, any constant jet target is solved exactly by its assigned
   pair of consecutive modes with multiplier degree `floor(A/2)`.

It also records an exact counterexample to two tempting lifting arguments.
The translation does not commute with the raising operator, and the spill of
one filtered grade is not generally contained in the principal image of the
next grade.  Moreover, deleting the top-boundary term can destroy constant-
target controllability.  The global lemma is therefore a coupled
color/endpoint mapping-cone theorem, not ordinary grade-by-grade
surjectivity.  Sections 14--19 prove that theorem by Newton--Pade edge
factorization, compatible fiber-product lattices, `2`-adic contraction,
and extension-of-scalars descent.

T1 is closed here only as rational filtered surjectivity.  The enormous
one-time lattice certificate is explicitly excluded from the quantitative
T2/T3 budgets.  No Schanuel proof is claimed.

## 2. The exact translation defect

Let `R_A=Q[N]_<=A`, in the coefficient basis `1,N,...,N^A`.  Put

```text
 (Tau_a p)(N)=p(N+a),
 Lp=pi_<=A(Np),
 epsilon_A(p)=[N^A]p.                                (1)
```

Thus

```text
 (Tau_a)_(r,d)=binom(d,r)a^(d-r),
 L_(r,r-1)=1.                                        (2)
```

Define the endpoint vector

```text
 u_a(N)=N^(A+1)-(N-a)^(A+1)
       =sum_(r=0)^A (-1)^(A-r)binom(A+1,r)
          a^(A+1-r)N^r.                              (3)
```

**Theorem 1 (rank-one endpoint defect).**  For every `a in Q`,

```text
 Tau_a^(-1) L Tau_a = L-aI+u_a epsilon_A.             (4)
```

**Proof.**  If `p_A=epsilon_A(p)`, multiplication of `p(N+a)` by `N`
before truncation removes precisely `p_A N^(A+1)`.  Translating back gives

```text
 Tau_a^(-1)L Tau_a p
   =(N-a)p(N)-p_A(N-a)^(A+1).
```

The degree-`A+1` terms cancel.  Separating the truncation of `(N-a)p`
leaves

```text
 (L-aI)p+p_A(N^(A+1)-(N-a)^(A+1)),
```

which is (4).  QED.

The defect of every power is still supported by endpoint functionals.  If
`M_a=L-aI` and `E_a=u_a epsilon_A`, then

```text
 (M_a+E_a)^s-M_a^s
  =sum_(i=0)^(s-1) M_a^(s-1-i) E_a(M_a+E_a)^i.        (5)
```

This Duhamel identity is exact; it does not assert that the resulting sum is
zero or harmless.

## 3. Application to the Weyl pair

Equation (62) of `T2-LIFTED-GRAM-LEVERAGE.md` says, in color blocks,

```text
 C_(jJ)=(C_0)_(jJ) Tau_(j-J).                        (6)
```

For

```text
 mathcal T=diag(Tau_0,...,Tau_B),
 J=diag(0,...,B),
```

this is the exact similarity

```text
 C=mathcal T(C_0 tensor I)mathcal T^(-1).             (7)
```

The color diagonal `D` commutes with `mathcal T`, but `L` does not.  By
Theorem 1,

```text
 Lambda=mathcal T^(-1)L mathcal T
       =L-J+E,
 E=diag(u_j epsilon_A)_(0<=j<=B).                    (8)
```

Consequently the full transformed two-window coefficients are

```text
 bar F_s=Lambda^s(C_0 tensor I)^s/s!,
 bar G_s=D Lambda^s(C_0+cI)^sD^(-1)/s!.              (9)
```

Formula (9) is an exact normal form for the filtered problem.  It separates
three mechanisms which the associated graded merges:

```text
 L       additive-layer raising,
 -J      moving-color exponential,
 E       finite-rectangle top endpoint.              (10)
```

In particular, the proposed shortcut
`bar F=sum L^s C_0^s U^s/s!` is false.

If `E` is temporarily deleted, an eigenmode `v_m=(2^(jm))_j` of `C_0`
has, in color `j`, the bulk generating factor

```text
 2^(jm) exp(mU(N-j)).                                 (11)
```

Thus the lower filtered terms are exactly the motion
`v_m -> (2^(jm)exp(-mjU))_j`, not arbitrary noise.  The endpoint term then
closes this moving-mode system at degree `A`.

## 4. Exact local two-mode theorem

Fix one color `j`, put `x=X-j`, and assign two consecutive modes `m,m+1`.
At this color their directional generating functions are, up to nonzero
constant weights,

```text
 exp(mUx), exp((m+1)Ux).                              (12)
```

**Theorem 2 (one-color exact Pade solver).**  For every polynomial
`E(x)` of degree at most `A`, there are polynomials

```text
 P_m(U,x), P_(m+1)(U,x),
 deg_x <=A,  deg_U <=floor(A/2),                      (13)
```

such that

```text
 exp(mUx)P_m+exp((m+1)Ux)P_(m+1)
       =E(x) mod x^(A+1),                            (14)
```

as an identity in `Q[U][[x]]/(x^(A+1))`.

**Proof.**  It is enough to treat `E=x^d`.  Put `H=A-d` and
`q_d=floor(H/2)`.  The two-point confluent Hermite theorem used in the proof
of the graded vector-mode Pade theorem gives polynomials `p,q` of degree at
most `q_d` satisfying

```text
 exp(mz)p(z)+exp((m+1)z)q(z)=1 mod z^(H+1).           (15)
```

(Nonzero color weights merely rescale `p,q`.)  Substitute `z=Ux` and set

```text
 P_m=x^d p(Ux),  P_(m+1)=x^d q(Ux).                  (16)
```

Then (14) follows.  Also `deg_U<=q_d<=floor(A/2)` and
`deg_x<=d+q_d<=A`.  Summing over the monomials of `E` proves the theorem.
QED.

This theorem is stronger than a local associated-graded rank statement: it
annihilates every positive `U` coefficient at the chosen color.  The global
difficulty is that the same two modes also act at all other colors.

## 5. What the exact audits disprove

Two bounded exact audits are used only to reject stronger claims, not to
prove the remaining theorem.

First, `computations/t1_filtered_spill_inclusion.py` constructs the complete
filtered Weyl system.  Already at `(A,B,q)=(1,1,0)`, spill from grade `-1`
to grade `1` has rank one while the principal block at grade `1` has rank
zero.  Hence

```text
 spill_delta(S_gamma) subset image(principal_delta)
```

is false in general.  A grade-by-grade Neumann correction cannot work.

Second, `computations/t1_translation_endpoint_defect.py` verifies (4) and
compares (9) with the bulk model obtained by setting `E=0`.  On exact small
instances:

```text
 (A,B,q)=(3,1,1): finite rectangle solves all constant targets;
                 bulk model does not.
 (A,B,q)=(3,2,1): finite rectangle solves all constant targets;
                 bulk model does not.
 (A,B,q)=(4,1,2): finite rectangle solves all constant targets;
                 bulk model does not.                (17)
```

Thus the rank-one endpoint is not merely an obstruction to be discarded.
It supplies missing global directions and must participate in the homotopy.

## 6. The global lemma

The global statement proved in Sections 14--19 is the following.

**Coupled color-endpoint lemma.**  Pair the `2c` modes with the
`c` colors by the anti-Monge matching

```text
 j <-> {2(c-1-j),2(c-1-j)+1}.                        (18)
```

The direct sum of the local solvers in Theorem 2, coupled by the moving-mode
term `-J` and the endpoint cone `E` in (8), has zero constant-target
cokernel through multiplier horizon `q=floor(A/2)`.

The proof takes the second of these two equivalent forms:

1. an explicit homological perturbation in which the endpoint maps in (5)
   kill the homology left by the moving-mode bulk; or
2. a `Q`-adic anti-Monge initial-term certificate for the complete block-
   Toeplitz image-containment matrix, whose local initial blocks are the
   exact two-mode solvers of Theorem 2.

The second formulation is especially promising because the geometric node
factor is `Q^(jm)`.  A valid certificate must prove consistency of all
off-diagonal output rows, not just invert a chosen square minor.

## 7. Methodological role and reusable tools

The proof role of this note is to replace an unspecified filtered spill by
the explicit finite complex `(L-J)+E`.

Reusable mechanisms:

1. **Conjugate, then retain the truncation defect.**  Translation exactly
   diagonalizes the Euler blocks, but truncated multiplication acquires a
   computable rank-one endpoint.
2. **Treat boundaries as active homological maps.**  Here deleting a
   rank-one boundary destroys controllability; the boundary is part of the
   solution, not an error estimate.
3. **Solve local curved packets exactly.**  Substitution `z=U(X-j)` turns a
   filtered jet problem into ordinary two-function Hermite--Pade.
4. **Use failed inclusions diagnostically.**  The smallest exact
   counterexample rules out ordinary filtered-surjectivity and forces a
   coupled mapping cone.

Tool assets:

```text
 computations/t1_translation_endpoint_defect.py
 computations/t1_filtered_spill_inclusion.py
```

The first verifies the endpoint algebra and separates finite/bulk ranks; the
second audits proposed spill-image inclusions.  Both keep their finite
computations explicitly separate from the uniform theorems above.

## 8. Exact relative Schur formulation

The failure of bulk constant-target surjectivity in (17) means that the
ordinary Woodbury formula cannot be applied on the constant-target space.
There is nevertheless an exact relative replacement.

Let

```text
 A_0:X->O,       A=A_0+UV,
 Y_0=image(A_0), K=kernel(A_0).                       (19)
```

Choose a projection `P:O->Y_0` and a section `R:O->X` such that

```text
 A_0R=P,  R=RP.                                      (20)
```

Put `H=(I-P)O`.  Then a target `t in O` belongs to `image(A)` if and only if
there are `z in Z` and `k in K` satisfying

```text
 (I-P)Uz=(I-P)t,
 (I+VRU)z-Vk=VRt.                                    (21)
```

Indeed, if (21) holds, then

```text
 x=R(t-Uz)+k
```

satisfies `Vx=z` by the second equation and `Ax=t` by the first.  Conversely,
given `Ax=t`, take `z=Vx` and `k=x-R(t-Uz)`; the first equation says
`t-Uz in Y_0`, and then `k in K` and the second equation follow.

Equivalently, writing `K_Z=V(K)`, one only needs to solve the endpoint
system

```text
 z |-> ((I-P)Uz, [(I+VRU)z] mod K_Z)                 (22)
```

against

```text
 ((I-P)t, [VRt] mod K_Z).                            (23)
```

This is the correct relative Schur/Feshbach matrix.  The first component
kills the actual bulk cokernel; the second enforces that the chosen endpoint
data really come from one source vector.  Ordinary Schur reduction is the
special case `Y_0=O` and `V(K)=0`.

For the selector, the factorization `A-A_0=UV` is explicit.  Write

```text
 Lambda=M+E,  M=L-J,  E=U_e V_e,
 U_e:Q^c->R_A^c,  V_e:R_A^c->Q^c,                   (24)
```

where `U_e` has color columns `u_j` and `V_e` reads the top coefficient in
each color.  For every `s>=1`,

```text
 Lambda^s-M^s
 =sum_(i=0)^(s-1) M^(s-1-i)U_e V_e Lambda^i.         (25)
```

For source multiplier coefficient `a`, channel zero, and output coefficient
`a+s`, take one endpoint copy `z_(0,a,s,i) in Q^c` with

```text
 U_(0,a,s,i)z = M^(s-1-i)U_e z/s!,
 V_(0,a,s,i)x = V_e Lambda^i(C_0 tensor I)^s x_a.    (26)
```

For channel one use

```text
 U_(1,a,s,i)z = D M^(s-1-i)U_e z/s!,
 V_(1,a,s,i)x
   =V_e Lambda^i(C_0+cI)^sD^(-1)x_a.                (27)
```

Embedding (26)--(27) in output slot `a+s` and taking their direct sum gives
an exact finite factorization

```text
 A_full=A_bulk+U_endpoint V_endpoint.                (28)
```

No rank assertion is hidden in (28).  A literal endpoint space has dimension
at most

```text
 2c(q+1) sum_(s=1)^A s
   =c(q+1)A(A+1),                                    (29)
```

and can subsequently be compressed by its actual row and column ranks.
Equations (22), (26), and (27) give the precise target space and endpoint
basis needed for a valid Schur computation.  In view of (17), the cokernel
component in (22) is essential rather than optional.

## 9. Exact anti-Monge zero graph

The geometric base can be replaced temporarily by an indeterminate `Q`.
There is an explicit pair of tropical row and column potentials whose zero
graph is exactly the desired color--mode pairing.

Write the modes as `m=0,...,2c-1`.  Pair `m=2p,2p+1` with

```text
 j_p=c-1-p,       0<=p<c.                            (30)
```

Define integer doubled column potentials `U_m=2u_m` by `U_0=0` and

```text
 U_(2p+1)-U_(2p)=2j_p,
 U_(2p+2)-U_(2p+1)=2j_p-1       (p<c-1).             (31)
```

For every color put

```text
 V_j=min_m(2jm-U_m).                                 (32)
```

**Theorem 3 (two-edge zero graph).**

```text
 rho_(j,m)=2jm-U_m-V_j >=0,                          (33)
```

and equality holds exactly when

```text
 j=j_p and m in {2p,2p+1}.                           (34)
```

**Proof.**  The successive slopes `U_(m+1)-U_m` are strictly decreasing:

```text
 2(c-1),2(c-1)-1,2(c-2),2(c-2)-1,...,0.             (35)
```

For fixed `j`, the successive differences of `2jm-U_m` are therefore
strictly increasing.  At `j=j_p`, the difference between positions `2p`
and `2p+1` is zero; every earlier difference is negative and every later
difference is positive.  Hence these two positions, and only these, are the
minima.  Subtracting (32) proves (33)--(34).  QED.

Scaling rows and columns by the corresponding powers of `Q^(1/2)` therefore
makes the initial color graph the direct sum of the consecutive two-mode
blocks in Theorem 2.  Since all original exponents `jm` are integral, every
determinant ultimately has even total exponent in the half-power variable;
an initial coefficient `+/-1` would again specialize nontrivially at `Q=2`
by parity.

Theorem 3 proves the zero graph only.  It does not prove that the higher-
valuation off-diagonal blocks preserve the reachable subspaces.

## 10. Full local images are not mode-independent

At one centered color define the complete local map for a consecutive pair
`m,m+1` by

```text
 A_m:(P,Q) |-> exp(mUX)P+exp((m+1)UX)Q mod X^(A+1), (36)
```

where `deg_U P,Q<=q=floor(A/2)` and all output coefficients through degree
`A+q` are retained.  Let `I_m=image(A_m)`.

Theorem 2 says that every constant jet target belongs to every `I_m`.  The
stronger assertion

```text
 I_m=I_(m+1)                                          (37)
```

is false.  `computations/t1_local_pair_image.py` gives the exact smallest
nontrivial witness:

```text
 A=2, q=1:
 rank I_0=rank I_1=8,
 rank(I_0+I_1)=9.                                    (38)
```

Thus an off-color spill produced by one pair cannot automatically be handed
to the next local solver.  This is an exact counterexample to the naive
Q-adic lifting argument; it is not evidence against the full coupled
selector, which has additional freedom in choosing the first lift.

## 11. The exact two-color one-step condition

For colors `j,k` and assigned pairs `M_j,M_k`, let

```text
 A_(j,M): source coefficients of pair M
          -> every (U-degree, jet) output at color j. (39)
```

The one-step compatibility statement for a constant target `t` at color
`j` is

```text
 find x,y such that
 A_(j,M_j)x=t,
 A_(k,M_j)x=A_(k,M_k)y.                              (40)
```

Unlike a selected-minor check, (40) retains every output coefficient through
`U^(A+q)` at both colors.  It says that the lift at the first color can be
chosen so its entire spill lies in the next complete local image.

For the anti-Monge assignment with two colors,

```text
 color 1 <-> {0,1},       color 0 <-> {2,3},         (41)
```

`computations/t1_two_color_recursive_compatibility.py` verifies (40) over
`Q` for every constant jet target, in both directions, for `1<=A<=3` and
`q=floor(A/2)`.  This is finite exact evidence, not a uniform theorem.

## 12. Precise iterative invariance gap

Even a uniform proof of (40) for constant targets would not alone finish
T1.  After solving at color `j` and correcting its spill at color `k`, the
new source `y` creates a higher-`Q`-valuation return spill at earlier colors.
That return is generally not a constant target.

The remaining sufficient statement is therefore the following invariant-
space version.

**Coupled Q-adic invariance lemma.**  There are subspaces
`C_j` of the complete local output spaces such that:

```text
 (i)  every constant jet target at color j lies in C_j;
 (ii) A_(j,M_j) maps a chosen source subspace onto C_j;
 (iii) for k!=j, the spill of every chosen lift of C_j has, modulo
      lower-valuation colors, a representative in C_k;
 (iv) the endpoint maps E in (8) preserve the same filtered family.       (42)
```

Together with the strictly positive residual costs (33), (42) gives a
formal `Q`-adic contracting recursion.  Section 17 proves the rational
adjacent-edge part of (42).  Integral `2`-adic control remains separate:
the raw edge lattice already has a nontrivial determinantal divisor at
`A=3`, so an unqualified primitive-minor route is unavailable.

In the relative Feshbach language of Section 8, (42) is exactly the assertion
that the cokernel component `(I-P)U` and the source-compatibility component
modulo `V(K)` form one filtered triangular complex in the power--falling-
factorial endpoint basis.  Formula (4) makes its endpoint write map
triangular, but does not by itself prove invariance under the moving-mode
part `-J`.

## 13. Updated proof ledger

```text
proved: explicit anti-Monge potentials and exact two-edge zero graph;
proved: exact local two-mode solver for constant targets;
proved: exact relative endpoint/Feshbach formulation;
disproved: equality of complete local images for consecutive mode pairs;
evidence: full-tail two-color one-step compatibility for A<=3;
proved: uniform rational adjacent-edge compatibility for every Q!=0;
disproved: raw primitive edge minor in the present integer coordinates;
proved: finite denominator envelope and integral fiber-product lattices;
proved: T1 rational filtered surjectivity by Q2 convergence and descent;
warning: the envelope is supercritical and is forbidden in T2/T3.        (43)
```

The new computational assets are

```text
 computations/t1_local_pair_image.py
 computations/t1_two_color_recursive_compatibility.py
```

Their role is deliberately bounded: the first supplies a counterexample to
an overstrong claim, and the second tests the exact all-tail condition (40).

## 14. Maximal controlled invariant images

There is a sharper, intrinsic definition of the spaces requested in (42).
For two adjacent colors, let

```text
 D_j:S_j->O_j                    local assigned-pair map,
 B_(kj):S_j->O_k                 the same source observed at color k,
 I_j=image(D_j).                                      (44)
```

Starting with `V_j^0=I_j`, define synchronously

```text
 V_j^(n+1)
   =D_j {x in S_j : B_(kj)x in V_k^n}.               (45)
```

The sequence is descending and stabilizes in finitely many steps.  Its
stable value is the largest pair of output spaces for which one can choose
alternating lifts forever without leaving the receiver spaces.  This is the
standard controlled-invariant construction written here purely as a finite
kernel/image operation; no metric closure is involved.

Let `pi_k:O_k->O_k/I_k`.  The strongest possible first-step stability,

```text
 V_j^1=I_j,                                           (46)
```

has the following exact equivalent form:

```text
 pi_k B_(kj)(S_j)=pi_k B_(kj)(ker D_j).               (47)
```

Indeed, given `t=D_jx`, condition (46) asks for `z in ker D_j` such that
`B_(kj)(x+z) in I_k`, or

```text
 pi_k B_(kj)z=-pi_k B_(kj)x.
```

This can be solved for every `x` precisely when (47) holds.  Thus the
kernel syzygies of the local two-mode map must surject onto every cross-
color obstruction class.  In particular, (47) controls every element of
the complete local image, not just constant targets.

**Uniform adjacent-edge lemma.**  If color `j` is assigned modes
`m,m+1` and the adjacent color `j-1` is assigned `m+2,m+3`, then (47) holds
in both directions for all `A`, with `q=floor(A/2)` and with all output
coefficients through `U^(A+q)` retained.  This is proved over every field
of characteristic zero with `Q!=0` in Section 17.                 (48)

`computations/t1_controlled_invariant_spaces.py` constructs (45) exactly.
For `A=1,2,3`, the anti-Monge two-color system stabilizes immediately:

```text
 A=1: (dim I_1,dim I_0)=(3,3)   ->(3,3),
 A=2:                         (8,8)   ->(8,8),
 A=3:                        (12,12)  ->(12,12),      (49)
```

and both stable spaces contain all constant jet targets.  Additional exact
bounded checks of (47) for translated adjacent colors and several adjacent
mode pairs also pass for `A<=3`; they are now regression checks for (48),
not the proof.

## 15. Why the edge lemma closes the anti-Monge chain

By (48), a lift at one color creates a cross-color obstruction class.
Equation (47) allows that class to be changed arbitrarily, using a kernel
syzygy which leaves the already prescribed local output fixed, until it lies
in the next assigned local image.  The next color can therefore receive it
without reopening the completed equation at the current valuation.

The row/column potentials of Theorem 3 give every off-diagonal move strictly
positive `Q`-valuation.  Moreover, source translation between consecutive
integer colors obeys the exact group law

```text
 Tau_a Tau_b=Tau_(a+b),                              (50)
```

so a nonadjacent propagation factors through the chain of adjacent
relations.  Relations satisfying (47) have surjective projections in both
directions; their fiber-product composition again has surjective
projections.  Induction along

```text
 {0,1}<->{2,3}<->...<->{2c-2,2c-1}                  (51)
```

therefore routes every leading spill through the assigned local images.
The correction has strictly larger valuation, so repeating gives a formal
`Q`-adic solution for every constant target.

This argument uses the raw finite-rectangle maps `D_j,B_(kj)`.  Hence their
kernels and cokernels already include the rank-one endpoint anomaly (4) and
all Duhamel returns (25); no separate assertion that the endpoint term
preserves an associated-graded space is needed.  The local rational
statement needed here is supplied by the Newton--Pade factorization in
Section 17.  What remains for a genuinely `2`-adic use of this routing
argument is control of the denominators of repeated lifts.

The formal argument proves solvability over the Laurent-series extension.
Sections 18--19 put the recursion in one fixed fractional `2`-adic lattice,
specialize to `Q=2`, and descend the resulting solution to `Q`.

## 16. Integral specialization bottleneck

One possible specialization strategy had been to require, after divided-
Taylor factorial scaling, a maximal-rank edge minor whose normalized lowest
`Q`-coefficient is `+/-1`.  If such compatible normalized minors existed,
their
combination with the two-point Hermite minors of Theorem 2 would give a
global maximal minor

```text
 Q^E(+/-1+Q Z[Q]).                                   (52)
```

Its value at `Q=2` is nonzero by parity.  Consequently the generic rank
cannot drop at the geometric specialization, while all augmented minors
expressing target containment already vanish identically over `Q(Q)`.
This would prove constant-target containment at `Q=2`, including every
unselected output row.

Section 17 shows that the corresponding **raw-coordinate** premise is false
already at `A=3`: the edge determinantal divisor is `6`.  This does not
refute the normalized statement, because that `6` is a fixed confluent-
Vandermonde node factor.  It identifies exactly what a correct integral
formulation must record.  The needed replacement is one of the following
kinds:

```text
 construct a saturated power--falling-factorial lattice preserved by all
 edge lifts, or bound the Smith denominators of those lifts and prove that
 every anti-Monge valuation gain exceeds the accumulated 2-adic loss.   (53)
```

The falling-factorial evaluation diagonal supplies the known
`0!,1!,...,B!` finite factors; it must not be multiplied once per edge.
Rational surjectivity at `Q=2` is proved below, but by itself it does not
bound denominators in an infinite `2`-adic correction process.  Section 18
constructs the first alternative with an explicit conservative index, but
its final budget audit shows that this index is too large for T1.

## 17. Univariate reduction of the edge lemma

The source of the local kernels in (47) can be described uniformly.  Center
the source coordinate at its own color and grade a monomial `U^a X^k` by

```text
 delta=a-k.                                           (54)
```

The complete local map preserves `delta`.  On one grade, after removing the
fixed monomial factor, it is the univariate map

```text
 (p(z),q(z)) |-> exp(mz)(p(z)+exp(z)q(z)) mod z^(L+1),
 z=UX.                                                (55)
```

For `delta>=0`, one has

```text
 L=A,          deg p,q<=q-delta,                     (56)
```

and for `delta<0`,

```text
 L=A+delta,    deg p,q<=min(q,A+delta).              (57)
```

The two-function Hermite normality used in Theorem 2 therefore gives the
kernel dimension exactly:

```text
 max(0,2(d+1)-(L+1)),                                (58)
```

where `d` is the degree bound in (56) or (57).  Summing (58) gives

```text
 dim ker D_j=(q+1)^2.                                (59)
```

Formula (59) holds for both parities of `A`; it follows by summing the
triangular sequence of kernel dimensions on the negative grades.  Thus the
syzygy space available in (47) is explicit and is built entirely from
ordinary two-exponential Pade kernels.

There is also an explicit integral basis for every nonzero kernel in (58).
Put `K=2d-L+1` and, for `0<=h<K`, define

```text
 Z_(d,L)(x)=product_(r=d+1)^L (x-r),
 f_h(x)=Z_(d,L)(x)(x)_h.                             (60)
```

The degree of `f_h` is at most `d`.  Write its Newton expansion as

```text
 f_h(ell)=sum_(b=0)^d binom(ell,b) q_(h,b),
 q_(h,b)=Delta^b f_h(0),                              (61)
```

and set, in divided powers,

```text
 q_h(z)=sum_b q_(h,b) z^b/b!,
 p_h(z)=-sum_b f_h(b) z^b/b!.                         (62)
```

The divided coefficient of `z^ell` in `exp(z)q_h(z)` is `f_h(ell)`.
It is cancelled by `p_h` for `ell<=d` and vanishes for
`d<ell<=L`.  Hence `(p_h,q_h)` is a kernel vector.  The polynomials `f_h`
are independent and their number is (58), so they form a basis.  This is a
uniform theorem, not a computational ansatz.

The receiver quotient is equally explicit.  On a positive grade `delta`,
put `d_delta=q-delta`.  The receiver image is spanned by

```text
 z^a exp((m+2)z), z^a exp((m+3)z), 0<=a<=d_delta.    (63)
```

Let

```text
 P_delta(partial)
  =(partial-(m+2))^(d_delta+1)
   (partial-(m+3))^(d_delta+1).                       (64)
```

The first

```text
 h_delta=A+1-2(d_delta+1)                            (65)
```

jets at zero of `P_delta(partial)f` give coordinates on the quotient of
the `(A+1)`-jet space by (63).  This follows from the monic constant-
coefficient ODE (64): its kernel is exactly (63), and its remaining initial
jets are free.

After translating the Newton--Pade basis (60)--(62) by one color and
applying (64), one obtains a completely explicit edge matrix `E_A`.  It has
only `(q+1)^2` columns and
`sum_(delta=1)^q h_delta` rows; no ambient selector matrix is needed.

### Correction to the earlier `A-1` hypothesis

The cross obstruction is **not** concentrated in the top positive grade.
What held accidentally through `A=5` was only the numerical identity
`rank E_A=A-1`; the row support was already spread across several positive
grades.  Exact construction of `E_A` gives

```text
 A:          2  3  4  5  6  7  8  9
 rank E_A:   1  2  3  4  6  8 10 12.                (66)
```

Thus `A=6` is already a counterexample to the proposed `A-1` dimension.
The nonzero obstruction is distributed over `delta=1,...,q`.

The graded rank contributions are in fact exactly

```text
 A=2q:   r_delta=min(2delta-1,2(q+1-delta)),
 A=2q+1: r_delta=2 min(delta,q+1-delta).              (67)
```

Consequently

```text
 rank E_(2q)   =q(q+1)/2,
 rank E_(2q+1) =floor((q+1)^2/2).                    (68)
```

Here is a proof which also removes the specialization issue.  It is useful
to separate the edge map into two maps.  For a source kernel vector indexed
by `(d,h)`, write its two divided coefficient lists as

```text
 p_b=-f_h(b),  q_b=Delta^b f_h(0).                   (69)
```

After translating the source center from `1` to `0`, its positive grade
`delta` component is the pair of polynomials

```text
 (-1)^(d+delta) sum_(b>=delta)
   binom(d+b,b-delta) p_b w^(b-delta)/b!,

 Q^(-1)(-1)^(d+delta) sum_(b>=delta)
   binom(d+b,b-delta) q_b w^(b-delta)/b!.            (70)
```

Thus the first map lands in

```text
 H_+ = direct_sum_(delta=1)^q
       (Poly_(q-delta) exp(0w) + Poly_(q-delta) exp(w)),
 dim H_+=q(q+1).                                     (71)
```

Call the map before the invertible `Q^(-1)` scaling `S_q`.  It is onto.
There is a compact finite-difference certificate for this assertion.  The
same certificate works for both parities after replacing `d` by
`d-(A mod 2)`.  For `A=2q`, order the rows of `S_q` by
`(delta,mode,a)`, where `1<=delta<=q`, `mode=0,1`, and
`0<=a<=q-delta`.  Order the Newton--Pade columns by `(d,h)`, and retain

```text
 0<=d<=2q-1,
 0<=h<=min(d,2q-d-1).                                (72)
```

This gives a square `q(q+1)` minor.  Direct Newton elimination, using

```text
 Delta (x)_h = h (x)_(h-1),
 binom(d+b,b-delta)
  =binom(d+b-1,b-delta)+binom(d+b-1,b-delta-1),       (73)
```

reduces its determinant `s_q` to

```text
 s_1=-1,
 s_q=(-1)^q s_(q-1) / product_(k=2)^q k^k.           (74)
```

No division by a matrix entry is used in this elimination; (74) is an
identity over `Z` after the displayed divided-factorial coordinates are
cleared.  Hence

```text
 s_q=(-1)^(q(q+1)/2)
     product_(k=2)^q k^(-k(q-k+1)) != 0.             (75)
```

This proves the surjectivity in (71).  It also explains why even and odd
`A` have the same positive-spill matrix: the parity shift changes the sign
of every selected column, while `q(q+1)` is even.

The second map is block diagonal in `delta`.  Put `n=q-delta`.  Its source
block is

```text
 H_delta=Poly_n exp(0w)+Poly_n exp(w),                (76)
```

and it maps to the jet quotient by
`Poly_n exp(2w)+Poly_n exp(3w)`.  The confluent Vandermonde matrix for the
four distinct nodes `0,1,2,3` has every initial-row rank maximal.  Therefore
this block has rank

```text
 min(A+1-2(n+1),2(n+1)),                             (77)
```

which is exactly (67).  Since `S_q` is onto the direct sum (71), all these
block ranks occur simultaneously, so their sum is (68).  This proves the
uniform edge-rank lemma.  The argument is valid for every `Q!=0`, because
`Q` occurs only as the invertible scaling of the second component in (70).
Reversing the edge replaces the unit translation by `-1` and, after a
common exponential shift, replaces the four nodes by `0,1,-2,-1`; the same
finite-difference minor and confluent-Vandermonde argument apply.  A common
mode shift only multiplies by an invertible exponential.  Hence the proof
covers both directions and every adjacent pair in (48).
In particular, rational full rank at generic `Q` and full rank at `Q=2`
are now the same theorem; no specialization-by-parity argument is needed.

There is also a necessary correction concerning primitivity.  In the raw
ordinary-jet/Newton coordinates used by the computation, a primitive
maximal minor does **not** always exist.  Already at `A=3`, `Q=2`, the edge
matrix is

```text
 [ 7  6  5  0 ]
 [ 1  0 -1  0 ],                                     (78)
```

whose nonzero maximal minors are `-6,-12,-6`; their gcd is `6`.  Thus a raw
primitive-minor claim is false, but this example does not refute
primitivity after removal of fixed geometric-node factors.

The normalization suggested by the proof is explicit.  Multiplying the
row `(delta,mode,a)` of the spill minor by `(a+delta)!` changes (75) into

```text
 +/- product_(k=2)^q (k!)^q.                         (78a)
```

Thus the fixed spill factor to remove is
`F_q=product_(k=2)^q(k!)^q`.  Each quotient block then has the usual
confluent-Vandermonde determinantal factor for the four nodes `0,1,2,3`
with the multiplicities selected in (77).  After saturating by `F_q` and
these node-difference factors, the displayed minors become units.  This is
the correct candidate normalized-primitivity statement.  What is not yet
proved is that these saturated lattices can be chosen compatibly for every
edge and endpoint return in the global chain.  The rational `Q=2` edge rank
itself follows directly from (70)--(77).

The exact controlled-invariant regression tool is

```text
 computations/t1_controlled_invariant_spaces.py,
 computations/t1_explicit_edge_matrix.py,
 computations/t1_spill_rank_certificate.py.          (79)
```

The first performs bounded kernel/image operations and reports immediate
stability for `A<=3`.  The second constructs (60)--(65) directly and
checks (66).  The third checks the small exact recurrence certificate
(74)--(75) through `q=4` without constructing the ambient selector.  The
proof of the uniform rank statement is (69)--(77), not the bounded
computations; the scripts make no raw Smith-primitivity claim.

## 18. A fixed denominator envelope

Raw primitivity is stronger than is needed for the filtered lifting
argument.  The factorization above gives a single denominator which can be
paid once for the whole adjacent-edge system.

Use divided `U` coefficients and the falling-factorial basis in the jet
variable.  Integer translations are unimodular in this basis, by

```text
 (X+a)_k=sum_(r=0)^k binom(k,r)(a)_(k-r)(X)_r.       (80)
```

After multiplying the spill row `(delta,mode,a)` by `(a+delta)!`, the
minor (72) is an integer matrix of determinant

```text
 F_q=product_(k=2)^q (k!)^q.                         (81)
```

The adjugate identity therefore gives, for the standard positive-spill
lattice `L_H`,

```text
 F_q L_H subset S_q(L_K).                            (82)
```

This containment is the point: it does not require the image lattice to be
saturated or the determinant to be a unit.

For the grade-`delta` quotient block, choose the full-rank confluent-
Vandermonde minor used in (77), in divided derivative coordinates, and let
`g_delta` be its nonzero integer determinant.  It can be chosen in the
standard form

```text
 |g_delta|=product_(i<j)|lambda_j-lambda_i|^(mu_i mu_j),
 lambda=(0,1,2,3),                                   (83)
```

where the multiplicities `mu_i` are those of the selected columns; when
the cross block is injective all four are `n+1`, and in the surjective case
the two receiver multiplicities are `n+1` while the two cross
multiplicities sum to `h_delta`.  Put

```text
 G_A=product_(delta=1)^q |g_delta|,
 D_A=F_q G_A.                                        (84)
```

Applying the adjugate identity first to the quotient blocks and then to
the spill minor proves the uniform integral containment

```text
 D_A L_C subset E_A(L_K),                            (85)
```

where `L_C` is the direct sum of the standard obstruction lattices.  Thus
every obstruction divisible by the single fixed number `D_A` has a kernel
lift whose entire positive spill is again expressed in the same fixed
divided/falling-factorial lattices.

Reversing an edge, shifting both modes, or translating the color conjugates
(82)--(85) by integer Pascal/falling-factorial matrices with determinant
`+/-1`.  The rank-one endpoint vector (4) also has integer binomial
coefficients in this basis.  Nevertheless, (85) alone does **not** imply
that the same scalar sublattice has surjective projections on both sides of
every edge.  The fiber-product lattice has to be chosen compatibly.

Here is the required compatibility construction.  Let
`R_e subset C_u direct_sum C_v` be the rational adjacent-edge relation.
By (48), both projections are onto.  Put

```text
 K_(e,u)={x:(x,0) in R_e},
 K_(e,v)={y:(0,y) in R_e}.                           (86)
```

Then `R_e` induces an isomorphism

```text
 phi_e:C_u/K_(e,u) -> C_v/K_(e,v).                  (87)
```

Choose a full lattice at one end of the color chain.  Transport its
quotient lattice by `phi_e`, choose arbitrary full lattices in the kernel
spaces (86), and take their inverse images in `C_v`.  Because the color
graph (51) is a chain, this recursively defines full lattices `Lambda_j`
with no cycle-consistency condition.  Define

```text
 Gamma_e=R_e intersect (Lambda_u direct_sum Lambda_v). (88)
```

By construction,

```text
 pr_u Gamma_e=Lambda_u,
 pr_v Gamma_e=Lambda_v.                              (89)
```

Thus both projections are integrally onto, not merely rationally onto.
All the lattices are commensurable with the standard power--falling-
factorial lattices.  The adjugate bounds (82)--(85) give a conservative
explicit common clearing factor for a chain of `c` colors:

```text
 D_(A,c)=D_A^c.                                      (90)
```

More sharply, one may replace each factor `D_A` by the exponent of the
finite cokernel of the corresponding integral matrix for `phi_e` and its
inverse.  Formula (90) is sufficient and makes the additional spatial
index explicit: it is paid once along the finite chain, not once per
filtered correction step.

Finally, fiber products introduce no further index.  If
`Gamma_(01)` and `Gamma_(12)` satisfy (89), then for any
`x in Lambda_0` choose `(x,y) in Gamma_(01)` and then
`(y,z) in Gamma_(12)`.  This proves surjectivity of the first projection of

```text
 Gamma_(01) fiber_product_(Lambda_1) Gamma_(12),     (91)
```

and the reverse choice proves surjectivity of the last projection.
Induction proves the same statement for the whole chain.  Because (71) is
a direct-sum surjection, the element used in (88) is one simultaneous
kernel lift for all grades; no independent grade choices are being glued.

For an arbitrary integral target `t`, run the filtered correction for
`D_(A,c)t` in the adapted lattices and divide the final source once by
`D_(A,c)`.  Every off-zero anti-Monge move still contributes a strictly
positive power of the half-power uniformizer, while the fixed denominator
is never charged again during the iteration.  The `A=3` divisor `6` in
(78) is therefore a one-time lattice index (with the conservative spatial
power exposed in (90)), not a repeated loss of `v_2(6)` at every correction
round.

The size of this certificate is supercritical if it is treated as a height
bound.  Indeed,

```text
 log F_q
  =q sum_(k=2)^q log(k!)
  =q sum_(r=2)^q (q-r+1)log r
  =(1/2)q^3 log q-(3/4)q^3+O(q^2 log q).             (92)
```

With `q=floor(A/2)`, its leading term is
`(A^3/16)log A`; the four-node factor `G_A` adds `Theta(A^3)`.  The
conservative chain factor (90), with `c=B+1`, therefore has

```text
 log D_(A,c)=Theta(B A^3 log A),                     (93)
```

far above the Roy parameter budget.  It must therefore not be imported
into T2 or T3.  This does not obstruct the qualitative T1 statement,
because `D_(A,c)` is only an existence certificate.

## 19. T1 descent and separation from T2/T3

Let `K=Q_2(pi)` with `pi^2=2`, and let `O_K` be its valuation ring.  The
doubled potentials (31)--(33) are integral powers of `pi`.  After the
one-time scaling (90), the adapted lattices of (89) are fixed fractional
`O_K`-lattices.  If the current error lies in `pi^n Lambda`, the simultaneous
lift furnished by (71), (89), and (91) kills its initial term, while every
off-zero edge has positive residual cost.  Hence the new error lies in

```text
 pi^(n+1) Lambda.                                    (94)
```

The corrections form a Cauchy sequence in a finite-dimensional complete
`K`-space.  Its limit `x_K` satisfies the specialized finite selector
equation

```text
 M(2)x_K=D_(A,c)t.                                   (95)
```

Dividing once by the nonzero integer `D_(A,c)` gives a `K`-solution for
`t`.  Now `M(2)` and `t` have rational entries.  Solvability over the field
extension `K/Q` says

```text
 rank_K M(2)=rank_K [M(2)|t].                        (96)
```

Matrix rank is unchanged by field extension: the relevant minors are
rational, and a rational minor vanishes in `K` exactly when it vanishes in
`Q`.  Therefore (96) holds over `Q`, and the same equation has a rational
solution.  This closes T1 precisely as **rational filtered
surjectivity**.

No coefficient of that rational solution, and no value of `D_(A,c)`, is
used as an auxiliary-polynomial height estimate.  T2 must choose and bound
a solution independently by its real/Euclidean minimum-norm geometry; T3
must control integral content independently through its Smith/homotopy
argument.  Importing (90), (92), or (93) into either budget is forbidden.
The only role of `D_(A,c)` is to place the `2`-adic existence proof in one
fixed complete lattice before the extension-of-scalars descent.
