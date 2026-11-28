# Branch-aware mixed Hodge bridge audit for Schanuel

Date: 2026-11-27

## 0. Verdict

Let `P=(exp(t_1),...,exp(t_n)) in G_m^n(C)` and let `t=(t_i)` be the
specified lift, not merely its class modulo `(2*pi*i*Z)^n`.

There is no located theorem which simultaneously provides, on the actual
CommonRoy production object,

1. the algebraic point `P`;
2. the specified lift `t` rather than its orbit under integral monodromy;
3. an adelic/arithmetic L1 height and a positive-definite archimedean L2 Gram;
4. a quantitative comparison with the required least-singular-value bound.

There are strong partial theorems, and their exact boundary is important:

* Deligne's integral Hodge realization of a 1-motive stores the **torsor of all
  lifts** of `P`.
* Adding a marked element or a splitting stores the **chosen lift**, but this is
  extra framing, not part of the 1-motive or its isomorphism class.
* A mixed Hodge metric gives a positive Hermitian metric after polarizations of
  the weight-graded pieces are fixed.  It is not an adelic height comparison and
  has not been identified with the CommonRoy column Gram.
* Hain--Zucker path/monodromy constructions can transport a choice along a path.
  The path is extra data and changing it acts by monodromy.
* Ax--Schanuel and o-minimal period-map theorems are qualitative dimension,
  algebraicity, and definability results.  They do not give a numerical lower
  bound for a nonzero constant period or a CommonRoy singular value.

Therefore this route supplies a precise **branch-framed candidate category**,
but not the missing Schanuel bridge.  Schanuel's conjecture is not proved.

### OM3 type correction

The former Section 9 used a deprecated symbol `Q_N^dp` for a supposed map
from relation coordinates to Roy coefficients.  That map does not exist in
the actual OM3 assembly.  The current types are:

    Lambda_Roy,N = direct_sum_(a,b) Z e_(a,b),
    D_A: Lambda_Roy,N -> Lambda_Roy,N,  e_(a,b) |-> a! e_(a,b),
    E_(p,N): Lambda_Roy,N -> direct_sum_(m,k) L_(p,T(m,k)),
    C_N^cert = Phi_N^(-1)(Z*1)/ker(Phi_N) when the endpoint Phi_N exists.

`D_A`, `E_(p,N)`, and `C_N^cert` have different domains, directions, and
consumers.  No Hodge metric statement below identifies them.  In particular,
this audit retracts the old full-Roy-lattice frame inequality.

## 1. Permanent source exclusion

`EXCLUDED_FALSE_PROOF`: the Masullo 940-page material is treated as a false
proof.  It is not a source, dependency, heuristic premise, or evidence for any
statement in this audit; it was not read, cited, or mined for methods and must
remain excluded from future work.

## 2. Deligne's 1-motive realization: exactly what is remembered

For a complex 1-motive

    M = [X --u--> G],

where `X` is a finite free `Z`-module and `G` is semiabelian, Deligne's
Construction 10.1.3 defines

    T_Z(M) = Lie(G) x_G X

using `exp: Lie(G) -> G`.  It sits in an exact sequence

    0 -> H_1(G,Z) -> T_Z(M) -> X -> 0.                 (2.1)

With its weight and Hodge filtrations, this is an integral mixed Hodge
structure of types `(0,0)`, `(0,-1)`, `(-1,0)`, and `(-1,-1)`.  Deligne proves
the corresponding equivalence with torsion-free mixed Hodge structures of
these types whose weight `-1` graded piece is polarizable.

For the torus `G=G_m^n`, the fibre above `x in X` is

    {v in C^n : exp(v)=u(x)}
      = v_0 + (2*pi*i*Z)^n.                            (2.2)

Thus `T_Z(M)` does not lose the exponential covering: it contains every lift as
an element.  But the mixed Hodge structure does not designate one element of
this fibre.  The extension class records `u(x)` or equivalently the logarithm
class modulo the period lattice.

### 2.1 The exact branch enhancement

A specified input `t` can be stored by enhancing the object to

    (M, s_t),   s_t: X -> T_Z(M),                      (2.3)

where `s_t` is a splitting of the underlying lattice sequence and sends the
chosen basis labels to their selected logarithms.  Since `X` is free, such an
underlying group splitting exists.  It is not canonical.  Replacing `t` by
`t+2*pi*i*k` changes `s_t` by a homomorphism `X -> H_1(G,Z)`.

In general `s_t` is not a morphism of mixed Hodge structures; demanding that
would force splitting conditions on the extension and erase the extension data
one intended to study.  Hence the honest object is a **framed integral MHS**,
not an ordinary 1-motive alone.

This resolves a potential overstatement: Hodge realization does not make a
specified branch impossible to carry.  It makes it non-intrinsic and requires a
new marked field in every same-object theorem.

## 3. What polarizability and the mixed Hodge metric do not imply

An admissible graded-polarized mixed Hodge structure has polarizations on its
pure graded pieces `Gr_k^W`.  It does not carry one polarization of the entire
mixed object in the pure-Hodge sense.  Using Deligne's splitting and the graded
polarizations, the standard mixed Hodge metric is a positive Hermitian metric
on the complexified vector space and its associated bundles.  Pearlstein--Peters
study its curvature and conditions under which a pulled-back metric is Kahler.

For a framed object `(M,s_t)`, one may therefore form the positive number

    ||s_t(x)||_Hdg^2.                                  (3.1)

This is a legitimate analytic norm after the graded polarizations and
normalizations have been declared.  It does not close the desired bridge:

1. (3.1) is not intrinsic to the unframed 1-motive because `s_t` is extra;
2. it depends on the Hodge metric normalization and graded polarizations;
3. it is not a global arithmetic height with a product formula;
4. no cited theorem identifies its Gram in the **actual CommonRoy source
   basis**;
5. positive definiteness in a finite-dimensional Hodge fibre does not give a
   uniform least singular value after a growing integral coordinate map.

The last point is essential.  A Hodge pullback is relevant only **after** the
Roy-small vector has been selected and a new nonzero endpoint has been assembled.
If that endpoint produces a returned certificate lattice `C_N^cert`, the first
possible Hodge map has type

    j_N: C_N^cert -> H_N(M(P),s_t),                    (3.2)

not `Lambda_Roy,N -> H_N`.  Its pullback Gram would be

    G_N^cert = j_N^* h_Hdg j_N.                        (3.3)

Positivity of `h_Hdg` says nothing quantitative about `G_N^cert` until the
actual endpoint, its integral generator/basis, `j_N`, and the returning
evaluation functional are all constructed.  It says still less about the
full Roy sampling matrix, which deliberately has a Roy-small near-kernel.

## 4. Biextension heights are specialized invariants, not the missing Gram

Mixed Hodge theory associates real heights/metrics to special biextension mixed
Hodge structures, and Hain's work relates them to archimedean height pairings.
Later work studies biextension metrics, curvature, jumps, and degeneration.
These are genuine theorems, but they do not supply the claimed Schanuel
interface.

A biextension height is an invariant of a specific extension/biextension class
with prescribed weight-graded data.  It is not a general positive-definite norm
on all branch splittings `s_t`, and the cited theory does not prove an adelic
L1/L2 comparison for arbitrary toric 1-motives.  In particular, no theorem was
found that turns

    t -> t + 2*pi*i*k

into a uniformly coercive CommonRoy energy while simultaneously charging the
same certificate at finite places.  Calling a biextension height the missing
positive Gram would conflate a scalar extension invariant with a growing matrix
on a declared production lattice.

## 5. Hain--Zucker VMHS and paths

Hain--Zucker develop unipotent variations of mixed Hodge structure using
unipotent monodromy and mixed Hodge structures on completed fundamental-group
or path objects.  This is the natural framework for iterated integrals and
analytic continuation.

It can preserve a branch in the following qualified sense.  Fix a base point,
a lift there, and a homotopy class of path.  Parallel transport/analytic
continuation selects a lift at the endpoint.  Changing the path by a loop acts
by monodromy.  For `G_m`, this is exactly addition by `2*pi*i*k`.

Therefore VMHS does not canonically choose the branch from the endpoint `P`.
It can **carry** the branch after a path or tangential base-point choice is added.
Admissibility controls boundary behaviour and monodromy filtrations; it is not
a theorem giving an arithmetic lower bound for the selected iterated integral.

This route is valuable for bookkeeping because it makes branch changes into an
explicit monodromy action.  Its unproved production step remains a quantitative
height/metric comparison for the marked path torsor.

## 6. Ax--Schanuel is functional and qualitative

### 6.1 Ax's exponential theorem

Ax's 1971 theorem proves Schanuel-type inequalities in a differential-algebraic
setting.  It concerns functions equipped with derivations and gives a
transcendence-degree/dimension conclusion.  Specializing all functions to
arbitrary complex constants kills their derivatives; the theorem does not imply
the numerical Schanuel conjecture for those constants.

It also does not provide an effective inequality of the form

    0 < |F(t,exp(t))| >= exp(-explicit height),         (6.1)

nor a lower bound for a least singular value.  A dimension inequality is not an
L2 coercivity estimate.

### 6.2 Pure and mixed period Ax--Schanuel

Bakker--Tsimerman prove Ax--Schanuel for pure polarized integral variations of
Hodge structures.  Gao--Klingler and independently Chiu prove mixed versions
for admissible graded-polarized integral VMHS.  Bakker--Tsimerman also prove a
functional transcendence theorem comparing flat and algebraic coordinates of
admissible graded-polarizable integral VMHS.

These theorems constrain algebraic subvarieties intersecting graphs or inverse
images of period maps: an unexpectedly large intersection forces a weak
Mumford--Tate/geometric explanation.  They are powerful qualitative
functional-transcendence statements.  Their conclusions do not state:

* an effective lower bound at one prescribed complex point;
* a branch-sensitive norm for one chosen lift;
* an adelic height identity;
* a CommonRoy lattice map or Gram estimate.

Using a constant variation does not repair this: the period map has zero
variation, so the functional dimension mechanism needed by Ax--Schanuel
disappears.

## 7. O-minimal period maps are tame, not metrically coercive

Bakker--Klingler--Tsimerman prove definability of pure period maps in an
o-minimal structure.  Bakker--Brunebarbe--Klingler--Tsimerman equip integral
graded-polarized mixed period spaces with a definable analytic structure and
prove admissible mixed period maps are `R_an,exp`-definable.

Definability supplies finite stratification, tame geometry, and access to
o-minimal counting/algebraicity arguments.  On a fundamental region one can
use a definable local branch.  None of this makes the branch global: different
regions are related by integral monodromy, and a chosen lift still requires a
deck-transformation label.

More importantly, definability alone gives no lower Lipschitz constant, no
uniform Hessian bound, no arithmetic product formula, and no least singular
value for the CommonRoy matrix.  A definable positive function can approach
zero arbitrarily fast along an unbounded definable set.  Quantitative
coercivity must be proved separately from tameness.

## 8. The precise no-go and the precise surviving candidate

### 8.1 No-go for unframed functorial invariants

Any invariant functorially attached only to the unframed 1-motive
`M=[X->G_m^n]` or to its mixed Hodge isomorphism class is unchanged when one
relabels a chosen logarithm by

    t -> t + 2*pi*i*k.

It therefore cannot distinguish or coercively norm all specified lifts.  This
is a structural impossibility, not a missing literature search.

### 8.2 Framing evades the no-go, but shifts the burden

The enhanced object `(M,s_t)` does distinguish the lifts.  It may be equipped
with a Hodge norm.  The no-go does not apply because the input object has been
enlarged.  The new obligations are:

* prove independence or controlled dependence under changes of framing basis;
* connect the framing to algebraic/adelic data at all finite places;
* assemble a new endpoint from the already selected Roy-small vector;
* map its returned boundary certificate, not the full Roy coefficient box,
  into the same framed object;
* prove a production-scale certificate Gram/height comparison.

No located theorem discharges these obligations together.

## 9. Corrected OM3 assembly and minimum new lemma

### 9.1 The three actual OM3 objects

The full Roy coefficient lattice is

    Lambda_Roy,N = direct_sum_(0<=a<=A,0<=b<=B) Z e_(a,b).

Its divided-power coordinate change is `D_A=diag(a!)`, with
`D_A^*D_A>=I`.  This is a tautological coefficient-coordinate Gram and has no
relation-prime content.

The actual relation operator goes in the other direction from the old imagined
map:

    E_(p,N): Lambda_Roy,N
      -> direct_sum_(m,k) L_(p,T(m,k)).                (9.1)

The row labels are `(m,k,gamma)`, its columns are `(a,b)`, and evaluation at
the fixed exponential point gives the scalar Roy sampling matrix:

    epsilon_x E_(p,N) = S_N.                           (9.2)

Divided-power normalization is `E_(p,N)^dp=E_(p,N)D_A^(-1)`.  A monic
normal-form lift points from `L_(p,T)` back to a polynomial ring and is not a
section of (9.1).

Finally,

    C_N^cert = Phi_N^(-1)(Z*1)/ker(Phi_N)              (9.3)

is a rank-one certificate only after one based endpoint map `Phi_N` has been
assembled and the rank/saturation hypotheses have been proved.  It is not a
coefficient lattice and is neither the domain nor codomain of `D_A` or
`E_(p,N)`.

In the adjacent endpoint notation, the based map has the more explicit form

    Phi_N = M_N(p_N) = [B_N(p_N); c_N(p_N)]
      : S_N^src -> R_N^sat,                            (9.4)

where `c_N` is the primitive constant coordinate and `B_N` is the quotient by
the constant line.  Then

    C_N^cert = ker(B_N)/ker(Phi_N)

whenever the stated rank and saturation hypotheses hold.  If `q_N` is an
oriented primitive generator, its endpoint return is

    Phi_N(q_N)=a_N*1,
    lambda_N(q_N)=(epsilon_x o Phi_N)(q_N)=a_N.         (9.5)

For an adjacent cofactor chart `(I,J)`, the literal localization consumer is

    E_(I,J)=c_N x_(I,J) != 0,
    REA_N=log(a_N ||x_(I,J)||_2/|E_(I,J)|).             (9.6)

Thus evaluation descent and controlled cofactor return are separate declared
fields of the same endpoint.  A Hodge attachment must commute with (9.5) and
survive the localization cost in (9.6).

### 9.2 Why a full Roy Hodge frame is impossible

Waldschmidt--Roy supplies a nonzero `p_N in Lambda_Roy,N` whose scalar samples
are exponentially small.  A lower frame bound on `S_N`, or on a Hodge map
whose return consumer is literally `S_N`, with exponent below the Roy gain
would contradict this supplied near-kernel.  The route must retain `p_N` and
build a **new nonlinear/determinant endpoint** from it.  `D_A^*D_A>=I` does
not change this fact because `D_A` is only a coordinate normalization.

The admissible flow is therefore

    p_N in Lambda_Roy,N selected first
      -> endpoint data K_N=(p_N, filtrations, saturated targets, bases,
                            orbit window, jet window)
      -> one based map Phi_N(p_N)=[B_N;c_N]
      -> returned boundary/determinant certificate C_N^cert
      -> evaluation lambda_N and cofactor return E_(I,J)
      -> maximum-type arithmetic lower bound.          (9.7)

For the corrected two-logarithm test a literal Sylvester resultant endpoint is
already emitted, but its structured maximum-type lower bound remains open.

For the general fixed-Roy/finite-cutoff route, the previously proposed map to
the **complete principal-Borel target is ruled out**, not open.  The pole-leading
rank theorem shows that the actual Roy box misses a specified Borel generator,
so no degree-zero-surjective chain map to that complete target can exist, even
after localization.  It must not be listed as a future supplier.

The replacement first arrow to the literal actual image is already proved:

    Phi_N^0:S_N^0 -> A_N=im_Z(Phi_N^0).               (9.8)

The actual image has a free integral presentation, its induced Rees module is
`z`-saturated in the ambient Rees module, and the adjacent actual-image
sequence cancels the unfiltered common determinant-line bulk.  What fails is
the naive individual-chart filtration: explicit hidden-lowering classes occur
already at `A=1`.  Uniform hidden-lowering **vanishing** is therefore also a
false target.

A deterministic fraction-free multilevel lowering algorithm and finite-cutoff
termination are proved.  They produce a localized strict presentation at every
fixed cutoff.  What is not proved is uniform subcritical control or a
simultaneous adjacent construction in the production family.

### 9.3 Global earliest missing field

Across the current general Schanuel assembly, the earliest missing theorem is
**not** a Hodge map and is **not** a first arrow to the complete
principal-Borel complex.  It is the following production-scale package on the
proved actual-image first arrow:

1. controlled actual-image multilevel lowering/source enlargement, including
   uniform generators for the specialized Pascal/Krylov/factorial-path
   leading syzygies and bounds for all basis changes and localization factors;
2. the construction simultaneously for the augmented map
   `M_N=[c_N;B_N]` and boundary map `B_N`, with literally common lowering
   generators and common bulk;
3. a lowering-stable integral split-kernel interface (SKI), possibly over one
   declared localization `Z[D_N^(-1)]`;
4. cancellation of the common finite Smith content and Archimedean determinant
   volume before estimates are taken;
5. a subcritical primitive return

       log|a_N D_N| + returned_chart_height = o(N^u). (9.9)

Finite lowering termination alone does not give this package: paying every
leading pivot separately is supercritical.  Rational SKI or abstract Smith
bases also do not give it: they can hide a large integral denominator or
returned factor.  The open assertion is therefore **controlled simultaneous
adjacent actual-image lowering + SKI/common-bulk + subcritical return**.

After that simultaneous endpoint and its returned consumer have been assembled,
the first
Hodge-specific missing field is

    j_N: C_N^cert -> H_N(M(P),s_t),                    (9.10)

together with a functional `ell_t` on the Hodge target satisfying the literal
return square

    ell_t o j_N = lambda_N,                            (9.11)

where `lambda_N=epsilon_x o Phi_N` is the evaluation descended from the same
`Phi_N`.  In addition, the attachment must retain the controlled chart return
`E_(I,J)=c_Nx_(I,J)`; it is not identical to `lambda_N`.  A map lacking (9.11)
or losing the earlier chart identity (9.6) does not feed the endpoint consumer.

### 9.4 BranchFramedReturnedCertificate lemma (open)

For the actual returned certificate after the simultaneous package above,
construct one metrized integral object and (9.10)--(9.11) such that:

1. its finite-place L1 terms equal the finite divisor/height ledger of the
   same `C_N^cert` and returned chart;
2. its archimedean metric `h_t` is positive on `j_N(C_N^cert)` and, in the
   declared primitive certificate generator, obeys

       j_N^* h_t j_N
         >= exp(-2*C*F_N) I_(C_N^cert);                (9.12)

3. the upper smallness returned by `lambda_N` is the actual Roy-controlled
   cofactor/resultant functional, not all scalar samples on `Lambda_Roy,N`;
4. branch replacement `t -> t+2*pi*i*k` acts through the declared integral
   monodromy on the framing, with every finite and archimedean cost charged
   once;
5. the lower bound (9.7), finite L1 ledger, and consumer (9.6) survive the
   AFREC contraction and controlled cofactor-chart localization.

Equation (9.12) is a rank-one/returned-boundary certificate estimate, not a
frame bound on the full Roy coefficient lattice.  The lemma is downstream of
the controlled simultaneous actual-image lowering/SKI/return theorem; it
cannot replace that globally earlier arithmetic package.

## 10. Gate ledger

| Gate | Status | Exact reason |
|---|---|---|
| `T_Z(M)=Lie(G) x_G X` | theorem | Deligne 10.1.3 |
| torsor of all exponential lifts is preserved | theorem | fibre-product definition |
| one specified lift intrinsic to `M` | false | fibre is a period-lattice torsor |
| specified lift stored by extra framing | elementary construction | choose `s_t` |
| positive mixed Hodge metric after graded polarizations | theorem | mixed Hodge metric theory |
| metric is a global adelic height | not established | different structures and invariance |
| biextension height is a general branch Gram | false as a claimed inference | specialized scalar invariant |
| Hain--Zucker path object transports a branch | theorem-level framework | requires path/basepoint; monodromy remains |
| Ax--Schanuel gives functional dimension bounds | theorem | Ax; pure and mixed period variants |
| Ax--Schanuel gives numerical CommonRoy lower bound | not established | no effective pointwise height estimate |
| mixed period maps are `R_an,exp`-definable | theorem | BBKT |
| definability implies coercive L2 Gram | false as a general inference | tameness is not quantitative conditioning |
| `D_A` coefficient Gram | theorem / tautological | `diag((a!)^2)>=I`; no endpoint lower bound |
| stacked relation operator `E_(p,N)` | explicit | direction is Roy coefficients to normal forms |
| full Roy production frame below Roy gain | impossible | contradicts supplied Roy-small vector |
| complete principal-Borel first arrow | impossible | pole-leading inaccessible generator |
| actual-image integral first arrow | proved | canonical image presentation |
| induced actual-image Rees embedding | proved `z`-saturated | source strictness is separate |
| uniform hidden-lowering vanishing | false | explicit `A=1` class |
| finite based multilevel lowering | proved | terminates at every finite cutoff |
| global earliest missing package | open | controlled actual-image source enlargement + simultaneous adjacent SKI/common-bulk + subcritical return |
| production `C_N^cert` return | open downstream | needs actual adjacent constant line, SKI and bound on `a_ND_N` |
| Hodge map `j_N:C_N^cert->H_N` | downstream missing | no domain until endpoint is assembled |
| BranchFramedReturnedCertificate lemma | open | corrected branch/height bridge |
| Schanuel conclusion | open | production bridge not closed |

## 11. Primary and authoritative sources

1. P. Deligne, *Theorie de Hodge III*, Publ. Math. IHES 44 (1974),
   5--77; especially 10.1.2--10.1.3.
   https://www.numdam.org/item/10.1007/BF02685881.pdf
2. R. Hain, S. Zucker, *Unipotent variations of mixed Hodge structure*,
   Invent. Math. 88 (1987), 83--124.
   https://doi.org/10.1007/BF01405093
3. J. Carlson, R. Hain, *Extensions of variations of mixed Hodge structure*,
   Asterisque 179--180 (1989), 39--65.
   https://www.numdam.org/item/AST_1989__179-180__39_0.pdf
4. G. Pearlstein, C. Peters, *Differential Geometry of the Mixed Hodge
   Metric*, Comm. Anal. Geom.; arXiv:1407.4082.
   https://arxiv.org/abs/1407.4082
5. J. Ax, *On Schanuel's conjectures*, Ann. Math. 93 (1971), 252--268.
   https://annals.math.princeton.edu/1971/93-2/p03
6. B. Bakker, J. Tsimerman, *The Ax--Schanuel conjecture for variations of
   Hodge structures*, Invent. Math. 217 (2019), 77--94.
   https://arxiv.org/abs/1712.05088
7. Z. Gao, B. Klingler, *The Ax--Schanuel conjecture for variations of mixed
   Hodge structures*.
   https://arxiv.org/abs/2101.10938
8. K. C. T. Chiu, *Ax--Schanuel for variations of mixed Hodge structures*.
   https://arxiv.org/abs/2101.10968
9. B. Bakker, Y. Brunebarbe, B. Klingler, J. Tsimerman, *Definability of
   mixed period maps*.
   https://arxiv.org/abs/2006.12403
10. B. Bakker, B. Klingler, J. Tsimerman, *Tame topology of arithmetic
    quotients and algebraicity of Hodge loci*.
    https://arxiv.org/abs/1810.04801
11. B. Bakker, J. Tsimerman, *Functional Transcendence of Periods and the
    Geometric Andre--Grothendieck Period Conjecture*.
    https://arxiv.org/abs/2208.05182

## 12. Reproducibility boundary

`check_branch_aware_mixed_hodge_schanuel_bridge_audit.py` verifies the report's
source/status anchors and the elementary covering-torsor computation.  It does
not verify Deligne's equivalence, mixed Ax--Schanuel, or any external theorem,
and it does not prove Schanuel.
