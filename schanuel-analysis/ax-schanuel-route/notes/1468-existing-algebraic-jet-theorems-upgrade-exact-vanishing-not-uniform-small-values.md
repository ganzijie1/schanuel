# Existing algebraic jet theorems upgrade exact vanishing, not uniform small values

## 1. The narrow interface

Note 1463 reduces fixed-order exponential contact to a saturated
Groebner/Fitting computation, while Notes 1464--1465 distinguish the full
determinant lattice from the much cheaper inverse jet-window operator.  The
question here is whether a published algebraic theorem automatically upgrades
such finite computations to an all-order statement with a uniform small-value
bound along

\[
                     \gamma(t)=(t,e^t).                         \tag{1.1}
\]

There is one useful exact upgrade: effective differential Nullstellensatz can
turn nonexistence of an all-order differential solution into a finite derivative
certificate.  None of the audited differential-power, jet-scheme, Rees/Nash,
Fitting, or multiplicity theorems upgrades finite **smallness** to a uniform
all-order archimedean/adelic jet-window estimate.

## 2. Differential and symbolic powers

For a prime `P` in a smooth algebra over a perfect field, the
Zariski--Nagata theorem identifies

\[
 P^{\langle n\rangle}
 =\{f:D(f)\in P\text{ for every differential operator }
                    \operatorname {ord}D\leq n-1\}
 =P^{(n)}.                                             \tag{2.1}
\]

De Stefani--Grifo--Jeffries extend this to smooth `Z`-algebras and, using
`p`-derivations, to primes in mixed characteristic; their 2025 sequel removes
separability restrictions with `Z`-linear differential operators.

This is usable for interpreting an exact order condition intrinsically and for
building integral finite-place models.  It does not solve the present problem:

- (2.1) uses **all** differential operators along the whole prime variety,
  whereas `D_b^jF(p)=0` uses one exponential derivation at one point;
- membership is binary and contains no norm of a surviving symbol; and
- equality for each `n` is not finite generation of the whole filtration.

The last warning is real.  Symbolic Rees algebras need not be Noetherian;
Kurano gives a characteristic-zero space-monomial prime whose symbolic Rees
algebra is not finitely generated.  Thus Zariski--Nagata does not by itself
make all differential powers recoverable from finitely many computed levels.
At a smooth regular-embedding chart ordinary and symbolic behavior is much
better, but the directional exponential-contact filtration is still not the
ordinary power filtration of `I(V)`.

Primary sources:

- A. De Stefani, E. Grifo and J. Jeffries,
  [*A Zariski--Nagata theorem for smooth Z-algebras*](https://arxiv.org/abs/1709.01049).
- A. De Stefani, E. Grifo and J. Jeffries,
  [*Differential and symbolic powers of ideals*](https://arxiv.org/abs/2503.21754).
- K. Kurano,
  [*Symbolic Rees algebras of space monomial primes of degree 5*](https://arxiv.org/abs/2601.15692).

## 3. Jet schemes and arc spaces

The `m`-jet scheme represents maps from `Spec k[t]/(t^(m+1))`; the arc space
is the inverse limit of all jet schemes.  Mustata's theorem characterizes
rational/canonical lci singularities by irreducibility of every jet scheme,
and Ein--Lazarsfeld--Mustata identify contact-locus components with divisorial
valuation data.

These theorems can validate Hilbert dimensions, components, contact orders and
the singular strata detected by a finite computation.  They do not say that a
jet surviving one fixed large order extends to all orders.  Greenberg-type
stabilization says that for each fixed truncation level `m`, the image of arcs
in that `m`-jet space is eventually the image of a sufficiently higher jet
space; the required higher level depends on `m`.  This is not one finite level
controlling the full inverse limit, and it has no coefficient-height or
complex-norm conclusion.

For the schemes `Z_T` of Note 1463, projectivity and Noetherianity can turn
nonemptiness at every `T` into a compatible all-order direction.  Jet-scheme
theory does not replace the proof of nonemptiness for every `T`, nor does it
turn `|D_b^jF(p)|` being small into exact contact.

Primary sources:

- M. Mustata,
  [*Jet schemes of locally complete intersection canonical singularities*](https://arxiv.org/abs/math/0008002).
- L. Ein, R. Lazarsfeld and M. Mustata,
  [*Contact loci in arc spaces*](https://arxiv.org/abs/math/0303268).
- L. Ein and M. Mustata,
  [*Jet schemes and singularities*](https://arxiv.org/abs/math/0612862).

## 4. Rees differential saturation is a genuine finite algebraic upgrade

Villamayor associates to a finitely generated Rees algebra

\[
                 \mathcal G=\bigoplus I_nW^n                         \tag{4.1}
\]

on a smooth scheme its smallest differential saturation `G(mathcal G)`, with

\[
                 D(I_N)\subset I_{N-r}
       \quad(\operatorname {ord}D=r<N).                 \tag{4.2}
\]

Theorem 3.4 constructs this saturation from finitely many generators and their
bounded-order derivatives.  Theorem 6.12 shows compatibility with integral
closure.  This is the closest Rees-theoretic mechanism for replacing repeated
finite differentiation by one finitely generated algebraic object.

Its output is still the singular/order locus and its behavior under blowups
and integral closure.  Integral closure and differential saturation preserve
order-theoretic data but forget the selected coefficient, its sign, its
archimedean norm and the finite-place lattice of a normalized jet window.
Moreover (4.2) concerns ambient differential operators acting on a graded
filtration; it does not assert that a small value of one iterate propagates to
all later iterates of the exponential vector field.

Primary source: O. Villamayor,
[*Rees algebras on smooth schemes: integral closure and higher differential
operators*](https://arxiv.org/abs/math/0606795), Theorems 3.4 and 6.12.

## 5. Nash blowups and Fitting ideals remain rank/order devices

For a complete intersection, the Nash modification is the blowup of the
Jacobian ideal; more generally Rees algebras of modules make the construction
functorial and independent of a chosen versal embedding in the appropriate
characteristic-zero setting.  Fitting ideals cut out rank-drop loci and commute
well with base change.

This is directly useful for:

- producing the finite Plucker atlas for the Gauss/conormal map;
- saturating away the singular and rank-drop locus; and
- replacing a presentation-dependent minor by an invariant coefficient ideal.

It is first-order information.  Blowing up a Jacobian/Fitting ideal records
limiting tangent spaces, not the infinite tower
`F,D_bF,D_b^2F,...`.  Rees functoriality gives no inequality for the largest
surviving normalized derivative and no comparison with the Hermite inverse
norm of Note 1465.

Primary sources:

- D. Eisenbud, C. Huneke and B. Ulrich,
  [*What is the Rees algebra of a module?*](https://arxiv.org/abs/math/0209187).
- A. Nobile, *Some properties of the Nash blowing-up*, Pacific J. Math. 60
  (1975), 297--305, for the blowup description; the complete-intersection
  Jacobian formulation is the standard specialization of that theorem.

## 6. Effective differential Nullstellensatz: what it really closes

Encode the exponential leaf by the polynomial differential system

\[
 x'=1,\qquad y'=y,qquad F_i(x,y)=0,                   \tag{6.1}
\]

or include constant direction parameters `b` and the corresponding equations.
Effective differential Nullstellensatz supplies a bound `B`, depending on the
number of variables, orders and degrees, such that

\[
 1\in[F_1,\ldots,F_s]_{\rm diff}
 \quad\Longleftrightarrow\quad
 1\in(D^jF_i:0\leq j\leq B)                           \tag{6.2}
\]

after the full differential system is included.  Golubitsky--Kondratieva--
Ovchinnikov--Szanto prove general effective order bounds; later ordinary-DAE
results give double-exponential-type bounds in the relevant parameters under
additional hypotheses.

Therefore a sufficiently large finite Groebner certificate can, in principle,
prove the **exact** all-order statement that no formal exponential trajectory is
contained in `V`.  Conversely, consistency through the universal bound avoids
an algebraic differential inconsistency certificate.

This does not yield the desired jet-window small value:

1. (6.2) distinguishes zero from nonzero, not `e^(-W)` from a unit;
2. the published order bounds are far above the `O(D^2)` window relevant to
   Note 1465;
3. the Nullstellensatz coefficients and their heights are not controlled at the
   `O(D^2 log D)` inverse-operator scale; and
4. evaluation at the remote transcendental point still has no product-formula
   lower bound.

Thus this theorem can close the formal-germ **existence gate**, but not the
adelic/smallness gate.

Primary sources:

- O. Golubitsky, M. Kondratieva, A. Ovchinnikov and A. Szanto,
  [*A bound for orders in differential Nullstellensatz*](https://arxiv.org/abs/0803.0160).
- L. D'Alfonso, G. Jeronimo and P. Solerno,
  [*Effective differential Nullstellensatz for ordinary DAE systems with
  constant coefficients*](https://arxiv.org/abs/1305.6298).
- O. Leon Sanchez and A. Ovchinnikov,
  [*On bounds for the effective differential Nullstellensatz*](https://arxiv.org/abs/1508.07508).

## 7. Polynomial-vector-field multiplicity estimates

Nesterenko's `D`-property and Binyamini's geometric refinements bound

\[
                  \operatorname {ord}_{p}(F\circ\gamma)          \tag{7.1}
\]

polynomially in the degree, provided `F` does not vanish identically on the
trajectory.  Binyamini--Salant add coefficient height globally, bound the
number of zeros in a fixed compact disk, and give a lower bound outside a
controlled union of exceptional disks.

These results are usable as follows: they give a uniform finite window in
which some derivative is nonzero, and they can rule out unexplained very high
exact multiplicity.  They do not give the size of that derivative at the
specified zero.  The zero itself lies in the exceptional disks of the global
minimum-modulus theorem.  Hence they do not improve the `O(D^2 log D)` Hermite
window recovery of Note 1465 into an all-order small-value theorem.

Primary sources:

- G. Binyamini,
  [*Multiplicity estimates, analytic cycles and Newton polytopes*](https://arxiv.org/abs/1407.1183).
- G. Binyamini,
  [*Multiplicity estimates: a Morse-theoretic approach*](https://arxiv.org/abs/1406.1858).
- G. Binyamini and Y. Salant,
  [*Sharp zero estimates for trajectories of polynomial vector fields*](https://arxiv.org/abs/2609.24148).

## 8. Verdict

| Theory | What finite computation can be upgraded to | Missing output |
|---|---|---|
| differential/symbolic powers | intrinsic exact order membership | one-direction value and norm |
| jet/arc schemes | components, dimensions and compatible exact arcs | one fixed finite level and small values |
| differential Rees saturation | finitely generated all-degree order algebra | selected jet coefficient and height |
| Nash/Fitting | invariant rank-drop/Gauss charts | higher exponential contact |
| differential Nullstellensatz | finite certificate for exact all-order inconsistency | usable order/height and approximate vanishing |
| vector-field multiplicity | polynomial bound for first nonzero order | lower bound for its size at the zero |

Hence there is no existing theorem that turns a finite Groebner/Fitting
calculation into an all-order uniform exponential-curve jet-window **small
value**.  The strongest available synthesis is two-part:

1. use differential Nullstellensatz or differential Rees saturation for exact
   formal containment/noncontainment; and
2. use the explicit Hermite-cardinal inverse of Note 1465 for the finite
   analytic window.

Bridging those parts still requires a new normed differential certificate:
an effective identity whose differentiation order is `O(D^2)`, whose
coefficient height is `o(D^4 log D)` (preferably `O(D^2 log D)`), and which
remains generator-invariant after the Nash/Fitting chart changes.  None of the
primary results above supplies that quantitative combination.
