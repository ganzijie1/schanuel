# RH methodology, tensor Euclidean geometry, and Schanuel: integrated gate

Date: 2026-11-25

## 1. Evidence levels

This synthesis keeps four classes separate:

- **proved:** an argument valid for all stated parameters;
- **exact finite evidence:** rational/integer computations on a bounded grid;
- **methodological transfer:** a proof pattern whose hypotheses are not yet
  verified for the Schanuel object;
- **open:** a new uniform theorem required by the Roy budget.

No item below is promoted from one class to another merely because the three
research lines use similar language.

## 2. What the RH line contributes

The full methodology map is
`RH-PROOF-METHODOLOGY-PARADIGMS-TOOLS.md`.  Its contribution is not a single
lemma.  The reusable architecture is:

1. replace global inversion by several low-complexity spectral killers;
2. separate a positive main term from an additive frame defect;
3. frame a moduli problem before counting it;
4. turn failure of construction into a rigid symmetry and exclude that
   symmetry independently;
5. accumulate finite-place length and archimedean norm in a saturated quotient
   slope rather than in the full source lattice;
6. iterate a structure-preserving operation which adds local defect faster
   than global height;
7. maintain separate kernel-dependency and mathematical-semantics ledgers.

The CM, theta, Hecke, Selmer, and automorphic inputs that supply the actual RH
gain remain special.  They are not available at a general exponential point.

### 2.1 Whole-proof methodology acceptance rule

"Organizing the RH result" means organizing the entire proof system, not
extracting one terminal theorem.  Every audited component must therefore be
recorded in four columns:

1. **role in the proof:** what input it consumes and what later step it feeds;
2. **reusable mechanism:** the invariant, recurrence, normalization, or
   compactness principle that makes the step work;
3. **failure boundary:** which tempting strengthening is false, and where the
   proof uses RH-specific arithmetic or geometry;
4. **transfer asset:** a lemma schema, proof architecture, formal interface,
   exact-computation oracle, or height ledger that can be tested elsewhere.

Consequently, a final implication such as `EveryCharacter -> RH`, a verified
kernel dependency graph, or one new selector lemma is not by itself a completed
organization of the RH proof.  Completion requires the analytic, arithmetic,
automorphic, geometric, slope, and formal-verification layers to be connected
by explicit interfaces, with their hypotheses and non-transferable inputs
listed.  This is the acceptance rule for the continuing RH work and for every
claimed contribution to the Schanuel toolchain below.

## 3. What tensor Euclidean geometry contributes

The audit is
`OPENAI-EUCLIDEAN-TENSOR-GEOMETRY-SCHANUEL-AUDIT.md`.

The OpenAI paper supplies no polynomial right inverse, Popov degree, Smith
index, or Pluecker-height theorem.  Mean width is an average directional
quantity and does not control the selected-direction gauge

```text
inf { ||x||_1 : H(U)x=e }.
```

Two proof-design principles survive the audit:

1. finite chart selection should cost logarithmically after a valid semiring
   or tensor-power normalization has been constructed;
2. the archimedean object should retain all charts through the lifted Gram
   matrix and the Cauchy--Binet sum of squares, rather than select two badly
   conditioned minors and apply Bezout.

Thus the usable new target is the minimum-norm leverage

```text
lambda_e(Phi_q)
 = min_(Phi_q x=e) ||x||_2^2
 = e^T (Phi_q Phi_q^T)^+ e,
```

not mean width.  The pseudoinverse is essential because the coefficient lift
usually has dependent rows.  Cauchy--Binet gives the exact identity

```text
lambda_e(Phi_q)
 = D_(rho-1)(Phi_q with the target row deleted) / D_rho(Phi_q),
```

where `D_r` is the sum of squares of all `r`-minors and
`rho=rank(Phi_q)`.  This is the precise all-chart positive object suggested
by tensor geometry.  It must still be paired with an independent primitive
Hasse--Smith estimate.

## 4. What the selector line proves

For

```text
V = direct_sum_(j=0)^B Q[U][N]/N^(A+1),
J=S+N,
A_U=2^S exp(UN),
H_(L,K)(U)=[A_U^m J^k v],
```

the following are proved:

1. if `K>=A+1` and `L>=(A+1)(B+1)`, then `H_(L,K)` has a polynomial right
   inverse over `Q[U]`;
2. the bare dimension condition `LK>=(A+1)(B+1)` is insufficient: at
   `(A,B,L,K)=(1,1,2,2)` a square determinant is `1-2U^2` and rank drops at
   its roots;
3. clearing a rational selector denominator does not itself enlarge the
   projective coefficient/output ratio, although primitive finite content
   remains to be controlled.

The selector line now also proves:

4. a bivariate directional-jet reformulation of the whole matrix;
5. after a constant confluent-Hermite change in the `m` packet, two spectral
   packets select the value and first additive layers modulo `N^2`;
6. all coordinate targets have degree at most `q` exactly when one
   block-Toeplitz image-containment rank test holds.

Exact rational and modular evidence, not a theorem, shows that with

```text
K=A+1,  L=2(B+1),
```

all coordinate targets have multiplier degree at most `floor(A/2)` on the
audited grids.  Exact tests include anisotropic cases through `A=20` for
`B=1` and `A=13` for `B=2`; independent modular all-target tests cover
`B=1,2,3`, `1<=A<=20`.  The two-layer normal form explains the observed
`A/2` scale, but its off-color `N^2` remainder prevents a naive induction.

## 5. The merged theorem stack

The three lines point to one four-part package.

### T1. Target-specific stable-frame degree

For `K=A+1`, `L=2(B+1)`, prove every selected coordinate lies in the
polynomial image with `deg_U x=O(A)`.

This is a structured minimal-basis theorem on the constant-target subspace,
not generic lifted surjectivity.  The exact missing statement is a balanced
shifted complementary-index lemma after the two-layer spectral Hermite
normal form.  Natural rows are not uniformly row reduced when `A` is large
relative to `B`, so a raw average-degree argument is invalid.

There is now a proved global second-order killer.  With
`F(X)=prod_(j=0)^B(X-j)` and `G(Y)=prod_(j=0)^B(Y-2^j)`, suitable rational
`C(X),E(Y)` give

```text
R(U,X,Y)=G(Y)-U C(X)F(X)+U^2 E(Y)F(X)^2,
R(U,j+t,2^j exp(Ut))=U t^2 rho_j(U,t),
rho_j(U,0) != 0.
```

Thus one `U` degree genuinely removes two additive jet layers at every color,
which rigorously explains the `A/2` staircase.  Direct iteration, however,
spends `deg_X R<=2B+2` at each step and only fits an `A+O(AB)` box.  Compressing
that cost back to `K=A+1` is exactly the remaining structured-syzygy theorem.

Powers of this single killer cannot provide that compression: modulo the next
Rees layer, `R^r` has both `X`- and `Y`-degree at least `r(B+1)`.  This is a
proved failure boundary.  The replacement paradigm is a two-window Weyl normal
form:

```text
F(U)=sum_s U^s/s! L^s C^s,
G(U)=D(sum_s U^s/s! L^s(C+(B+1)I)^s)D^(-1).
```

Its first difference is `LQ`, where
`Q=DCD^(-1)-C+(B+1)I`.  A Euclidean-division/Vandermonde argument proves
`det Q != 0`; hence the first transfer controls every positive jet layer in
the fixed rectangle and only the base layer remains defective.  The reusable
idea is to replace repeated annihilator powers by a multi-generator twisted
transfer whose principal symbol cancels the Rees extreme component.  The
This reduces T1 to finite-horizon matrix-Pade tail cancellation for the full
Weyl pair, rather than generic syzygy existence; the later paragraphs refine
that cancellation to an endpoint saddle complex.

The associated-graded part of that Pade problem is now completely proved.
Put `c=B+1`, `v_m=(2^(jm))_(0<=j<c)`, and `q=floor(A/2)`.  For every `A,c`,

```text
(p_m)_(0<=m<2c) |-> sum_m v_m exp(mz)p_m(z) mod z^(A+1),
deg p_m<=q,
```

is onto.  For odd `A`, introduce a geometric base `Q`; the unique lowest
`Q`-degree determinant transport is the anti-monotone capacity matching, and
its local blocks are two-point divided-Hermite determinants `+/-1`.
Specializing `Q=2` therefore cannot cancel.  Even `A` follows by deleting
the highest Taylor row of the next odd square system.  This closes the sharp
`q=floor(A/2)` diagonal rank gate uniformly.

It does not close filtered T1.  Lower flag terms of `C` strictly increase the
conserved grade `delta=a-h`, while the positive-`delta` diagonal blocks are
dimensionally not onto.  Thus the remaining extension theorem must prove that
every spill lies in its smaller reachable subspace, or construct a coupled
multi-grade homotopy.  The failed inference
`graded-surjective => filtered-surjective` is now explicitly ruled out.

The spill has nevertheless been compressed further.  If `Tau_a` is the
finite jet-translation matrix, then the uniform identity

```text
Tau_a^(-1)L Tau_a=L-aI+u_a e_A^T
```

shows that the translation/Weyl commutator has rank one and reads only the
top input jet.  Its `s`-th power defect has rank at most `s` and factors
through the top `s` input jets.  Thus the filtered extension is an explicit
finite-window endpoint complex, not an unrestricted upper-triangular error.
This does not yet supply the endpoint homotopy, but it sharply reduces the
remaining T1 theorem and supplies the same low-rank boundary language needed
by the T3 finite-rectangle gluing.

A direct Woodbury lift from the bulk is nevertheless false.  After exact
translation the bulk operator is `L-J`, and finite checks at
`(A,B,q)=(3,1,1),(3,2,1),(4,1,2)` show that its image misses some constant
targets which the full endpoint-corrected map reaches.  The valid reduction
is cokernel-relative: first solve the endpoint compatibility equation in
`coker(A_bulk)`, then close a residual Schur equation modulo
`ker(A_bulk)`.  The exact saddle identity is recorded in
`LOW-RANK-ENDPOINT-SCHUR-REDUCTION.md`; its selector-specific quotient and
endpoint bases remain to be constructed.

There is now an exact local filtered theorem behind that saddle system.  At
one color, its assigned pair of consecutive modes solves every constant jet
target with multiplier degree `floor(A/2)` and cancels all positive `U`
coefficients, by substituting `z=U(X-j)` into the two-function confluent
Hermite--Pade solver.  Globally, translation gives

```text
Lambda=L-J+E,
E=diag(u_j e_A^T),
```

and a Duhamel expansion supplies an explicit finite factorization
`A_full=A_bulk+U_endpoint V_endpoint`.  Thus T1 is no longer missing a local
tail solver or a description of the perturbation.  Its sole algebraic gate is
to prove that the resulting cokernel-relative endpoint saddle map kills the
moving-color bulk cokernel while satisfying the source-compatibility equation.

The anti-Monge isolation itself is now uniform.  There are explicit dual
potentials whose residual exponent is nonnegative and whose zero graph is
exactly the assigned consecutive pair of modes at every color.  Hence the
`Q`-adic initial matrix has precisely the local two-mode solvers on its
diagonal.  This does not by itself lift: for `A=2,q=1`, two different local
pair images both have rank `8` but their joint image has rank `9`.  A stronger
two-color one-step compatibility, retaining every positive-`U` tail row, is
verified exactly in both directions for `A<=3`.  The remaining uniform T1
lemma is now an invariant-space theorem: the nonconstant spill returned by
one correction must stay inside this relative compatible image under every
subsequent moving-mode and endpoint step.  At `Q=2` its primitive initial
minor must also have lowest coefficient `+/-1`, not merely be nonzero over a
rational function field.

This invariant-space gate is now finite and explicit.  For a local assigned-
pair map `D_j` and its observation `B_kj` at the adjacent color, let `pi_k`
be the quotient by the receiver image.  First-step stability of the maximal
controlled image is equivalent to

```text
pi_k B_kj(S_j)=pi_k B_kj(ker D_j).
```

The right side consists of kernel syzygies which alter the spill without
changing the already-fixed local output.  If this adjacent-edge lemma holds
in both directions, the translation group law composes it along the anti-
Monge color chain, while every correction strictly raises `Q`-valuation.
Because `D_j,B_kj` are the raw finite-rectangle maps, this one statement
already includes moving-mode and endpoint Duhamel returns.

Grading by `delta=a-k` reduces the lemma to univariate two-exponential Pade
kernels, whose total dimension is exactly `(q+1)^2`.  An explicit Newton
basis is available: a kernel vector is generated from
`F(l)=prod_(r=n+1)^L(l-r)g(l)` using forward differences, while the receiver
quotient is detected by the initial jets of
`(partial-(m+2))^(n+1)(partial-(m+3))^(n+1)`.  The early conjecture that the
cross obstruction is concentrated in the top `delta=q` quotient is false:
for `A>=6` several positive `delta` layers contribute.

The full rational edge rank is now proved uniformly.  The Newton--Pade kernel
first maps onto

```text
direct_sum_(delta=1)^q
  (Poly_(q-delta) exp(0w)+Poly_(q-delta) exp(w)).
```

A square Newton minor satisfies an explicit nonzero finite-difference
recurrence, and the subsequent quotient is block diagonal in `delta`.  The
four distinct confluent nodes `0,1,2,3` give maximal initial-row rank in each
block.  Hence

```text
A=2q:   r_delta=min(2delta-1,2(q+1-delta)),
A=2q+1: r_delta=2 min(delta,q+1-delta),
rank E_(2q)=q(q+1)/2,
rank E_(2q+1)=floor((q+1)^2/2).
```

The parameter `Q` appears only as an invertible scaling, so this holds for
every `Q!=0`, including `Q=2`, with no specialization argument.

The raw primitive-minor strengthening is false.  At `A=3,Q=2` the edge
matrix has maximal-minor gcd `6`.  Unit minors arise only after passing to
the saturated quotient lattices and removing the fixed divided-factorial and
four-node confluent-Vandermonde factors.  Therefore T1's rational edge gate
is closed, and the local compatibility relation composes formally along the
anti-Monge color chain.  The remaining T1 gate is specifically integral
specialization of that formal routing to `Q=2`: either construct one
saturated power--falling-factorial lattice preserved by every edge lift and
translation, or prove that the Smith-denominator loss at each lift is
strictly smaller than the anti-Monge `2`-adic valuation gain.  The fixed
factorial/node content must be charged once, not once per edge.  Thus neither
edge rank nor rational controlled-invariant composition remains open; the
open point is their common integral lattice.

That common-lattice construction is now available up to one final routing
audit.  In divided `U` and falling-factorial jet coordinates, integer
translations are unimodular.  Clearing the canonical spill minor gives

```text
F_q=product_(k=2)^q (k!)^q,
F_q L_H subset S_q(L_K).
```

For each grade choose the full-rank four-node confluent-Vandermonde minor
with determinant `g_delta`, and put

```text
D_A=F_q product_(delta=1)^q |g_delta|.
```

Two adjugate identities give the simultaneous integral containment

```text
D_A L_C subset E_A(L_K).
```

For the whole color chain, transport quotient lattices along each rational
edge relation and add arbitrary full lattices in the one-sided kernels.  The
resulting integral edge relations have surjective projections on both ends,
and fiber products preserve this property.  Direct-sum surjectivity supplies
one simultaneous lift for all grades.  A conservative common clearing
factor is `D_(A,c)=D_A^c`.

This factor is enormous:
`log D_(A,c)=Theta(B A^3 log A)`, so it is forbidden in the Roy height,
minimum-norm or Smith budgets.  It is needed only as a rank certificate.
Run the anti-Monge iteration for `D_(A,c)t` in the fixed fractional
`Q_2(sqrt(2))` lattice, divide the resulting solution by `D_(A,c)`, and
obtain a solution over that extension.  Since the matrix and target are
rational, equality of the matrix and augmented ranks descends under field
extension and gives a solution over `Q`.  T2 independently chooses a
minimum-norm solution and T3 independently controls finite content; neither
calls this denominator certificate.

Therefore **T1 rational filtered surjectivity is closed**.  The huge
denominator is retained only as an isolation warning: using it in T2, T3 or
the auxiliary height would destroy the subcritical parameter window.

### T2. Lifted Gram leverage

For a degree `q=O(A)` lift `Phi_q`, prove for every admissible target row

```text
log(e^T(Phi_q Phi_q^T)^+e)
 <= O(A log(A+2) + A log(B+2) + B^2 log(B+2) + L^2).
```

This is the archimedean frame-defect theorem.  It is equivalently a uniform
adjacent all-chart Gram--Pluecker comparison.  The packet has the exact
two-window factorization

```text
H(U)=[M(U), A_U^(B+1) M(U)],
```

and at `U=0` there is an explicit right inverse of acceptable height
`O(A log B+B^2)`.  At this stage the open step is a Toeplitz
boundary/basis-extension inequality which shares this one-time color cost
across all nilpotent layers; below it is refined to a relative endpoint
inverse.
Generic Hadamard bounds lose an unacceptable rank factor.

More precisely, a constant preconditioner puts the two windows in the form
`[F,G]` with `F(0)=G(0)=I` and charges the complete geometric-Vandermonde
cost only once.  If `P=F^(-1)`, `R=P(G-F)`, and `p=Pe`, the finite selector
problem is exactly the single boundary system

```text
B_q(R)v=p_tail,
B_q(R)=[R_(q+i-s)]_(1<=i<=A,0<=s<=q).
```

The remaining metric statement is a minimum-norm bound for this system in
the barycentric/translation-balanced metric.  Existing positive
Christoffel--Darboux theorems do not apply: these boundary matrices are
generally rectangular, nonsymmetric, and have singular Gram matrices.

The balanced analysis now supplies two reusable tools.  Barycentric
conjugation and the translation group law bound an entire path by
`O(B^2+A log A+A log B)`, so the geometric color cost is paid once rather
than once per jet layer.  The first transfer also has one coherent inverse:

```text
K=T(K_0 tensor I)T^(-1),
S K_0 S^(-1)=V_+ V_-^T.
```

After normalizing `R_t` by this inverse, `Rhat_1=L`; every positive-degree
tail lies in `im L`, so derivative-zero rows are genuine zero rows and can be
deleted.  Negative four-cycles prove that a direct total-nonnegative path
model is unavailable.  Equivalently, T2 asks for a target-subspace right
inverse for the reduced finite-horizon matrix generated by
`Rhat_2,...,Rhat_A`, with logarithmic norm `O(A log A+A log B)` in the
explicit balanced metric.

The normalized T2 theorem is complete for `A=1`: here `q=0`,
`Rhat_1=L`, and the exact target lift is `y_0=-Ce`.  Barycentric conjugation
of `C_0` and the derivative translation weights give
`log ||Q C Q^(-1)||=O(log(B+1))` uniformly.

For general `A`, the metric gate is now the same cokernel-relative endpoint
complex as T1.  If `W` spans `ker(A_bulk^T)`, one must bound a right inverse
of the compatibility map `W U_endpoint` on constant-target data and then the
residual Feshbach inverse on `ker(W U_endpoint)`.  Every individual endpoint
arrow has logarithmic height `O(A+log(B+1))`; what remains is an amortized
bound for the two inverses, not an entrywise coefficient estimate.  Exact
`A=2` minimum-norm calculations through `B=8` confirm solvability but show
substantial conditioning growth, so coefficient upper bounds alone cannot
close the argument.

The first genuine compatibility layer occurs at `A=3`.  The raw-mode formula
for every endpoint column is now exact:

```text
2^(jm)m^s/s! [Tau_j^(-1)L^sTau_j-(L-jI)^s]t^h.
```

Exact checks through `B=3` and modular checks through `B=12` replace the
earlier accidental triangular-number pattern by the capacity-truncated one

```text
rank(W U_endpoint)=4B-2,
rank(W target)=4B-3,                  B>=2.
```

All compatibility directions are generated by four top-jet channels.  In
falling degree, their checked layer ranks are `B-1,B-1,B,B`; appending those
columns to the bulk and deleting one fixed six-row Ferrers boundary gives a
square nonsingular minor on the checked range.  The remaining `A=3` algebraic
gate is the uniform nonvanishing of this confluent-Ferrers minor.  The metric
gate is then a Neville/Popov factorization of the same minor with logarithmic
inverse norm, since determinant/cofactor bounds would again multiply the
rank cost.

A `Q`-adic audit further rules out the simplest proof of that determinant
theorem.  For `2<=B<=12` the lowest-exponent coefficient matrix is full rank,
but its tight bipartite graph is one connected component with many minimum
matchings; there is no unique anti-Monge permutation and no product of
bounded local initial blocks.  The uniform algebraic target is therefore the
invertibility of the **global** tight Ferrers initial matrix.  Two viable
routes remain: an explicit triangular equivalence to a confluent strictly
totally-positive `exp(xy)` minor, or a flag-Schur/LGV positive expansion.

The symbolic normal form behind those routes is now exact for `A=3`.  A bulk
entry, after removing `Q^(jm)`, is

```text
(-1)^e m^s j^e/(d!e!),
s=k-a, d=r-h, e=s-d,
```

and a unit-triangular binomial identity converts each `m^s j^e Q^(jm)` into
mixed derivatives of `exp((log Q)jm)`.  The finite endpoint columns are outer
layers of the same derivative flag.  A two-dimensional antiderivative turns
the row-minus-column derivative orders into sums of nonnegative row and
column multiindices, suggesting a flag-Schur/LGV model.  The remaining
coherence issue is real: the local conversion coefficients depend on row-
column differences and have not yet been factored into independent global
row and column operations.  Positivity of the underlying Taylor coefficients
alone is therefore not yet a determinant proof.

The bulk part of that coherence issue now has an exact Riordan--Möbius
factorization.  In divided coordinates the conversion is

```text
R_d f(x)=(1-zx)^(-d-1) f(x/(1-zx)),
R_(r-h)=M^r R_0 C_h,
```

and generalized Vandermonde decomposes `R_0` into independent row moves
`k->k-u` and column moves `a->a+v`.  The complement of the fixed six-row
Ferrers deletion is closed under those row moves, so no `B`-dependent
leakage remains.  After combining the Riordan and Mobius factors before
restriction, the apparent `k<0` boundary cancels identically and the only
multiplier-restriction commutator is supported at `a=1`.  In the divided
coordinates of `T2-A3-MIXED-DERIVATIVE-NORMAL-FORM.md` it is exactly

```text
Delta_(d,e;k)
  =-sum_(i=1)^e binom(k-1,i-1)(log Q)^(-i) A_(d,e-i).
```

This commutator is **not** the finite-translation endpoint defect.  Their
supports already differ: the endpoint table has `h=3,r<h` terms, while the
commutator has `d=r-h>=0`; on their common diagonal the polynomial degrees
in `mj` also differ.  Thus the previously hoped-for identification of all
boundary corrections with one endpoint table is false.  A valid global
flag-Schur/LGV factorization must carry two distinct fixed local operators:
the `a=1` multiplier commutator and the finite-translation endpoint layer.
This is now an explicit failure boundary of the single-boundary paradigm,
not a missing calculation.  Until the joint two-boundary determinant and
its Neville/Popov inverse are proved, the uniform determinant theorem and
metric norm bound remain open.

There is a second exact failure boundary: the finite endpoint table admits
no unsigned planar LGV realization.  After the natural sign normalization
and the order `s=3,2,1`, its absolute table is

```text
H = [1 3 3 2; 2 7 8 2; 1 4 6 4].
```

The first three columns form a strictly totally positive matrix `H_0` with
`det H_0=1`, but a `2x2` minor using columns `0,3` equals `-2`; an exact
check of all row and column orders finds no totally nonnegative ordering.
Moreover

```text
H_0^(-1) H[:,3]=(20,-10,4)^T,
```

so one signed endpoint transition is both necessary and locally sufficient.
The correct global ansatz is therefore a positive bulk core plus two signed
boundary-channel families: the `a=1` Riordan commutator and the endpoint
`-10` channel.  Each family repeats `O(B)` times, so this is not a fixed-rank
Woodbury perturbation.  Conditionally write

```text
M_B=N_B+U_B J_B V_B^T,
J_B=diag(-I_R,-10 I_E),
S_B=J_B^(-1)+V_B^T N_B^(-1)U_B.
```

The T2 determinant and balanced-inverse gate is now reduced to polynomial
bounds for `N_B^(-1)`, the boundary embeddings, and especially `S_B^(-1)`.
The next structural target is to prove that `S_B` is banded or has uniformly
bounded displacement rank; invertibility of isolated fixed endpoint blocks
does not suffice.

Exact and modular scans disprove that next hoped-for structure.  For
`B=2,...,12`, `S_B` has full bandwidth, while the natural block-shift,
geometric-diagonal and Jordan displacement ranks grow linearly (stably
`2B+2` for `B>=3`).  The cross-window transfer

```text
T_B=V_B^T N_B^(-1)U_B
```

does have exact rank `B+1`, with its first `B+1` rows and columns pivoting.
A CUR identity therefore compresses the inverse problem without loss to

```text
K_B=R_B+C_B J_B A_B,
```

of size `B+1`.  This is a growing-rank reduction, not fixed-rank Woodbury.
The kernel `K_B`, its inverse and their simple displacements are themselves
full; moreover its row space is not any of the tested degree-`B` ordinary,
Hermite or geometric-polynomial models.  Thus bandedness, fixed displacement
and naive polynomial diagonalization are now recorded failed routes.

For the positive core `N_B`, a usable metric interface remains: a balanced
Neville bidiagonal factorization with total logarithmic factor mass
`O(log B)` would give a polynomial bound for `N_B^(-1)`.  The unresolved T2
problem is correspondingly sharp: prove a polynomial inverse bound for the
compressed `K_B`, likely through sign-regular Neville pivots or a bordering
recurrence, and combine it with the positive-core certificate.

The two suggested raw-coordinate routes are now also excluded.  Exact
rational checks through `B=8` show that `K_B` is not sign-regular, no
checkerboard normalization fixes its signs, its inverse has mixed
checkerboard signs, and row/column Neville multipliers have both signs.
Furthermore the leading overlap of `K_(B+1)` with `K_B` differs by full rank,
and even the entrywise-ratio matrix has full rank, excluding the natural
low-rank bordering and diagonal-rescaling recurrences.  Balanced numerical
condition estimates also deteriorate sharply, though they are diagnostics,
not a proof of superpolynomial growth.

The credible remaining route is therefore a change of *quotient
presentation*, not a conjugation of the raw CUR kernel: rebuild the transfer
directly in the falling-factorial endpoint basis, using the four layer ranks
`B-1,B-1,B,B` and the bidiagonal/Smith structure of `E_B`, then establish a
new recurrence and track the basis-change norm.  T2 remains open.

This new presentation has now exposed two explicit totally positive blocks.
With geometric nodes `u_i=2^i` and `t_i=u_i-1`, the standard divided-power
block `P_(i,d)=t_i^d/d!` has Neville pivots

```text
p_(i,j)=product_(k=i-j)^(i-1)(t_i-t_k)/j! >0,
```

while the shifted-degree block has

```text
p^+_(i,j)=t_i product_(k=i-j)^(i-1)(t_i-t_k)/(j+1)! >0.
```

Hence both are strictly totally positive and have checkerboard inverses.
Lagrange interpolation on the geometric nodes gives a uniform bound for the
standard inverse,

```text
||P_u^(-1)||_infinity
 <= product_(k>=1)(1-2^(-k))^(-1)
    sum_(i>=0) 1/product_(k=1)^i(2^k-1) < 8.27.
```

Translation from `u` to `t` costs at most `e`, and the shifted block costs
only an additional factor `O(B)`.  Thus these quotient inverse losses have
logarithm `O(log B)`, not the catastrophic raw-CUR conditioning.

The remaining T2 issue is now metric assembly.  The falling-factorial value
matrix has inverse infinity norm at most `2`, but its forward direction has
factorial growth.  One must show that the original Euclidean column
normalization/weighted quotient norm absorbs this one-way cost and then
reassemble the two TP blocks with the signed endpoint channels.  Until that
norm comparison is proved, the full balanced inverse remains open.

The local metric accounting is now complete.  In the weighted quotient norm,
the falling extraction has `||E_B^(-1)||_infinity<=2` and
`||E_B^(-1)||_2<=sqrt(2e)`; using the unweighted norm instead costs only
`O(B log B)`, already absorbed by the allowed `B^2 log B` term.  The fixed
endpoint state matrices and their inverses have absolute constant norms, so
their Hilbert direct sums do not accumulate with `B`.

However, the remaining quotient-intertwining statement is equivalent to the
original fixed-six-row Confluent--Ferrers determinant being nonzero.  If the
selected falling classes form the required cokernel basis, adjoining the
bulk and deleting the six rows gives that square minor; conversely,
nonvanishing of the minor is what proves those quotient coordinates and the
two multiplier layers are independent.  Defining the quotient by the
minor's inverse would therefore be circular.  Thus all local TP and norm
ingredients are proved, but the unique T2 gate remains a direct global
nonvanishing proof for this Ferrers minor, followed by balanced elimination.
The current routes under audit are a lowest-`Q` flag-Schur expansion and a
signed LGV cancellation using the single `-10` endpoint state.

A direct lowest-layer block elimination has now broken the main cancellation
problem.  For a regular color `j`, the two selected modes `m,n` give a
`20x20` local block whose determinant factors exactly as

```text
j^36 m^3 n^3 (m-n)^14 (m+n)^2
 (m^2+n^2)(m^2-mn+n^2)(m^2+4mn+n^2)
 (2m^2-mn+2n^2) / 2985984.
```

It is strictly positive for `j>0` and distinct positive modes.  In the tight
quotient graph, a regular color meets only its left-even, unique-odd and
right-even mode groups.  Eliminating the ten odd columns leaves a ten-
dimensional even-to-even transfer whose two ends are invertible by the
displayed formula.  Hence the entire regular-color chain has no local signed
cancellation.

The remaining global problem has an exact finite-state form.  The top two
colors and their 28 exclusive high-mode columns leave a four-dimensional
state in the shared ten-dimensional space `X_(2B-2)`.  Every regular color
preserves that state dimension through the proved local graph transfer.  At
the unique mode `m=B` lacking its two endpoint columns, the mode space drops
from dimension ten to eight and the state drops once from four to two (for
both parities of `B`).  The bottom cap has 38 exclusive columns; together
with the incoming two-state it gives a `40x40` restriction and, after exact
elimination, a final `2x2` closure determinant.  This construction uses only
local inverses and is therefore noncircular.

T2 is still open at three sharply isolated assertions: the top-cap rank and
injective projection, transversality of the four-to-two defect, and
nonvanishing of the final `2x2` closure after the transfer product.  These
must then be accompanied by the weighted transfer-norm bound before the
balanced inverse theorem can be declared complete.

Exact finite-state computation now verifies all three rank/nonvanishing
assertions for `4<=B<=13`, including both parity branches, but this remains
bounded evidence rather than a theorem.  Primitive Pluecker normalization
shows that the final two-plane/covector pairing has a stable sign for
`B>=5`; its 45 summands nevertheless have both signs, so termwise total
positivity is not available.  Fixed low-dimensional shortcuts are also
excluded: adjacent raw transfers have only the scalar common commutant, and
the actual post-defect Pluecker state has full Krylov dimension 45 modulo a
large prime.

The surviving structure is a parameter-dependent graph gauge.  Splitting a
regular local block into ten-row halves `A(j,m)=[U(j,m);L(j,m)]` gives

```text
det U(j,m)=j^8 m^3/2,
R_j(m)=L(j,m)U(j,m)^(-1)
      =diag(m^rho)diag(j^alpha) C
         diag(j^(-beta))diag(m^(-gamma)),
```

where `C=R_1(1)` is fixed and

```text
rho   =(2,2,3,3,3,3,4,4,4,4),
gamma =(0,0,0,0,1,1,1,1,2,2),
alpha =(0,-1,3,2,1,0,4,3,2,1),
beta  =(0,-1,-2,-3,1,0,-1,-2,2,1).
```

Thus the regular three-mode transfer is a matrix cross-ratio of explicit
diagonal gauges and one fixed rational core.  It proves the per-step
polynomial norm bound and hence the coarse chain budget `O(B log B)`.  The
remaining uniform theorem is now a statement about the special cap-generated
Grassmannian orbit under these cross-ratios: prove its single four-to-two
defect and final two-covector pairing never vanish, with polynomial reciprocal
height.  Ordinary full-space total positivity is false and is not used.

The color part of this gauge has a stronger exact interpretation.  The full
upper block is bihomogeneous, and after cancelling output-row weights it is

```text
G_j(m)=S_m diag(j^w),
w=(0,1,2,3,-1,0,1,2,3,2).
```

For fixed shared mode `m`, every color product therefore telescopes:

```text
T_(b-1)(m)...T_a(m)=S_m diag((b/a)^w)S_m^(-1).
```

The same holds on `Lambda^2`, with weight multiplicities
`(-1:2,0:3,1:7,2:9,3:10,4:7,5:6,6:1)`.  Hence the color direction has no
accumulated condition-number loss.  This does not yet telescope the actual
chain, because its shared mode changes with the color; the unresolved
operator is the coupling of `S_(m-2)^(-1)S_m` with the dense consecutive-mode
cross-ratio.  Exact modular diagnostics give a 52-dimensional generated
mode algebra and scalar common commutant, so a fixed direct-sum splitting is
not being assumed.

The bare mode-frame change is itself sparse: `S_(m-2)^(-1)S_m` has 40
nonzero entries and is block lower triangular in a `4|3|1|1|1` ordering; its
diagonal determinants multiply to `(m/(m-2))^3`.  This supplies another
polynomial-height certificate.  The filtration is not preserved after
composition with the dense mode cross-ratio, however, so it is not a hidden
full-chain invariant flag.

An inverse-free mode pencil was initially reported with shifted indices.
That old pencil, its four parameter-dependent factors, moving bundle and
minor counts remain **invalidated for the actual chain**: it used
`Delta_e^(-1)Delta_(e+1)` instead of
`Delta_(e-2)^(-1)Delta_(e-1)`.  The true pencil has now been recomputed only
after exact comparison with the raw `20 x 20` solve at `(j,e)=(2,6),(3,8),
(5,12)`.  It again factors into five quadratics, but four factors are new.
The fixed factor `x^2+10x+1` genuinely survives the correction.  For every
real `e>=6`, its root `-5-2sqrt(6)` is the unique spectral-radius eigenvalue,
and no eigenvalue is positive real.  Hence the true one-step operator
preserves no nonzero proper closed pointed convex cone.

The corrected inverse also has a certified polynomial presentation: its
entries have numerator degree at most `30`, a common denominator of degree
`13`, rational height `O(e^30)`, and max-entry size `O(e^17)` for integer
`e>=6`.  This is a valid local reciprocal-height theorem, not a full-chain
bound: multiplying it over `O(B)` steps would still lose the required
amortization.  See `T2-CORRECTED-MODE-SPECTRAL-AUDIT.md`.

The surviving fixed quadratic has now been objectified.  In the normalized
mode gauge there is an explicit fixed rank-two quotient `Q` with

```text
Q M_e = C Q,              det(xI-C)=x^2+10x+1.
```

The right primary two-spaces move (three calibrated examples are pairwise
transverse), whereas the dual quotient is fixed.  This distinguishes a
nonsplit quotient from a nonexistent common invariant complement.  The
color gauge does not preserve `Q`, so this is not yet a quotient of the
full color-coupled chain.  However its relative change is diagonal with
weights in `[-3,3]`, giving explicit kernel--quotient leakage `O(1/j)` and
total linear leakage `O(log B)` under the section `R=(e_1,e_5)`.  A full
noncommutative product bound must still combine this leakage with the
expanding quotient block, kernel action and endpoints.  See
`T2-FIXED-QUOTIENT-DECOMPOSITION.md`.

The quotient now admits an explicit invariant rational section `R_e` with
`Q R_e=I` and `M_eR_e=R_eC`; its numerator and denominator degrees are at
most seven and four.  The quotient block has determinant one.  The uniform
bottom covectors annihilate `G_(B-1)^(-1)R_4` identically, while the exact top
four-plane projects onto the full quotient for every checked `5<=B<=12`.
Thus the apparent expanding vector eigenvalue is paired with its reciprocal
inside the full quotient two-area.  The remaining object is a Grassmann
graph potential on the vertical kernel two-plane, not a vector cone.  See
`T2-QUOTIENT-GRASSMANN-POTENTIAL.md`.

The proposed weighted kernel coordinates have now been audited exactly.  They
give `Nhat_e=eA_1+A_0+O(e^(-1))` with a rank-two square-zero leading shear,
but `wedge^2 A_1` is nonzero and
`||wedge^2 Nhat_e||_2=Theta(e^2)`.  Two adjacent steps retain a nonzero
`Theta(e)` nilpotent term.  Splitting the shear into the `A_0` eigenvalues
`1` and `-5` yields an explicit quadratic unipotent solution of the leading
cohomological equation, yet exact substitution into the complete rational
block produces a rank-one `e^3` lower-Laurent resonance.  Hence weighted
degree successfully diagnoses the coordinate shear but does not close the
metric gate.  The next proof must control the actual vertical two-plane or
the full product, unless a different complete rational moving frame with
polynomial condition is constructed.  This failure certificate does not
exclude all rational frames.  See `T2-WEIGHTED-KERNEL-BLOCK-AUDIT.md`.

The corrected transfer has now been tied exactly to the raw local solve:

```text
M_e=S_(e-2)^(-1)Delta_(e-2)^(-1)Delta_(e-1)S_e.
```

At the genuinely regular-chain point `(j,e)=(2,12)`, corresponding to
`B=7`, its two-step product contains four entries in rows `0,2` and columns
`0,9` with signs `(+,+;-,+)`.  Their exact rational product is negative.
This `2 x 2` sign-cycle is invariant
under arbitrary left and right diagonal sign gauges, so no such gauge can
make even this single two-step matrix entrywise positive.  Three-step
products have one stable left/right outer sign on all 25 legal segments
through `B=15`; the proposed all-parameter statement is reduced to 100
bivariate coefficient checks but remains unproved after exact expansions
timed out.  More decisively, at the first legal segment `(B,j,e)=(9,2,16)`
the sign-gauged matrix is entrywise positive while its second compound has
`1210` positive and `815` negative minors and its fourth compound has `21871`
positive and `22229` negative minors.  The left and right sign vectors also
differ, and the number of ordinary steps on either side of the defect is not
fixed modulo three.  Thus three-step entry positivity, even if later proved,
would neither iterate one cone nor transport the actual four-/two-plane
states.  See `T2-THREESTEP-SIGNED-POSITIVITY.md`.

The final primitive Plucker pairing has now been computed exactly for
`4<=B<=22`; it is nonzero throughout and has one sign for `B>=5`.  This is
still bounded evidence.  Modular full-rank certificates at three independent
primes exclude step-one polynomial recurrences through orders `1,...,6` with
degree frontiers `8,4,3,2,1,0`, and parity-separated recurrences through
orders `1,2,3` with degree frontiers `3,1,0`.  Thus a blind low-degree rational
ratio or low-order P-recursive guess is now a certified failed route on the
whole sampled window, not a route to uniform closure.  The useful next object
is the unnormalized boundary-minor cluster together with its two primitive
contents, or a direct separation theorem for the transported two-plane and
bottom kernel.  See `T2-CLOSURE-RECURRENCE-AUDIT.md`.

### T3. Primitive Hasse--Smith content

The old minimal-window formulation is false: at
`(A,B,L,K,q)=(2,2,6,3,1)` the exact primitive index is `216`, which does not
divide `A!(B!)^2=8`.  Increasing only the node count does not repair it.

Use instead the conservative, budget-compatible window

```text
L=2(B+1),
K>=2A+2B+2,
q>=max(1,floor(A/2)),
```

and prove for the selected rank-one quotient that the primitive index divides
`A!(B!)^2`.  The proved identity

```text
(mJ-partial_U)(A_U^m J^k v)=mS(A_U^m J^k v)
```

turns interpolation in `2^S` into Newton interpolation in the integral
spectrum `S=0,...,B`.  The sole remaining arithmetic step is a truncated
Toeplitz mapping-cone homotopy showing that only two endpoint torsion groups
remain.  The derivative lattice itself has cokernel exponent
`lcm(1,...,q)`, not `q!`.

The formal-adjoint rectangle recurrence is now proved:

```text
<T_m lambda,U^h c_(m,k)>
 =m<lambda,U^h c_(m,k+1)>+h<lambda,U^(h-1)c_(m,k)>,
T_m=mS^*+partial_U^*.
```

It gives one `B!` color factor and one `A!` ordinary-jet factor on the
constant associated graded.  It does not yet lift through the upper `U`
endpoint.  A sequential lift is impossible in the target range: after color
separation, the single-color Ferrers module first reaches full rank with
`A+1` nodes (verified exactly through `A=6`; the smallest failure is rank
`8/9` for `A=2,q=1` with two nodes).  Since `L=2(B+1)` can be much smaller,
the missing proof must couple color and node elimination in one block
mapping cone.

The coupled analysis now gives the adjacent curved-square identities

```text
T_(m+1)-T_m=S^*,
D_m=T_m-mJ^*=partial_U^*-mN^*,
D_(m+1)-D_m=-N^*.
```

It also proves the general-`B` top-jet flat endpoint lemma.  For
`T=S+R`, `R e_(j,t)=(t+1)e_(j,t+1)`, and
`Q_J(X)=product_(ell!=J)(X-ell)`, color selection contributes
`J!(B-J)!`, which divides `B!`.  In fact the positive-degree tail costs no
second factorial: since `S` and `R` commute,
`Q_J(S+R)-Q_J(S)=R P_J(S,R)` with integral `P_J`, so that tail is already an
integral `R`-boundary.  Any second `B!` visible in the full problem must arise
only when this special boundary is transported through curvature and glued
back into the finite `k` window.  A unimodular binomial difference on
consecutive nodes replaces the rational `D`-twist by integral coordinates;
at `p=2` the positive-color diagonal entries
`2^j-1` are units, so the apparent `B(B+1)` 2-adic width was a coordinate
artifact.

For `B=1`, integral Hermite CRT already proves the full local statement: for
every `A` and target derivative `d`, the primitive index is exactly `d!`
once `K>=2A+2`.  For general `B`, the remaining T3 gate is narrower: lift the
curved-square reduction to the saturated filtered quotient in the finite
`(L,K,q)` rectangle and control leakage through the last `k` layers.  The
methodological asset is integral boundary extraction in unimodular local
coordinates, together with a precise localization of any extra factorial to
the curved finite-window gluing step; the failed alternatives are rational
diagonal normalization and sequential Ferrers generation.

The abstract filtered endpoint Smith problem is now also closed.  The
ordinary-jet cokernel has the exact filtration sequence

```text
0 -> W_</(I intersect W_<) -> W/I -> W_top/pi(I) -> 0,
```

and the curvature contraction `N^*h=A!(1-pi_top)` pays one shared `A!`.
Finite-translation leakage lies in the factorial coefficient lattice, so it
does not introduce a second ordinary-jet factorial.  In falling-factorial
color coordinates, the endpoint evaluation matrix has

```text
SNF(E_B)=diag(0!,1!,...,B!).
```

Consequently every two-level endpoint matrix

```text
[ I tensor E_B    X
  0               I tensor E_B ]
```

has cokernel exponent dividing `(B!)^2` for arbitrary integral `X`, independent
of the number of endpoint bands.  Combined with the shared ordinary factor,
the abstract endpoint complex has exactly the budget `A!(B!)^2`.

The remaining T3 theorem is now an integral identification, not a Smith
estimate: using the original unimodular consecutive-node columns, identify
the actual finite `(L,K,q)` relative endpoint map with this two-level filtered
complex and prove that every correction stays inside `k<K` and `h<=q`.

The pure finite-translation write map has now been identified integrally.
Its color coefficients are integer combinations of `j^d`, hence of
`(j)_s`, so its diagonal color blocks factor through `E_B`.  Moreover the
safe finite-difference word

```text
sum_(i=0)^s (-1)^(s-i) binom(s,i) T_(a+i)^s = s!(S^*)^s
```

uses at most `s<=B` additional `k` layers and only lowers `h`.  Thus the
required horizon is preserved for pure translation words.  There is also a
genuine integral lift of one diagonal endpoint layer:

```text
(J)_s=sum_(k=0)^s signedStirling1(s,k)J^k,
```

formed from node-zero columns.  It preserves the `N`-filtration and has
associated-graded write matrix exactly `E_B`.

The full identification cannot be inferred from this.  The minimal remaining
class is the cross-node transport mismatch

```text
Xi_(m,k,h)=S(A_U^m J^k v U^h).
```

Exact finite cokernels give orders `4` at `(A,B,m,k,h)=(2,3,0,0,1)` and `8`
at `(3,3,0,0,1)`.  These fit the total `A!(B!)^2` budget but do not lie in a
single `B!` endpoint quotient.  Equally, conjugating the central color
operator by the falling-evaluation matrix is neither integral nor triangular:
already for `B=2`, `E_B^(-1)C_0E_B` has entries `7/6,-1/3,-3/4` on both sides
of the diagonal.  Therefore the rational Vandermonde/`C_0` chart is a banned
shortcut.  The remaining theorem must reduce every `Xi` directly in the
unimodular consecutive-node basis to the two Stirling endpoint layers plus a
filtration-raising integral map.

That reduction now has an exact consecutive-node recurrence.  With
`E=A_U-I`, set

```text
d_(s,k,h)=U^h E^s J^k v,       Xi_(s,k,h)=S d_(s,k,h).
```

Then

```text
partial_U d_s=h d_(s,h-1)+sN(d_s+d_(s-1)),
s Xi_s=s d_(s,k+1,h)-partial_U d_s+h d_(s,h-1)
       +s d_(s-1,k+1,h)-s Xi_(s-1,k,h),
Xi_0=d_(0,k+1,h)-N d_(0,k,h).
```

Thus the curved class descends through difference levels `s=B,...,1` with
diagonal weights `1,...,B`, paying exactly one `B!`; the base class is an
allowed node-zero column plus a strictly filtration-raising `N` remainder.
The recurrence uses at most `B` spare `k` layers and never raises `h`, so it
stays in the conservative window.  The two apparent chain compatibilities
are now closed below: all iterated derivative terms assemble into the same
flat endpoint copy, and every `N` remainder contracts with the already-
budgeted single `A!` rather than creating a second ordinary-jet factor.

The horizontal part itself is now sharper.  Writing its recurrence as

```text
s(Xi_s+Xi_(s-1))=b_s,
```

gives a bidiagonal presentation with diagonal `1,...,B`; its cokernel
exponent is only `lcm(1,...,B)`, hence divides `B!`.  Equivalently,

```text
s! Xi_s=(-1)^s s! Xi_0
  +sum_(r=1)^s (-1)^(s-r)(s!/r)b_r.
```

Thus iterating the derivative terms does not repeat endpoint factors.  The
landing chain map is explicit.  Projection to the top ordinary-jet row
commutes with both `S^*` and `partial_U^*`, so the Newton derivative sum is
one flat boundary `R P_J(S,R)pi(w)`.  The oriented homotopy
`N^*h=A!(1-pi_top)` contracts all positive-jet remainders with that same
single `A!`.  Finally, in the original consecutive-node lattice,

```text
Delta_s(m c_(m,k))=s(d_(s,k)+d_(s-1,k)),
```

so the last-`k` truncation commutator is exactly the two `k+1` terms in the
horizontal recurrence.  The Pascal difference basis is unit lower
triangular and the fixed adjoint sign is absorbed by multiplying one endpoint
generator by `-1`.  Hence this is an integral presentation of the finite
rectangle, not a rational comparison.  The resulting three-level upper-
triangular endpoint complex has diagonal blocks `diag(1,...,B)`, `E_B`, and
the single `A!` contraction.  Therefore the conservative T3 theorem is
proved: whenever `rank M_tau=rank B_tau+1`,

```text
a_tau divides A!(B!)^2
```

for `L=2(B+1)`, `K>=2A+2B+2`, and
`q>=max(1,floor(A/2))`.

### Common endpoint basis

The endpoint write vector has exact color dependence

```text
(u_j)_r=(-1)^(A-r)binom(A+1,r)j^(A+1-r).
```

The Stirling change `j^k=sum_s S(k,s)(j)_s` is integral unit triangular,
as is its inverse, and both have logarithmic height `O(A log(A+2))` on the
relevant bands.  Thus power-ordered endpoint bands can be changed
unimodularly to falling-factorial color bands within the T2 budget.  In that
basis, evaluation at `j=0,...,B` is the matrix `E_B` used by T3.

This gives a single candidate block order for all three gates.  What is not
yet proved is that the remaining moving-mode and Duhamel factors preserve it;
small-rank patterns must also be truncated by the available endpoint-column
capacity.  In particular, power--falling triangularity controls scalar
translation polynomials but not the non-scalar central color transport.  The
exact basis theorem and its height/Smith ledgers are recorded in
`POWER-FALLING-ENDPOINT-BASIS.md`, while the cross-node obstruction and the
failed `C_0` conjugation are recorded in `T3-PRIMITIVE-HASSE-SMITH.md`.

### T4. Saturated quotient-slope transfer

Insert T1--T3 into

```text
Q_E = Phi_E^(-1)(Z*1)/ker(Phi_E)
```

and prove a subcritical adjacent primitive-Pluecker ratio.  This is where the
RH finite-place/archimedean/slope ledger becomes an actual Schanuel tool.

Even a complete curve version is not yet the full Schanuel conjecture.  Roy's
criterion for `ell` logarithms allows a hypothetical relation prime of any
dimension `d<ell`.  The endpoint/certificate theorem must therefore be
promoted from the present two-logarithm curve pressure test to orbit-jet
Macaulay maps over arbitrary relation varieties, with a bound independent of
their bulk Hilbert rank.  Iteratively cutting to a curve is not legitimate:
it introduces coefficient fields and heights not controlled over `Q`.
Accordingly the full T4 gate contains both the rank-one quotient-slope bound
and this uniform higher-dimensional globalization.

The dimension-independent linear-algebra layer is now explicit.  For a
prime relation ideal `p`, first use the saturated filtered coordinate lattice

```text
R_n^sat=span_Q(im(Z[X]_(<=n)->R_Q)) intersect
        Z[X]/(p_Q intersect Z[X]),
```

not the possibly unsaturated raw low-degree image.  The orbit-jet Macaulay
map is then defined between direct sums of these lattices.  For a primitive
certificate target `C` of rank `t`, with adapted row matrices
`A=[B;C_0]`, the certificate quotient satisfies the exact formula

```text
covol(Q_C)=covol(L_B)/covol(L_A)
           =||pl_prim(B)||_2/||pl_prim(A)||_2.
```

This formula, its saturated-flag telescoping, and fixed-target monotonicity
under adding orbit-jet columns are independent of the relation-variety
dimension.  In particular, an arbitrary-dimensional relation variety still
has a rank-one certificate quotient when the target is `Z*1`; dimension only
enlarges the Hilbert bulk.

The remaining T4 theorem is filtered adjacent cancellation in that saturated
coordinate ring: the two row lattices must have identical strict bulk graded
pieces, with mapping cone supported only on the rank-`t` certificate boundary
and bounded orbit/jet endpoints.  Only then can the primitive exterior ratio
avoid a factor `rank R_T^sat=Theta_p(T^d)`.  Curve cutting is not a substitute,
because without a separate metrized base-change theorem it introduces
uncontrolled coefficient fields, Bezout degree-times-height, saturation
content, and orbit/derivation mismatch.

An abstract dimension-free cancellation lemma is now proved.  Over each DVR,
write the adjacent maps as `A:F->W` and `B=pi A:F->W/C`, with `C` the
primitive certificate line.  If `C` is a pure filtered boundary summand, both
Rees images are saturated in the Rees parameter, and the two maps admit the
same filtered unimodular elimination of every bulk block, then the common
bulk is a direct sum of contractible unit complexes

```text
[U_i --1--> U_i].
```

These blocks contribute neither local cokernel length nor adelic determinant
norm.  The certificate index and primitive Pluecker ratio are represented
entirely by the bounded endpoint comparison, plus one controlled structural
divisor.  The associated long exact sequence gives

```text
length(C/Q)=length(coker A)-length(coker B),
```

while the based determinant line gives the archimedean cancellation.  The
ordinary unbased comparison cone is quasi-isomorphic to the free line `C`;
its torsion homology is not the certificate index.  What remains for T4 is
to verify Rees saturation and common filtered unit pivots for the actual
orbit-jet Macaulay maps.

For one orbit direction this verification has an exact conditional
criterion.  Strictness is equivalent to the orbit jets being a filtered
standard basis,

```text
in_F((q_0,...,q_K))=(in_F q_0,...,in_F q_K),
```

including the truncated multiplier module.  It follows from a monic Rees
module Groebner basis with free standard monomials.  If, after one structural
localization, the relation ring also has a monic filtered Noether basis, the
orbit leading symbol is noncharacteristic and transverse-linear, both
adjacent maps use the same pivot order, and the windows are order ideals,
then transverse monomials merely replicate one contractible orbit block.
This verifies the common-bulk conditions in arbitrary dimension.

These hypotheses are not automatic for a prime relation ideal.  For example,
the domain `Q[X,Y]/(X-Y^2)` has a total-degree degeneration
`Q[X,Y]/(Y^2)`, where the orbit symbol can lose its regular pivot.  Thus full
T4 still requires either a low-height monic Rees/Noether position which is
noncharacteristic for the fixed Roy orbit, or a multi-direction contraction
which bypasses that chart.  Primeness, normality, or Cohen--Macaulayness alone
does not close this gate.

The reachability audit shows that this is a genuine obstruction, not merely
a missing generic-coordinate argument.  For

```text
R=Q[X,Y]/(XY-1),       fixed orbit coordinate L=X,
```

the ring `Q[X,X^(-1)]` is not finite over `Q[X]`, and every positive finite-
piece weight degeneration has associated graded ring `Q[X,Y]/(XY)`, where
`X` is a zero divisor.  No change of term order preserving the fixed orbit
direction repairs the one-direction criterion.

There are therefore three T4 regimes: a favorable constrained Noether chart;
a normalized Rees defect split into a universal finite-window width plus a
fixed-relation excess; or a genuinely multidirectional packet.  In the last
regime the direction symbols
must cover every projective associated component,

```text
V_+(in(p),sigma_1,...,sigma_s)=empty,
```

so their Koszul/Cech complex is exact on the bulk and leaves homology only at
the certificate/endpoints.  The hyperbola needs both `X` and `Y`.  Hence the
next full-Schanuel audit must prove that Roy's available orbit directions
supply such a cover with uniform height and bounded Rees defect; otherwise
the one-direction T4 route cannot handle arbitrary relation primes.

The projective-support half of that audit is now closed by the actual Roy
packet.  Roy's box already contains every axis node `m=e_j` and the invariant
jets of `D=partial_Z+W partial_W`.  If

```text
P(Z,W)=sum_(i=0)^a p_i(W)Z^i,       deg p_a=b,
```

then the top additive symbol at the `j`-th axis node is

```text
sigma_(j,k)=(J^k p_a)(A_j)Y_j^a,    J=W partial_W, 0<=k<=b.
```

The Euler--Vandermonde matrix `(r^k w^r)_(0<=k,r<=b)` has determinant
`w^(b(b+1)/2) product_(r<s)(s-r)`, so
`p_a,Jp_a,...,J^b p_a` have no common torus zero.  Hence every `Y_j^a`
lies in the radical of the axis-symbol ideal and

```text
V_+(in(p), all sigma_(j,k))=empty
```

on the relative additive `Proj`, for every relation prime `p`.  Coordinate
multipliers alone do not remove orbit-jet basepoints; the correct rational
bulk packet is **axis orbit jets plus coordinate Koszul multipliers**.  It
uses only the existing `ell(B+1)` Roy subpacket, has Koszul length `ell`, and
adds only fixed-`ell` degree shifts and subcritical height costs.

This is not yet the integral T4 theorem.  The rational common bulk
contraction must still be lifted to one integral Rees-strict chain map for
the adjacent lattices.  A fixed relation prime alone does **not** make the
total Rees saturation exponent `O_p(1)`: already for `p=0` and
`q_1=x^n,q_2=x^n+1`, homogenization gives `(x^n,x^n+z^n)` and requires
`z^n`.  The correct normalization separates the growing universal window
from the fixed relation excess.

After localizing a coefficient chart and the Euler--Vandermonde divisor,
write the fixed associated-graded relation model as a graded
`S_p=B_p[Y_1,...,Y_ell]`-module `G_p`, and let `beta_p` be the largest shift
in one fixed finite graded free resolution.  Koszul homology is

```text
Tor_u^(S_p)(S_p/(Y_1^a,...,Y_ell^a),G_p),
```

and vanishes above degree `beta_p+ell(a-1)`.  Therefore

```text
total Rees width <= ell(a-1)+1 + beta_p,
universal window = O(ell A),
additional relation excess = beta_p=O_p(1).
```

This proves the bounded-excess relation lemma and preserves the Roy budget
because `ell` is fixed and `t_0<u`.  At this stage the four components to be
glued into one primitive adjacent presentation were coefficient content,
Euler--Vandermonde content, the fixed relation resolution, and finite-window
commutators.  The next step closes the first two globally and packages the
third; the lower-filtered/window lift remains open.

The coefficient-chart and Euler parts of that gluing are now proved.  Write
the top coefficient row as `a=g_a bar(a)` with `bar(a)` primitive.  The global
augmented Koszul complex on the entries of `bar(a)` replaces every local
coefficient chart by one split based integral complex; chart transition
denominators therefore do not multiply, and at most one primitive row norm
can survive at the endpoint.  For the Euler selector

```text
V_b=(r^k)_(0<=k,r<=b),
SNF(V_b)=diag(0!,1!,...,b!).
```

The Smith exponent is `e_b=b!`, including after taking the direct sum over
all `ell` axes.  Thus the relevant rank-one cost is
`log(b!)=O(B log B)`, not the full determinant cost
`log product_(k<=b)k!=O(B^2 log B)`.

Keeping the coefficient Koszul complex, Euler cones, fixed relation
resolution, `Y`-Koszul complex and finite Rees window inside one based total
complex gives a common bulk `N`.  In the adjacent comparison it contributes
`Cone(id_N)`, integrally contractible with torsion one regardless of its
internal differential.  Under an additional split relation-endpoint
condition, the rank-one endpoint divisor is only

```text
D_endpoint=g_a b! D_p D_fixed,
```

one copy, never a chart, axis or Hilbert-rank power.  Without that splitting,
the relation factor may acquire a power along the additive filtration; the
general bound is stated below.

There is now an exact integral model for one important part of this
statement.  For every coordinate sequence `(V_1,...,V_r)`, the complete
finite rectangular Koszul complex is the signed tensor product of split
one-coordinate complexes.  Consequently its higher integral homology
vanishes, `H_0` is saturated, and every nonzero Smith factor of every
differential is `1`.  Thus a complete coordinate relation block contributes
exactly

```text
D_coordinate-Koszul=1.
```

This is a relation-complex theorem, not an endpoint theorem.  The adjacent
certificate row may still have image ideal `a_N Z` with `a_N>1`; incomplete
rectangles, nonunimodular coordinate changes, arbitrary regular sequences,
arbitrary prime ideals and the returned multiplier/jet faces are also
outside the theorem.  The reusable rule is therefore to cancel a proved
saturated relation complex first, and only then compute the primitive
rank-one certificate on the surviving map.  Charging both would count the
same coordinate faces twice.

The lower-order differential has an exact integral ambient normal form.  If
`D=partial_Z+J`, `J=W partial_W`, `N=z partial_Z`, and
`q_k=D^kP`, `v_k=J^kP`, then on the prolonged jet module

```text
q=T(N)v,
T(N)_(k,r)=binom(k,r)N^(k-r),
T(N)^(-1)=T(-N).
```

Thus mixed lower terms introduce no intrinsic denominator before folding.
They cannot simply be removed after the Macaulay fold: for `P=Z`, the
packets `(P,DP)=(Z,1)` and `(P,JP)=(Z,0)` already differ, and neither
`partial_Z` nor `J` need preserve the relation prime separately.  The final
T4 theorem is therefore the concrete Spencer identity

```text
Fold T(N)-Fold = d h+h d+epsilon_boundary,
```

obtained by telescoping
`partial_Z(mf)-m partial_Z(f)=(partial_Z m)f` over the multiplier/jet
double complex.  The required `epsilon_boundary` may use only the window
faces, the fixed relation-resolution endpoint and the constant certificate
row.

This localized Spencer theorem is now proved.  Above the relation/Koszul
regularity cutoff, the normalized symbol complex is a bounded acyclic
complex of projectives after one localization, hence has a
degree-preserving contraction `h_0`.  The actual lower Roy differential is
lifted recursively on the fixed free resolution and strictly lowers the
additive filtration.  Homological perturbation therefore gives the finite
Neumann contraction

```text
h_infty=h_0(1+delta h_0)^(-1).
```

For a rectangular multiplier/jet window, direct truncation gives

```text
epsilon_T=P_T[d(1-Q_T)h_infty+h_infty(1-Q_T)d]I_T,
```

which factors through exactly the four multiplier/jet faces.  Thus the full
lower-order differential creates no new interior Rees support and no new
prime outside `g_a b! D_p D_fixed`.

One-copy relation control is false in general.  For the fixed prime relation
`(Y-q)`, the associated graded quotient has no growing defect, but the
filtered endpoint `Y^a=q^a` has cokernel exponent `q^a`.  Hence a fixed
relation can require `D_p^(a+O_p(1))`; this rank-one example cannot be cured
by common-bulk cancellation.  The correct arbitrary-prime estimate is

```text
log finite endpoint
 <= log g_a + log(b!) + O_p(A) + fixed costs.
```

It is sharp in general, still has no Hilbert-rank multiplier, and remains
subcritical because `t_0<u`.  A one-copy `D_p` refinement is available only
when the relation endpoint filtration splits over every DVR (equivalently,
the relevant Bockstein maps vanish or the full endpoint is already killed by
`D_p`).

Under BIR-1--BIR-7, the final integral audit is closed without using
denominators from the localized homotopy.  Put the constant row, low strands, four window faces,
relation/Euler cells, and the supports of their forward differentials into
endpoint subcomplexes `E_A,E_B`.  Forward closure adds only an
`O(ell A+B)+O_p(1)` halo.  The quotient is the same original integral based
complex `N` on both sides:

```text
0 -> E_A -> K_A -> N -> 0,
0 -> E_B -> K_B -> N -> 0.
```

Thus `N` cancels integrally in the determinant line.  A relation-filtration
spectral sequence of length
`L_p<=ell(a-1)+beta_p+O_p(1)` gives the general exponent

```text
D_T4=g_a * b! * D_fixed * D_p^L_p.
```

Therefore the **T4 primitive integral adjacent presentation and its
finite-place ledger are closed conditionally on BIR-1--BIR-7**.  Their
applicability to every arbitrary fixed relation prime remains open by
`T4-BIR-APPLICABILITY-AUDIT.md`.  A non-coordinate positive result is now
available for the weighted monic triangular tangent (WMTT) class: compatible
weight strands give saturated integral Koszul windows, the explicit tangent
Roy connection supplies the lower-filtered lift, and the relation endpoint is
zero.  This proves relative IFA stability for that class, not arbitrary-prime
BIR applicability; for a general prime the first missing object is still the
per-window `F_raw -> F_sat` inclusion and its Smith ledger.  What remains
is not merely an abstract archimedean inequality.  One must identify this
finite-place endpoint with the T2 structured system, its metric, its primitive
constant coordinate, and its descended Roy evaluation on one and the same
rank-one quotient, then insert that common object into the contradiction.

The remaining metric theorem has an exact rank-one reformulation.  If the
adjacent endpoint matrix is `A=[B;c]` and `e` is the constant-certificate
coordinate, then Schur complement and saturation give

```text
||pl_prim(B)||/||pl_prim(A)||
 = [Delta(A)/Delta(B)] sqrt(e^T(A A^T)^(-1)e).
```

Thus the T4 finite content ratio and the T2 leverage are precisely the
finite and archimedean factors of the same abstract quotient.  The remaining
theorem is to identify the based four-face/constant-row endpoint with the T2
structured system in the same balanced metric, with isometric or
subcritically conditioned basis changes.  This is not currently an equality
of known objects: T4 uses truncation-face cells tensored with a relation
resolution, while T2 uses color translation defects, two spectral windows
and selected falling classes.  Concrete chain maps `Theta_X,Theta_Y` must
identify the primitive constant class with the same T2 target coordinate,
descend through both quotients, account for every Smith factor and control
the pullback Gram matrices.  Once that theorem is proved, taking a separate
determinant over all boundary rows would be a double charge.  The abstract
identity is in `T2-T4-SCHUR-COMPLEMENT-BRIDGE.md`; the eight concrete
obligations are in `T2-T4-ENDPOINT-IDENTIFICATION.md`.

This common-object requirement is recorded by the interface

```text
CommonRoyCertificate(p,N):
  one integral map Phi_N and primitive constant target;
  one rank-one quotient Q_N and positive image generator a_N;
  the T4 finite divisor and T2 metric on that same quotient;
  one descended evaluation functional using only Roy-small columns.
```

The T1, T3, and T4 suppliers do not yet feed this consumer merely because
their separate bounds are subcritical.  Coordinate Koszul saturation also
only removes a relation-complex Smith charge; it does not force `a_N=1`.
Accordingly Gate I remains open at the same-object lattice/metric/evaluation
interface.  Conditional on this interface, the final product-formula budget
is formal.  The detailed audit is `ROY-PRODUCT-FORMULA-ASSEMBLY-AUDIT.md`.

## 6. Roy budget check

For the current representative exponents

```text
A ~ N^1.2,  B ~ N^0.6,
available nodes ~ N^0.66,
available jets ~ N^1.28,
multiplier cutoff ~ N^1.225,
smallness exponent u ~ 1.35,
```

the constant-factor packet is compatible with both discrete resources:

```text
L=2(B+1)=N^(0.6+o(1)) < N^0.66,
K=2A+2B+2=N^(1.2+o(1)) < N^1.28,
q=O(A)=N^(1.2+o(1)) < N^1.225.
```

Every term in the proposed archimedean bound has exponent at most `1.2`:

```text
A log A, A log B, B^2 log B, L^2 = N^(1.2+o(1)) < N^1.35.
```

The proved conservative T3 divisor and the general fixed-relation endpoint
cost only

```text
log(A!)+2log(B!)+O_p(A)=N^(1.2+o(1)) < N^1.35.
```

Therefore the corrected package remains strictly subcritical.  T1 rational
filtered surjectivity and the conservative T3 finite-place theorem are now
closed.  It is not yet a Schanuel proof: T2 still lacks the global balanced
inverse theorem.  T4's finite-place presentation is closed only under
BIR-1--BIR-7, whose arbitrary fixed-prime applicability remains open; WMTT
and supplied-connection resolutions are proved subclasses, not a replacement
for that quantifier.  Its
endpoint must additionally be identified with T2 and the Roy evaluation as one
`CommonRoyCertificate`; a separate archimedean estimate on an abstractly
isomorphic quotient is insufficient.

This cannot be repaired by retuning Roy's admissible parameters.  If

```text
h=max(1,t0,2t1)<min(s0,2s1),
max(s0,s1+t1)<u<(1+t0+t1)/2,
```

then necessarily `s0<u<t0+t1`.  Hence an `O(AB)` direct-killer cost exceeds
both the available jet exponent and the smallness exponent throughout the
entire admissible region.  Multi-generator compression is structurally
necessary, not an artifact of the representative numerical exponents.

## 7. Decision

The toolchain has advanced from an unspecified determinant problem to proved
T1 rational filtered solvability, a conservative T3 finite-place theorem,
and a dimension-free BIR-conditional T4 primitive finite-place adjacent
theorem with a subcritical relation endpoint.  Arbitrary fixed-prime BIR
applicability remains open, although WMTT relation extensions and
supplied-connection lower lifts now form a strictly larger proved class than
the coordinate prototypes.  It is not yet mature enough to claim
a Schanuel proof.  The immediate mathematical priorities are the remaining
T2 balanced-inverse/closure problem and the concrete T2--T4
CommonRoyCertificate identification, including the constant class, pullback
metric, descended evaluation, and Roy-small column set.  The ledgers remain
separate: polynomial solvability, archimedean conditioning, primitive finite
content, and evaluation descent do not imply one another.

The RH methodology work remains open as a whole-proof research program.  The
new comprehensive map records its present architecture and tools, while its
explicit audit boundary prevents kernel verification from being misstated as
a completed line-by-line semantic reconstruction.
