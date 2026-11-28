# Fixed-node derivative primitive-certificate no-go theorem

Date: 2026-11-28

## 0. Verdict

The additive primitive-certificate conjecture in
`DIFFERENTIAL-SUBRESULTANT-QUOTIENT-EXPERIMENT.md` is false for a single
fixed node, even after the polynomial gcd of all derivatives is divided
out.  The obstruction is not an ordinary resultant artifact.  It is the
primitive adjacent-Pluecker quotient itself.

For every `A>=1` and every nonzero fixed node `c`, there is an affine pencil

\[
 P_T(Z,W)\in\mathbf Z[T,Z,W],\qquad
 \deg_ZP_T\le A,\quad\deg_WP_T\le A,              \tag{0.1}
\]

whose `K=A+1` consecutive genuine derivatives

\[
 q_k(T,Z)=(D^kP_T)(Z,c),\qquad D=\partial_Z+W\partial_W, \tag{0.2}
\]

have gcd one over `Q(T)[Z]`, and also after every specialization outside
`A+1` fixed exceptional values.  Nevertheless their first-prolongation
primitive certificate quotient has

\[
 h_{\rm cert}(P_M)=A\log|M|+O_A(1),               \tag{0.3}
\]

whereas `log H(P_M)=log|M|+O_A(1)`.  Thus the worst-case cost is genuinely
`degree times height`, not additive or one-Lipschitz, in this balanced
`B=A`, `K=A+1` regime.  This does not by itself settle the active
anisotropic window `B<<K`.

```text
FIXED_NODE_ADDITIVE_PRIMITIVE_CERTIFICATE_BOUND:  REFUTED
COUNTEREXAMPLE_IS_GENUINE_CONSECUTIVE_D_JETS:    PROVED
GENERIC_AND_LARGE_SPECIALIZED_DERIVATIVE_GCD:    ONE
CERTIFICATE_SLOPE_OVER_INPUT_SLOPE:              A
PURE_ADDITIVE_B0_THRESHOLD_K_GE_A_PLUS_1:        PROVED
FULL_D_K_GE_A_PLUS_1_RESCUE:                     FALSE
K_GT_A_PLUS_B_ANISOTROPIC_DEFECT_EXAMPLES:       VERIFIED
ACTIVE_ANISOTROPIC_AB_OVER_K_LOWER_BOUND:         OPEN
GROWING_ORBIT_SAME_SOURCE_ROUTE:                  NOT_REFUTED
SCHANUEL_PROVED:                                  FALSE
```

## 1. The primitive certificate invariant

Let `C(T)` be the `(A+1) by K` matrix whose `k`-th column is the coefficient
vector of `q_k(T,Z)` in `1,Z,...,Z^A`.  Its first prolongation is the
coefficient matrix

\[
 S(C):\mathbf Z[T]^{2K}\longrightarrow
       \mathbf Z[T][Z]_{\le A+1}                 \tag{1.1}
\]

of the generators `q_k,Zq_k`.  Let `S_+(C)` be obtained by deleting the
constant-coefficient row.  For a full-row-rank matrix `M`, write
`pl_prim(M)` for its maximal-minor vector divided by the polynomial gcd of
its entries.  At a large integer specialization `T=M`, define

\[
 h_{\rm cert}(M)=
 \log\frac{\|\operatorname{pl}_{\rm prim}S_+(C(M))\|_2}
                {\|\operatorname{pl}_{\rm prim}S(C(M))\|_2}. \tag{1.2}
\]

This is exactly the adjacent primitive-Pluecker covolume computed by
`quotient_data`: Gram determinants give the two Pluecker norms and Smith
determinantal divisors remove their contents.  Hence its slope along a
one-parameter pencil is

\[
 \deg\operatorname{pl}_{\rm prim}S_+
 -\deg\operatorname{pl}_{\rm prim}S.             \tag{1.3}
\]

There is no hidden specialization-content loophole here.  If an integral
polynomial vector is primitive over `Q[T]`, a polynomial Bezout combination
of its coordinates is a fixed nonzero integer.  Therefore the integer gcd
of its coordinates at every `T=M` divides that fixed integer.  Primitive
normalization after specialization changes its logarithmic norm by only
`O_A(1)`.  Thus (1.3) gives the integer Smith--Gram asymptotic (0.3), not
merely a function-field proxy.

## 2. General Veronese counterexample

Choose pairwise distinct integers

\[
 t_0,\ldots,t_A,\qquad \lambda_0,\ldots,\lambda_A,
\]

and let `V=(lambda_j^i)_(0<=i,j<=A)`.  After clearing one fixed denominator,
set

\[
 C(T)^t=V\,\operatorname{diag}(T-t_0,\ldots,T-t_A)V^{-1}. \tag{2.1}
\]

It is an affine pencil with leading coefficient the identity.  If its
columns represent `q_0,...,q_A`, then for `T` outside the `t_i`, `C(T)` is
invertible.  The tuple spans all of `Q[Z]_{<=A}`, and therefore

\[
 \gcd_Z(q_0,\ldots,q_A)=1.                        \tag{2.2}
\]

At `T=t_i`, the image of `C(t_i)` is exactly the codimension-one space of
polynomials vanishing at `Z=lambda_i`.  Its first prolongation is therefore
the `(A+1)`-dimensional space

\[
 (Z-\lambda_i)\mathbf Q[Z]_{\le A}.              \tag{2.3}
\]

Consequently `S(C(t_i))` has corank one, while projection of (2.3) away
from the constant coefficient is injective and `S_+(C(t_i))` has full row
rank.  The eigenvalue `T-t_i` is transverse, so the loss is simple.  There
are no other bad fibers because `C(T)` is invertible elsewhere.  Thus

\[
 \gcd(\text{maximal minors of }S)=\prod_{i=0}^A(T-t_i),
 \qquad
 \gcd(\text{maximal minors of }S_+)=1.            \tag{2.4}
\]

At infinity `C(T)=T I+O(1)`.  Both `S(I)` and `S_+(I)` have full row rank,
so maximal minors attain the entrywise degree bounds `A+2` and `A+1`.
After (2.4) is removed, the primitive degrees are therefore

\[
 \deg\operatorname{pl}_{\rm prim}S=1,
 \qquad
 \deg\operatorname{pl}_{\rm prim}S_+=A+1.        \tag{2.5}
\]

Equations (1.3) and (2.5) prove the exact defect `A`.

## 3. Why these are genuine same-source D-jets

The counterexample above is not merely an arbitrary polynomial tuple.  Let
`K=A+1`, `B=A`, and prescribe its columns as `q_0,...,q_A`.  Put

\[
 r_k=\sum_{a=0}^k(-1)^a\binom ka\partial_Z^a q_{k-a}. \tag{3.1}
\]

If `P=sum_(j=0)^A P_j(Z)W^j`, then at `W=c`

\[
 r_k=(W\partial_W)^kP(Z,c)=\sum_{j=0}^A j^k c^jP_j(Z). \tag{3.2}
\]

The matrix `(j^k c^j)_(0<=k,j<=A)` is invertible for `c!=0`.  Equations
(3.1)--(3.2) uniquely reconstruct rational polynomials `P_j`; clearing a
denominator independent of `T` gives (0.1) over `Z`.  Direct substitution
then gives (0.2), up to that harmless common integer scale.

This proves a useful surjectivity fact:

> When `B>=K-1`, the first `K` fixed-node `D`-jets can be an arbitrary
> `K`-tuple of polynomials of `Z`-degree at most `A`.

Thus no theorem based only on consecutive derivatives from the same `P`
can improve the general polynomial-tuple certificate height in this range.

## 4. The K threshold and the extra W term

There is a genuine positive boundary in the pure additive subclass `B=0`.
Then `D=partial_Z` on `P(Z)`, and if the family is indexed
`q_0,...,q_(K-1)`, inclusion of

\[
 q_A=P^{(A)}=A!\operatorname{lc}(P)               \tag{4.1}
\]

requires `K>=A+1`, not merely `K>=A`.  A constant certificate is then
already present, with logarithmic combinatorial cost `O(A log A+log H(P))`.

For `K<A+1`, even a two-jet same-source example can have the ordinary
Bezout cost.  Take

\[
 q_0=Z^A,\qquad q_1=1-HZ.                         \tag{4.2}
\]

The reduced identity is

\[
 H^Aq_0+(1+HZ+\cdots+H^{A-1}Z^{A-1})q_1=1.       \tag{4.3}
\]

It is forced: reducing any certificate modulo `1-HZ` gives its `q_0`
coefficient the value `H^A` at `Z=1/H`.  Hence reduced certificate height is
at least `H^(A-1)`.  This pair is itself realized at any fixed `c!=0` by

\[
 \widetilde P=c(q_0-q_1+q_0')+(q_1-q_0')W,        \tag{4.4}
\]

for which `P(Z,c)=c q_0` and `(DP)(Z,c)=c q_1`.

The positive boundary (4.1) does **not** extend to the full derivation.
The term `W partial_W` preserves `Z`-degree, so `D^A P(Z,c)` need not be a
constant.  More decisively, Section 3 realizes the Veronese obstruction
with `K=A+1`.  The extra spectral degree has exactly enough freedom to
defeat the ordinary-derivative terminal constant.

## 5. Balanced scale consequence and anisotropic audit

For fixed `A`, specializing the affine pencil at a large integer `M` gives

\[
 \log H(P_M)=\log M+O_A(1),\qquad
 h_{\rm cert}(P_M)=A\log M+O_A(1).                \tag{5.1}
\]

Taking `M` larger than the fixed interpolation denominators makes the ratio
of slopes arbitrarily close to `A`.  In this construction `B=A` and
`K=A+1`, so already `AB/K=Theta(A)` and the example realizes

\[
 h_{\rm cert}=\Theta((AB/K)\log H(P))             \tag{5.2}
\]

in the worst case.  This is also the number of isolated contact fibers
permitted by the general multiplicity-forest dimension count in this
balanced regime.

It is **not** legitimate to substitute the active parameters directly into
(5.2).  The explicit proof used `B>=K-1`, while the active window has

\[
 A=N^{1.2+o(1)},\qquad B=N^{0.5+o(1)},\qquad
 K=N^{1.25+o(1)},                                 \tag{5.3}
\]

and hence `B<<K`.  The extra jets `q_(B+1),...,q_(K-1)` obey recurrence
constraints and cannot be prescribed freely by the spectral inversion in
Section 3.  Therefore an active-window lower bound

\[
 h_{\rm cert}=\Omega((AB/K)\log H(P))             \tag{5.4}
\]

remains open, as does an additive upper bound specialized to that window.

There is nevertheless exact evidence that merely crossing `K>A+B` does not
force the certificate height to collapse.  Integral affine pencils produced
by imposing all `K` contact equations at `r` fibers give:

```text
(A,B,K,r)   K>A+B   primitive degrees (S_+,S)   defect
(2,1,4,2)     yes             (3,2)                1
(3,1,5,3)     yes             (4,2)                2
```

In the first case every full maximal minor has the factor `T(T-1)`; selected
minors have gcd exactly that factor, while selected `S_+` minors have
constant gcd.  In the second case the corresponding exact factor is
`T(T-1)(T-2)`.  All derivatives `q_0,...,q_(K-1)`, including those with
`k>=B+1`, are present.  By the bounded-specialization-content argument of
Section 1, their integer certificate heights have slopes respectively `1`
and `2` times `log|T|`.  These examples support a possible `r-1` defect law,
but two finite cases plus the dimension estimate `rK<=2(A+1)(B+1)` are not
a proof of (5.4): uniform generic rank, transverse contact, and absence of
extra `S_+` base factors still require an all-parameter theorem.

The single-coefficient and nested arcs in the earlier experiment remain
correct computations; they simply avoid the isolated Veronese base locus.
They cannot support a uniform theorem.

## 6. Surviving route

This no-go result applies to unrestricted one-fixed-node families, and the
aligned construction in
`PROLONGATION-BASE-LOCUS-BARRIER.md` also rules out a fixed pair of nodes.
It does not refute a theorem restricted to the active anisotropic window,
nor the growing translated family

\[
 D^kP(mU+V,3\,2^m),                               \tag{6.1}
\]

where the number of node-jet conditions exceeds the coefficient dimension.
A viable theorem must exploit either the high-jet recurrence specific to
`B<<K`, or that global overdetermination, before taking primitive contents.
Derivative-gcd division alone, without either extra structure, is
insufficient.

## 7. Reproduction

Run

```powershell
python computations/check_fixed_node_derivative_primitive_certificate_nogo.py
python computations/check_fixed_node_anisotropic_contact_fibers.py
```

The checker verifies the short two-jet Bezout identity and its same-source
realization, reconstructs genuine `D`-jet pencils from Veronese tuples,
checks generic and specialized gcd one, verifies the exact primitive degree
profiles, and checks specialized Smith--Gram slopes for `A=1,2,3`.  It
performs no large parameter enumeration.  The second checker verifies the
two `K>A+B` pencils using only selected determinant witnesses and exact rank
loss at the prescribed fibers.
