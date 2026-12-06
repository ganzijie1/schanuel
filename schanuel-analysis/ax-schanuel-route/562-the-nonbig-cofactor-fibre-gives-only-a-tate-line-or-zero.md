# The nonbig cofactor fibre gives only a Tate line or zero

## Status

`EXACT FUNCTION-FIELD MODEL / P-CURVATURE NO-GO / IRREGULAR-PUSHFORWARD
DICHOTOMY`. This note audits the positive-dimensional cofactor fibre in the
arity-three example of Note 550, which is the sharp local model for the
additive ruling forced in Notes 557--559, from the viewpoints of derivations,
`p`-curvature, Fourier transform, and Dwork direct image.

The fibre direction is algebraic over a number field but not rational over
`Q`. Standard differential and arithmetic `D`-module operations preserve
that algebraic frequency; they do not turn it into an integer character.
More sharply, the Dwork direct image along the affine cofactor fibre has only
two outcomes:

1. the actual cofactor combination is constant along the fibre and gives an
   ordinary constant/Tate contribution; or
2. a combination which sees the fibre direction has acyclic linear
   exponential cohomology and gives zero generically.

Adding a nonlinear phase can create Airy-type slopes, but that phase is new
external data and no longer has Schur complement equal to the fixed circuit
minor. Thus a nonbig cofactor fibre does not itself supply the positive-slope
bridge sought in Notes 551--552.

## 1. Exact function field and its vertical derivation

Retain the notation of Note 550. Over a number field `k` containing
`alpha,beta,gamma` and the `a_i`, choose `v in k^3` such that

\[
 \alpha\cdot v=0,\qquad \beta\cdot v=1.
\]

Since `alpha dot gamma=beta dot gamma=0`, the graph surface has the
parametrization

\[
 x=v\ell+\gamma s,\qquad y_i=\ell-a_i,                  \tag{1.1}
\]

on a dense open set. Hence

\[
 k(W)=k(\ell,s).
\]

The derivation tangent to a generic fibre of the cofactor map is

\[
 \delta=\frac{\partial}{\partial s},\qquad
 \delta(\ell)=0,\quad \delta(x_i)=\gamma_i,\quad
 \delta(y_i)=0.                                          \tag{1.2}
\]

It is defined over `k`, and its constants are `k(ell)`. Thus the fibre is an
algebraic `G_a,k`-orbit. The obstruction in Note 550 is not algebraicity of
the leaf; it is descent of its direction to the integer character lattice.

Indeed the coordinates of `gamma` are linearly independent over `Q`, so

\[
 m\cdot\gamma\ne0\qquad(0\ne m\in\mathbf Z^3).           \tag{1.3}
\]

The circuit forms restrict to

\[
 \omega_i=d\log y_i-dx_i=-\gamma_i\,ds.                 \tag{1.4}
\]

The cofactor generator `c(ell)` lies in `span_k{alpha,beta}` and therefore

\[
 c(\ell)\cdot\gamma=0,
 \qquad
 \sum_i c_i(\ell)\omega_i=0.                            \tag{1.5}
\]

Formula (1.5) is an algebraic relation over `k(ell)`, not a relation over
`Z`. No change of differential notation alters that coefficient field.

## 2. Reduction and `p`-curvature do not rationalize the direction

At every good prime, the reduced constant derivation satisfies

\[
                         \delta^{[p]}=\delta^p=0          \tag{2.1}
\]

on the rational function field: it kills `ell` and `s`, hence the whole
field. Thus the vertical foliation is `p`-closed. This merely rediscovers
that its leaves are algebraic affine lines. It says nothing about whether
`gamma` is proportional to a rational vector.

For a rank-one connection on the fibre

\[
                         \nabla_\lambda=d-\lambda\,ds,
\]

where `lambda` is constant under `delta`, direct calculation gives

\[
 \psi_p(\delta)
   =\nabla_{\lambda,\delta}^{p}
      -\nabla_{\lambda,\delta^{[p]}}
   =-\lambda^p                                             \tag{2.2}
\]

up to the harmless sign convention. For an integer row `m`, the frequency
is `lambda=m dot gamma`. By (1.3), it is a nonzero algebraic number, so (2.2)
is nonzero at all but finitely many primes for each fixed nonzero `m`.
Consequently zero-`p`-curvature algebraicity criteria cannot manufacture a
fixed integer annihilator of `gamma`.

At split primes there are often nonzero vectors `m_p in F_p^3` satisfying
`m_p dot gamma_bar=0`. These congruence rows do not lift to a fixed
characteristic-zero relation. In fact, if their integral lifts belonged to
one finite set for infinitely many primes, one fixed nonzero `m` would occur
infinitely often; the nonzero algebraic number `m dot gamma` would then be
divisible by infinitely many prime ideals, a contradiction. Hence any such
rows necessarily vary with unbounded arithmetic complexity.

Collecting Frobenius conjugates does not improve this. It replaces `gamma`
by the span of `gamma,gamma^p,...` over the residue field. A trace or norm is
defined over the prime field, but it acts on the collection of conjugate
directions or conjugate varieties; it does not produce an integer row
annihilating the original characteristic-zero direction.

There is a normalization caveat. The integral Dwork connection has form
`d-pi lambda ds`. Since `pi` is a ramified uniformizer, its naive reduction
has zero connection and hence zero `p`-curvature for **every** `lambda`.
That vanishing is the Dwork comparison normalization, not evidence that
`lambda` has become rational or zero. The frequency remains in the
Frobenius multiplier and in the Fourier support.

## 3. Fourier transform preserves the algebraic frequency

The statement is already visible in the one-variable Weyl algebra. The
linear exponential module is

\[
                 D_s/D_s(\partial_s-\lambda).
\]

Under Fourier transform, `partial_s` becomes the dual coordinate, up to
sign, so this module becomes a skyscraper module supported at

\[
                            \xi=\lambda.                 \tag{3.1}
\]

Huyghe's arithmetic Fourier transform is the corresponding pull-push with
the Dwork kernel. It changes a linear exponential into its frequency
support; it does not move an algebraic point `lambda` to the rational point
zero.

Restriction of scalars from `k` to `Q` replaces (3.1) by the union of the
Galois-conjugate support points, defined by the minimal polynomial of
`lambda`. It does not select `xi=0`. Therefore arithmetic `D`-module descent
can make the *orbit* rational while leaving every individual frequency
nonrational. That is insufficient for an integer exponential character.

## 4. Exact Dwork pushforward dichotomy

Consider a coefficient row `a=(a_i)` over `k(ell)` and the corresponding
linear phase along the fibre. By (1.1), its vertical part is

\[
 \sum_i a_i x_i
   =\text{a function of }\ell +(a\cdot\gamma)s.          \tag{4.1}
\]

Put `lambda=a dot gamma`. The relative twisted de Rham complex on the
affine `s`-line is the two-term complex

\[
 k(\ell)[s]
   \mathbin{\mathop{\longrightarrow}^{\partial_s+\pi\lambda}}
 k(\ell)[s],ds.                                         \tag{4.2}
\]

### Proposition 4.1

Generically over `k(ell)`, (4.2) has the following alternatives.

1. If `lambda != 0`, it is acyclic.
2. If `lambda=0`, it is ordinary affine-line cohomology: without compact
   support it contributes only the constant class, while with compact
   support it contributes the corresponding Tate line in top degree.

### Proof

When `lambda != 0`, the operator `partial_s+pi lambda` is bijective on
polynomials. For a given polynomial, solve for the coefficients of its
preimage recursively from highest degree down; injectivity follows from the
highest-degree coefficient as well. This is the algebraic form of the finite
field identity

\[
              \sum_{s\in\mathbf F_q}\psi(\lambda s)=0
              \quad(\lambda\ne0).
\]

When `lambda=0`, (4.2) is the ordinary de Rham complex of `A^1`. `QED`

The same dichotomy appears in the overconvergent Dwork direct image and its
trace formula. Possible exceptional direct-image support lies on the locus
`lambda=0`; it does not create a generic positive-slope family.

Apply the proposition to the actual cofactor row. Equation (1.5) gives

\[
                         \lambda=c(\ell)\cdot\gamma=0.
\]

Thus the coefficient which preserves the declared cofactor minor is exactly
the nonoscillating case. Its direct image contains only the free constant or
Tate contribution. Conversely, every row with nonzero vertical frequency
has zero generic direct image. This proves the promised dichotomy:

```text
same cofactor row          -> constant/Tate comparison factor;
row seeing fibre direction -> zero generic pushforward.
```

Neither branch supplies a nonsplit positive-slope quotient returning to the
same minor.

## 5. Why nonlinear phases do not contradict the dichotomy

One may add a phase such as

\[
                         s^3+t s.
\]

Its relative Dwork cohomology is the Airy object of Note 552 and can have a
genuine slope gap. But the cubic term and the parameter `t` are not supplied
by the constant cofactor fibre. They are a new nonlinear correspondence.
Projection formula then tensors that new object with the circuit line, and
the same-slope return obstruction of Note 552 applies.

Equally, differentiating the algebraic coefficients `c(ell)` transversely
can detect motion of the cofactor map, but `delta(c)=0` along the fibre.
Vertical pushforward therefore cannot convert transverse cofactor curvature
into oscillation. Doing so requires a mixed kernel coupling the base
derivative `d/dell` to the fibre coordinate `s`; writing such a kernel is
additional incidence data, not a consequence of `p`-curvature or Fourier
transform.

## 6. Verdict and surviving target

`PROVED`: the fibre direction is already algebraic over a number field and
`p`-closed after reduction. Standard foliation algebraicity has nothing left
to prove and cannot strengthen algebraicity over `k` to rationality over
`Q`.

`PROVED`: `p`-curvature and Fourier transform preserve the nonzero algebraic
frequencies `m dot gamma`; Dwork normalization can hide them in reduction
but retains them in the comparison/Fourier data.

`PROVED`: for linear exponential coefficients, relative Dwork pushforward
along the nonbig cofactor fibre is either constant/Tate for the same cofactor
row or zero for a row which detects the fibre. It yields no residual
positive slope attached to `M_I`.

`OPEN TARGET`: Target AR of Note 559 cannot be obtained from the standard
vertical arithmetic mechanisms audited here. A genuinely mixed base--fibre
kernel `K(ell,s)` would instead have to be constructed whose
stationary phase uses `dc/dell`, whose integral direct image has a
non-isoclinic quotient, and whose primitive return has Schur complement
exactly `u_N M_I` with bounded comparison valuation. Such a kernel would be
new structure. It is not produced by the vertical derivation, standard
`p`-curvature, linear Dwork exponential, or arithmetic Fourier transform.
