# A=3 endpoint compatibility: raw modes, falling bands, and the six-boundary minor

Date: 2026-11-25

## 1. Result status

This note gives an exact raw-mode formula for the `A=3,q=1` bulk and finite
endpoint columns, and isolates a concrete square minor whose nonvanishing
would prove endpoint compatibility for every `B`.  Section 11 records the
subsequent exact metric theorem for the falling coefficient blocks.

The raw formula and the translated-geometric block estimates are theorems.
The rank pattern, the proposed confluent-Ferrers minor, and the descent of
those blocks through the endpoint quotient are verified on bounded
exact/modular grids but are not yet uniform theorems.  No inverse-norm
estimate for the full endpoint minor is claimed before that descent.

## 2. Exact raw-mode formula

Let `c=B+1`, let `L` be truncated multiplication by `t` on
`Q[t]_(<=3)`, and let `Tau_j p(t)=p(t+j)`.  After changing the color
coordinates back to spectral modes, the two windows together have modes

```text
 0<=m<=2B+1.                                           (1)
```

The first window gives `0<=m<=B`; the second gives `B+1<=m<=2B+1`.
For a source multiplier `U^a`, `a=0,1`, and jet polynomial `t^h`, the
coefficient in output color `j` and `U`-degree `k=a+s` is, in the moving
bulk,

```text
 2^(jm) m^s/s! (L-jI)^s t^h,                          (2)
```

and in the finite rectangle it is

```text
 2^(jm) m^s/s! Tau_j^(-1)L^s Tau_j t^h.               (3)
```

**Proof.**  In the first window the color Euler operator has eigenvector
`(2^(jm))_j` with eigenvalue `m`.  In the second window the diagonal twist
shifts the mode by `c`, giving the second interval in (1).  Conjugating by
`mathcal T=diag(Tau_j)` sends the finite raising operator to
`Tau_j^(-1)L Tau_j`, while deleting its endpoint anomaly leaves `L-jI`.
Taking the `s`-th divided coefficient gives (2)--(3).  QED.

Therefore every endpoint-difference column is explicitly

```text
 2^(jm) m^s/s!
 [Tau_j^(-1)L^sTau_j-(L-jI)^s]t^h.                    (4)
```

For `m=0`, (4) vanishes: the `s=0` difference is zero and every `s>0`
contains `m^s`.

## 3. The corrected compatibility profile

Let `M` be the bulk convolution matrix, `F` the finite one, and `E=F-M`.
For any left-kernel matrix `W` of `M`, quotient ranks can be computed without
choosing `W`:

```text
 rank(WE)=rank([M,F])-rank(M),                         (5)
 rank(WT)=rank([M,T])-rank(M).                         (6)
```

Exact calculations for `B<=3` and modular calculations modulo `1000003`
for `B<=12` give

```text
 rank(WE)=4B-2,          B>=2,
 rank(WT)=4B-3,          B>=2,                         (7)
 WT subset im(WE).
```

The exceptional value is `rank(WE)=3` at `B=1`.  These statements are
bounded evidence, not a characteristic-zero proof for arbitrary `B`.

The earlier values `3,6,10` at `B=1,2,3` accidentally agree with triangular
numbers.  Formula `binom(B+2,2)` is false as a general conjecture: the four
top-input-jet channels already span `im(WE)`, giving the linear upper bound
`4(B+1)`.

## 4. Explicit falling-band candidate basis

There are four top-jet channels, indexed by window `w=0,1` and multiplier
degree `a=0,1`.  Replace the color values in each channel by the
falling-factorial columns

```text
 (j)_d,       0<=d<=B.                                (8)
```

On every checked grid `2<=B<=12`, the following `4B-2` columns are
independent modulo `im M` and span `im(WE)`:

```text
 first window:   d=1,...,B-1, for a=0,1;
 second window:  d=0,...,B-1, for a=0,1.              (9)
```

The six omitted columns are

```text
 first-window d=0 for a=0,1;
 degree d=B in all four channels.                     (10)
```

For each fixed multiplier `a`, the first- and second-window pieces in (9)
have quotient ranks `B-1` and `B`, and their images meet trivially.  The two
multiplier layers also meet trivially, giving

```text
 (B-1)+B+(B-1)+B=4B-2.                               (11)
```

This is precisely the two-step endpoint organization used in T3: a flat
band and a curved/translation band, repeated over two multiplier layers.
The power-to-falling change is Stirling triangular; evaluation of (8) at
consecutive colors is the matrix `E_B` with Smith exponent `B!`.  Thus the
candidate basis aligns the archimedean T2 compatibility problem with the
integral T3 endpoint basis rather than introducing a separate complex.

Again, (9)--(11) are presently verified identities of ranks on a bounded
grid, not a uniform proof.

## 5. A fixed codimension-six square minor

Append the columns (9) to the bulk matrix.  It has `20(B+1)` output rows and
`20(B+1)-6` columns.  On every checked grid, deleting exactly the following
six output coordinates makes a nonsingular square matrix:

```text
 color j=0,
 (U-degree, t-degree)=
 (2,0), (3,0), (3,1), (4,0), (4,1), (4,2).            (12)
```

These are the positive-diagonal Ferrers boundary `k-r>=2` at the initial
color.  The same six rows are selected for every `B`; hence (12), unlike an
arbitrary maximal minor, is a viable target for induction or an anti-Monge
initial-term proof.

In raw mode coordinates there is an equivalent description.  Mode `m=0`
gives two zero endpoint columns.  Among the remaining `2B+1` modes, removing
both multiplier columns at any two modes leaves `4B-2` endpoint columns that
span the compatibility image on the checked grid.  This was exhaustively
verified for `B<=5`.  It is the matroid pattern expected from a confluent
moment curve.

## 6. Exact remaining determinant theorem

Substituting (2)--(4) into the minor of Section 5 expresses every entry as

```text
 2^(jm) times a polynomial in j and m of bounded local degree.           (13)
```

The missing uniform statement is:

**Confluent-Ferrers endpoint determinant conjecture.**  For every `B>=2`,
the square matrix formed from all bulk columns, the endpoint columns (9),
and all output rows except (12) has nonzero determinant.

Proving this conjecture proves compatibility surjectivity, (7), and the
falling-band decomposition (11) over `Q`.  The most promising proof is to
order the mixed jets by `k-r` and the modes by `m`, then apply the same
anti-Monge initial-term method as the graded Pade theorem.  Formula (13)
reduces each matched local block to a bounded confluent exponential block;
the six deleted rows make the two Ferrers diagrams complementary.

There is a relevant classical tool, but it does not apply automatically.
The kernel `exp(xy)` is extended totally positive, including confluent
derivative minors; see J. Burbea, *Total positivity and reproducing
kernels*, Pacific J. Math. 55 (1974), Theorem 10
([primary source](https://msp.org/pjm/1974/55-2/pjm-v55-n2-p04-p.pdf)).
To use that theorem here one must first construct explicit row and column
triangular transformations taking the mixed `(U,t)` Ferrers matrix in
(13) to a standard confluent derivative minor with consecutive derivative
orders.  The local dimensions `20 x 8/10` and the six missing rows show why
this identification is plausible, but it has not been proved.  Quoting
extended total positivity before producing those transformations would be
a gap.

No proof is obtained merely from the modular scans.  In particular, the
stable pivot pattern is evidence for the determinant theorem, not a
substitute for it.

### Q-adic initial matrix: progress and a failed shortcut

Treat the geometric base as a variable `Q`.  In the raw-mode basis every
nonzero entry of the fixed minor is a single monomial

```text
 c_(row,column) Q^(j m),                              (14)
```

with `j` the output color and `m` the input mode.  Hence the lowest
`Q`-exponent is an integer transportation problem.  Hungarian dual
potentials expose the tight-edge coefficient matrix whose determinant is
the coefficient of that lowest power.

`computations/t2_a3_antimonge_initial.py` performs this calculation without
forming a large integer determinant.  Modulo `1000003`, for `2<=B<=12`,
the tight coefficient matrix has full rank.  The observed minimum exponents
are

```text
89, 255, 555, 1031, 1721, 2667, 3907, 5483,
7433, 9799, 12619.                                    (15)
```

This is evidence that the initial coefficient does not cancel.  It is not a
uniform proof.

The same audit **disproves the simple unique-matching shortcut**.  The tight
matching is highly nonunique, and its bipartite tight-edge graph is one
connected component for every checked `B`.  For example, at `B=2` the
`54 x 54` initial matrix has 382 tight edges; at `B=12` the `254 x 254`
matrix has 2898.  Thus the initial coefficient does not factor into
independent bounded local determinants under the raw transport ordering.

The corrected algebraic target is consequently:

```text
prove that the global tight Ferrers initial matrix is nonsingular.       (16)
```

Two viable proof routes remain.  One is an explicit filtration-preserving
row/column transformation from (16) to an allowed confluent minor of the
extended-totally-positive kernel `exp(xy)`.  The other is a flag-Schur or
nonintersecting-path expansion showing that the connected initial
determinant is a positive specialization of a single flag shape.  Neither
transformation/identification has yet been constructed, so total positivity
or Schur positivity cannot yet be invoked as the proof.

`T2-A3-MIXED-DERIVATIVE-NORMAL-FORM.md` now gives an exact entrywise normal
form.  Each local monomial `m^s j^e` is unit-triangularly expressible through
normalized mixed derivatives of `exp((log Q)jm)`, and the
endpoint defect is an explicitly tabulated outer boundary layer of the same
derivative flag.  A global row-column factorization of this pairwise
conversion is not yet proved, so it is not yet a determinant-preserving
matrix equivalence.  The note also
pinpoints why scalar extended total positivity still does not finish the
argument: both derivative orders depend on row and column indices.  An
anchored-antiderivative lift converts these differences to nonnegative sums
of two-dimensional row and column multiindices, reducing the open step to a
multivariate flag-Schur/LGV positivity statement with the six-row Ferrers
boundary.

The subsequent Riordan-Mobius audit sharpens this point.  On the ambient
jet lattice the derivative conversion does admit a row-lowering/column-
raising factorization.  After restriction to multiplier degrees `a=0,1`,
its only commutator is the explicit strictly lower-triangular term (4j) in
`T2-A3-MIXED-DERIVATIVE-NORMAL-FORM.md`; the apparent `k<0` boundary cancels.
This commutator is not the finite-translation endpoint defect: it is
supported on `a=1,r>=h`, whereas the endpoint layer contains `h=3,r<h`.
Thus an LGV proof must represent both fixed local boundary operators rather
than identifying them.

There is also a sharp obstruction to an unsigned joint LGV model.  After
the natural endpoint sign normalization, no row/column ordering of the
fixed `3x4` endpoint coefficient table is totally nonnegative.  A smallest
negative minor is `-2`.  Reversing the shift order exposes a strictly TP
`3x3` core of determinant one, and the remaining column has core
coordinates `(20,-10,4)`.  Consequently the minimal joint model needs one
signed boundary state.  This is a fixed local cost, but its global
cancellation still has to be controlled; ordinary positive-path
noncancellation is unavailable.

## 7. Metric consequence and remaining risk

Once the determinant theorem is proved, its elimination must be performed
in the balanced metric.  Two coordinate costs must be kept separate:

1. individual endpoint arrows cost only `O(A+log(B+1))` by the finite-jet
   translation lemma;
2. blindly inverting the full falling evaluation matrix can cost much more
   and would not prove `O(A log A+A log B)`.

Thus the desired norm bound requires a bidiagonal/Neville or Popov
factorization of the minor in Section 5, not a determinant/cofactor bound.
The geometric factors `2^(jm)` suggest that barycentric telescoping can
charge the spectral conditioning once, but this has not yet been proved for
the endpoint inverse.

`computations/t2_a3_feshbach_modular_scan.py` verifies (5)--(7), top-jet
generation, and target compatibility through a configurable bounded grid.
The exact small-grid quotient construction remains in
`computations/t2_endpoint_feshbach_profile.py`.

## 8. Joint signed-state and balanced-inverse interface

The local audits now determine the form of any viable global path model.
After diagonal signs, the spectral kernel and the two divided-power bulk
channels are positive.  Two distinct negative boundary mechanisms remain:

```text
 R-channel:  the a=1 Riordan commutator (4j),
 E-channel:  the endpoint transition -10 in (8c).    (17)
```

Both have a fixed number of local state types, but each is repeated over
`O(B)` modes.  Therefore the joint correction has rank `O(B)`, not fixed
rank.  A statement that treats (17) as a scalar or bounded-rank Woodbury
update would be false.

A useful target factorization is

```text
 M_B = N_B + U_B J_B V_B^T,                          (18)
```

where `N_B` is the unsigned TP/flag core, `U_B,V_B` are the two boundary
incidence maps, and

```text
 J_B = diag(-I_(R), -10 I_(E)).                      (19)
```

Positive local weights from (4j) and `(20,4)` from (8c) are absorbed into
`U_B,V_B`.  The block sizes in (19) are linear in `B`.  Constructing (18)
coherently with the fixed six-row deletion is still open; the negative
local endpoint minor proves that `J_B` cannot simply be omitted.

Once (18) is available, the correct inverse interface is the boundary Schur
matrix

```text
 S_B = J_B^(-1) + V_B^T N_B^(-1) U_B,               (20)
```

and the signed Woodbury identity

```text
 M_B^(-1) = N_B^(-1)
   -N_B^(-1)U_B S_B^(-1)V_B^T N_B^(-1).             (21)
```

For the balanced T2 estimate it is enough to prove, in the balanced source
and target metrics,

```text
 log ||N_B^(-1)|| = O(log(B+1)),
 log ||U_B||+log ||V_B|| = O(log(B+1)),
 log ||S_B^(-1)|| = O(log(B+1)).                     (22)
```

The fixed matrices `H_0`, `H_0^(-1)` and the constants in (19) contribute
only `O(1)`: explicitly

```text
 H_0^(-1) = [10 -6  3
             -4  3 -2
              1 -1  1].                             (23)
```

The first estimate in (22) is the Neville part: it should follow from
bidiagonal factorizations of the exponential and divided-power positive
core, with balanced diagonal scalings telescoping across modes.  The third
is the Popov part.  Because the two boundary mechanisms in (17) are local
and ordered by mode, `S_B` should be sought as a banded or fixed-
displacement-rank matrix and reduced by fraction-free Popov elimination.
No such bandedness theorem has yet been proved.  Determinant nonvanishing
alone would not imply the last bound in (22).

Thus the next exact algebraic target is narrower than the original full
minor: construct (18) and prove that its boundary transfer matrix (20) has
a uniform banded/Popov description.  This simultaneously addresses global
noncancellation and the norm estimate without a cofactor bound.

## 9. Concrete Schur scan and failure of simple structured inverses

A concrete reference core can be defined without an abstract positive
completion.  In the signed endpoint coordinates of (8b), replace the last
column by

```text
 H_ref[:,3] = 4 H_0[:,2] = (12,32,24)^T.             (24)
```

The actual-minus-reference column is

```text
 H[:,3]-H_ref[:,3] = H_0 (20,-10,0)^T.               (25)
```

Thus every endpoint mode contributes two explicit boundary inputs.  In
natural `s=1,2,3` order their profiles are

```text
 u_0=(1,2,1),       u_1=(4,7,3),
 actual-reference = 20u_0-10u_1.                    (26)
```

Let `N_B` be the fixed six-row minor with (24) in place of every actual
endpoint column.  Equations (25)--(26) define `U_B,J_B,V_B` exactly, with
`J_B=diag(20I,-10I)` and `V_B` selecting the endpoint columns.  This is one
fully specified instance of (18), not just a conditional decomposition.

`computations/t2_boundary_schur_scan.py` solves `N_B X=U_B` directly over a
finite field; it never forms a symbolic dense inverse.  The following
patterns hold for every `2<=B<=12` modulo `1000003`:

```text
 rank N_B                         = 20(B+1)-6,
 rank S_B                         = 8B-4,
 bandwidth S_B                   = 8B-5,
 rank T_B                         = B+1,
 T_B = V_B^T N_B^(-1) U_B,
 first B+1 rows and columns of T_B are pivots.        (27)
```

Characteristic-zero rational solves verify (27) for `B=2,3`.  Hence (27)
is a stable conjecture, not yet a theorem for all `B`.

The scan gives explicit counterexamples to the earlier banded/fixed-
displacement hope.  For `B>=3`, both the two-window block-shift displacement
and the tested geometric-node diagonal/Jordan displacements have rank

```text
 2B+2.                                                   (28)
```

The off-window block has rank `B+1`; the response is global across the two
endpoint windows.  Thus `S_B` is neither banded nor of uniformly bounded
rank for these natural displacement operators.

Rank `B+1` still gives an exact growing-rank compression.  Put `k=B+1`, let
`P={0,...,k-1}`, and define

```text
 R=T_B[P,P],       A=T_B[:,P],       C=T_B[P,:].
```

If the pivot pattern in (27) is proved, then

```text
 T_B=A R^(-1) C.                                      (29)
```

Writing `D=J_B^(-1)`, the boundary inverse reduces exactly to

```text
 K_B = R + C D^(-1) A = R + C J_B A,                 (30)
 S_B^(-1)=D^(-1)-D^(-1)A K_B^(-1)C D^(-1).           (31)
```

This is not a fixed-rank Woodbury step: `K_B` has size `B+1`.  In the same
scan, `K_B`, its inverse, and its simple shift displacement all have full
bandwidth/rank.  Consequently a norm proof must use a nontrivial basis or a
recurrence not visible in the raw mode ordering.

Several obvious degree-`B` polynomial models were tested and fail
maximally.  Stacking the row space of `T_B` with each of the following
`B+1` dimensional feature spaces gives rank `2B+2`:

```text
 powers m^d;
 value/derivative Hermite data selected by multiplier a;
 value/derivative data selected by boundary family;
 powers (2^m)^d and their multiplier-Hermite version. (32)
```

Thus `rank T_B=B+1` does not come from these standard polynomial or
geometric Vandermonde spaces.  A block-Toeplitz symbol is likewise ruled out
in the raw ordering by (28).  The remaining algebraic question is to
identify the quotient-space basis responsible for (27), probably through
the falling endpoint compatibility basis rather than raw modes.

### Usable norm interface for the reference core

The reference core still needs a polynomial inverse bound.  A sufficient
Neville certificate is the following balanced factorization:

```text
 D_out N_B D_in^(-1)
   = D_0 (prod_t (I+L_t)) (prod_t (I+U_t)) D_1,       (33)
```

where `L_t,U_t` are bidiagonal or block-bidiagonal and

```text
 log ||D_0^(+-1)|| + log ||D_1^(+-1)|| = O(log(B+1)),
 sum_t ||L_t|| + sum_t ||U_t|| = O(log(B+1)).         (34)
```

Then submultiplicativity and `1+x<=exp(x)` give

```text
 log ||D_in N_B^(-1) D_out^(-1)|| = O(log(B+1)).      (35)
```

This is the required polynomial-norm interface: it avoids cofactors and
allows many Neville factors provided their balanced total mass telescopes as
in (34).  The fixed local matrices (23)--(26) cost only `O(1)`.  To finish
the full inverse, one additionally needs an analogous telescoping or
orthogonal-polynomial certificate for the compressed `K_B` in (30); raw
bandedness and the elementary polynomial models (32) are now excluded.

## 10. Exact oscillation and bordering audit of the compressed kernel

`computations/t2_compressed_kernel_audit.py` constructs the rational matrix
`K_B` in (30) exactly for `2<=B<=8`.  It checks all leading principal
minors, both row and column Neville eliminations, sign regularity, the sign
of the checkerboard inverse, and Ruiz-style row/column balanced singular
values.

The sign-regular/oscillatory route fails at the smallest size:

1. `K_2` already has positive and negative entries, so order-one minors are
   not sign regular;
2. checkerboard row/column signs do not repair sign regularity;
3. both Neville eliminations have positive and negative multipliers;
4. `K_B^(-1)` has both signs after checkerboard normalization for every
   checked `B`.

There are no zero Neville pivots through `B=8`, but their signs and the
leading-principal-minor signs do not follow a stable alternating or positive
pattern.  Hence the classical oscillatory-matrix or positive-Neville inverse
bound is unavailable in these coordinates.

The balanced numerical condition estimates are

```text
 B:        2        3        4        5        6
 cond: 1.09e2   2.02e3   4.53e4   2.43e5   9.05e5

 B:        7        8
 cond: 3.99e10   3.08e10.                              (36)
```

These are numerical diagnostics, not rigorous lower bounds, but they give
no evidence for a polynomial inverse estimate in the present scaling.  The
jump at `B=7` also warns that determinant nonvanishing and nonzero Neville
pivots are far too weak for the metric claim.

The natural bordering recurrence fails maximally.  For every transition
`B -> B+1`, `2<=B<=7`, let `A_B` be the leading `(B+1)x(B+1)` block of
`K_(B+1)`.  Exact rational calculation gives

```text
 rank(A_B-K_B)=B+1.                                   (37)
```

The entrywise ratio matrix `(A_B)_(ij)/(K_B)_(ij)` also has full rank
`B+1`; hence (37) is not hidden diagonal row/column rescaling.  Therefore
the raw CUR pivot basis supplies neither a low-rank border update nor a
scalar three-term recurrence.

This is a coordinate obstruction, not a proof that the original T2 inverse
is badly conditioned.  The rank identity `rank T_B=B+1` still points to a
`B+1` dimensional quotient.  The next viable change is to construct that
quotient directly in the falling-factorial endpoint basis (9), in which the
two windows have ranks `B-1` and `B` and the endpoint evaluation matrix has
known bidiagonal/Smith structure.  Forming `K_B` only after that basis
change is necessary before another recurrence or norm claim is credible.

## 11. Translated-geometric coefficient theorem and exact remaining gap

`T2-FALLING-GEOMETRIC-QUOTIENT.md` carries out the required basis audit.
The spectral-to-falling coefficient blocks are

```text
 F_B[i,d]=(2^(i+1)-1)^d/d!,        1<=d<=B-1,
 G_B[i,d]=(2^(B+1+i)-1)^d/d!,      0<=d<=B-1,          (38)
```

each repeated over the two multiplier layers.  Translating `t` to `u=t+1`
turns their nodes into exact geometric nodes `A2^i`.  Thus they are
geometric Vandermonde collocation matrices followed by an exponential
Pascal translation, not beta/Bernstein matrices.

Their Neville pivots have the closed positive formulas

```text
 p_(i,j)=prod_(k=i-j)^(i-1)(t_i-t_k)/j!,
 p^+_(i,j)=t_i prod_(k=i-j)^(i-1)(t_i-t_k)/(j+1)!.    (39)
```

It follows that both blocks are strictly totally positive and their
inverses have strict checkerboard signs.  A Lagrange-coefficient argument
at the geometric nodes gives the rigorous bounds

```text
 ||G_B^(-1)||_infinity <= e W_2,
 ||F_B^(-1)||_infinity <= (B-1)eW_2,
 W_2<8.26.                                             (40)
```

The falling evaluation matrix also has the exact inverse

```text
 E_B^(-1)[d,j]=(-1)^(d-j)binom(d,j)/d!,
 ||E_B^(-1)||_infinity<=2.                             (41)
```

The forward matrix is not cheap in the raw Euclidean metric:
`||E_B||_infinity<eB!`, whereas the extraction map has uniformly bounded
norm.  The falling synthesis column sizes are therefore included in the
weighted quotient metric/column normalization.  In that metric (40)--(41)
cost only `O(log(B+1))`; comparison back to the unweighted source metric
costs `O(B log(B+1))`, still within the global `B^2 log B` budget.

The remaining issue is no longer the conditioning or signs of (38).  The
complete identity `V_B=E_B P_B^T` must be shown to descend through the bulk
cokernel and the six omitted directions so that the signed boundary Schur
matrix is boundedly equivalent to
`diag(F_B,F_B,G_B,G_B)` with the fixed `(20,-10)` local state.  Bounded-grid
rank tests verify the dimensions but not this uniform quotient
intertwining.  Once that single assembly lemma is proved, (40)--(41) give
the endpoint contribution `O(log(B+1))`, and hence the intended total T2
budget

```text
 O(A log A + A log B + B^2 log B + L^2).              (42)
```

`T2-Q-INITIAL-BLOCK-CHAIN.md` attacks this remaining determinant directly.
It identifies exact quadratic Hungarian potentials, shows that the tight
color-mode graph is a path, and proves the symbolic local factorization

```text
 det[A(j,m) A(j,n)]
 =j^36 m^3 n^3 (m-n)^14 times six positive quadratic factors
   /2985984.                                           (43)
```

Thus every ordinary ten-state transfer is nonsingular with fixed sign.  The
growing initial determinant is reduced noncircularly to a four-state top
cap, one `4 -> 2` transition at the unselected mode `m=B`, and a two-state
bottom closure.  The remaining nonvanishing test is a fixed `40 x 40`
restriction, equivalently a `2 x 2` determinant after eliminating 38
exclusive bottom columns.  Its inputs depend on the product of the local
transfers, so this fixed-state reduction is substantial but is not yet a
uniform nonvanishing proof.

The same local chart now has an exact graded-dilation normal form.  With
explicit integer weight vectors `beta_U,gamma_U,w,v`, its upper block is

```text
 U(j,m)=diag(j^beta_U)diag(m^gamma_U)U(1,1)
        diag(j^w)diag(m^v),                           (44)
 w=(0,1,2,3,-1,0,1,2,3,2).
```

Consequently color changes telescope exactly while the shared mode is held
fixed.  The actual path changes the mode by two at each step, so the true
residual is the coupling of `S_(m-2)^(-1)S_m` with the mode cross-ratio;
it does not telescope globally.  The bare frame change is nevertheless a
`4|3|1|1|1` block-lower-triangular matrix with determinant
`(m/(m-2))^3`.  This refines the metric analysis: color scaling is an exact
representation-theoretic dilation, while all unresolved sign dynamics is
confined to a one-parameter mode family.  Finite-field tests show that this
family has only scalar common commutant, so no fixed simultaneous block
decomposition may be assumed.
