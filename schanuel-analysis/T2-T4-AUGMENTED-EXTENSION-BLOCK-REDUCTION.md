# T2--T4 augmented extension-block reduction

Date: 2026-11-25

## 1. Purpose

The missing endpoint comparison is not an unspecified isomorphism after the
already proved relation-free Spencer bridge.  It is one integral extension
class.  This note isolates that class and gives the exact quantitative
criterion which constructs the required based chain equivalence.

No claim is made here that the extension class vanishes for the actual Roy
endpoint.  In particular, equality of ranks, Smith exponents, or determinant
lines does not imply the criterion below.

## 2. Core transport already available

On the relation-free orbit--jet block the existing maps are explicit:

```text
mixed packet --Theta_X--> pure Euler packet = Phi_q,
polynomial target --Delta V_0--> central jet target,
1 |-> e_(0,0).
```

Here `Theta_X` is integral unitriangular, and `Delta V_0` transports the
target and the primitive constant together.  The latter has intrinsic cost
one on the rank-one certificate line.  If ambient coordinates are retained,
the proved conservative cost of all core changes is

```text
H_core(N)
 =O(A log(A+2)+A log(B+2)+B^2 log(B+2)+L^2).        (2.1)
```

This includes the Spencer, power/falling, central-frame, factorial, and
fixed spectral changes already listed in the endpoint basis ledger.  Roy's
strict parameter inequalities make (2.1) `o(N^u)`.

The natural stabilization is the total complex of the raw analytic map with
the fixed relation resolution,

```text
Tot(Phi_q tensor C_rel),                              (2.1a)
```

rather than a map sending every relation cell into an unrelated T2 row.
The Spencer source transport acts as `Theta_X tensor id` in every resolution
degree.  This is a block-diagonal repetition, so its induced `1`-norm is the
norm of `Theta_X`; it is not raised to a Betti or Hilbert rank.  The
augmentation `id tensor rho` sends degree-zero homology to the actual
relation quotient and carries `1 tensor 1` to the primitive constant.

The recursive lower-order lift is a strictly lower-filtration perturbation
of (2.1a).  Forward closure retains its noncontractible relation and window
endpoint.  Cancelling only the literally common based tensor bulk then
produces (2.2).  This explains why stabilization is legitimate while direct
identification of relation cells with the original two T2 windows is not.

Transport the actual T4 residual endpoint through these proved core maps,
but do not discard the relation/Euler/four-face cells.  Stabilize the raw
orbit--jet endpoint by those same based cells.  In the resulting source and
target decompositions the two-term endpoint differential has the form

```text
             X_raw       X_ext
          +---------------------+
Y_raw     |   P_N          C_N  |
Y_ext     |    0           R_N  |
          +---------------------+.                         (2.2)
```

`P_N` is the active raw orbit--jet matrix (with its constant row), `R_N` is
the signed relation/Euler/four-face endpoint block, and `C_N` is the sole
remaining coupling.  Forward closure gives (2.2): the common interior bulk
has already cancelled as `Cone(id)`, while the extension cells are closed
under their forward differential.  Formula (2.2) is a block presentation,
not a claim that `R_N` is contractible or has unit Smith factors.

## 3. Exact extension equation

Let

```text
D_N=[ P_N  C_N ; 0  R_N ].                            (3.1)
```

For integral matrices `X_N:X_ext->X_raw` and
`Y_N:Y_ext->Y_raw`, define based unitriangular maps

```text
V_N=[ I  -X_N ; 0  I ],
U_N=[ I  -Y_N ; 0  I ].                               (3.2)
```

Direct multiplication gives

```text
U_N D_N V_N
 =[ P_N  C_N-P_N X_N-Y_N R_N ; 0 R_N ].               (3.3)
```

Consequently the endpoint extension splits by an integral based chain
equivalence if and only if

```text
C_N=P_N X_N+Y_N R_N.                                  (3.4)
```

Equivalently, `[C_N]` must vanish in the integral cokernel of

```text
delta_N: Hom_Z(X_ext,X_raw) direct_sum Hom_Z(Y_ext,Y_raw)
          -> Hom_Z(X_ext,Y_raw),
(X,Y) |-> P_N X+Y R_N.                                (3.5)
```

Thus the unresolved object is an explicit integral `Ext^1`/chain-homotopy
class, not the full Hilbert bulk.  Equation (3.4) is decidable by one Smith
normal-form computation on the Kronecker matrix of (3.5).

For the general nonsplit relation endpoint, integral vanishing is stronger
than needed and can be false.  Let `D_fin(N)` be the finite endpoint exponent
already charged by T4.  The exact denominator-aware replacement is

```text
D_fin C_N=P_N X'_N+Y'_N R_N                         (3.6)
```

with integral `X'_N,Y'_N`.  Then (3.4) holds over `Q` with
`X_N=X'_N/D_fin`, `Y_N=Y'_N/D_fin`.  Equation (3.6) says precisely that the
extension class in (3.5) is killed by the already recorded finite exponent;
it does not silently assert an integral splitting.  No new finite factor is
allowed here: the denominator must divide the same
`g_a b! D_fixed D_p^L_p` already present in the adjacent Smith ledger.

### 3.1 The finite exponent kills the extension class

There is a general based-complex lemma which closes the existence part of
(3.6).  Let `E_bullet` be a bounded complex of finite free abelian groups,
assume `H(E_bullet) tensor Q=0`, and suppose the exponent of every integral
homology group divides `D`.  Then there is an integral degree-one map `h_D`
such that

```text
d_E h_D+h_D d_E=D id_E.                              (3.7)
```

Indeed, over the PID `Z`, a bounded finite free complex is chain equivalent
to a direct sum of elementary two-term Smith complexes
`[Z --s--> Z]`, contractible unit blocks, and its free homology.  Rational
acyclicity removes the last summands.  On an `s`-block, `s|D` and the scalar
homotopy `D/s` proves (3.7).  Transporting the direct-sum homotopy back gives
the asserted integral map.  This is an existence theorem; Smith transport
can have large archimedean height.

Regard `C_N` as the degree-one cocycle defining the extension of the raw
complex by the nonconstant endpoint complex `E_N`.  The Hom-complex identity
and (3.7) give, with the standard totalization sign,

```text
D[C_N]=[C_N(d_E h_D+h_D d_E)]=0.                     (3.8)
```

Thus (3.6) follows with `D=D_fin` whenever `R_N` is precisely the complete
nonconstant endpoint complex, is rationally acyclic, and its homology
exponent is the already proved T4 endpoint exponent.  This identifies the
Bockstein/face exponent with the extension class; it is not an inference
from unrelated Smith data.

In the two-term square case the formula is explicit:

```text
h_D=D R_N^(-1) in Mat_Z,
Y'_N=C_N h_D,       X'_N=0,
Y'_N R_N=D C_N.                                     (3.9)
```

The evaluation chain identity
`lambda_raw C_N+lambda_ext R_N=0`, multiplied on the right by `h_D`, gives
`lambda_raw Y'_N+D lambda_ext=0`; hence (4.3) is automatic.  For a
multidegree endpoint, the same statement follows by composition with the
labelled contraction (3.7).

For every actual T4 endpoint which satisfies the BIR/FFR hypotheses, removal
of the primitive constant leaves precisely such a rationally acyclic
nonconstant endpoint and its homology exponent divides `D_fin`.  Under that
instantiated decomposition, (3.7)--(3.9) close algebraic existence of the
controlled isogeny.  The current arbitrary-fixed-prime construction has not
yet emitted this complete `R_N` in the comparison bases, and the abstract
theorem does not bound `h_D` there.

## 4. Constant and evaluation augmentation

Let `e in Y_raw` be the standard constant coordinate and let
`lambda_raw:Y_raw->C`, `lambda_ext:Y_ext->C` be the evaluation rows.  The
actual T4 evaluation supplies

```text
lambda_raw P_N x+lambda_raw C_N z+lambda_ext R_N z
```

on a source vector `(x,z)`.  The relation/boundary augmentation has
`lambda_ext R_N=0`.  A solution of (3.4) is an augmented solution precisely
when

```text
lambda_raw Y_N+lambda_ext=0.                          (4.1)
```

Indeed the transformed evaluation row is
`(lambda_raw,lambda_ext)U_N^(-1)
=(lambda_raw,lambda_raw Y_N+lambda_ext)`.  In the actual forward-closed T4
endpoint the constant is already in `Y_raw`, so the required concrete
conditions are

```text
U_N(e,0)=(e,0),       (lambda_raw,lambda_ext)U_N^(-1)
                      =(lambda_raw,0).                (4.2)
```

They are linear integral constraints on the entries of `Y_N` and can be
adjoined to the Smith system (3.5).  This is stronger than merely knowing
that evaluation kills boundaries.

For the labelled equation (3.6), the integral augmentation constraint is

```text
lambda_raw Y'_N+D_fin lambda_ext=0,                  (4.3)
```

which is exactly (4.1) after division by `D_fin`.

### 4.1 Primitive unit-pair reduction

There is one preliminary reduction which must be performed before applying
(3.1) to the repaired literal T4 face packet.  Let `P:X->Y` be an integral
map, let `E in Y` be primitive, and suppose an integral vector `x_0` satisfies

```text
P x_0=E.                                               (4.4)
```

Then `x_0` is primitive: a factorization `x_0=kx` with `|k|>1` would make
`E=kPx` nonprimitive.  Extend `x_0` and `E` to integral bases of `X` and
`Y`.  In these bases the first column of `P` is `(1,0)^T`.  Subtracting the
integer constant-row entry of every other source column times `x_0` gives
unimodular source and target changes for which

```text
P  ~  [1 0; 0 P_red],
[P|-E] ~ [1 0 -1; 0 P_red 0].                        (4.5)
```

Thus the constant-image ideal is `Z E`, its positive generator is `a=1`,
and the primitive constant pair is a split unit block.  Removing this block
does not create a finite Smith charge.  It also cannot be identified by a
constant-preserving based map with an endpoint whose constant-image ideal is
`a Z E` for `a>1`, because that ideal is invariant under such a diagram.

The reduction is metric-sensitive.  If the source has Gram `G`, the reduced
Gram is the pullback under the displayed unimodular source change followed by
the Schur complement of the unit direction.  The unit Smith factor alone does
not make this cost zero.  Consequently a bounded explicit `x_0` gives a
bounded finite-packet metric change, but an all-window argument must still
record its condition number in `H_ext`.

For the repaired literal B/R packets, the exact preimages have `l1` norms
`171` and `269` and are supported in the `q=1` window, so (4.4)--(4.5) hold
for every `q>=1` with fixed local support.  Their unit consumer must first be
split off.  Only the reduced nonconstant packet may enter `R_N`; the actual
T2 endpoint's independent `3 Z E_T2` consumer remains in `P_N`.  Recombining
them still requires (3.6), the evaluation constraint (4.3), and the Gram
bound (5.6).  This is a reduced-complex bridge, not a direct identification
of the two constant consumers.

## 5. Quantitative bound and Gram distortion

The inverses of (3.2) are obtained by changing the minus signs to plus
signs.  Therefore, in the induced `1`-norm,

```text
||U_N^(+-1)|| <=1+||Y_N||,
||V_N^(+-1)|| <=1+||X_N||.                            (5.1)
```

Let

```text
H_ext(N)=2 log(1+||X_N||_(1->1))
        +2 log(1+||Y_N||_(1->1)).                    (5.2)
```

The complete endpoint change then satisfies

```text
H_change(N)<=H_core(N)+H_ext(N).                      (5.3)
```

The same matrices control the Euclidean pullback Grams because
`cond_2(M)<=sqrt(dim_source dim_target) cond_1(M)`.  Hence polynomial ranks
contribute only logarithmically, and

```text
H_ext(N)=o(N^u)                                      (5.4)
```

simultaneously proves the required bidirectional coordinate bound and the
subcritical Gram distortion.  Under (3.4), (4.2), and (5.4), the stabilized
extension block `R_N` carries its Smith charge exactly once, while the raw
block `P_N` carries the T2 leverage estimate exactly once.

In the denominator-aware case (3.6), use the rational shears in (3.2).  Their
archimedean cost obeys the sharper direct bound

```text
H_ext(N)<=2log(1+||X'_N||_1/D_fin)
          +2log(1+||Y'_N||_1/D_fin),                 (5.5)
```

and may conservatively be bounded by the same expression without dividing
by `D_fin`.  The denominator is a finite-place charge already present in
T4, not an additional analytic loss.  What is still required is a
**constructive Bockstein null-homotopy** proving (3.6) with

```text
log(1+||X'_N||_1)+log(1+||Y'_N||_1)=o(N^u).          (5.6)
```

The labelled-contraction lemma (3.7)--(3.9) identifies the complete
nonconstant endpoint exponent with the class (3.5) and proves (3.6).  The
remaining issue is coefficient height: the abstract Smith transport used in
that lemma gives no bound (5.6) in the original forward-closed bases.

A concrete sufficient height supplier is now transparent.  Suppose the
recursive lift is represented in the stabilized tensor bases by a strictly
filtration-lowering operator `S_N` of depth `L=O_p(A)` and

```text
||S_N||_1 <=(A+B+2)^c_p.                              (5.7)
```

Then `S_N^L=0`, and its finite triangular inverse satisfies

```text
||(1+S_N)^(-1)||_1
 <=sum_(j=0)^(L-1)||S_N||_1^j,
log ||(1+S_N)^(+-1)||_1=O_p(A log(A+B+2))=o(N^u).    (5.8)
```

Thus a polynomial local lift bound plus the already proved filtration depth
would close the archimedean part.  The current recursive-lift argument gives
existence after localization but does not give (5.7).

### 5.1 Constructive labelled perturbation formula

The labelled contraction need not be obtained from a global Smith basis.
Suppose the normalized associated-graded nonconstant endpoint has an
integral local contraction

```text
d_0 h_0+h_0 d_0=D_p id,                              (5.9)
```

Choose the standard normalized Smith contraction, so `h_0^2=0`, and suppose
the actual differential is `d=d_0+delta`, where `delta` strictly lowers
a filtration of length `L`.  Over `Q`, `h_0/D_p` is a contraction of `d_0`.
The finite homological-perturbation series is

```text
h_Q=(h_0/D_p)(1+delta h_0/D_p)^(-1).
```

Multiplication by `D_p^L` gives the integral formula

```text
H_L=sum_(n=0)^(L-1)(-1)^n D_p^(L-1-n)
                         h_0(delta h_0)^n,            (5.10)
d H_L+H_L d=D_p^L id.                                (5.11)
```

Formula (5.11) follows directly from the rational perturbation identity;
every term of (5.10) is integral.  It is the constructive chain-level form
of the Bockstein exponent and uses exactly `D_p^L`, not a determinant power.
Its norm satisfies

```text
log(1+||H_L||_1)
 <=log(L+1)+L[log(D_p+1)+log(1+||h_0||_1)
                         +log(1+||delta||_1)].        (5.12)
```

Consequently, if the fixed-resolution graded contraction and recursive lift
obey

```text
log(1+||h_0||_1)+log(1+||delta||_1)
 =O_p(log(A+B+2)),                                   (5.13)
```

then `L=O_p(A)` gives the required
`log(1+||H_L||_1)=O_p(A log(A+B+2))=o(N^u)`.
The one-copy factors `g_a,b!,D_fixed` belong to the already transported core
and must not be inserted into every perturbation step; (5.9)--(5.13) apply
to the residual fixed-relation block whose graded denominator is `D_p`.

Thus the final quantitative task is local and testable: write `h_0` and
`delta` in the actual normalized forward-closed bases and prove (5.13).

## 6. Same certificate and no repeated finite charge

The controlled isogeny is used only to compare real minimum norms.  It does
not replace the original T4 lattice or its positive image generator.  Let
`a_N` be computed from the original integral `D_N`, and retain the proved
T4 statement

```text
a_N divides D_fin(N).                                 (6.1)
```

Assume (3.6), (4.2), and put `D'_N=U_N D_N V_N` over
`Q`.  Since `U_N(e,0)=(e,0)`, the substitution `x=V_N z` gives a bijection

```text
{x:D_N x=(e,0)} <-> {z:D'_N z=(e,0)}.                (6.2)
```

For `D'_N=diag(P_N,R_N)` with the orthogonal stabilized source metric,

```text
min_(D'_N(x,z)=(e,0)) ||(x,z)||_2
 =min_(P_N x=e)||x||_2,                               (6.3)
```

because `z=0` is feasible and any `z in ker R_N` only increases the norm.
Equations (5.1), (6.2), and (6.3) compare the original T4 leverage with the
T2 leverage by the condition number of `V_N`.

The finite factor in the product formula remains the original `a_N` from
(6.1).  It is not recomputed on `diag(P_N,R_N)`, and the denominator of the
rational shear is not multiplied into `a_N` a second time.  Therefore the
extension rank never appears: finite places are paid once by the exponent
`D_fin`, while infinity pays only the real shear norm.  This is the precise
rank-one reason that a controlled isogeny is sufficient.

## 7. Why existing finite data do not prove (3.4)

The scalar example

```text
P=[2],       R=[2],       C=[1]                       (6.1)
```

has the same diagonal blocks and hence the same separately listed Smith
exponents as the split matrix, but (3.4) would read

```text
1=2x+2y,
```

which has no integral solution.  Thus common-bulk cancellation and finite
annihilator bounds do not force the augmented extension to split.

Over `Q`, (6.1) does split.  Clearing that rational splitting can change the
rank-one finite certificate and cannot be hidden inside an archimedean norm
estimate.  In this example the extension class is killed by `2`, and
`2C=P*1+0*R`; hence (3.6) records the rational shear with denominator two
honestly.  This is exactly why an abstract rational chain isomorphism is not
an acceptable replacement for the denominator-labelled equation (3.6).

## 8. Reduced Gate I obligation

The previous single symbol `U_N` is now replaced by the following finite
matrix obligation on the actual endpoint:

1. emit the blocks `P_N,C_N,R_N` in the original forward-closed bases after
   the already proved core transport;
2. instantiate the labelled contraction (3.7) on the complete nonconstant
   endpoint, which gives (3.6) and the augmentation using only `D_fin`;
3. prove (5.6) for that contraction/null-homotopy in the original bases.

Everything outside this extension system is supplied by the existing core
bridge, four-face support, relation filtration, evaluation descent, and
rank-one Schur identity.  Finite-labelled vanishing follows abstractly from
the complete endpoint exponent; what remains open is a subcritical height
bound for the labelled contraction in the actual bases.  No current document
emits `C_N` or a quantitative `h_D`, so this note does not close Gate I.

## 9. Exact checker

`computations/t2_t4_augmented_extension_block.py` verifies (3.3), the
inverse and norm bounds, constant/evaluation augmentation in a nontrivial
integer example, and the nonsplit obstruction (6.1).  It also constructs
the Kronecker matrix of (3.5) and checks solvability by exact Smith/Hermite
integer linear algebra.  The checker validates the reduction; it is not a
substitute for emitting the actual Roy blocks.
