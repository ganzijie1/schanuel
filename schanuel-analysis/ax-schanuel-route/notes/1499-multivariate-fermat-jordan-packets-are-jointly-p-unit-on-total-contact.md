# Multivariate Fermat--Jordan packets are jointly `p`-unit on total contact

## 1. Outcome

Note 1495 proved that the one-variable Fermat--Euler operator

\[
                         Q_p(D)=D^p-D                       \tag{1.1}
\]

has no `p`-Smith slope on the actual high-contact lattice.  This note gives
the exact `d`-variable extension, including the sharp interpolation order
for an arbitrary integer Ferrers frequency set.

Let `Lambda` be a finite nonempty lower set in
`[0,D]^d cap Z^d`, let the amplitude indices form the box

\[
             \mathcal A=\{a:0\le a_i<m_i\},\qquad m_i\le p,             \tag{1.2}
\]

and assume that `p` is prime and `p>D`.  On the block with frequency
`lambda`, write

\[
             D_i=\lambda_i I+N_i,\qquad
             N_i e_{\lambda,a}=e_{\lambda,a-e_i}.          \tag{1.3}
\]

The exact Ferrers interpolation threshold is

\[
             \boxed{\ T_\Lambda=1+\max_{\lambda\in\Lambda}|\lambda|_1\ }.       \tag{1.4}
\]

It is not `|Lambda|`, nor the dimension of all polynomials in a surrounding
simplex.  For the total-order contact lattice `K_T`, if
`T>=T_Lambda`, then

\[
 (K_T/pK_T)\cap\bigcap_{i=1}^d\ker N_i=0.                 \tag{1.5}
\]

Since

\[
       Q_{p,i}=D_i^p-D_i\equiv-N_i\pmod p,                \tag{1.6}
\]

the joint first Koszul map

\[
 Q=(Q_{p,1},\ldots,Q_{p,d}):K_T\longrightarrow E^d       \tag{1.7}
\]

is injective modulo `p`.  Every one of its Smith factors is therefore a
`p`-unit.  A single `Q_{p,i}` can still have a large kernel on `K_T`; it is
the joint packet that has none.

Exterior powers of (1.7) remain injective modulo `p` and cannot restore
`p`-content.  The full ambient Koszul complex does contain genuine
`p`-content in higher degrees, but this is a different phenomenon: it lies
in ambient classes which are not reached from the contact source.  Thus a
higher-Koszul rescue needs a new contact-preserving connecting morphism; it
does not follow by exteriorizing the Fermat--Euler packet.

## 2. Multivariate Jordan and contact lattices

Use the divided-power exponential basis

\[
 e_{\lambda,a}(z)
   ={z_1^{a_1}\cdots z_d^{a_d}\over a_1!\cdots a_d!}
      e^{\lambda_1z_1+\cdots+\lambda_dz_d},
 \quad \lambda\in\Lambda,\ a\in\mathcal A.               \tag{2.1}
\]

It spans the free integral module

\[
                         E=\bigoplus_{\lambda,a}\mathbf Ze_{\lambda,a}.          \tag{2.2}
\]

For a multiindex `beta`, the raw jet at the origin is

\[
 A_\beta(\lambda,a)=
   \prod_{i=1}^d {\binom{\beta_i}{a_i}}
                         \lambda_i^{\beta_i-a_i},          \tag{2.3}
\]

with a zero factor when `a_i>beta_i`.  Define total-order contact by

\[
 K_T=\ker_{\mathbf Z}(A_\beta:|\beta|_1<T).                \tag{2.4}
\]

This kernel is saturated, because it is the kernel of a map between free
abelian groups with torsion-free target.  Consequently

\[
                         K_T/pK_T\hookrightarrow E/pE.     \tag{2.5}
\]

All claims below concern this saturated lattice, not a chosen family of
integer null vectors.

In characteristic `p`, the commuting binomial formula gives

\[
 (\lambda_iI+N_i)^p-(\lambda_iI+N_i)
   =(\lambda_i^p-\lambda_i)I+N_i^p-N_i=-N_i.              \tag{2.6}
\]

Here `lambda_i<p` and `N_i^p=0` because `m_i<=p`.  Moreover,

\[
 \bigcap_i\ker N_i
       =\bigoplus_{\lambda\in\Lambda}\mathbf F_p e_{\lambda,0}.       \tag{2.7}
\]

Thus only a multivariate frequency interpolation theorem is needed to
prove (1.5).

## 3. Sharp Ferrers interpolation order

Put

\[
                         r_\Lambda=\max_{\lambda\in\Lambda}|\lambda|_1.          \tag{3.1}
\]

For each `alpha in Lambda`, consider the integer-valued Newton polynomial

\[
                 B_\alpha(x)=\prod_{i=1}^d\binom{x_i}{\alpha_i}.       \tag{3.2}
\]

Its total degree is `|alpha|_1<=r_Lambda`.  Order `Lambda` by any linear
extension of the coordinatewise partial order.  Then

\[
 B_\alpha(\lambda)=0\quad\hbox{unless }\alpha\le\lambda,
 \qquad B_\alpha(\alpha)=1.                               \tag{3.3}
\]

The square Newton evaluation matrix is triangular with determinant one.
Because every `alpha_i<p`, its factorial denominators are units modulo `p`.
It follows that polynomials of total degree at most `r_Lambda`, equivalently
jets with `|beta|<r_Lambda+1`, interpolate all functions on `Lambda` over
`F_p`.  This proves the upper bound in (1.4).

The bound is sharp.  Choose `mu in Lambda` with `|mu|_1=r_Lambda`.  Since
`Lambda` is Ferrers, the entire box `0<=nu<=mu` lies in `Lambda`.  The
finite-difference functional

\[
 \ell_\mu(F)=
 \sum_{0\le\nu\le\mu}(-1)^{r_\Lambda-|\nu|_1}
       \binom{\mu}{\nu}F(\nu)                             \tag{3.4}
\]

annihilates every polynomial of total degree less than `r_Lambda`.  Its
coefficient vector is nonzero modulo `p`, because every `mu_i<p`.
Therefore interpolation fails at `T=r_Lambda`.  In fact (3.4) gives an
explicit nonzero vector

\[
 \sum_{\nu\le\mu}(-1)^{r_\Lambda-|\nu|_1}
       \binom{\mu}{\nu}e_{\nu,0}
 \in K_{r_\Lambda}\cap\bigcap_i\ker N_i.                 \tag{3.5}
\]

This proves both the minimality of (1.4) and the sharpness of the contact
statement.

Examples are immediate:

| Ferrers frequencies | exact `T_Lambda` |
|---|---:|
| simplex `|lambda|_1<=R` | `R+1` |
| box `0<=lambda_i<=s_i` | `1+sum_i s_i` |
| arbitrary lower set | `1+max_Lambda |lambda|_1` |

## 4. Joint Smith theorem

### Theorem 4.1

Under (1.2), `p>D`, and `T>=T_Lambda`, every Smith invariant of the
restricted joint matrix (1.7) is prime to `p`.

### Proof

Let `v` lie in the kernel of the reduction of (1.7).  By (2.6),
`N_i v=0` for every `i`, so (2.7) writes

\[
                         v=\sum_{\lambda\in\Lambda}c_\lambda e_{\lambda,0}.      \tag{4.1}
\]

As `v` comes from `K_T/pK_T`, every contact equation reduces to

\[
                   \sum_{\lambda\in\Lambda}c_\lambda\lambda^\beta=0,
                   \qquad |\beta|_1<T.                    \tag{4.2}
\]

Section 3 says that these rows have full column rank as soon as
`T>=T_Lambda`.  Hence all `c_lambda` vanish.  The reduced joint matrix has
full column rank, so an integral maximal minor is nonzero modulo `p`.
The integral matrix has full column rank and all of its Smith invariants are
`p`-units.  \(\square\)

This proof uses the largest total weight in the Ferrers diagram, not a
dimension count.  For the `d`-simplex of radius `R`, the needed contact is
only `R+1`, although the number of frequencies is `binom(R+d,d)`.

## 5. Why one operator may fail while the packet succeeds

The kernel of one nilpotent lowering operator is

\[
 \ker N_i=\operatorname {span}\{e_{\lambda,a}:a_i=0\},     \tag{5.1}
\]

which retains all other amplitude directions.  Contact interpolation kills
only the common bottom-amplitude space (2.7), not each space (5.1).

For the smallest example, take `d=2`, `Lambda={(0,0)}` and amplitudes
`0<=a_1,a_2<2`.  The exact threshold is `T_Lambda=1`.  Then `K_1` has basis
represented by

\[
                         e_{10},\quad e_{01},\quad e_{11}.              \tag{5.2}
\]

Modulo `p`, `Q_{p,1}=-N_1` kills `e_{01}` and `Q_{p,2}=-N_2` kills
`e_{10}`.  Each individual map has rank two on the three-dimensional
contact space, but their joint map has rank three.  Thus a coordinatewise
kernel is real; it supplies no joint Smith slope.

## 6. Exterior powers cannot recover the slope

Let `F=Q|_{K_T}` and let `k<=rank K_T`.  Since `F mod p` is injective,

\[
                    \bigwedge^k(F\bmod p)
       =\left(\bigwedge^kF\right)\bmod p                 \tag{6.1}
\]

is also injective.  Hence every Smith invariant of every nonzero exterior
power `wedge^k F` is a `p`-unit.  Taking minors, Pluecker coordinates, or
determinants of the joint packet cannot manufacture `p`-content which is
absent from its first map.

This differs from exteriorizing one coordinate `Q_{p,i}`.  Such an exterior
power can vanish because that coordinate has a kernel, but a zero invariant
is not a positive `p`-valuation and does not produce a nonzero-small-value
determinant.

## 7. The ambient Koszul complex does have `p`-content

There is a subtle but important qualification.  On the entire ambient
module define the cochain Koszul differential

\[
 \delta_k:E\otimes\bigwedge^k\mathbf Z^d
       \longrightarrow E\otimes\bigwedge^{k+1}\mathbf Z^d,
 \qquad
 \delta(v\otimes\omega)=\sum_iQ_{p,i}v\otimes e_i\wedge\omega.        \tag{7.1}
\]

Modulo `p`, this is the Koszul complex of the lowering maps `N_i`.  For a
rectangular amplitude module it is the tensor product of the one-variable
complexes `N_i`.  Its cohomology on every frequency block is

\[
                         \dim_{\mathbf F_p}H^k=\binom dk.   \tag{7.2}
\]

Over `Q`, the block at `lambda` is contractible whenever some
`lambda_i>=2`, because `Q_p(lambda_i+N_i)` is triangular with nonzero
diagonal `lambda_i^p-lambda_i`.  If every `lambda_i` is zero or one, then

\[
 Q_p(\lambda_i+N_i)=N_iU_i(N_i),\qquad
 U_i(0)=Q_p'(\lambda_i)\in\{-1,p-1\},                    \tag{7.3}
\]

and the commuting `U_i` are rational and `p`-local units.  These blocks
have the same Koszul cohomology as the `N_i` complex.

Consequently every frequency in

\[
                         \Lambda_{\rm out}
 =\Lambda\setminus\{0,1\}^d                              \tag{7.4}
\]

creates an exact rational-to-mod-`p` rank drop

\[
 \operatorname {rank}_{\mathbf Q}\delta_k
 -\operatorname {rank}_{\mathbf F_p}(\delta_k\bmod p)
       =|\Lambda_{\rm out}|\binom{d-1}{k},
       \qquad 0\le k<d.                                   \tag{7.5}
\]

Indeed, if `a_k` denotes the difference of the two ranks at differential
`k`, exactness of the rational complex and (7.2) give
`a_{k-1}+a_k=binom(d,k)`, with `a_{-1}=0`.  Pascal's identity yields
`a_k=binom(d-1,k)`, proving (7.5).

Thus the ambient higher differentials really do have Smith factors
divisible by `p`; it would be false to declare the whole Koszul complex
`p`-unit.

But (7.5) does not rescue the contact construction.  A vector from `K_T`
is not a degree-zero Koszul cycle modulo `p`, by Theorem 4.1.  Applying the
first differential gives an exact boundary, and applying the next gives
`delta_1 delta_0=0` identically.  The positive-degree classes in (7.2)
require independent higher-chain source data; they are not exterior powers
or images of the contact lattice.  Pulling them back to the target would
require a new chain-level correspondence which simultaneously:

1. lifts an ambient higher Koszul class;
2. restores total-order contact lost by leaving `K_T`; and
3. controls the denominators `lambda_i^p-lambda_i` in a return map.

None of these is furnished by the Fermat--Euler operators themselves.

## 8. Ledger and consequence

| construction | exact mod-`p` statement | consequence |
|---|---|---|
| one `Q_{p,i}` on `K_T` | may have kernel | no joint slope |
| joint first map on `K_T`, `T>=T_Lambda` | injective | all Smith factors `p`-unit |
| any exterior power of the joint map | injective | all nonzero Smith factors `p`-unit |
| ambient Koszul differential | rank drop (7.5) | genuine ambient `p`-content |
| pullback from ambient Koszul homology | no natural map from `K_T` | new correspondence required |

The multivariate packet therefore strengthens rather than weakens the
one-variable no-go at the actual contact interface.  Several coordinate
operators remove each other's nilpotent kernels exactly when total contact
reaches the sharp Ferrers interpolation order.  Higher Koszul torsion is a
real arithmetic object, but it lives on the wrong source unless an
additional contact-preserving return mechanism is constructed.

## 9. Reproducibility

`tools/check-multivariate-fermat-jordan-koszul.py` verifies:

- unit-triangular Newton matrices and the exact threshold (1.4) for
  simplex, box, and nonrectangular Ferrers sets;
- the congruences `Q_{p,i}=-N_i mod p` on multivariate Jordan blocks;
- saturated total-contact kernels and full joint rank modulo `p`;
- the explicit example where each coordinate map has kernel but the joint
  packet is injective;
- `p`-unit Smith forms for all exterior powers in that example; and
- an ambient two-variable block whose rational Koszul ranks are `(4,4)`,
  whose mod-5 ranks are `(3,3)`, and whose mod-5 cohomology dimensions are
  `(1,2,1)`, while its contact first map remains injective.

The computations are regression checks.  Sections 2--7 prove the results
for every Ferrers set and every parameter satisfying the stated bounds.
