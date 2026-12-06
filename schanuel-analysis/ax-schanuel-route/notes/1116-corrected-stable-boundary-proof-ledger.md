# Corrected stable-boundary proof ledger

Status: this ledger records the proof frontier after the first extrapolation
pages invalidated three attractive low-order patterns.  It is intended to
prevent later arguments from silently reusing a disproved coordinate chart or
rank formula.  Schanuel's conjecture is not proved.

## 1. Exact statements now proved

1. The intrinsic page-jump shell has dimension
   `n+ceil(n/2)` in every audited stable chart.  Its candidate source-pivot
   word has the closed two-arm recursion `Pi_n`; every candidate local
   diagonal coefficient is one and the first possible source position is
   `u=1`.
2. The same-grade endpoint column space satisfies `S_N=H_N` and the quotient
   by lower groups has constant dimension three.  Canonical survivors are
   `q_0,q_(N-1),q_N`.
3. On those three channels the positive Hermite tail has rank two.  The
   depths `0,1,2` jet determinant is
   `N(N-1)/16`, and after a common unit Toeplitz factor the tail is `1,A(y)`,
   exposing the reciprocal-factorial kernel.
4. The reciprocal-factorial Ferrers minors have the strict sign regularity
   proved in Note 1106.
5. The Newton rim-cascade candidates are linearly independent for every
   `s`, by the explicit unit lower-triangular negative-binomial restriction.
6. The two `N=4` endpoint elimination identities have been checked by Lean
   over an arbitrary commutative ring.
7. The masked-window commutator vanishes rowwise below deficit `B-m`.
   Consequently WCA follows from the quotient residual support bound
   `K_m=K_(m+1)+(K_m cap {d < B-(m+1)})`; no cancellation between adjacent
   pages is required.  The stronger support inclusion for all of `K_m` is
   an unproved wall-injection statement, not a consequence of Smith data.
8. In corrected coordinates
   `Qhat=Q-Q(x,0)`, all odd half-string residuals are unitriangularly
   equivalent to the shared flag `Qhat,Qhat^3,...`.  Thus formal ORC holds
   in every order.  The different half strings share this flag; their
   auxiliary dimensions must not be added.
9. The Newton apex satisfies the all-page descent identity
   `H_(0,D)=-(1/D)H_(1,D+1)`.  More generally
   `H_(1,m+1)+m H_(0,m)` is supported on exactly the three cap-`m+1`
   channels with coefficients `1,2,1`.  Hence the top-weight rim belongs to
   `row(E_s)` for every `s`.
10. At every fixed cap/weight, the complete `v=1` Hermite-depth packet is
    lower triangular with diagonal `1/n!`.  The odd boundary-difference
    packet is lower triangular with diagonal `-1/(n-1)!`.  Thus its
    determinant is nonzero in every order; a scalar two-row descent is
    false, but the full Hermite packet has exact factorial pivots.
11. Conditional on the still-open nesting `K_(m+1) subset K_m`, QRSB is
    exactly equality of the high-coordinate projections of
    `K_m,K_(m+1)`, equivalently equality of the full and safe-row rank
    increments.  The former reduction to one bordered relative Ferrers
    *nonvanishing* minor is retracted: it confused `row(E_m)` with the
    column space that actually controls `ker(E_m^T)`.  The entire `q=B`
    wall and the current wall remain commutator-safe in all orders.
12. The complete fixed-weight source packet has activation index
    `nu=m-a+r+2u`.  Every `v>=1` channel (for all `u,r`) vanishes before activation and
    have the explicit nonzero leading vector
    `2^r v! S(m+u-a,v)/(m+u-a)!`; an odd boundary row multiplies the whole
    associated-graded packet by `-nu`.  Thus no hidden source channel lies
    outside the activation filtration.
13. The radial correction `W=x/(2+x)` is a causal unitriangular series in
    `Z=(3x+x^2)/2`; `(x^B)=(Z^B)=(W^B)` for every wall, and the shear
    `Qhat=Q+W(Z)` preserves every formal total-degree/radial prefix.  Radial
    transport therefore creates no independent finite-wall obstruction.
14. The three adjacent-cap arrows have a common shift `x=tw` times the unit
    row `(U_S,U_R,U_H)` with constants `(1,2,1)`.  Since `U_S` is a unit,
    this Hermite--Koszul row has an explicit contracting section.  Together
    with the rim-prefix matching, the symbolic cross-weight
    prefix-to-suffix descent is split in every order.
15. Every rim cell reaches the universal first intermediate row
    `(D-m+1,D+1)` and its restored Toeplitz suffix stays inside
    `q<J,d<d0`, with global deficit-wall margin `J`.  This closes the
    row-label cutoff only.  The source-shift section exits the honest fan at
    `u=B-1`, leaving a terminal-source remainder; unconditional containment
    is therefore not yet proved.
16. The formal monomials `Z^(n-k)Qhat^k` have an explicit bijection to the
    first `n` letters of `Pi_n`.  The stronger assertion that JNB and QRSB
    use the same relative Schur matrix is retracted with Note 1118's
    row/column-space error.  A correct comparison must use either the
    relation kernels directly or transposed/column-space coordinates.
17. At the terminal `u` fibre, the normalized two-term `R/H` map has
    pure-`a` cokernel.  In the complete cap/Koszul complex its overlap
    kernel is killed by the second differential.  Adding the incoming `S`
    arrows from `u=B-2` shifts `e_a` to `e_(a+1)`, so the normalized endpoint
    cone has one cyclic `H_0` root module `A e_(0,0,0)` and no `H_1`.  Thus
    there is no hidden type-level homology; the entire finite-wall
    obstruction is the actual evaluated image of this cyclic module after
    multiplication by the nonunit common shift and pointed old-row Schur
    reduction.  Its scalar generator has zero wall image, but this does not
    kill residues `f(w)e_(0,0,0)` with positive `w` degree.  The first live
    class is `T^(B-1)w^2e_0`; its level jump is the nonzero vector
    `b_(m+1)(B-1)e_(B+m,2)`.  Absorbing these vectors into each preceding
    `Pi_n` prefix is exactly the remaining pointed Schur-border vanishing.
18. Lean now certifies the abstract normalized endpoint calculation over an
    arbitrary field: a weighted augmentation with one nonzero base weight
    is surjective, its kernel is the range of the explicit star/Koszul
    contraction, and the pure-`a` shift is injective with one-dimensional
    cokernel.  This formalizes the normalized cone only; it does not prove
    the positive-`w` pointed leakage vanishing.
19. The first torsion-root wall coefficient must be interpreted in the
    boundary-coordinate shell, not directly as a source row.  If `Z_m` has
    rows spanning `K_m/K_(m+1)`, the deficit-two leakage is proportional to
    `Z_m[:,(B+m,2)]`.  The formerly used untransposed row-quotient chart is
    not a valid model of kernel nesting (Note 1131); in any event a boundary
    coordinate can never be inserted directly as a source-space row.  Finite exact
    audits through the recorded small pages find the shell column zero at
    two primes, but the all-order deficit-two coloop/inverse-system probe is
    not proved.
20. Causal successors have bidegrees `deg X=(1,1)`, `deg Y=(1,2)`.  Hence
    deficit two does not generate higher deficits on the same wall without
    forbidden division by `T`.  Across layers, earlier deficit-two seeds
    reach exactly `3<=d<=2m+2` on layer `m`; this formally covers every
    current-strip cell except its new `d=2` seed.  Passing this cone through
    the old-row quotient still requires pointed-prefix commutator control.
21. The terminal truncated Hermite logarithm is a genuine all-order vector
    in `ker P` and gives
    `C_hat_m y_0=sum_(h<=m)b_h(B-1)e_(B+h,2)`.  This proves the base
    `m=0` deficit-two coloop unconditionally.  For `m>0` it gives one
    triangular relation only; the induction to all levels is conditional on
    kernel nesting, or must be replaced by an explicit principal-part
    backflow cancellation.  Lean certifies this abstract conditional
    induction with the nesting hypothesis exposed.  Wall-only shifted-log
    solutions are not probes unless their complete lower output vanishes.
22. The square chart symbol has an exact codimension-two decomposition.
    The only columns of initial deficit below two are `(0,0,0)` and
    `(1,0,0)`, and after ordering them first,
    `G=[[I_2,0],[L,D]]`.  Hence every positive-deficit inverse-system
    principal part is controlled by the `(R-2) x (R-2)` block `D^-1`, and
    `det D=det G` in this ordering.  This proves why all finite `d=2`
    probes omit exactly those two chart types.  The remaining problem is
    nonvanishing with sign control for the valuation-compatible Ferrers
    subminors of `D`, not inversion of the inert two channels.
23. The unsaturated and transition/plateau inverse-packet symbol minors of
    `D` are now proved over `Z`, with
    ordered signs.  The layer at height `h` splits into odd Hermite packets
    of sizes `1,3,...,2h-1`, so its cumulative active dimension is `h^2`.
    The packet determinant is `(-1)^(q-1)` and the cumulative determinant
    is `(-1)^(h(h-1)/2)`.  Thus the observed prefix
    `1,4,9,...,s^2` is an all-order unimodular Ferrers theorem.  The
    remaining columns enter in packets of sizes
    `2s,3s,2(s-1),...,2`; each atomic Schur extension has determinant
    `-1`, the packets exhaust all `R-2` active columns, and the completed
    plateau determinant is `(-1)^s`.  This is not an exact lower-Toeplitz
    pivot theorem.  Already at `s=1`, the finite packet prefix has ranks
    `1,2,3,3,4,5`, and `3C_1-6C_2-4C_3-C_4` vanishes below `q=B` but first
    appears at wall row `(B,5)`.  Finite cutoff deliberately turns one
    would-be packet pivot into a kernel/wall direction.  What remains is a
    packet-compatible basis of the complete finite kernel and its wall
    coloop theorem.
24. The finite right wall is exactly a relative block-Toeplitz/Ferrers
    problem for `D`.  After a lower pivot minor is fixed, the wall Schur
    matrix is explicit, and the `d=2` target is isolated precisely when its
    row is a coloop.  This requires one nonzero target-containing maximal
    border, vanishing of all maximal borders after deleting the target, and
    one nonzero next-smaller cofactor.  Reflection does not supply these
    identities automatically.  The reciprocal-factorial model has strict
    order-two factor
    `-1/((a+2)(a+1)^2(a!)^2)`, but a triangular factorization from the
    actual wall Schur matrix to that model remains unproved.
25. The first nontrivial actual right wall has now been computed exactly
    over `Q`, not merely modulo primes.  On page `s=2`, the common lower
    matrix has rank `128` and nullity `70`.  At levels `m=0,1`, the wall
    Schur ranks are `31,34`, while deleting the respective deficit-two
    targets lowers them to `30,33`; explicit nonzero maximal and
    next-smaller minors certify all three coloop conditions.  The level-one
    actual maximal factor is
    `251493034078961987/(2^74 3^10 5^6 7^2 29)`, so it is emphatically not
    the reciprocal-factorial model value `-1/2`.  This proves the complete
    page-two case and fixes the real factorization target, but is not an
    all-page formula.
26. A natural source-shift/packet order on page `s=3` gives the same lower
    pivot structure over two good primes.  The wall Schur ranks at levels
    `m=0,1,2` are `86,91,94`, and deleting the deficit-two target gives
    `85,90,93`; hence all three finite targets are coloops.  The base
    quotient is exactly one-dimensional over `Q`, supported at
    `(B-1,0,0,s-1)=(18,0,0,2)` with factor `-2`.  Page four again has a
    base coloop with the same unique terminal-coordinate pattern, but its
    two-prime factor is `+3`, disproving the factorial guess.  The observed
    sequence `1,-2,3` now suggests only the unproved candidate
    `(-1)^s(s-1)`.  The higher targets remain dense terminal
    Toeplitz--Hermite bands, so this does not yet prove their all-page
    coloop theorem.
27. The pure `v=0` part of the complete finite kernel now has an exact
    Hermite--Padé/shifted-Popov description.  With `z=tw` and slope
    `lambda=u-a`, the lower equations split into rational Padé sectors;
    polynomialization by `(1+z)^(2s+1)` gives an integer coefficient matrix
    and total kernel dimension `3s(s+1)`.  A Popov relation with first term
    `gamma z^nu/(1+z)^(2s+1)` has an explicit translation interval and first
    wall coefficient `gamma`.  Independent diagonal Hermite kernels are
    insufficient: their dimensions are `8,34,88,180` on `s=1,2,3,4`,
    against full dimensions `12,70,232,580`; the mixed-extension gaps are
    `4,36,144,400=s^2(s+1)^2` on these pages.
28. The page-one cutoff relation is not a new kernel generator.  In the
    older Rees notation it is exactly `-4 P^2 rho`, a descendant in the
    already free weighted module `Q[Q,P]rho`.  Page-two residual shell
    dimensions `2,3` match the Hilbert coefficients of
    `R(-1) direct-sum A(-1)`.  Page one has a genuine current-row endpoint
    exception (rank one instead of the formal rank two), so `WI(1,1)` must
    be stated with that truncation or as an explicit exception.  The main
    all-page gap is still relative wall injection after old-row reduction.
29. Corrected wall injection must use the actual endpoint quotient.  On
    `(s,n)=(1,1)` the formal triangle endpoint is absent and only the half
    endpoint survives.  For `s=2,3`, the complete corrected relative
    minors are full rank over two good primes.  However strict separation
    into triangle and half blocks is false first at `(s,n)=(3,2)`: the
    direct half block is zero and its pivot is created by the cross Schur
    term.  At `(3,3)` the triangle block is itself singular while the full
    coupled `5 x 5` determinant remains nonzero.  The remaining all-page
    theorem is therefore a coupled, likely interleaved, Ferrers determinant,
    not a product of independent triangle and half determinants.
30. The base right-wall factor has an exact terminal-log reduction.  The
    terminal restriction is the Stirling triangle
    `M_(k,v)=v! S(k,v)/k!`; after deleting the target, its visible pivots
    leave `v=s-1`, and the logarithm identity gives the candidate natural
    coordinate `(-1)^s(s-1)`.  This terminal calculation is exact for every
    `s` (and has been audited over `Q` through `s=24`), but the natural
    coordinate still requires the finite terminal-support statement
    `r_1-(-1)^s(s-1)e_(B-1,0,0,s-1) in H_s`.  Earlier nonterminal pivot rows
    can carry terminal tails, so the terminal triangle alone does not prove
    that membership.  The base target coloop itself is unconditional.
31. The mixed lower-kernel quotient has two explicit candidate flags of size
    `N_s=s(s+1)`.  Their local blocks are
    `[[r-n,r-n+1],[1,1]]`, hence the global flag pairing is unimodular with
    determinant `(-1)^(s(s+1)/2)`.  The full Hermite-excess entries also have
    an exact Stirling--binomial formula, and `N_s^2` equals the proved mixed
    quotient dimension `s^2(s+1)^2`; exact audits now pass through `s=3`.
    What is not yet proved is that these local flags define an actual
    isomorphism `L_s tensor R_s -> K_full/(direct sum_v K_v)`.  That requires
    the coupled shifted-Popov/Ferrers determinant excluding cancellation
    among different excess paths; dimension equality is not a substitute.
32. Interleaving the corrected-WI rows and columns exposes a genuine
    Dulmage--Mendelsohn packet structure.  The first shells split into forced
    `1 x 1` packets and one `2 x 2` cross packet, but `(s,n)=(4,3)` has an
    irreducible `4 x 4` zero-pattern component with eight perfect matchings.
    After the correct column interleaving its determinant obeys the bordered
    recurrence `det(M)=ell det(A_3)+g k det(A_2)`.  For the actual coefficients
    the `ell det(A_3)` branch vanishes at two good primes and the other branch
    is nonzero.  Thus the next theorem is a confluent branch-vanishing identity
    plus nonvanishing/sign control of the surviving bordered-Ferrers minors;
    zero-pattern matching alone cannot exclude cancellation.  At `s=4,n=4`
    the closed-Ferrers candidate coordinates are not full rank and the finite
    checker must use actual quotient pivots, so that fallback is not evidence
    for a closed-Ferrers all-order theorem.
33. FTS now has exact sparse row-space certificates over `Q` on pages
    `s=2,3,4`, verified directly against every original chart coefficient.
    Writing `R_(j,d)` for the level-zero wall row, `L=P_(B-1,1)`, and
    `D(n;a,c)=sum_j binom(n,j)R_(a+j,a+j+c)`, they are
    `R_02-E_2=-L`, `R_02+2E_3=-L+D(2;0,3)`, and
    `R_02-3E_4=-L+(3/2)D(2;0,3)-D(3;1,4)`.
    Thus the nonterminal backflow is organized by binomial diagonal packets,
    not arbitrary dense tails.  The all-page FTS problem is now to expand the
    left side in the finite family of such packets inside the actual Ferrers
    mask, cancel every nonterminal chart column, and prove the packet endpoints
    do not cross the current-strip cutoff.
34. The proposed positive-excess construction of the mixed flag map is false
    already at `s=1`: the only adjacent direction starts at `v=0`, but
    `(exp(tw^2)-1)^0=1`, so every positive-excess block and hence every
    projected `Gamma^(1)` block has rank zero, while the mixed quotient has
    dimension four.  The actual mechanism is leading-image overlap:
    `ker[A_0 A_1]/(ker A_0 direct-sum ker A_1)` identifies with
    `im(A_0) intersect im(A_1)`.  Its exact dimension is four on page one;
    on page two the successive overlap dimensions are `24,12`, exactly the
    known Hermite-height signature.  For `v>0` the first correction obeys
    `Gamma_v^(1)(d,m)=(v/2)Gamma_v^(0)(d-2,m-1)`, but it acts only after a
    leading overlap has been lifted by compatible Popov sections.  The correct
    all-page mixed lemma is therefore nonvanishing of the leading-overlap
    Ferrers minors plus boundary-safe excess correction, not an excess-one
    unitriangular board.
35. Complete binomial diagonal packets do not by themselves prove FTS in all
    orders.  At `s=5`, the old packets together with every admissible order-four
    packet give coefficient/augmented ranks `7/8`; even all 40 complete
    Ferrers-contained packets `D(n;a,c)` give ranks `12/13` over `Q`.
    Therefore the exact `s=2,3,4` certificates expose a real structure but do
    not extrapolate as a closed packet basis.  The next task is to compute the
    one-dimensional residual modulo this packet span and identify the extra
    truncated/current-strip packet forced by the finite wall.
36. The `s=5` FTS residual modulo all complete diagonal packets is now
    localized: on terminal columns it is `3 e_(40,0,0,3)+4 e_(40,0,0,4)`.
    The desired factor `4` is already present; the obstruction is the extra
    `v=3` coefficient.  A broken current-strip prefix
    `R_(2,5)+4R_(3,6)+6R_(4,7)+4R_(5,8)` has terminal ratio `90:120=3:4`,
    but also produces exactly four nonterminal residues.  Hence the next
    correction, modulo complete packets, must equal
    `(1/30)e_(39,1,0,0)-(4/15)e_(40,2,0,0)
     -(1/5)e_(40,1,0,2)-(1/5)e_(40,1,0,3)`.
    No complete `D` packet, single lower diagonal-binomial packet, tested
    single/double truncated-wall packet, or single row in the first eight
    lower layers can do this.  The next tested ansatz must therefore couple
    at least two structured lower directions (without claiming absolute
    minimality outside the tested families).
37. The mixed quotient has a precise full-filtered common-image formulation.
    For the complete block operators,
    `K_(<=v)/(K_(<v)+K_v) = im(A_<v) intersect im(A_v)`.  Its actual pivot
    rows form a doubled Ferrers staircase of size
    `4(2q+1)(T_s-T_q)`, `q=s-v`; summing over `v` gives exactly
    `s^2(s+1)^2`.  Explicit rational minors on this row set are nonzero for
    every layer through `s=3`.  The raw Hermite-leading intersections are
    much larger (`7` versus `4` on page one and `52/18` versus `24/12` on
    page two), so a proof cannot first establish raw overlap and then merely
    add excess corrections.  The remaining determinant is the full
    Stirling--binomial filtered common-image Ferrers minor.
38. The first nontrivial corrected-WI branch cancellation is now exact over
    `Q`, not only observed modulo primes.  In the `(s,n)=(4,3)` central
    `4 x 4` bordered packet, the `3 x 3` branch has the row identity
    `R_(33,5)+2R_(32,4)+R_(31,3)=0` (equivalently an explicit proportionality
    of its two relevant columns).  After alternating normalization this is a
    second finite difference.  Hence the recurrence
    `det(M)=ell det(A_3)+gk det(A_2)` rigorously reduces here to
    `gk det(A_2)`.  The all-order target is now to derive the corresponding
    confluent finite-difference identities for every larger bordered ladder
    and control the signs/nonvanishing of the surviving lower minors.
39. The full-filtered overlap minor is not naturally a classical
    Cauchy/Vandermonde determinant in the current RREF bases; its large prime
    denominators are basis artifacts, and naive northwest Schur recursion
    already fails away from `q=0`.  A basis-independent Ferrers flag does
    stabilize.  Splitting the explicit row set into radial pairs `E_k` of
    size `4 min(k,2q+1)`, every tested prefix and suffix restriction has full
    expected rank through `s=3`: the prefix ranks are `4,12,24` for `(2,1)`,
    `4,12,24,40,60` for `(3,1)`, and `4,12,24,36,48,60` for `(3,2)`.
    Hence nonsingularity reduces to the local unique-continuation statement
    `dim W^(k-1)/W^k=4 min(k,2q+1)`.  A flag-adapted basis would then make the
    overlap matrix block triangular with identity diagonal blocks.  The
    remaining proof must derive this local rank from the full
    Stirling--binomial recurrence while controlling positive-excess backflow.
40. Hermite excess has a universal exact row-shear factorization.  If
    `(Jy)_(Q,d)=y_(Q-1,d-2)` and `L_v` is the excess-zero matrix, then
    `A_v=H_v(J)L_v` with
    `H_v(x)=((exp(x)-1)/x)^v`.  Since `J` is nilpotent, `H_v(J)` is lower
    unipotent; positive excess moves only to later rows in the refined
    `(Q,d)` order.  Inside a coarse radial pair block it can still be nonzero,
    but remains strictly triangular.  Relative adjacent layers are governed
    by the Bernoulli shear `H_v^(-1)H_(v-1)=J/(exp(J)-1)`.  This supplies the
    concrete differential that can kill the oversized raw-leading
    intersections.  The candidate local diagonal is
    `I_2 tensor diag(G_(q,1),...,G_(q,m))`, `m=min(k,2q+1)`, where each `G`
    is a spine unit block or a unimodular arm block.  It has exactly the
    required `4m` size; what remains is strictness of the intersection
    filtration under the relative Bernoulli shears.
41. The corrected-WI bordered recurrence persists on page five with exact
    rational finite-difference cancellations.  The only nontrivial vanishing
    branches are `n=3,4`.  For `n=3`,
    `R_(46,5)+2R_(45,4)+R_(44,3)=0`; for `n=4`, the relevant restricted rows
    obey `R_(44,4)+R_(45,5)=0`.  The associated central determinants each
    have two bordered-continuant branches, and these identities kill one
    branch exactly, leaving the observed nonzero lower minor.  Thus pages
    four and five support a general binomial finite-difference recurrence,
    but its all-order derivation and the sign of every surviving branch are
    still open.
42. The finite-difference cancellation now has a parametric entry proof in
    its stable chamber.  For a source type `(A,r,v)`, the coefficient along
    consecutive diagonal rows `(q_0+j,d_0+j)` has fixed Hermite index and,
    after the alternating gauge, is a polynomial in `j` of degree at most
    `A-1`; `r,v`, finite source normalization, and the adjacent corrected-WI
    jump do not increase that degree.  Therefore any branch with `m+1`
    consecutive diagonal rows and source exponents `1<=A<=m` has the exact
    left-kernel vector `(binom(m,0),...,binom(m,m))` and vanishing determinant.
    This uniformly explains the killed branches on `(4,3)`, `(5,3)`, and
    `(5,4)`.  The remaining combinatorial theorem is that every general DM
    bordered recurrence admits the required ordering and that each branch
    selected for deletion satisfies `max A<=m`; surviving branch signs remain
    to be controlled.
43. The Ferrers-stage diagonal is now explicit.  For the true common-image
    quotient `S_k=P^(k-1)/P^k`, restriction to the new radial pair `E_k` is
    injective.  With `m=min(k,2q+1)`, the Hermite shear contributes
    `U_(v,m)=[[I,0],[(v/2)S_m,I]]`, determinant one.  Excess `j` sent from
    parity `epsilon` lands `floor((epsilon+j)/2)` stages later with parity
    `epsilon+j mod 2`; it never lands earlier, and only `epsilon=0,j=1`
    remains in the same stage.  The complete candidate diagonal is
    `U_(v,m)(I_2 tensor G_(q,m))`, where `G_(q,m)` is the first `m`
    unimodular spine/arm chart pairs, so its rank is exactly `4m`.
    Consequently all remaining uncertainty is concentrated in one statement:
    relative-shear packet strictness, asserting that after earlier-stage and
    Bernoulli-shear elimination those first `m` chart pairs are independent
    in `S_k`.  The Hermite shear itself can no longer create a kernel or
    cokernel.
44. The proposed `FTS(5)` natural-coordinate lift now faces a full-interface
    obstruction, not merely failure of a structured ansatz.  Using every
    lower row, every retained old-wall deficit, and the full current strip,
    the retained row space has rank `2067` modulo each of two good primes;
    adjoining either the direct vector `R_(B,2)+4E_4` or its four-coordinate
    quotient representative raises the rank to `2068`.  The four residual
    unit coordinates themselves represent one common nonzero quotient line
    in both tests.  This rules out any existing-row coupled packet modulo
    those primes and makes `FTS(5)` very likely false.  It is not yet a
    characteristic-zero counterexample unless an exact rational rank upper
    bound or rational separating left-annihilator is supplied; until then the
    base coloop is unconditional but the natural factor
    `(-1)^s(s-1)` remains only conditional.
45. The first characteristic-zero upgrade attempts do not yet close this
    obstruction.  The support-graph/Hall bound gives only
    `rank_Q <= 2138`, not the required `2067`.  The complete transpose kernel
    modulo `1000003` has nullity `885`; among the standard nullspace basis
    vectors that separate the direct FTS vector, the sparsest still has
    `1255` nonzero coordinates (pairing `4`).  Thus there is no small dual
    certificate in that canonical basis.  The next exact route is to fix its
    pivot/free-coordinate normalization across several good primes, apply
    CRT and rational reconstruction, and then verify the reconstructed dense
    functional row by row over `Q`.  Until that final verification succeeds,
    the finite-field obstruction remains diagnostic rather than a rational
    counterexample.
46. The phrase "first `m` chart pairs" in item 43 does not by itself define
    classes in the finite common-image quotient: radial positions, exact
    common-image corrections, earlier-block vanishing, and later support all
    have to be supplied.  Note 1146 packages these requirements as corrected
    packet lifts `Theta_(k,lambda)`.  Conditional on those lifts **and** the
    all-order identity `dim W=|F|`, the Ferrers restriction is block lower
    triangular with diagonal
    `D_k=U_(v,m)(I_2 tensor G_(q,m))` and has an explicit recursive left
    inverse.  The uncorrected inverse packets are false already at `s=1`,
    where `3C_1-6C_2-4C_3-C_4=0`.  Thus the remaining theorem is a genuine
    finite Toeplitz/Popov lifting-existence statement together with the
    all-order overlap-dimension identity; neither follows merely from the
    computed diagonal block.
47. Dense rational reconstruction of the `FTS(5)` separator is now
    resumable.  Across the first eight good primes the RREF pivot pattern
    has the same hash, the canonical free coordinate is always `2949`, and
    the support size is always `1255`.  The accumulated CRT modulus has 160
    bits; 434 coordinates do not yet rationally reconstruct, so there is no
    `Q` certificate yet.  The reconstruction script accepts a candidate only
    after streaming exact verification against every original rational row
    and a nonzero exact pairing with the direct FTS vector.
48. The Ax--Schanuel route has been reconnected at the correct logical level
    in Note 1148.  Minimal-counterexample induction plus ordinary
    Ax--Schanuel eliminates positive-dimensional components, but leaves an
    isolated arithmetic fibre.  The missing bridge is the simple-zero
    specialization statement `trdeg_Q Q(c,exp(c)) >= m`.  A stable-boundary
    determinant can contribute only after a finite branch packet, an exact
    corrected nonzero minor, an arithmetic norm/resultant, and uniform
    analytic/product-formula bounds are all supplied.  None of these four
    arithmetic-specialization requirements is currently complete.
49. The boundary subcase `v=s` has a concrete all-order proof interface
    candidate.  Its only symbols are `H_s(tw)` and
    `(1+t)^(-1)H_s(tw)`, whose lowest radial/Hermite jet is unit triangular.
    If the earlier Ferrers elimination is a composition of strictly
    valuation-raising Toeplitz shifts, its inverse is `I+N` with `N` strictly
    raising and cannot change that unit jet.  This would give a determinant
    `+/-1` minor for every boundary `beta_k`; exact checks through `s=3` give
    determinant `1`.  The remaining proof is the explicit construction of
    that correction operator from `K_(k-1)`.
50. The first nontrivial high-order DM core is now explicit.  After outer
    low-degree peeling at `(s,n)=(6,5)`,
    `det M = b*i*det C + a*(f*i-g*h)*det C_(0,1)`, where `C` is the residual
    `3x3` core and `C_(0,1)` the indicated `2x2` minor.  Thus strict weight
    separation gives a unique nonzero leading branch; in the equal-weight
    case a sign-normalized positivity check suffices.  This replaces the
    false universal two-attachment continuant.  It proves only local
   determinant nonvanishing: the arithmetic norm step still needs a fixed
   number field, uniform denominator clearing, and a product-formula bound.
51. The boundary filtered-unit-minor argument is sharpened in Note 1150.
    The exceptional `(epsilon,r)=(0,1)` excess stays in the same stage and
    is exactly the explicit within-stage shear `U_0`.  After removing `U_0`,
    all remaining excess terms form `N_+` with
    `N_+(F^(>=k)) subset F^(>=k+1)`, so `N_+` is nilpotent and
    `(I+N_+)^(-1)=sum_j(-N_+)^j`.  A packet first appearing in `E_k` keeps
    its `4x4` unit leading block and determinant/sign.  The remaining
    all-order task is sharply stated: prove that the actual finite
    common-image correction factors as `U_0(I+N_+)`; this is verified only
    through `s=3` so far.
52. Note 1152 isolates the arithmetic specialization step as an exact norm
    gate.  If a fixed number field `K` and denominator `D_T^{M_T}` make the
    interpolating determinant a nonzero algebraic integer, then its conjugate
    product is at least one.  A uniform analytic estimate with product less
    than `D_T^(-[K:Q] M_T)` gives the contradiction.  The local stable-boundary
    determinant supplies only the nonzero leading term; fixed-field,
    denominator, and all-conjugate analytic bounds remain to be proved.
53. Note 1151 now writes the actual boundary relation matrix in Ferrers-stage
    blocks as `M=U_0(D+L)`, with `L_(ell,k)=0` for `ell<=k`.  The exact
    Hermite support inequality gives
    `ell-k=floor((epsilon+r)/2)`.  For `v=s`, every positive shift leaves the
    current four-row block, so `U_0=I`; if the diagonal blocks are invertible,
    `N_+=D^(-1)L` is strictly block-lower-triangular and the finite inverse
    follows.  The all-order boundary gap is therefore reduced to proving that
    lower-level elimination introduces no new diagonal term; the support
    inequality is the proposed proof mechanism.  The checker passes over Q
    for `s=1,2,3`.
54. Note 1153 supplies a fixed-field norm bookkeeping certificate over
    `Q(sqrt(2))`: with `D=6`, `M=2`, `Delta=1-sqrt(2)/6`, one gets
    `I=36-6sqrt(2)` and `Norm(I)=1224`.  The exact threshold is
    `D^(-[K:Q]M)=6^(-4)=1/1296`; the toy shows that integrality alone is
    insufficient and that an all-conjugate product saving is indispensable.
55. Note 1154 removes a logical ambiguity in the boundary argument: raw
    spine packets do not satisfy the finite relation.  Relation-compatible
    columns must instead be chosen as exact right inverses of `beta_k`; their
    common-image matrix is then `I+L` with strict lower-stage tail, or `D+L`
    after prescribing the unit packet diagonal.  The remaining all-order
    assertion is precisely surjectivity of every `beta_k`, not a determinant
    claim about raw packets.
56. Note 1155 connects the norm gate to an explicit simple-zero triangular
    system over `Q(sqrt(2))`.  Its logarithmic Jacobian has
    `Delta=1+sqrt(2)/3`; clearing denominators with `D=6` gives an algebraic
    integer of norm `1008`.  The required product threshold is `6^(-4)`, which
    the toy does not meet.  This confirms that fixed-field integrality is only
    bookkeeping; the missing general theorem is a uniform all-conjugate
    analytic saving for a finite branch packet.
57. The pure support part of the `v=s` boundary argument is now checked
    independently of rank calculations by
    `tools/check-boundary-support-all-s.py`.  For every tested `s` (up to 30
    in the recorded run), every positive Hermite excess leaves the selected
    Ferrers window entirely; hence the selected-row tail is actually `L=0`,
    stronger than merely strict block lower triangular.  This proves the
    valuation/support assertion for all symbolic `s`; it does not prove
    surjectivity of `beta_k`, which still requires relation-compatible right
    inverses.
58. Note 1156 proposes an explicit all-order spine lift at `v=s` from the
    Hermite factorization `H_s=H_1 H_(s-1)`: apply the finite Toeplitz operator
    `Pi_B H_1(J)` to the level-`s-1` spine source.  Since the constant term of
    `H_1` is one and `J` raises excess, the proposed lift preserves the unit
    spine jet and gives the desired first-stage packet; truncation is exact on
    lower rows because omitted source positions only reach the wall.  This is
    currently a formal construction pending direct coefficient-matrix
    verification; it must not yet be counted as a proof of beta surjectivity.
59. Note 1157 formulates a fixed-field branch-packet truncation lemma under
    explicit strong hypotheses: Galois-stable branches over a fixed `K`,
    recursively bounded integral jets after a uniform denominator, uniform
    Cauchy bounds for every conjugate, and defect annihilation.  It yields an
    algebraic-integer interpolant and a norm contradiction when the tail is
    below the finite leading determinant.  The general simple-zero problem
    fails these hypotheses at present because branch coefficients lie in
    `K(c,exp(c))`, packets may grow with interpolation order, and conjugate
    bounds are not uniform.
60. The `v=s` spine lift is now an exact verified construction, not merely a
    formal candidate.  Since `H_s=H_1 H_(s-1)`, taking a level-`s-1` spine
    source `y` and setting `x_<s=Pi_B H_1(J)y`, `x_s` equal to the matching
    level-`s` spine gives `A_<s x_<s=A_s x_s` on every lower row; omitted
    terms reach only the wall.  The constant term of `H_1` is one, so the
    leading jet is unchanged.  The checker
    `tools/check-d2-closed-spine-lifts.py` passes over Q for `s=1,...,5`, both
    spines, all lower q<B and the tested deficit window.  Since q=0 has no
    arm symbols, this proves the closed spine relation-compatible lift for
    the boundary chart.  General `v<s` still requires arm-packet lifts.
61. The Hermite factorization explains exactly why the boundary construction
    does not immediately solve the arms.  For `v=s`, the lower chart contains
    the same two spine labels, so `H_1(J)` changes only the Hermite power and
    preserves the chart prefactor.  For `v<s`, lowering to `v-1` changes
    `q` and relabels an arm by shifts in both its `a` and `r` indices; the
    generating symbol also carries different powers of `w` and `tw`.  A mere
    `H_1(J)` factor therefore cannot match the arm leading term.  The next
    missing construction is an additional lowering/syzygy operator for these
    arm labels, to be identified explicitly rather than inferred from the
    spine identity.
62. The first evaluated arm obstruction is now exact.  On the `s=2,v=1`
    page, every current arm column with radial shift `u=0,...,5` has augmented
    rank one larger than the full `v=0` lower-image rank, even when all lower
    columns are allowed.  At `u>=6` the column enters the image, which is a
    post-wall tail effect.  Note 1159 records this certificate.  Therefore an
    arm lift requires a genuine wall correction/syzygy; the missing operator is
    not merely a normalization choice.
63. Coupling both natural relabelings does not remove the obstruction.  The
    exact checker in Note 1159 adds `(a+2,r)` and `(a+1,r+1)` lower arms,
    multiplies by `H_1`, and permits finite polynomial corrections from both
    spines.  For `(s,v)=(2,1),(3,1),(3,2)` the target-arm rank gap remains
    respectively `2,4,2`, stable under larger truncations.  Hence the next
    construction must introduce a genuinely new wall generator, a cross-`v`
    syzygy, or an explicit Hermite-lowering quotient.
64. The cross-`v` collision chains have now been rechecked from the exact
    generating functions through `s=10` by `tools/check-universal-q-chain.py`.
    For both endpoint deficits `D=2s` and `D=2s+1`, every adjacent chain
    difference is exactly `B_(d,m) R^v Q`, and the full difference flag is
    `B_(d,m) span{Q,...,Q^m}` with universal `Q`.  This removes any remaining
    local-symbol ambiguity.  The only unresolved local-to-finite step is the
    wall no-backflow/injection statement for these Q-power endpoint states.
65. Note 1160 proves a genuine all-order sector of the residual-support bound.
    For `v=0`, the coefficient matrix splits by the exact slope `q-d=u-a`
    and becomes a rational Padé/Popov module.  Its terminal output has the
    form `z^nu Q(z)/(1+z)^(2s+1)` with `nu<=2s+1`, giving boundary support
    `d<=3s+1 < B-(m+1)` for `s>=2`; the `s=1` exception is checked directly.
    The checker `tools/check-d2-v0-pade-popov.py` passes over Q for `s=1,2,3`.
    The remaining full RSB is exactly the coupled `v>0` mixed Popov block,
    whose excess cokernel has dimension `s^2(s+1)^2`; treating it as a direct
    sum would be an unjustified assumption.
66. Note 1161 gives the exact mixed obstruction.  Writing `ell=v+j` and
    primary slope `lambda=u-a-v`, the full lower map is block triangular:
    `M_(lambda,mu)=0` for `mu>lambda`, diagonal blocks are shifted v=0
    Padé matrices, and the `j`-th subdiagonal is multiplication by `z^(2j)`
    with coefficient `v! S(v+j,v)/(v+j)!`.  The unresolved classes are the
    resulting maps into the cokernels of earlier Padé blocks.  Their total
    mixed defect is `s^2(s+1)^2`; a diagonal-by-v proof cannot control it.
    A conditional support bound `d<=N+2s` follows if the cokernel lifts stay
    within the source-cap strip.  Proving precisely that cap estimate is the
    remaining pointed wall-injection problem.
67. The mixed operator identity is independently checked over Q.  The new
    `tools/check-mixed-hermite-popov-extension.py` verifies 465 excess terms
    for `s<=4`: each `ell=v+j` term has slope `u-a-ell`, the exact
    `z^(2j)` shift, and the Stirling coefficient
    `v! S(v+j,v)/(v+j)!`.  This confirms the block-triangular decomposition
    in Note 1161; it does not assume or conceal the missing source-cap bound.
68. The saturated honest chart has an exact cap-contraction graph: every
    non-axis type has a predecessor lowering the activation by one, and the
    forward adjacent-cap channels raise the normalized activation by exactly
    two.  `tools/check-endpoint-leakage-cokernel.py --maximum 30` passes.  This
    supplies the combinatorial contraction needed for a future mixed-cap
    estimate, but does not yet prove that the corresponding cokernel lift
    avoids the finite source wall.
69. Note 1162 turns the mixed cap issue into an explicit displacement
    inequality.  A `j`-excess correction from `(u,a,r,v)` to `(a',r',v')`
    uses source index `u'=u+(a'+v'-(a+v)-j)`.  Thus the condition
    `a'+v'<=a+v+j` for every relevant Padé-cokernel representative is a
    sufficient inductive criterion for no source-cap backflow.  This is now a
    precise target for the mixed wall-injection proof.

## 2. Statements explicitly disproved

1. Old boundary labels are not an intrinsic triangular chart from distance
   four onward.
2. The full `(2b+1)`-dimensional endpoint EGB block does not survive lower
   same-grade elimination.  It fails first at `b=2`; the actual quotient rank
   is three while the proposed block rank is five.
3. The cross-depth intersection does not have dimension `4s-2` for all `s`.
   At `s=5` its dimension is 20, not 18.
4. The naive even half-Ferrers set is not successor closed.  It fails first
   at `(n,b)=(5,1)` because the Toeplitz factor produces a nonzero depth-one
   residual.
5. The actual masked page jump is not entrywise equal to the endpoint tail.
   A nonzero window commutator is present.
6. The whole intermediate Ferrers band is not stable under honest Hermite
   dilation, even after adjoining only the current strip.
7. The `R/H` overlap kernel is not a second endpoint homology arm.  It is
   killed by the next Koszul differential.  Consequently a path count that
   derives the two rim arms directly from the cokernel and this kernel does
   not prove the RCI upper bound.
8. Kernel nesting is not equivalent to
   `row(E_m) subset row(E_(m+1))`.  The correct condition is
   `col(E_m) subset col(E_(m+1))`, equivalently the corresponding row-space
   inclusion after transposing.  The actual `s=2` chart already violates
   the old untransposed statement, so the relative Schur-minor construction
   of Notes 1118/1122 is not a proof of QRSB or JNB.

## 3. The three exact remaining local lemmas

### WCA/JNB

For the row-dependent source-window mask `P_q`, prove the remaining quotient
residual support bound

\[
 K_m=K_{m+1}+\bigl(K_m\cap\{d<B-(m+1)\}\bigr).
\]

The entrywise commutator formula of Note 1116 then annihilates the selected
low-strip representatives at each of the two consecutive levels.  Next prove that the
remaining endpoint-tail Toeplitz rank profile jumps exactly at `Pi_n`.  The
`(2,2)` chart is a separate finite base case.  The present finite checker
proves equality of rank profiles, not entrywise equality of the actual jump
and the endpoint-only matrix.
Before using QRSB one must first prove the all-order column-space nesting.
With a maximal minor of `E_(m+1)` fixed, this is an explicit family of
mixed bordered minors that must **vanish** (Note 1131).  Only after that may
the equality of high-coordinate projections be attacked; the former
alternating Schur-border recurrence is not currently valid.

### Actual ORC / JNB transport

The formal odd-residue problem is closed: the even half-depth set completes
to the full prefix through one universal nested odd-`Qhat` flag.  Radial
transport through every finite wall is now proved causal.  What remains is
JNB itself: identify the formal monomial prefix with the actual `Pi_n`
source order after old-image reduction.  Conditional on JNB, the
unit Toeplitz factor has determinant one and Note 1106 applies.  Treating all
`(b,j)` residuals as separate independent directions is false (the first
dimension contradiction is at `n=13`).

### RCI

Prove in genuine Newton coordinates that the multi-rim cascade is exactly

\[
 \operatorname{row}(E_s)\cap\operatorname{row}(L_s)
 =\operatorname{row}(E_s)\cap\operatorname{row}(L_s^0).
\]

Candidate independence and all row-label cutoff inequalities are proved.
The cross-weight split homotopy is exact before the terminal source wall,
but its `S` section leaves the honest fan at `u=B-1`.  One must classify that
endpoint remainder.  Its normalized mapping cone is now known to have one
root and no higher homology, so the remaining containment statement is that
the actual evaluated root is absorbed after pointed old-row reduction
(equivalently, prove the pointed no-backflow statement).  The other
remaining theorem is the upper bound excluding common rows outside `C_s`,
including after the current strip is adjoined.  The earlier two-arm endpoint
path count is only a numerical model, because its proposed `R/H` homology arm
is a Koszul boundary.

## 4. Finite certificates retained

At two independent good primes:

* actual source-pivot shells agree with the corrected recursion through
  `s=5` in the audited cases;
* Newton rim cascades equal both old and full intersections for `s=1,...,5`;
* current growth is zero for `s=1,...,5`;
* the endpoint quotient has rank three through the symbolic ranges tested;
* the three-channel jet determinant and factorial tail agree through
  `b=8`, depth ten.
* the correctly typed torsion-root audit through `s=5` finds every
  deficit-two shell column zero although its raw source row is nonzero;
  deficit three is the first surviving quotient class in the observed
  distances, while higher tested deficits vanish.  This is finite-field
  diagnostic evidence for the deficit-two coloop, not an all-order proof.

These are exact finite rank/minor certificates, not all-order proofs.

## 5. Route back to the global problem

`RCI` proves the stable-boundary identity of Note 1071.  `WCA/JNB` and the
now-formal ORC factorization provide the intrinsic triangular/half
factorization needed to prove the same identity by the endpoint route and
identify its nonzero determinants.  Only
after this local stable boundary is closed can the argument return to the
nonstable overlap and the Ax--Schanuel arithmetic bridge.  None of the local
identities alone proves Schanuel or its negation.
