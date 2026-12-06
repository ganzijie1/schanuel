# Chow, norm, and Deligne pairing globalize divisors, not a generic small value

## 1. The globalization problem

Let `k=Qbar`, let `V/k` be an integral projective variety of dimension
`n>0`, and let `q in V(C)` be generic over `k`: evaluation at `q` embeds
`k(V)` into `C`.  Suppose a jet construction produces

\[
                         0\ne J\in k(V).               \tag{1.1}
\]

There are two different operations which must not be conflated.

1. Clearing the poles of `J` writes `J=P/Q`, where `P` and `Q` are
   algebraic sections of one line bundle on `V`.  This globalizes its
   divisor.
2. Producing a nonzero scalar in `k` requires intersecting or pushing all
   the way to a zero-dimensional `k`-scheme.  It does not preserve
   evaluation at the transcendental generic point `q`.

The second step is exactly where Chow forms, norms, Deligne pairings, and
arithmetic intersections cease to control `J(q)`.

## 2. A positive theorem: finite projection globalizes to a rational base

Choose a finite linear projection

\[
                 \pi:V\longrightarrow\mathbb P_k^n,
 \qquad [k(V):k(t_1,\ldots,t_n)]=\Delta.              \tag{2.1}
\]

Then the field norm is well-defined and nonzero:

\[
                 N_\pi(J)=N_{k(V)/k(t)}(J)\in k(t)^*. \tag{2.2}
\]

Its divisor is exactly

\[
                         \operatorname{div}N_\pi(J)
                         =\pi_*\operatorname{div}J.    \tag{2.3}
\]

This is the strongest canonical norm available in positive dimension.
There is no field norm `k(V)->k`: the extension has positive
transcendence degree and is not finite.

Suppose `V subset P^N` has degree `Delta`, the projection satisfies
`pi^*O(1)=O_V(1)`, and `P,Q` have degree at most `D`.  From (2.3), after
canceling common factors, the numerator and denominator of `N_pi(J)` have
base degree at most

\[
                              \Delta D.                \tag{2.4}
\]

For primitive projective models with logarithmic coefficient heights
`h(P),h(Q)` and Chow height `h(V)`, the standard arithmetic resultant
estimate has the form

\[
 h(N_\pi(J))\le
 \Delta\bigl(h(P)+h(Q)\bigr)+2D h(V)
 +C_{N,n}\Delta D\log(D+2),                            \tag{2.5}
\]

after choosing a projection of bounded height.  The exact constants depend
on height normalization, but the multidegrees `Delta` in the section
coefficients and `D` in the Chow coefficients are forced.  Thus norm does
not erase degree or height; it multiplies them by the finite-fibre degree.

Evaluating (2.2) at `pi(q)` still gives a generally transcendental number.
Specializing the base at an algebraic point gives an algebraic scalar, but
it evaluates `J` on that algebraic fibre, not at `q`.

## 3. Chow forms and Deligne pairings give the same zero-cycle operation

Choose algebraic divisors `D_1,...,D_n` on `V`, in proper position, and put

\[
                 Z=D_1\cap\cdots\cap D_n.             \tag{3.1}
\]

Assume also that `Z` avoids the zeros and poles which would make the norm
symbol undefined; the general formula is the corresponding rational
section identity.

If `D_i` has degree `d_i`, then the zero-cycle degree is

\[
                         \mu=\deg Z
                         =\Delta\prod_{i=1}^n d_i.     \tag{3.2}
\]

The Chow resultant of the graph of `J`, the norm from `Z`, and the Deligne
pairing symbol all contain the same factor

\[
                  N_{Z/k}(J|_Z)=prod_{z\in Z(\bar k)}
                  J(z)^{m_z}\in k^*.                  \tag{3.3}
\]

For Deligne pairings this is the exact change-of-section rule

\[
 \langle Js_0,s_1,\ldots,s_n\rangle
 =N_{Z/k}(J|_Z)\langle s_0,s_1,\ldots,s_n\rangle.     \tag{3.4}
\]

In particular, scaling `J` by `c in k^*` scales the algebraic output by
`c^mu`.  The operation has positive weight `mu`; it is not a weight-zero
extraction of one branch.

Arithmetic Bezout gives the corresponding height ledger.  Schematically,

\[
 h(Z)\le \Bigl(\prod_i d_i\Bigr)h(V)
 +\Delta\sum_i\Bigl(\prod_{j\ne i}d_j\Bigr)h(D_i)
 +O_{N,n}\left(\Delta\prod_i d_i\log(2+\max d_i)\right), \tag{3.5}
\]

and

\[
 h\bigl(N_{Z/k}(J|_Z)\bigr)
 \le\mu(h(P)+h(Q))+2D h(Z)+O_{N,n}(\mu D).             \tag{3.6}
\]

These bounds are useful once a suitable algebraic zero-cycle is known.
They contain no term involving the isolated complex value `J(q)`.

## 4. Why an algebraic zero-cycle cannot select the generic point

No zero-dimensional `k`-subscheme of `V` contains `q`: every point in such
a scheme is algebraic over `k`, whereas `q` has residue field of
transcendence degree `n`.

Equivalently, if a `k`-defined divisor contains the generic point, it
contains all of `V`.  Therefore one cannot choose the divisors in (3.1)
to pass through `q` without one of two failures:

* the restrictions vanish identically on `V`, giving no zero-cycle; or
* their coefficients depend on `q`, so the Chow form or Deligne pairing is
  defined over `k(q)`, not over `k`.

Taking the latter coefficients and then calling the result algebraic is
precisely the forbidden descent step.

## 5. Generic smallness has no coefficient lower bound

There is no function of algebraic degree and coefficient height alone
which lower-bounds a nonzero rational function at an arbitrary generic
complex point.  Already on the affine chart of `V=P^1_k`, take

\[
                         J(t)=t,qquad q_M=e^{-M}.       \tag{5.1}
\]

For every positive integer `M`, Lindemann--Weierstrass makes `q_M`
transcendental, hence generic on `P^1`, while

\[
                         |J(q_M)|=e^{-M}.               \tag{5.2}
\]

The function has degree one and height zero, but its value is arbitrarily
small.  Its divisor, Chow data, and all coefficient heights stay fixed.

An algebraic scalar `alpha` produced by (3.3) does have a Liouville lower
bound, for example

\[
                 \log|\sigma(\alpha)|\ge
                 -[K:\mathbb Q]h(\alpha)               \tag{5.3}
\]

after placing it in a number field `K`.  However, (5.3) helps only if one
also proves an upper comparison between `|alpha|` and `|J(q)|`.  Sections
2--4 show that Chow/norm/pairing formalism supplies no such comparison.

Likewise, the primitive coefficient vector of `P` contains a nonzero
algebraic coefficient with a Liouville lower bound.  This is already true
before using a Chow form.  It does not lower-bound `P(q)`: the example
`P(t)=t` has a unit coefficient while `P(q_M)=e^{-M}`.  The missing datum
is an evaluation lower bound, not a coefficient-globalization device.

## 6. High transverse order is independent of the surviving coefficient

On `A^1_t times A^1_x`, consider

\[
                         H_T(t,x)=t(x-t)^T.             \tag{6.1}
\]

It has transverse order exactly `T` along the diagonal, but

\[
 {1\over T!}\partial_x^T H_T(t,x)|_{x=t}=t.            \tag{6.2}
\]

Thus its first surviving jet at `q_M` is `e^{-M}`, arbitrarily small with
fixed coefficient height.  Conversely replacing `t` by `1` makes the
surviving jet equal to one at the same transverse order.  High order only
records the factor `I_Delta^T`; it gives no lower or upper bound for the
residual coefficient in `k(V)^*`.

Global intersection theory faithfully records this factor: the diagonal
multiplicity contributes `T` to cycle degrees and arithmetic intersection
weights.  Dividing it off returns the unconstrained rational function `t`.
There is no arithmetic amplification hidden in the intersection product.

## 7. The exact circularity test for the Schanuel route

For exponential points, the proposed globalization is noncircular only if
all of the following are known independently:

1. a `k`-model of `V` with effective degree and Chow height;
2. proof that the distinguished point defines an injection
   `k(V)->C`;
3. proof that `J` is nonzero in `k(V)`, without evaluating an expected
   algebraically independent tuple;
4. algebraic divisors producing a zero-cycle, plus a comparison of its
   norm with the value on the distinguished analytic branch.

If `V` is chosen to be the **expected** Zariski closure of
`(z,e^z)` and item 2 is justified by its expected dimension, then Schanuel
has already been assumed.  If instead `V` is the actual arithmetic Zariski
closure, its dimension, defining equations, degree, and height are not
effective until the same algebraic relations under investigation are
known.  Likewise, proving `J!=0 mod I(V)` by saying that the exponential
coordinates are generic is circular unless that genericity comes from an
independent theorem.

The legitimate output of the four globalization formalisms is therefore

\[
 \boxed{\text{an algebraic divisor or an algebraic product over a chosen
 zero-cycle, with degree/height multiplied by its intersection degree}.} \tag{7.1}
\]

They do not turn one small value, or one high transverse order, at a
transcendental generic point into a global algebraic coefficient lower
bound.  Such a step requires a new transcendence measure or a uniform
analytic estimate over every branch of an independently constructed
algebraic fibre.

## 8. Verification

`tools/check-chow-norm-generic-point-boundary.py` verifies that a finite
quadratic norm remains a rational function on the positive-dimensional
base, that zero-cycle norms/resultants aggregate algebraic fibres with the
predicted weight, and that arbitrary transverse order leaves an
unconstrained first jet.  It also numerically exhibits generic
Lindemann points with fixed input degree and height but arbitrarily small
values.
