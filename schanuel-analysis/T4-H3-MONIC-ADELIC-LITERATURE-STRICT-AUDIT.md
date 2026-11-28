# Monic adelic contact problem: strict primary-literature audit

Date: 2026-11-28

## 0. Target and strict verdict

The active integer-height gate is the following exact problem.  Put

\[
 N=\lfloor s^2/2\rfloor.
\]

Find

\[
 F_s(z,y)=y^s+\sum_{k=0}^{s-1}B_k(z)y^k,
 \qquad B_k\in\mathbf Z[z],\quad \deg B_k<s,
\tag{0.1}
\]

such that

\[
 \operatorname{ord}_{z=0}F_s(z,e^z-1)\ge N,
 \qquad \log H(F_s)=o(s^2).
\tag{0.2}
\]

This audit looked only for theorems which simultaneously provide:

```text
(I)   integral coefficients over Z (not merely over Qbar);
(M)   the marked coefficient [y^s]F_s is literally 1;
(C)   contact order N=floor(s^2/2) with deg_z B_k<s;
(H)   logarithmic coefficient height o(s^2), uniformly as s grows.
```

No theorem found in the four closest primary-literature families satisfies
all four conditions.  In particular, a monic normalization over a field is
not condition (M): clearing its denominators generally changes the marked
coefficient to a nonunit.

```text
EXPLICIT_EXPONENTIAL_HERMITE_PADE:             I+C, NOT M+H
SHIFTED_POPOV_APPROXIMANT_BASIS:               C+FIELD_MONIC, NOT I+M+H
FRACTION_FREE_INTERPOLANT_BASIS:               I+C, NOT M+H
BOST_KUNNEMANN_EXTENSION_CLASS:                I+M EXACTLY MODELED, H OPEN
GAUDRON_ADELIC_AUXILIARY_SECTION:              C+GLOBAL_HEIGHT, NOT I+M
BHARGAVA_P_ORDERING_REGULAR_BASIS:             LOCAL I, CHEAP z-BASIS, NOT C+H
PUBLISHED_I+M+C+H_THEOREM:                     NOT FOUND
SCHANUEL_PROVED:                                FALSE
```

The useful positive extraction is narrower but rigorous: Bhargava/Newton
coordinates give a marked-preserving change of basis in the `z` direction
whose logarithmic cost is only `O(s log s)=o(s^2)`.  Thus the `z`-basis may be
adapted prime by prime without spending the critical budget.  What remains
missing is a single globally integral choice of the lower `y`-coefficients
which realizes (0.2).

## 1. Explicit integral Hermite--Pade systems

### 1.1 The theorem that is actually available

Waldschmidt's Proposition 2.7 records Hermite's explicit type-II construction.
For nonnegative `n_0,...,n_m`, put

\[
 f(t)=\prod_{j=0}^{m}(t-j)^{n_j},\qquad D=\sum_j n_j.
\]

The derivative polynomials `Q,P_1,...,P_m` satisfy

\[
 Q(x)e^{\mu x}-P_\mu(x)=O(x^{D+1}),
\]

and `Q/n_0!`, respectively `P_mu/n_mu!`, have integral coefficients.

Primary source:

- Michel Waldschmidt, *An introduction to irrationality and transcendence
  methods*, Proposition 2.7 and Lemma 2.8,
  https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/IntroductionDiophantineMethods.pdf

### 1.2 Exact mapping to (0.1)--(0.2)

The construction supplies integrality and high contact for a **type-II**
system with one common polynomial `Q`.  The active target is a **type-I**
row with a prescribed endpoint coefficient.  Moreover the leading nonzero
coefficient of `Q/n_0!` is

\[
 \frac{f^{(n_0)}(0)}{n_0!}
 =\prod_{j=1}^{m}(-j)^{n_j},                         \tag{1.1}
\]

which is normally far from a unit.  Normalizing (1.1) to one is legitimate
over `Q`, but destroys integral coefficients.  Mahler inverse-transpose
duality has the same problem: the transfer divides by a determinant, and no
published cofactor-content theorem keeps the distinguished coordinate equal
to one.

The explicit formulas also do not give a growing-rank `o(s^2)` height bound
for the literal type-I endpoint row.  They are therefore a source of local
divisibility identities, not a solution of the marked height gate.

## 2. Approximant bases and integral normal forms

### 2.1 Shifted Popov bases

For a matrix of truncated series over a field `K`, Jeannerod--Neiger--Villard
prove that the module of approximants has a canonical shifted-Popov basis.
The pivot entries are monic and the sum of the minimal column degrees is at
most the total approximation order.

Primary source:

- Claude-Pierre Jeannerod, Vincent Neiger, and Gilles Villard,
  *Fast computation of approximant bases in canonical form*, especially
  Problem 1 and Lemma 2.2, https://arxiv.org/abs/1801.04553

Map the input functions to

\[
 1,(e^z-1),\ldots,(e^z-1)^s
\]

truncated modulo `z^N`, and use the shift encoding `deg B_k<s`.  The
approximant module then contains exactly the homogeneous contact rows.
However, the theorem assumes a **field**.  Its monic pivot is a normalization
in `K[z]`; it is not the assertion that the coefficient of the fixed component
`y^s` is one in a vector over `Z[z]`.  Clearing denominators multiplies that
coefficient by the common denominator.  The arithmetic-operation bound also
does not bound numerator/denominator height.

There is a second mismatch: Popov monicity refers to the leading coefficient
in the polynomial variable of the pivot component.  In (0.1), the marked datum
is the entire component multiplying `y^s`, which must be the constant
polynomial one.  A shift can favor that component but cannot force its content
to be a unit in the integral approximant lattice.

### 2.2 Fraction-free rational interpolation

Beckermann--Labahn give fraction-free algorithms over an integral domain for
Padé, Hermite--Padé, Newton--Padé, simultaneous Padé and matrix interpolation.
Their formalism includes confluent derivative and Newton divided-difference
functionals.

Primary source:

- Bernhard Beckermann and George Labahn, *Fraction-free computation of
  matrix rational interpolants and matrix GCDs*, SIAM J. Matrix Anal. Appl.
  22 (2000), 114--144,
  https://cs.uwaterloo.ca/~glabahn/Papers/siam.pdf

This result genuinely prevents divisions during computation.  It does **not**
assert that a prescribed component is a unit, nor does “fraction-free” mean
small final coefficients.  Pseudo-division retains determinant/content
factors; its output can be an integral multiple of the primitive row.  The
paper controls arithmetic complexity and intermediate representation, not an
asymptotic `o(s^2)` height of the primitive marked solution.

Consequently neither Popov canonicality nor fraction-free arithmetic closes
the arithmetic normalization gap.  The missing algorithmic theorem would be
an **anchored primitive Popov theorem** bounding the content quotient of the
specific `y^s` pivot.

## 3. Adelic Siegel lemmas and Bost slopes

### 3.1 The exact marked object is an arithmetic extension class

Let `A_s c=-b_s` be the matrix form of (0.1)--(0.2), and write

\[
 0\longrightarrow K_s\longrightarrow
 E_s:=\ker_{\mathbf Z}[A_s\mid b_s]
 \stackrel{\pi}{\longrightarrow}\mathbf Z\longrightarrow0,\tag{3.1}
\]

where `pi` is the marked coordinate.  A splitting of (3.1) over `Z` is
exactly an integral contact row whose marked coordinate is one.

Bost--Kunnemann's arithmetic extension group is therefore the closest exact
published framework.  Corollary 3.5.5 identifies the size of an admissible
extension with the least distance of an integral trivialization from the
orthogonal splitting.  Proposition 3.7.1 identifies the maximum over extension
classes with a covering radius.  Theorem 3.7.2 gives

\[
 \rho(L)\lambda_1(L^*)\le \frac{\operatorname{rk}L}{2}.\tag{3.2}
\]

Primary source:

- Jean-Benoit Bost and Klaus Kunnemann, *Hermitian vector bundles and
  extension groups on arithmetic schemes. I. Geometry of numbers*,
  Corollary 3.5.5 and Theorems 3.7.2--3.7.3,
  https://arxiv.org/abs/math/0701343

Thus this theory preserves the marked coordinate in exactly the right
integral sense.  But its general quantitative theorem is uniform over all
extension classes and factors through the full covering radius.  For the
active `K_s`, the audited exponentially short dual direction makes (3.2)
critical/exponential on the `s^2` scale.  No theorem in the paper bounds the
particular class represented by `b_s` by `exp(o(s^2))`.

### 3.2 Absolute and approximate adelic Siegel lemmas

Gaudron's auxiliary-section formulation twists adelic norms by evaluation
maps.  His absolute approximate Siegel lemma gives a nonzero
`x in E tensor_Q Qbar` with a height bound involving rank ratios and operator
norms.  It is particularly useful because finite and Archimedean estimates may
be taken from different presentations of the same subspace.

Primary source:

- Eric Gaudron, *Minorations simultanees de formes lineaires de logarithmes
  de nombres algebriques*, Section 4.1, especially the “lemme de Siegel
  approche absolu”, Bull. Soc. Math. France 142 (2014), 1--62,
  https://lmbp.uca.fr/~gaudron/art12.pdf

This theorem chooses a nonzero projective vector over an algebraic extension.
It neither chooses a splitting of (3.1) over `Z` nor forces one coordinate to
be `+/-1`.  Dividing by its marked coordinate is a projective normalization
and generally loses integrality.  The universal `1/2 log(rank)` term is also
`Theta(log s)` per selected vector; this is harmless once, but using a full
rank-`Theta(s^2)` basis would cost `Theta(s^2 log s)`.

The slope method can still be used after one proves that the **specific**
extension class has small phase, or after proving near-semistability of every
quotient of `K_s`.  It does not supply either fact by itself.

## 4. Formal groups and p-integrability

Bost's formal-leaf method attaches finite-place radii and jet norms to an
algebraic foliation.  For commuting derivations, the formal flow is expanded
by a Taylor formula; `p`-integrability produces the decisive non-Archimedean
gain.  Gaudron's Chudnovsky change of variables similarly optimizes the
ultrametric norms of formal logarithm coordinates.

Primary sources:

- Jean-Benoit Bost, *Algebraic leaves of algebraic foliations over number
  fields*, especially Sections 3.4 and 4,
  https://numdam.org/item/10.1007/s10240-001-8191-3.pdf
- Eric Gaudron, op. cit., Sections 4--6,
  https://lmbp.uca.fr/~gaudron/art12.pdf

For the active curve `y=e^z-1`, this literature validates the strategy of
using strict local coordinates

\[
 y_q=(e^{qz}-1)/q,
 \qquad z=\log(1+qy_q)/q,
\]

and attaching finite-place gains to the same jet map.  It does not construct
the polynomial (0.1).  Bost's theorems are algebraicity criteria derived from
all jet quotients; Gaudron's auxiliary section is selected homogeneously.
Neither theorem retains a prescribed integral coefficient of that section.

The formal-group literature therefore supports the already proved
`p`-typical Witt--Newton coordinate theorem, but it leaves the same marked
adelic gluing problem open.

## 5. Bhargava p-orderings: what survives the height test

Bhargava associates to a subset `S` of a Dedekind domain local
`P`-orderings and factorial ideals.  When the relevant factorial ideals are
principal, they produce Pólya-style regular bases for `Int(S,R)`.  The later
paper constructs higher differentiability/analyticity-adapted local bases.

Primary sources:

- Manjul Bhargava, *P-orderings and polynomial functions on arbitrary
  subsets of Dedekind rings*, J. reine angew. Math. 490 (1997), 101--128,
  https://eudml.org/doc/153942
- Manjul Bhargava, *On P-orderings, rings of integer-valued polynomials,
  and ultrametric analysis*, J. Amer. Math. Soc. 22 (2009), 963--993,
  https://doi.org/10.1090/S0894-0347-09-00638-9

For `R=Z` and `S=Z`, the regular basis is the binomial/Newton basis

\[
 \binom zr=\frac{z(z-1)\cdots(z-r+1)}{r!}.
\]

This gives a useful but limited conclusion for (0.1): changing each
`B_k(z)` between monomials and falling factorials

\[
 z^{\underline r}=z(z-1)\cdots(z-r+1)
\]

preserves integrality, degree, and the marked term `y^s`.  The two transition
matrices are the signed/ordinary Stirling matrices.  For `r<s`, their entries
are bounded crudely by `r!` times a subexponential combinatorial factor, so

\[
 \log\|T_s\|_\infty+\log\|T_s^{-1}\|_\infty
 =O(s\log s)=o(s^2).                                 \tag{5.1}
\]

Hence Newton preconditioning in the `z` direction is free at the required
scale.

What Bhargava's theorem does not give is equally important:

1. a `P`-ordering is local and controls integer-valued evaluations, whereas
   (0.2) is contact along one formal exponential curve;
2. a regular basis is a basis of a homogeneous module, not a representative
   of the affine marked fiber;
3. local regular bases need not be one common globally short basis, and the
   theorem contains no Archimedean coefficient-height estimate after adelic
   gluing;
4. derivative/confluent distributions require more data than an ordering of
   the underlying nodes, as the existing valuated-matroid counterexamples in
   this workspace show.

Thus (5.1) is a valid preconditioner, not the missing certificate theorem.

## 6. Exact missing theorem and recommended use of the literature

The literature reduces the live target to the following genuinely new
statement.

### Anchored adelic formal-group approximant-basis theorem

For the integral contact map

\[
 J_s:\bigoplus_{0\le k,r<s}\mathbf Z z^r y^k
 \longrightarrow \mathbf Z^N,
 \qquad F\longmapsto
 \bigl(\partial_z^hF(z,e^z-1)|_{z=0}\bigr)_{h<N},
\]

and the marked column `a_s=J_s(y^s)`, prove that the affine fiber

\[
 J_s(B)=-a_s
\]

contains `B` with

\[
 \log\|B\|_\infty=o(s^2).                            \tag{6.1}
\]

Equivalently, prove that the arithmetic extension class (3.1), rather than
the worst class in its torus, has size `o(s^2)` after including the norm of
the orthogonal splitting.

The four literature packages should be used in distinct roles:

```text
Popov / fraction-free HP:
    compute and expose primitive contents, but do not infer a height bound.

Bhargava / Newton coordinates:
    optimize each finite place and precondition z-jets at O(s log s) cost.

Bost--Kunnemann:
    retain the literal marked coordinate by treating it as an extension class.

Gaudron / formal-group slopes:
    attach finite and infinite norms to the same contact map and compare them.
```

The missing bridge is an endpoint-specific phase estimate, for example

\[
 \operatorname{dist}(\delta_s,K_s)\le \exp(o(s^2)),
\]

or an anchored primitive-Popov/content theorem implying it.  None of the
cited sources contains that bridge.

## 7. Audit conclusion

The strict answer to the literature question is negative: no located theorem
both preserves the monic/marked coordinate and proves the required
subquadratic height.  The search does, however, rule out a large class of
false transfers and identifies a coherent combination of existing tools.

The immediately usable new constraint is that future constructions may change
the `z`-basis to Newton/Bhargava coordinates freely on the `s^2` scale, but
must keep the `y^s` coordinate outside every projective normalization.  Any
argument which first obtains a small homogeneous vector and then divides by
its endpoint coordinate has not solved the integral problem.

