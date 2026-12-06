# Relative higher-Chow suspensions retain an integral, not the wedge zero

## Status

`EXPLICIT CANDIDATE AUDIT / ABSOLUTE-CYCLE NO-GO / RELATIVE TARGET`.
Assume Note 577's logarithmic integrability and put

\[
 \Xi_{ij}=\frac12(\{Y_i,Z_j\}-\{Y_j,Z_i\})
       \in CH^2(U,2)\otimes\mathbb Q.                         \tag{0.1}
\]

There are two natural ways to try to promote (0.1) to a varying
Abel--Jacobi value.

1. Pull it to a product family such as `U x P1` or `U x E`, perhaps after
   multiplying by graph or fixed cycles.
2. Bound its cubical graph by Totaro/double-log cycles, thereby lowering the
   Deligne degree from a regulator one-form to a dilogarithmic value.

The first operation has zero fiber regulator by functoriality. The second
does produce the expected iterated-integral primitive, but its cubical
boundary is the original symbol. It is therefore a **relative** higher
cycle, not a fiberwise closed homologically trivial cycle. Closing it
absolutely requires the symbol to vanish already in `K_2`.

Even in the relative construction, the corrected value `L` satisfies

\[
 dL=-R_{ij}\nu.                                               \tag{0.2}
\]

Thus `R=0` is the critical-point equation `dL=0`, not the value equation
`L=0`. Totaro, double-log, graph, and elliptic suspensions do not fix the
integration constant. For the value route, a positive construction must
retain the relative boundary arithmetically and prove a new period-landing
theorem at `b_0`. Alternatively, Note 588 shows that an `F`-algebraic
coherent-sheaf realization of the infinitesimal invariant with strict
coefficient `-R nu` would already suffice.

## 1. Required output of a suspension

Let `p:X->U` be one of the proposed families. A successful relative cycle
`Z` must satisfy all four conditions:

1. `Z_b` is a closed, homologically trivial higher cycle on every fiber;
2. its Abel--Jacobi value `AJ(Z_b)` is nonzero in the appropriate fiber
   Jacobian, rather than the zero restriction of Note 583;
3. the Gauss--Manin derivative is the corrected regulator coefficient
   `-R_ij nu`; and
4. in a fixed arithmetic rigidification,

   \[
   AJ(Z_b)=0\quad\Longleftrightarrow\quad R_{ij}(b)=0.         \tag{1.1}
   \]

Conditions 3 and 4 are independent. Every candidate below which reaches
Condition 3 still fails Condition 4 for the local reason of Note 582. It
may nevertheless become useful for INF-W of Note 588 if Condition 3 is a
canonical arithmetic infinitesimal invariant rather than a branch-framed
one-form representative.

## 2. The product with `P1` has zero fiber value

Let

\[
 X=U\times\mathbb P^1,
 \qquad \widetilde\Xi_{ij}={\rm pr}_U^*\Xi_{ij}.              \tag{2.1}
\]

For `b in U`, functorial restriction gives

\[
 i_b^*\widetilde\Xi_{ij}
 =\frac12(\{Y_i(b),Z_j(b)\}-\{Y_j(b),Z_i(b)\})
 \in CH^2(\mathbb P^1,2)\otimes\mathbb Q.                   \tag{2.2}
\]

The constants in (2.2) are pulled back from `Spec C`. Their regulator is
the pullback of

\[
 H_{\mathcal D}^2({\rm Spec}\,\mathbb C,\mathbb Q(2))=0.     \tag{2.3}
\]

In fact

\[
 H_{\mathcal D}^2(\mathbb P^1,\mathbb Q(2))=0,               \tag{2.4}
\]

because `H^1(P1)=0` and `F^2H^2(P1)=0`. Hence the fiber
Abel--Jacobi value of (2.1) is identically zero. The projective-bundle
formula confirms that pulling (0.1) to `U x P1` creates no hidden fiber
component.

Multiplying (2.1) by a fixed algebraic cycle on `P1` does not help. The
regulator is compatible with products, so the zero point regulator remains
zero after every fixed external product.

## 3. Ordinary graph cycles on `P1` are also zero

For a unit `f in O(U)^*`, its graph gives a section `Gamma_f` of
`U x P1`. The fiber divisor

\[
 (\Gamma_f-\Gamma_1)|_{X_b}=[f(b)]-[1]                       \tag{3.1}
\]

has degree zero, but `Pic^0(P1)=0`; it is principal and has zero ordinary
Abel--Jacobi value. Intersecting or cubically pairing the graphs of `Y` and
`Z` recovers their Milnor symbol on the base. It does not create a nonzero
fiber Jacobian.

If the boundary points `0,infinity` are retained as a modulus, then

\[
 {\rm Pic}^0(\mathbb P^1,\{0,\infty\})\simeq\mathbb G_m,     \tag{3.2}
\]

and (3.1) can remember the Kummer value `f(b)`. This is a genuine positive
relative observation. But the pair `(P1,{0,infinity})` is not an ordinary
proper fiber, and pairing two such Kummer values produces a `K_2`
biextension/gerbe with no canonical scalar origin. Its infinitesimal is the
regulator form; a scalar value again requires a path or trivialization.

Thus the universal `G_m/P1` construction recovers exactly the relative
torsor already isolated in Notes 581--583, not the ordinary algebraically
trivial-cycle normal function required by NF-W.

## 4. The product with an elliptic curve

Now take a fixed elliptic curve `E/F` and

\[
 X=U\times E,
 \qquad \widetilde\Xi_{ij}={\rm pr}_U^*\Xi_{ij}.              \tag{4.1}
\]

Unlike `P1`, the target

\[
 H_{\mathcal D}^2(E,\mathbb Q(2))
 \simeq
 H^1(E,\mathbb C)/H^1(E,\mathbb Q(2))                        \tag{4.2}
\]

is nonzero. Nevertheless the particular restriction of (4.1) is still a
constant symbol pulled back from a point, so naturality and (2.3) give

\[
 r_D(i_b^*\widetilde\Xi_{ij})=0.                              \tag{4.3}
\]

A nonzero fiber value needs rational functions on `E` with moving divisors,
not the pullback of the base symbol.

The simplest moving ordinary cycle is

\[
 [P(b)]-[O],\qquad P:U\longrightarrow E.                     \tag{4.4}
\]

Its Abel--Jacobi value is `P(b)`. It cannot be constructed universally from
a unit `Y(b)` or `Z(b)`: every algebraic morphism `G_m -> E` is constant by
properness. A curve-specific map `U->E` extends across the smooth
compactification, and the pullback of an invariant elliptic differential is
holomorphic. It cannot equal a nonconstant `dlog Y`, which has residues at
the boundary.

One may instead construct a moving `K_2(E)` cycle using elliptic functions.
That is new fiber geometry, not a suspension of (0.1). Its coefficient is
`H^1(E)(2)`, pure of weight `-3`, so it is a higher normal function rather
than the weight-`-1` normal function of an ordinary algebraically trivial
cycle. Identifying its derivative with (0.2) still requires the missing
additive-to-elliptic coefficient map of Notes 553 and 573.

## 5. Totaro cycles give the exact relative boundary

Let `K=F(U)` and use Bloch's cubical higher-Chow complex. For
`a in K-{0,1}`, the Totaro curve can be written

\[
 C_a=\left[t,1-t,1-\frac a t\right]\in z^2(K,3).             \tag{5.1}
\]

Its cubical boundary is

\[
 \partial C_a=[a,1-a]\in z^2(K,2).                           \tag{5.2}
\]

Its local regulator is the dilogarithm, with

\[
 d\operatorname {Li}_2(a)=-\log(1-a)d\log a.                \tag{5.3}
\]

The antisymmetric regulator form of the boundary (5.2) is

\[
 \eta_a=\frac12\bigl(
 \log(1-a)d\log a-\log a\,d\log(1-a)\bigr).                 \tag{5.4}
\]

Direct differentiation gives the exact relation

\[
 \eta_a=-d\operatorname {Li}_2(a)
 -\frac12d\bigl(\log a\log(1-a)\bigr).                      \tag{5.5}
\]

Thus the Totaro correction is exactly the same type of logarithmic gauge as
`dF_ij/2` in Note 577.

For a rational combination `beta=sum q_k[a_k]`, put

\[
 \delta\beta=\sum_kq_k(1-a_k)\wedge a_k.                     \tag{5.6}
\]

To reproduce the mixed-symbol word

\[
 w_{ij}=\frac12(Y_i\wedge Z_j-Y_j\wedge Z_i),                \tag{5.7}
\]

one would need

\[
 \delta\beta=w_{ij}.                                        \tag{5.8}
\]

But (5.8) says precisely that the Totaro combination has boundary
`Xi_ij`. It is a bounding chain for the desired symbol, not a closed element
of `CH^2(K,3)`.

If an **absolute** higher cycle with this boundary is demanded, then (5.8)
must be completed by a chain which kills `w_ij`. Existence of such a filling
means

\[
 [\Xi_{ij}]=0\quad\text{in }CH^2(K,2)=K_2^M(K).              \tag{5.9}
\]

For a regular curve the Gersten localization embeds `K_2(U)` in `K_2(K)`,
so (5.9) already kills the original class (0.1). Logarithmic integrability
does not imply this motivic vanishing.

If (5.9) happens exceptionally, the choice of filling is still not
canonical. Two fillings differ by a closed class in `CH^2(K,3)`, whose
dilogarithmic regulator changes the value while leaving the same boundary
and derivative. The integration constant has reappeared as a higher-Chow
ambiguity.

## 6. Double-log and graph cycles do not evade the boundary

The algebraic cycles for the double logarithm
`I_(1,1)(x_1,x_2)` have several graph-symbol boundary terms rather than the
single term (5.2). Their differential has the expected form

\[
 dI_{1,1}=\text{logarithm}\cdot d\log
          +\text{logarithm}\cdot d\log.                      \tag{6.1}
\]

This makes them a close analytic match to `S_ij`. It does not change their
motivic type: the explicit cubical cycle has a decomposable boundary. It
becomes closed only in a bar construction which retains all lower-weight
boundary words and their framings.

Consequently there are exactly two outcomes.

1. Keep the boundary. Then the construction is a relative mixed-Tate path
   torsor. Its value is an iterated integral depending on an anchor.
2. Kill the boundary. Then `Xi_ij` is motivically null and the choice of
   null-homotopy changes the value by a closed dilogarithmic period.

Graph-cycle and multiple-polylogarithm refinements reorganize this
dichotomy; they do not produce a canonical absolute value from a nonzero
`K_2` boundary.

## 7. Weight ledger

The candidate realizations occupy different weights:

| candidate | fiber realization | weight | outcome |
|---|---|---:|---|
| base symbol on `P1` | `H_D^2(P1,Q(2))` | none | zero |
| relative graph on `(P1,{0,infinity})` | Kummer/generalized Picard | `-2` | logarithm torsor |
| Totaro/dilog value | `H_D^1(point,Q(2))` | `-4` | value with `K_2` boundary |
| base symbol on `E` | `H_D^2(E,Q(2))` | `-3` | zero for constant pullback |
| moving `K_2(E)` cycle | `J(H^1(E)(2))` | `-3` | new higher cycle required |
| divisor graph on `E` | `E=J(H^1(E)(1))` | `-1` | algebraic value, wrong coefficient |

The only ordinary algebraically trivial-cycle candidate in the table is
the elliptic divisor graph. It has the right weight for the arithmetic
normal-function theorem but cannot carry the logarithmic symbol. The
candidates carrying the correct mixed logarithms are relative or higher and
therefore do not enter that theorem directly.

Adding a fixed Tate or algebraic cycle changes degrees and weights in the
formal way, but functoriality preserves the zero fiber regulator of the
base pullback. A nonzero result needs a non-product correspondence whose
moving geometry supplies a genuine new coefficient map.

## 8. The value equation remains stronger than the derivative equation

Suppose, optimistically, that a relative Totaro/double-log chain and a
motivic realization of the algebraic correction `C_ij` have been chosen so
that their local regulator value `L` satisfies (0.2). Near the selected
simple zero choose `t(b_0)=0`. By Note 564,

\[
 R_{ij}=t u(t),\qquad \nu=v(t)dt,
 \qquad u(0)v(0)\ne0.                                       \tag{8.1}
\]

Therefore

\[
 L(t)=c-\frac12u(0)v(0)t^2+O(t^3).                           \tag{8.2}
\]

The constant `c` is the relative dilogarithmic/iterated-integral value from
the arithmetic anchor to `b_0`. Neither the cubical boundary equation nor
the exact logarithmic correction determines it. Hence

\[
 R_{ij}(b_0)=0\quad\Longleftrightarrow\quad dL(b_0)=0,        \tag{8.3}
\]

but

\[
 R_{ij}(b_0)=0\quad\not\Longrightarrow\quad L(b_0)=0.        \tag{8.4}
\]

Subtracting `c` makes (8.4) true by definition, but uses the transcendental
endpoint. A fixed Totaro normalization, tangential base point, or boundary
rigidification is arithmetic; its value at `b_0` is exactly the unproved
relative-period landing condition of Note 582.

Nor can one arrange `R=0 iff L=0` by replacing `L` with a dilogarithm
functional equation. Functional equations alter the filling by closed or
decomposable cycles and hence alter `c`; they do not identify the zero
divisor of a function with its critical divisor.

## 9. The surviving explicit target

The strongest construction not excluded by this audit is a **relative
polylogarithmic suspension**:

\[
 \mathcal T_{ij}\in
 CH^2(\mathcal X,3;\mathcal D)\otimes\mathbb Q,
 \qquad \partial\mathcal T_{ij}=\Xi_{ij},                    \tag{9.1}
\]

where `(X,D)->U` is defined over the circuit number field and the relative
regulator includes the complete branch and boundary data. It must further
supply:

1. a geometric connecting/suspension morphism which turns the degree-one
   relative path object (9.1) into a genuine class

   \[
   \zeta_{ij}\in CH^2(X,2)_{\mathbb Q}                         \tag{9.2}
   \]

   with nonzero Leray `(1,1)` Abel--Jacobi edge, rather than the `(2,0)`
   pullback of the base symbol;
2. a motivic correction whose derivative is `C_ij`;
3. an arithmetic rigidification at a fixed algebraic or tangential point;
4. compatible etale and syntomic relative classes;
5. a theorem that the rigidified value at `b_0` is zero or torsion; and
6. an arithmetic zero-locus theorem applicable to this relative higher
   normal function.

The first line of (9.1) is plausible: Totaro and multiple-log cycles give
explicit chains with prescribed decomposable boundaries. It does not by
itself construct (9.2): a relative `CH^2(-,3)` primitive has Deligne degree
one, whereas the desired `K_2` normal-function edge has total degree two.
The connecting morphism in clause 1 is therefore substantive, in agreement
with Note 587's `(2,0)` versus `(1,1)` Leray obstruction. For the value
route, clauses 5 and 6 are the genuinely new arithmetic content. A second
option is to replace them by the arithmetic filtered-`D`-module descent,
gauge descent, and strict coefficient identity of Note 588. Without either
package, (9.1) is a precise model for the derivative identity already known,
not a proof of NF-W or INF-W.

## 10. Verdict

`PROVED`: pullback of `Xi_ij` to `U x P1` or `U x E`, and every fixed
external product of that pullback, has zero fiber regulator.

`PROVED`: ordinary graph divisors on `P1` have zero Abel--Jacobi value;
relative graph divisors on the punctured line recover Kummer logarithms but
leave the proper category.

`PROVED`: Totaro and double-log cycles give explicit regulator primitives,
but their cubical boundary is the symbol they are meant to suspend. An
absolute filling exists only after motivic vanishing of that symbol, and is
noncanonical even then.

`PROVED`: a moving elliptic divisor gives a genuine algebraic value, but no
universal algebraic map from the torus units to the elliptic curve exists;
moving elliptic `K_2` cycles are new weight-`-3` data.

`PROVED`: every surviving relative construction gives
`R=0 iff dAJ=0`, not `R=0 iff AJ=0`.

`OPEN`: construct (9.1), its genuine Leray-`(1,1)` suspension (9.2), and
either the arithmetic infinitesimal package of Note 588 or the arithmetic
period-landing and value-zero package of Note 579. The relative higher-Chow
chain itself is explicit; its promotion to a fiberwise normal-function edge
with one of those arithmetic structures remains new data.
