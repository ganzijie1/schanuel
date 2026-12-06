# The Pila--Zannier bridge needs an algebraic period point

## Status

`CONDITIONAL ARITHMETIC BRIDGE / AX-SCHANUEL INPUT AVAILABLE / ALGEBRAIC-POINT GATE MISSING`.

Recent unlikely-intersection proofs combine three ingredients:

1. an Ax--Schanuel theorem forcing a Betti relation into a weakly special
   or degeneracy locus;
2. a height bound and a polynomial lower bound for the Galois orbit of a
   point of bounded complexity; and
3. definable point counting, which turns many conjugates into a positive-
   dimensional semialgebraic arc.

This note checks whether those ingredients can close the selected point in
the minimal Schanuel counterexample.  They cannot be invoked at the current
level of generality because the selected point is transcendental and the
exponential map does not commute with field automorphisms.

## 1. An abstract bridge theorem

Let `A/S` be an abelian or semi-abelian scheme over a number field, let
`X subset A` be a positive-dimensional subvariety, and let `D_t` denote the
union of flat subgroup schemes of relative codimension greater than
`dim(X)`.  Assume:

\[
 \begin{array}{ll}
 (H_1)&\text{mixed Ax--Schanuel: every exceptional Betti arc in }X
       \text{ lies in the degeneracy locus;}\\
 (H_2)&\text{bounded height outside the degeneracy locus;}\\
 (H_3)&\text{a polynomial lower bound for Galois orbits in terms of}\\
       \text{the complexity of the subgroup relation;}\\
 (H_4)&\text{o-minimal definability of the uniformization and subgroup}\\
       \text{relations.}
 \end{array}                                                     \tag{1.1}
\]

Then the standard Pila--Zannier argument gives

\[
             (X\setminus X^{\rm deg})\cap D_t
             \quad\text{is finite}.                    \tag{1.2}
\]

The proof is by contradiction: unbounded complexity gives, via (H_3),
enough conjugates; (H_2) puts them in a bounded-height definable region;
Pila--Wilkie produces an analytic arc; and (H_1) puts that arc in
`X^deg`, contradicting the choice of the point.  This is the mechanism in
the recent degeneracy-locus theorem for abelian schemes.

## 2. What the minimal Schanuel point supplies

For a hypothetical minimal counterexample, let

\[
        p=(a,e^a)\in W(\mathbf C),\qquad
        W\subset\mathbb G_a^n\times\mathbb G_m^n,             \tag{2.1}
\]

be `Qbar`-generic on the algebraic circuit `W`.  Notes 430--596 supply the
functional part of (H_1): every positive-dimensional exceptional component
is torically degenerate, and the only remaining branch is the matched
rank-one irrational cylinder.  Thus the weakly-special classification is
not the missing step.

What is missing is an arithmetic realization of `p` to which (H_2)--(H_4)
apply.  In particular, one would need a number-field-defined period map

\[
                 \iota:W\dashrightarrow A/S                            \tag{2.2}
\]

and a point `iota(p)` of finite algebraic degree or finite Betti complexity
such that the residual `R=0` is equivalent to membership in a flat subgroup
of the type appearing in (1.2).

No such map is supplied by the exponential graph.  The coordinates `a_i`
are transcendental and `e^{a_i}` are generally transcendental; `p` is
generic on `W`, not an algebraic point of an arithmetic family.  Consequently
there is no finite field extension whose Galois orbit contains the relevant
analytic branches.

## 3. Why restriction of scalars does not create the orbit

Let `K` be a number field containing the coefficients of `W`.  A field
embedding `sigma:K -> C` produces the conjugate algebraic variety
`W^sigma`, but it does not produce a point

\[
                         (\sigma(a),e^{\sigma(a)})              \tag{3.1}
\]

from `(a,e^a)`.  There is no field automorphism of `C` extending `sigma`
that is known to commute with the analytic exponential function.  Hence
the conjugate point required for (H_3) is not available.  Taking a norm of
the defining equations rationalizes the variety but leaves the local germ
through `p` unchanged (Note 312).

This is stronger than a missing estimate: the object on which the Galois
orbit estimate would act has not been constructed.

## 4. The exact conditional route for the cylinder

The remaining branch could be closed by the following explicit additional
theorem.

### Arithmetic period realization (APR)

For every minimal matched cylinder `W` and selected point `p`, there exist a
number-field period family `A/S`, a rational map `iota`, and a flat subgroup
scheme `H` such that:

\[
 \begin{gathered}
   \iota(p)\in A(\overline{\mathbf Q})\quad\text{or has uniformly bounded}\\
   \text{Betti complexity},\\
   R(p)=0\iff \iota(p)\in H,\qquad
   \operatorname{codim}H>\dim\iota(W),                         \tag{4.1}
 \end{gathered}
\]

and the image `iota(W)` is not contained in the degeneracy locus.  Then the
bridge theorem (1.2) gives only finitely many such points; minimality and
`Qbar`-genericity of `p` exclude them, proving Schanuel.

APR is not a restatement of Ax--Schanuel.  It supplies precisely the missing
arithmetic anchor and Galois orbit.  In the matched branch, constructing APR
requires the constant character `Y^m=q` and the affine residual
`m dot A(b)-log q` to descend as a number-field period section.  Notes
585--600 show that the natural K2/Heisenberg/theta constructions do not
provide such a section automatically.

## 5. Consequence for the main proof program

The Ax--Schanuel route can therefore be organized into a genuine conditional
theorem:

\[
 \boxed{\text{Ax--Schanuel + APR + arithmetic Zilber--Pink}\Longrightarrow
        \text{Schanuel}.}                                      \tag{5.1}
\]

The first term is known.  The second is the selected-fibre arithmetic
specialization problem, and the third is available only in settings with a
number-field family and large Galois orbits.  This isolates the next target
without claiming that a functional theorem has already proved the numerical
conjecture.

## 6. Verdict

`PROVED`: the Pila--Zannier mechanism would close the minimal cylinder once
an arithmetic period realization with a genuine Galois orbit is supplied.

`PROVED`: the current exponential point supplies neither an algebraic point
nor a compatible Galois orbit; restriction of scalars and norms do not fix
this.

`NEXT TARGET`: construct APR for the rank-one matched cylinder, or prove a
direct selected-fibre substitute for its Galois-orbit input.
