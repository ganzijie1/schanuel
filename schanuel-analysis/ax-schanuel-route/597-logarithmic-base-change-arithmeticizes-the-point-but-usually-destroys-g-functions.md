# Logarithmic base change arithmeticizes the point but usually destroys G-functions

## Status

`EXACT SINGULARITY TRANSPORT TEST / G-FUNCTION NO-GO / POLYNOMIAL EXCEPTION`.

In the matched-character branch, Note 595 writes the selected cofactor
parameter as

\[
                              s_0=c=\log q,
 \qquad q\in\overline{\mathbf Q}^{*}.                   \tag{0.1}
\]

The substitution `z=e^s` sends the selected value to the algebraic point
`z=q`.  This appears to repair the arithmetic-specialization problem: an
evaluation at a transcendental `s` has become an evaluation at an algebraic
`z`.

Generically it destroys the other hypothesis needed by G-function methods.
If an algebraic coefficient branch `f(s)` has a genuine singularity at a
nonzero algebraic point `lambda`, then `f(log z)` has a genuine singularity
at `z=e^lambda`, which is transcendental by Lindemann--Weierstrass.  A
G-function over `Qbar(z)` cannot have such a singularity, because the finite
singular set of its minimal differential operator is algebraic.

Thus the change of variables trades an arithmetic evaluation point for a
nonarithmetic differential equation.  Only a very restricted polynomial or
two-point-ramified coefficient system survives this test.

## 1. The logarithmic pullback

Let `B/Qbar` be the cofactor curve and let

\[
                          s=m\cdot A\in\overline{\mathbf Q}(B)       \tag{1.1}
\]

be the nonconstant function from Note 594.  After normalization, `B -> P^1_s`
is a finite morphism.  Every coefficient used in the ruled normal form is
algebraic over `Qbar(s)`.  On a chosen local sheet write one such coefficient
as an algebraic function

\[
                              f(s)\in\overline{\mathbf Q(s)}.        \tag{1.2}
\]

On the logarithmic cover of `G_m,z`, put

\[
                              g(z)=f(\log z).             \tag{1.3}
\]

The selected branch of (0.1) satisfies

\[
                              g(q)=f(c).                  \tag{1.4}
\]

Equation (1.4) is exact after choosing compatible continuation paths.  The
issue is not the value identity but the differential and arithmetic class of
`g`.

## 2. Transcendental singularity obstruction

### Proposition 2.1

Suppose the algebraic branch `f` has a genuine pole or branch point at

\[
                              \lambda\in\overline{\mathbf Q}^{*}.   \tag{2.1}
\]

Then the corresponding continuation of `g(z)=f(log z)` is not a G-function
over `Qbar(z)`.

### Proof

Choose a branch of `log` near `z_lambda=e^lambda` with value `lambda`.
Since the derivative of `log z` at `z_lambda` is nonzero, it is a local
biholomorphism.  A genuine singularity of `f` at `lambda` therefore pulls
back to a genuine singularity of `g` at

\[
                              z_\lambda=e^\lambda.         \tag{2.2}
\]

Lindemann--Weierstrass makes `z_lambda` transcendental.  On the other hand,
a G-function is annihilated by a nonzero linear differential operator in
`Qbar(z)[d/dz]`; analytic continuation of any solution can have finite-plane
singularities only among the zeros and poles of the operator coefficients.
Those points are algebraic.  The singularity (2.2) is impossible. `QED`

This argument needs only the location of singularities.  It is stronger than
showing that a particular guessed differential equation is not globally
nilpotent.

## 3. Why composition closure cannot be assumed

Algebraic functions are G-functions on arithmetic local branches, and
`log z` is a G-function near an algebraic ordinary point such as `z=1`.
The class of D-finite or G-functions is nevertheless not closed under
composition of two arbitrary D-finite functions.

For example,

\[
                              f(s)=\frac1{1-s}            \tag{3.1}
\]

is rational, but

\[
                              f(\log z)=\frac1{1-\log z}  \tag{3.2}
\]

has a pole at `z=e`.  Proposition 2.1 rules out a G-operator over
`Qbar(z)`.  Thus the inference

```text
f algebraic and log a G-function
    => f(log z) a G-function
```

is false.

The same issue applies to an algebraic inverse branch `b=b(s)` of (1.1),
and hence to `A_i(b(log z))`, `Y_i(b(log z))`, and the ruling coefficients.
Moving the endpoint from `c` to `q` does not preserve the arithmetic
connection of Note 567 in general.

## 4. Ramification at the arithmetic centre

At `z=1` one has `s=0`.  If the cover `B -> P^1_s` is unramified at a point
above zero, its local inverse has an algebraic Taylor expansion in `s`.
After `s=log z` the resulting power series still has algebraic coefficients,
but Proposition 2.1 shows that coefficient arithmetic alone is insufficient:
global D-finiteness can fail because of transported singularities.

If the cover is ramified above zero, the inverse branch has a Puiseux
expansion in `s`.  Composition with `log z` produces fractional powers of
`log z`; it is not an ordinary holomorphic G-function germ at `z=1` without
an additional ramified local coordinate.  Passing to that coordinate does
not remove the transported singularities elsewhere.

For `q=1` and a nonzero branch `c=2\pi i k`, the selected point returns to
`z=1` after nontrivial logarithmic continuation.  It is still a monodromy
value, not the arithmetic initial value of the germ at `s=0`.

## 5. The exceptional coefficient systems

Proposition 2.1 leaves open only branches whose finite nonzero singularities
are absent.  For a single-valued algebraic function holomorphic at `s=0`,
absence of all finite singularities makes it an entire algebraic function,
hence a polynomial in `s`.  Its logarithmic pullback is a polynomial in
`log z`, which is D-finite and has arithmetic Taylor coefficients near
`z=1`.

For a genuinely algebraic multivalued branch, a cover ramified only over
`{0,infinity}` is a Kummer-type cover after normalization.  Its pullbacks
give powers of `log z`; fractional powers require a ramified Nilsson-type
setting rather than an ordinary G-function germ.

Therefore a positive use of `z=e^s` must first prove a strong geometric
restriction:

\[
 \boxed{\text{all required coefficient branches have no finite nonzero
 singular values in the }s\text{-line}.}                 \tag{5.1}
\]

Nothing in proper-rank rotundity, the constant irrational ruling, or the
matched unit character implies (5.1).

## 6. Consequence for the OpenAI-pi style strategy

Irrationality-measure arguments based on holonomic G/E-functions require
both an algebraic evaluation point and an arithmetic differential system.
The original `s`-description has algebraic differential coefficients but is
evaluated at the transcendental point `s=log q`.  The `z`-description is
evaluated at the algebraic point `z=q`, but generically has transcendental
singularities and is not governed by a G-operator over `Qbar(z)`.

Hence the two required properties do not coexist automatically:

```text
s-coordinate:  arithmetic equation, transcendental endpoint;
z-coordinate:  algebraic endpoint, generally non-G equation.
```

This is the exact obstruction to directly importing the holonomic
irrationality-measure mechanism used for constants such as `pi`.

The polynomial/Kummer exception in Section 5 remains worth testing.  If the
actual circuit forced (5.1), one could form arithmetic logarithmic germs at
`z=1`, continue them to the algebraic point `q`, and then perform a genuine
G-function value audit.  At present this is an additional geometric theorem,
not a consequence of the cylinder normal form.

## 7. Verdict

`PROVED`: logarithmic base change sends the selected parameter `log q` to
the algebraic point `q`.

`PROVED`: every genuine coefficient singularity at a nonzero algebraic
`s`-value becomes a transcendental `z`-singularity and rules out a
`Qbar(z)` G-operator.

`EXCLUDED`: closure of G-functions under the composition `f(log z)`.

`SURVIVING SPECIAL CASE`: coefficient branches polynomial in `s`, or more
generally covers ramified only over zero and infinity after the required
ramified reformulation.

`OPEN`: prove that the minimal-circuit geometry forces this special case,
or develop an arithmetic theory that permits the transported transcendental
singularities.
