# QKC simple zeros have Koszul resolutions but no positive top symbol

## 1. Scope of this audit

This note compares the conditional Ax bridge of Note 1364 with root Notes
01, 02, 992, and 995.  The question is whether the amplitude `A_1` windowed
resolution can be applied uniformly to the numerical square systems supplied
by QKC.

The answer is **no in its present form**.  There is a universal Koszul
resolution for a QKC simple zero, but it proves that the local graph
intersection is an isolated reduced point.  It therefore has no positive
top symbol.  The amplitude complex retains top classes only because it is
an underdetermined special complete intersection before all graph and
observation constraints are imposed.

Nothing below proves or disproves Schanuel's conjecture.  It identifies a
chain-level obstruction to treating the log-product model as a universal
QKC system.

## 2. The simple-zero Koszul no-top theorem

Let `k` be a characteristic-zero field, let

\[
 A=k[[z_1,\ldots,z_m]],\qquad \mathfrak m=(z_1,\ldots,z_m),
\]

and suppose `F_1,...,F_m` vanish at zero with

\[
 \det\left({\partial F_i\over\partial z_j}(0)\right)\ne0. \tag{2.1}
\]

### Theorem 2.1 -- regular-parameter chain theorem

Under (2.1):

1. the substitution `w_i -> F_i(z)` is an automorphism of complete local
   power-series rings;
2. `F_1,...,F_m` are a regular system of parameters and a regular sequence;
3. their Koszul complex resolves
   \[
                         A/(F_1,\ldots,F_m)\simeq k;       \tag{2.2}
   \]
4. for every `N>=1`,
   \[
   A/((F)+\mathfrak m^{N+1})\simeq k,
   \qquad
   \operatorname {image}(\mathfrak m^N)=0;               \tag{2.3}
   \]
5. consequently every honest finite-window complex quasi-isomorphic in
   degrees zero and one to the full Macaulay presentation has dual
   `H^0=k ev_0` and contains no functional nonzero on an exact degree-`N`
   symbol.

The first assertion is the formal inverse-function theorem.  It carries
the coordinate Koszul complex `K(z_1,...,z_m)` to `K(F_1,...,F_m)`, proving
the next two assertions.  Equation (2.3) follows because `(F)=\mathfrak m`.
The last assertion is precisely the finite-dimensional duality of Notes
992 and 1364.

This is the minimal uniform chain-map theorem for square simple systems.
It exists, but its conclusion is the opposite of top detection.

## 3. Application to every QKC system

Let

\[
 P_i\in\mathbf Q[X_1,\ldots,X_m,Y_1^{\pm1},\ldots,Y_m^{\pm1}]
\]

be a QKC square system at a simple zero `c`.  In graph-local coordinates
put

\[
 F_i(z)=P_i(c+z,e^{c_1+z_1},\ldots,e^{c_m+z_m}).           \tag{3.1}
\]

Then

\[
 {\partial F_i\over\partial z_j}(0)
 =(D_jP_i)(c,e^c),                                        \tag{3.2}
\]

so QKC nonsingularity is exactly hypothesis (2.1).  Theorem 2.1 applies to
every QKC output.

There is even a one-dimensional numerical counterexample to a proposed
universal positive endpoint.  Take

\[
 P(Y)=Y-2,\qquad c=\log 2.                                \tag{3.3}
\]

Here `D P=Y=2`, and in a local coordinate

\[
 F(z)=2(e^z-1)=2z+z^2+{z^3\over3}+\cdots .               \tag{3.4}
\]

Thus `(F)=(z)`.  Its truncated Macaulay quotient has dimension one and its
degree-`N` image is zero for every `N>=1`.  The tuple `(c)` is
`Q`-linearly independent because `c` is nonzero, so this example already
lies in the formal scope of IPS.  It is not a Schanuel counterexample; it
is a counterexample to obtaining top symbols from QKC simplicity alone.

## 4. Why the amplitude circuit is special

The amplitude equations of Note 1364 are two equations in the four ambient
variables `(A,C,X,Y)`.  Their Koszul quotient has expected dimension two.
On the parity cover, the special quadratic cone gives an `A_1` matrix
factorization and the log-product coordinates turn the interior into a
monomial model.  None of these features is supplied by QKC:

* a general QKC graph-local ideal has `m` generators in `m` variables;
* its nonsingular linear symbols already generate the full maximal ideal;
* a general complete intersection has a finite Koszul resolution, not the
  particular two-periodic `A_1` factorization;
* the numerical Laurent polynomials `P_i` have arbitrary supports and no
  uniform parity-cone or two-arm Cauchy exit.

The distinction can also be stated in ambient graph space.  The equations
`P_i(X,Y)=0` cut a codimension-`m`, hence generally positive-dimensional,
subvariety of `G_a^m x G_m^m`.  But after derived pullback to the
exponential graph, (3.2) makes the intersection transverse and isolated.
Top classes in the ambient Koszul quotient do not give top classes in the
graph-local Macaulay quotient.  A valid chain map must include this graph
pullback.

Accordingly, the phrase in Note 1364 that the Koszul resolution is
"equivalently represented" by the `A_1` matrix factorization is safe only
after an explicit comparison on the special parity cover.  It is not a
generic replacement of a complete-intersection Koszul complex and cannot
be transported to arbitrary QKC systems by functoriality.

## 5. What Note 1364 proves conditionally

The presentation-dual proposition in Note 1364 is correct finite linear
algebra: a genuine degree-`0,1` quasi-isomorphism to the full Macaulay map
turns a dual endpoint cocycle into an annihilator of all ideal multiples.
This addresses the generator-versus-ideal warning of Note 995.

However, quasi-isomorphism alone supplies no top symbol.  Theorem 2.1 shows
that for a QKC simple zero every positive-degree endpoint must map to zero.
Thus Items 1 and 2--3 in Note 1364's acceptance theorem are logically
independent.  In the universal square case they point in opposite
directions:

* an honest comparison identifies the target with the isolated quotient;
* nonzero unbounded top detection would identify it with a
  positive-dimensional quotient.

Producing the latter under a negative-predimension hypothesis would be the
new arithmetic specialization theorem, not a consequence of the Koszul or
windowed resolution.

There is also an arithmetic coefficient issue.  The system `P_i` has
numerical rational coefficients, but after centering at `c`, the Taylor
series (3.1) has coefficients in `Q(c,e^c)`, not in a fixed number field.
Formal coordinate straightening uses the inverse Jacobian at `(c,e^c)` and
does not preserve the product-formula lattice required by Note 992.  The
universal algebraic equations avoid centering but then do not themselves
provide the graph-local top functional.

## 6. Top-symbol detection is not a principal-symbol issue here

For a simple square system, the initial linear forms of the `F_i` form a
basis of `m/m^2`.  Hence

\[
                     \operatorname {in}(F_1,\ldots,F_m)
                     =(z_1,\ldots,z_m).                   \tag{6.1}
\]

Every positive-degree symbol is already killed in the associated graded
quotient.  Higher logarithmic exits, mixed corners, and filtered corrections
cannot restore it in an honestly equivalent complex.

By contrast, for a regular sequence of length `r<m`, the quotient has
dimension `m-r`; exact degree-`N` symbols can persist for every `N`.  The
checker compares `(x,y)` in two variables with `(x_1,x_2)` in four
variables and obtains respectively top dimensions `0` and `N+1`.  This is
the structural reason the underdetermined amplitude model can have an Ax
endpoint while a QKC square system cannot obtain one formally.

## 7. The affine Ax exception is a separate gate

Suppose some additional arithmetic argument did force a positive-dimensional
branch through the compressed QKC point `c`.  Ordinary Ax--Schanuel may
return

\[
                         q\cdot x=\kappa                 \tag{7.1}
\]

on that branch, with `q` rational and `kappa` a nonzero constant.  Rational
linear independence of the point `c` rules out only the homogeneous case
`q\cdot c=0`; it does not rule out `q\cdot c=\kappa\ne0`.

Translating the branch by `c` makes (7.1) homogeneous analytically, but it
also replaces multiplicative coordinates by

\[
                         e^{x-c}=e^{-c}e^x.                \tag{7.2}
\]

The coefficients `e^{-c}` need not be algebraic.  Therefore this
translation does not preserve the `Qbar`-defined variety required by the
arithmetic Ax statement.

Root Note 01 removes affine constants for the **original minimal-arity
counterexample** by induction on smaller arity.  The QKC tuple `c` may be
longer than that tuple and is only known to satisfy `delta(c)<=-1`; it is
not proved minimal or essential in every proper rational subspace.  Hence
the same induction cannot simply be reused after compression.  One needs
either:

1. an essential/minimal QKC compression that preserves the required
   proper-subspace predimension inequalities;
2. a descent of every affine Ax relation back to a proper-span relation of
   the original minimal tuple; or
3. a separate arithmetic theorem controlling the constants in (7.1).

Without one of these, "ordinary Ax controls the positive branch" does not
complete the homogeneous-exception step.

## 8. Correct universal target

The following is a safe minimal formulation.

> **CONDITIONAL ARITHMETIC DEGENERATION TARGET.**  Starting from a
> negative-predimension QKC point, construct over a fixed arithmetic
> coefficient ring a map to the full graph-local Macaulay complex which is
> top-detecting at unbounded levels.  Prove that the map is compatible with
> every ideal multiple, survives specialization and denominator clearing,
> and either avoids affine Ax exceptions or descends them to the original
> minimal core.

Theorem 2.1 says that such a map cannot arise from QKC nonsingularity or
Koszul exactness alone: if it exists under the counterexample hypothesis,
it must force an arithmetic degeneration of the expected simple-zero
complex.  The log-product `A_1` construction is a possible test model for
one special circuit, not a uniform construction for QKC and not a proof of
Schanuel's conjecture.

`tools/check-qkc-simple-zero-koszul-no-top.py` verifies with exact rational
truncated Macaulay matrices, through order six:

* the toric QKC example `Y-2` has quotient dimension one and top dimension
  zero;
* the nonlinear regular-parameter system `(x+y^2,y+x^2)` has the same
  behavior;
* the underdetermined complete intersection `(x_1,x_2)` in four variables
  retains top dimension `N+1`.
