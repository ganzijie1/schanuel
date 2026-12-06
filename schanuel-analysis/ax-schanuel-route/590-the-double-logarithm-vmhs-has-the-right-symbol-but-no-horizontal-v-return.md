# The double-logarithm VMHS has the right symbol but no horizontal V-return

## Status

`EXPLICIT HIGGS AUDIT / ORDERED-INTEGRAL MATCH / HORIZONTAL-QUOTIENT
NO-GO`.

The classical and double-logarithm variations provide the strongest known
Hodge-theoretic realization of the mixed-symbol calculation in Note 577.
After pullback to the cofactor curve, an ordered length-two iterated integral
has differential

\[
 d\bigl(I(Y_i,Z_j)-I(Y_j,Z_i)\bigr)
   =(\ell_iV_j-\ell_jV_i)\nu .                         \tag{0.1}
\]

Thus the ordered double logarithm produces the desired `V`-coefficient
without first adding the branch product `dF_ij/2`. This is a genuine
improvement at the level of a period matrix.

It does not, however, provide the quotient required by Note 588. The
right-hand side of (0.1) is the derivative of a depth-two period coordinate,
not the infinitesimal invariant of the outer extension. The actual Higgs
field has two adjacent-weight arrows. Projecting their composite to the
bottom Tate line would require a horizontal retraction of a nonsplit
unipotent extension. Such a retraction does not exist. Equivalently, the
branch translations span the same primitive wedge space as the desired
residual, so every linear quotient that kills all translations also kills
the residual.

Passing to the genuine double-logarithm VMHS on a configuration space such
as `M_0,5` supplies integrability, integral unipotent monodromy, and good
boundary behavior. It does not supply the missing horizontal retraction or
a branch-independent zero incidence.

## 1. The ordered length-two connection on the curve

Assume the logarithmic-integrability hypothesis of Note 577:

\[
                         d\log Z_k=V_k\nu .               \tag{1.1}
\]

Put

\[
 \alpha_i=d\log Y_i,\qquad \beta_j=d\log Z_j.             \tag{1.2}
\]

On the common open cofactor curve `U`, consider the three-step connection
with graded pieces `Q(0),Q(1),Q(2)` and connection matrix

\[
 A_{ij}=
 \begin{pmatrix}
 0&0&0\\
 \alpha_i&0&0\\
 0&\beta_j&0
 \end{pmatrix}.                                           \tag{1.3}
\]

With the convention `df=A_ij f`, a local period column is

\[
                    f_{ij}=(1,\ell_i,L_{ij})^t,
 \qquad d\ell_i=\alpha_i,
 \qquad dL_{ij}=\ell_i\beta_j.                            \tag{1.4}
\]

The curvature in the bottom-left entry is

\[
                         \beta_j\wedge\alpha_i.           \tag{1.5}
\]

It vanishes after pullback to the curve. Hence (1.3) is a flat regular
singular unipotent connection there, after enlarging the boundary by the
zeros and poles of `Y_i,Z_j`.

There is an important dimensional distinction. On all of `G_m^2`, with
independent coordinates `Y,Z`, the form `dlog Z wedge dlog Y` is nonzero.
Therefore the isolated rank-three ordered-word matrix is not a flat VMHS on
`G_m^2`. One must either pull it back first to a curve, where the wedge
vanishes, or use a larger configuration-space/KZ variation whose additional
logarithmic forms make the full connection integrable.

The first option is a curvewise null-homotopy. The second is the genuine
multiple-logarithm construction, but includes more boundary divisors and
more middle-weight coordinates than the pair `(Y,Z)` alone.

## 2. The exact ordered-integral coefficient

Antisymmetrize two ordered chains:

\[
                         K_{ij}=L_{ij}-L_{ji}.             \tag{2.1}
\]

Equations (1.1) and (1.4) give

\[
 \begin{aligned}
 dK_{ij}
   &=\ell_i\,d\log Z_j-\ell_j\,d\log Z_i\\
   &=(\ell_iV_j-\ell_jV_i)\nu
    =-(V_i\ell_j-V_j\ell_i)\nu .                         \tag{2.2}
 \end{aligned}
\]

After adding the algebraic correction from Note 577,

\[
                         C_{ij}=(V_iA_j-V_jA_i)\nu,        \tag{2.3}
\]

one obtains

\[
                         \boxed{dK_{ij}+C_{ij}=-R_{ij}\nu}.\tag{2.4}
\]

This is slightly cleaner than the antisymmetric `K_2` regulator
representative. For that representative one first has

\[
 \frac12S_{ij}
 =\frac12(\ell_i\,dz_j-z_j\,d\ell_i
          -\ell_j\,dz_i+z_i\,d\ell_j),                   \tag{2.5}
\]

and must add `dF_ij/2` to reach (2.2). The ordered word chooses one side of
the shuffle relation from the outset:

\[
 I(\alpha,\beta)+I(\beta,\alpha)
                         =(\log Y)(\log Z).               \tag{2.6}
\]

Thus the exact correction in Note 577 is precisely the change between an
antisymmetric regulator frame and an ordered iterated-integral frame.

## 3. Higgs field versus derivative of a period

Let `E_ij` denote the variation defined by (1.3). Its graded Higgs maps are

\[
 \theta_0:\operatorname {Gr}_0^WE_{ij}
       \longrightarrow
       \operatorname {Gr}_{-2}^WE_{ij}\otimes\Omega_U^1,
       \qquad \theta_0=\alpha_i,                           \tag{3.1}
\]

and

\[
 \theta_1:\operatorname {Gr}_{-2}^WE_{ij}
       \longrightarrow
       \operatorname {Gr}_{-4}^WE_{ij}\otimes\Omega_U^1,
       \qquad \theta_1=\beta_j.                           \tag{3.2}
\]

Integrability says

\[
                         \theta_1\wedge\theta_0=0         \tag{3.3}
\]

on the curve. It does not turn the two arrows into a new first-order arrow
from `Gr_0` to `Gr_-4`.

Indeed, regard `E_ij` as the outer extension

\[
 0\longrightarrow W_{-2}E_{ij}\longrightarrow E_{ij}
   \longrightarrow\mathbb Q(0)\longrightarrow0.          \tag{3.4}
\]

For the algebraic Hodge lift of `1`, its covariant derivative is represented
by the first arrow `alpha_i`. The expression `ell_i beta_j` appears only
after solving the first Kummer equation and inserting the multivalued period
`ell_i` into the second equation. Therefore

\[
 \boxed{\ell_i\beta_j\text{ is a derivative of a period coordinate, not
 an algebraic component of the outer infinitesimal invariant.}}           \tag{3.5}
\]

This distinction is exactly the missing type check in the proposed use of
Note 588. Pearlstein--Schnell's coherent section is made from the filtered
algebraic connection and a Hodge lift. It does not acquire a scalar
`ell_i beta_j` component merely because that expression occurs in a
fundamental solution matrix.

## 4. Why the bottom Tate line is not a horizontal quotient

The bottom `Q(2)` is a horizontal subobject of `W_-2 E_ij`. It is not a
horizontal quotient retaining the ordered top coordinate. A retraction

\[
                         W_{-2}E_{ij}\longrightarrow\mathbb Q(2)          \tag{4.1}
\]

would have to send the middle Kummer generator to zero while commuting with
the connection. But the middle generator has derivative `beta_j` times the
bottom generator. Horizontality of (4.1) therefore forces

\[
                              \beta_j=0,                    \tag{4.2}
\]

or forces the map to vanish on the bottom as well. Generically neither
alternative retains (2.2).

In representation-theoretic language, a rank-one quotient of a unipotent
monodromy representation has trivial unipotent monodromy. The ordered
length-two coordinate transforms by a lower logarithm, so every invariant
linear functional must kill that coordinate. The desired map is a map
between associated-graded pieces, not a morphism of the full variation.

Consequently the antisymmetric direct sum of the chains `E_ij` and `E_ji`
still has no horizontal line quotient whose infinitesimal section is
`dK_ij`. Selecting the difference of the two bottom graded lines is a
framing; it does not extend across the nonsplit middle layers.

## 5. The branch lattice gives the same no-go

Let `tau=2 pi i`. Under a branch change

\[
                         \ell_k\longmapsto\ell_k+\tau m_k,
 \qquad m_k\in\mathbb Z,                                  \tag{5.1}
\]

equation (2.2) changes by

\[
 \Delta(dK_{ij})
   =\tau(m_i\beta_j-m_j\beta_i)
   =\tau(m_iV_j-m_jV_i)\nu.                               \tag{5.2}
\]

Vectorially, the residual belongs to

\[
                         V\wedge\mathbb C^3,               \tag{5.3}
\]

while all branch translations are

\[
                         \tau V\wedge m,\qquad m\in\mathbb Z^3.          \tag{5.4}
\]

Because `Z^3` spans `C^3`, the vectors in (5.4) span the whole space in
(5.3). Hence any complex-linear quotient that kills every branch
translation satisfies

\[
 q(V\wedge\mathbb C^3)=0,                                 \tag{5.5}
\]

and in particular kills `V wedge (ell-A)`.

This strengthens the warning in Note 588 for this specific VMHS. Here the
transition law is known explicitly, so a horizontal linear quotient cannot
both descend the ordered coordinate and retain the residual. An affine
torsor can absorb the translations, but an affine torsor has no
translation-invariant distinguished zero. Declaring one is again a choice
of path or logarithmic branch.

## 6. What the genuine M_0,5 variation adds

The double logarithm and `Li_{1,1}` occur in genuine good unipotent
mixed-Hodge--Tate variations on complements of configuration divisors. In
weight two their period matrices have one weight-zero column, several
weight-one logarithms, and a bottom double-logarithm coordinate. Their
connections use logarithmic forms such as

\[
 d\log(1-x),\quad d\log(1-y),\quad d\log(1-xy),            \tag{6.1}
\]

whose relations make the full matrix integrable. The compactified
configuration-space interpretation, equivalently the `M_0,5` picture after
choosing cross-ratios, gives regular singularities, integral unipotent
monodromy, and canonical Deligne extensions.

These are genuine gains over the isolated matrix (1.3). They settle the
existence and admissibility of the *full* depth-two variation. They do not
alter its weight-triangular monodromy. The double-logarithm entry still
transforms by lower logarithms, and the bottom Tate line is still a
subobject without a horizontal retraction.

There is a second compatibility issue. An arbitrary algebraic map

\[
                         (Y,Z):U\longrightarrow\mathbb G_m^2             \tag{6.2}
\]

does not canonically lift to the required configuration-space complement
with its extra functions `1-x,1-y,1-xy`. Even when such a lift is supplied,
pullback preserves the full monodromy extension; it does not select the
ordered scalar in (2.2) as an algebraic quotient.

Single-valued real-analytic double logarithms remove branch ambiguity by
combining holomorphic periods with their conjugates and lower-weight
correction terms. They are not holomorphic algebraic sections of the
Pearlstein--Schnell coherent sheaf. Their real-analytic zero sets therefore
do not give the arithmetic constructibility statement required in Note 588.

## 7. Zero loci and the interpolation/theta packet

There are three different zero conditions:

1. `K_ij=0`, the value-zero condition for a chosen ordered integral;
2. `dK_ij(delta)=0`, its criticality in a normalized tangent direction;
3. `R_ij=0`, obtained from condition 2 only after the algebraic correction
   `C_ij` and a chosen ordered frame.

They are not intrinsically equivalent. Monodromy changes conditions 1 and 2
by lower logarithms as in (5.2), while the full VMHS and its Hodge filtration
remain unchanged. The intrinsic infinitesimal invariant of the outer
extension sees (3.1), not condition 2.

A multilevel theta lift or an interpolation determinant can amplify a
section only after that section has descended. Applying such a packet to
the full period matrix preserves the triangular unipotent monodromy; its
determinant has unit unipotent factor. Applying it only to `dK_ij` first
chooses the forbidden nonhorizontal projection. Thus multiplicity crossing
does not repair the missing quotient:

\[
 \text{depth-two period}
 \not\Longrightarrow
 \text{horizontal residual section}
 \not\Longrightarrow
 \text{arithmetic interpolation determinant}.             \tag{7.1}
\]

## 8. Exact remaining target

The double-logarithm calculation eliminates uncertainty about the analytic
coefficient: (2.4) is exact. A successful continuation must add genuinely
new structure, namely one of the following.

1. A relative geometric correspondence that converts the depth-two
   subobject into a horizontal quotient without splitting the variation.
2. A nonlinear arithmetic incidence whose zero is invariant under the
   affine branch group but whose linearization is the primitive wedge.
3. A theorem that the Pearlstein--Schnell infinitesimal-zero incidence of a
   larger relative VMHS is equivalent to `R_ij=0` without selecting the
   ordered scalar coordinate.

The first option cannot be an ordinary morphism of the double-logarithm
VMHS, by Sections 4--5. The second cannot be a linear coherent quotient.
The third remains logically open but is not supplied by classical
polylogarithm, `M_0,5`, theta lifting, or interpolation determinants.

## 9. Verdict

`PROVED POSITIVE AT PERIOD LEVEL`: the ordered double logarithm gives the
exact `V`-coefficient (2.2), and with the algebraic correction gives
`-R_ij nu`.

`PROVED NEGATIVE AT HIGGS/QUOTIENT LEVEL`: this coefficient is the
derivative of a depth-two period, not a scalar component of the outer
infinitesimal invariant. Every horizontal linear quotient that removes its
branch translations removes the entire primitive wedge space.

`NOT REPAIRED BY M_0,5`: the genuine multiple-logarithm VMHS supplies the
correct admissible full variation but retains the same nonsplit triangular
monodromy and has no canonical horizontal return to `R`.

`OPEN`: a nonlinear, arithmetic, monodromy-invariant incidence in a larger
relative variation whose tangent equation is exactly the corrected wedge.
