# Local Smith closure does not create a function-field place

The balanced attachment theorem of Note 1249 closes the outstanding local
rank problem on the base Hermite page. The ambient peeling recursion of
Note 1195 is still required to obtain RGL at every Hermite height. Even
after that recursion is supplied, the result does **not** close the
arithmetic bridge. The reason is
more structural than a missing estimate between two nearby constants: the
distinguished complex value is not one of the places in the geometric
function-field product formula.

## 1. The actual field and the actual point

For a minimal counterexample of arity `m`, the earlier Ax--Schanuel
reduction gives an irreducible locus `W` over a number field `K` with

\[
              \dim W=m-1>0,
 \qquad       F=K(W),
\]

and the counterexample point `p=(c,e^c)` is `K`-generic on `W`. Evaluation
at `p` is therefore an embedding

\[
                       \iota_p:F\hookrightarrow\mathbf C.
\]

On a normal projective model of `F`, the geometric product formula for
`f\in F^*` is

\[
       \sum_D \deg_H(D)\,\operatorname{ord}_D(f)=0,       \tag{1}
\]

where `D` runs through prime divisors. The real number
`\log|\iota_p(f)|` is not a summand of (1). The generic complex point is not
a prime divisor and has zero mass for the usual archimedean measure on a
positive-dimensional arithmetic model.

This is the point-mass obstruction of Note 21, now applied to the completed
local packet.

## 2. A one-variable test showing what divisor data cannot do

Take `W=\mathbf A^1_K`, `F=K(t)`, and send `t` to a transcendental complex
number `\xi`. For every `\varepsilon>0`, density of `\mathbf Q(i)` in
`\mathbf C` gives `a\in\mathbf Q(i)` such that

\[
                         0<|\xi-a|<\varepsilon.
\]

For `f_a=t-a`, the horizontal zero and pole degrees are always one, while

\[
                         |\iota_\xi(f_a)|<\varepsilon.    \tag{2}
\]

Thus no lower bound for the selected complex value can follow from the
geometric divisor degree alone. The coefficient height of `a` is the
missing quantity in this example. Once that height is included, obtaining
a sufficiently strong lower bound is a genuine transcendence-measure
problem, not a consequence of (1).

## 3. What Notes 1232--1249 now prove

They prove, in characteristic zero and at every order `s`, the following
local facts.

1. The corrected interior wedge has a primitive unimodular normalization.
2. The missing-prefix quotient has an explicit noncrossing Pascal-network
   minor in both parities.
3. The even terminal hook supplies exactly the last `s` directions.
4. The attachment module has the balanced controllability lengths of
   Note 1249.

Consequently the selected base-page determinant is nonzero and its finite
Smith lengths are known exactly. Note 1251 isolates the remaining ambient
Hermite-peeling contraction needed before this can be called a full local
RGL theorem.

They do not provide any of the following global data:

* a positive-capacity analytic neighbourhood on which the same determinant
  is uniformly small;
* an integral arithmetic model carrying that analytic determinant section;
* bounds for all horizontal divisors and all archimedean operator norms;
* a slope/product-formula theorem in which the selected analytic germ has
  positive weight.

In particular, a unit local minor controls neither the height of the global
comparison matrices nor the value at the generic complex embedding.

## 4. Correct global target

The next theorem cannot merely say that the boundary order exceeds the pole
order. It must first put the analytic term and the arithmetic terms in one
valid degree formula. One sufficient formulation is the following.

> **Positive-capacity packet theorem.** On one fixed arithmetic model of
> `W`, globalize the primitive packets of Notes 1232--1249 to a sequence of
> integral evaluation complexes. On a complex neighbourhood of `p` of
> explicitly controlled capacity, identify their determinant line with the
> local balanced attachment determinant and prove a uniform sup-norm bound.
> After all denominator, horizontal-divisor, capacity, and conjugate-metric
> terms are included exactly once, the normalized Arakelov slope has a
> strictly negative leading term.

Note 1275 adds an essential qualification: the capacity set must carry an
adelically meaningful family on which the defect annihilation remains
valid.  A neighbourhood in `W(C)` does not have that property, while the
local incidence `W cap Gamma_exp` is a singleton and has capacity zero.
Thus the displayed theorem also requires an incidence-spreading or
defect-preserving specialization input; local packets alone do not provide
one.

This is the capacitary-Fitting target of Note 21 with its local
nonvanishing component now supplied. An alternative would be a
defect-preserving algebraic specialization with equally uniform heights,
but ordinary specialization does not preserve the exponential graph.

## 5. Revised proof boundary

The base-page route is no longer conditional on a Smith or Ferrers
conjecture. The complete route still has two logically separate conditions:
the finite guard contraction of Note 1251 and the global positive-mass
arithmetic theorem above. Neither is a routine final estimate. Without the
second, the function-field product formula has no term to which the analytic
smallness at `p` can be compared.
