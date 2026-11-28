# CDT holonomy audit for `log 2 * log 3`

## 1. Exact Apéry parameters

Calegari--Dimitrov--Tang use

```text
eta(a) = (1/2) log((a+1)/(a-1)).
```

The direct rational choice

```text
a = 3,  b = 2
```

gives `eta(a)eta(b)=(1/4)log(2)log(3)`.  A number-field variant is

```text
a = 3,  b = 2+sqrt(3),  K = Q(sqrt(3)),
```

for which `eta(a)eta(b)=(1/8)log(2)log(3)`.  Thus a hypothetical
rationality of `log(2)log(3)` produces exactly the kind of period relation
used to construct the unlikely Hadamard-product G-function in CDT section 14.

## 2. Denominators

Write `u_n(c)=P_n(c)`, where `P_n` is the Legendre polynomial, and let
`v_n(c)` be the coefficients of `H(c,x)`.  The identity

```text
P_n(c) = 2^(-n) sum_k binom(n,k)^2 (c-1)^(n-k)(c+1)^k
```

shows the following.  For `b=2+sqrt(3)` and `pi=1+sqrt(3)`, one has
`b-1=pi`, `b+1=sqrt(3)pi`, and `pi^2=2b`; hence

```text
pi^n u_n(b) is in O_K.
```

Since `H(c,x)=A(c,x) integral_0^x A(c,t)dt`, convolution gives

```text
pi^(n-1) lcm(1,...,n) v_n(b) is in O_K.
```

The symmetrized coordinate satisfies `y=x^2/(x-1)=-x^2+...`, so its `n`-th
coefficient reads Hadamard coefficients through index `2n`. Consequently the
full construction has a common denominator bounded by
`pi^(2n) lcm(1,...,2n)^2`. Replacing `y` by `pi^2*y` removes the exponential
factor. Its average finite-place cost is `log 2`, because
`|Norm_K/Q(pi^2)|=4`.

For the rational pair `(3,2)`, the corresponding clearing factor is `4^n`.

## 3. Functional independence survives

The script `computations/cdt_algebraic_pair.py` extracts the published
degree-ten polynomial `R10` directly from the archived CDT LaTeX source and
computes over the exact relevant number field.  For each of the rational,
quadratic, and quartic candidate pairs it verifies:

```text
R4 is irreducible and separable;
R10 is separable;
gcd(R10,R4)=1;
R10(0)R10(4) != 0.
```

These are precisely the non-vanishing inputs used by the determinant argument
in CDT Lemma 14.3.1.  Thus the attempted extension does not fail at the
17-function linear-independence step.

## 4. Uniformization obstruction

For the particular modular-leaf implementation in CDT Proposition 2.9.3, the
unique-zero condition and Carathéodory's sharp theorem give

```text
|phi'(0)| <= 16 |alpha|.
```

For `(a,b)=(3,2)`, the four `y`-singularities before scaling are approximately

```text
-1.1399202785, -0.0022153452, 4.3419613074, 22.8001743164.
```

The hypothetical period relation overconverges only at the second one. After
the required scaling by `4`, the modular-leaf estimate gives

```text
|phi'(0)| <= 4.5596811140,
log |phi'(0)| <= 1.5172526900 < 4.
```

But the largest denominator row sum in the 17-function CDT construction is
`sigma_m=4`; the positivity hypothesis of the holonomy theorem requires
`log|phi'(0)|>4`.  Therefore no admissible map can make this construction prove
the irrationality of `log(2)log(3)`.

The unique-zero hypothesis is not needed for the final obstruction. After
scaling, two genuine non-overconvergent `R4` punctures are

```text
alpha = -0.2849800696,  beta = 1.0854903268.
```

The point `y=4` is not used here, because its order-two orbifold monodromy can
be absorbed by a ramified pullback. Any holomorphic map from the disc into
`C\{alpha,beta}` has derivative at the origin bounded by the conformal radius
of the universal cover at zero. With

```text
t = -alpha/(beta-alpha),
R = (beta-alpha)*(8/pi)*K(t)*K(1-t)*t*(1-t),
```

where `K` is the complete elliptic integral, Schwarz--Pick gives
`|phi'(0)|<=R`. The elementary estimates for `K(t)` and `K(1-t)` give

```text
R <= pi*(beta-alpha) = 4.3054597296,
log R <= 1.4598839219 < 4.
```

Thus the failure holds for arbitrary disc maps, even if they have additional
zeros and do not factor through the CDT modular leaf.

For the quadratic pair, the two embeddings give the sharper placewise bounds

```text
6.6285812981 and 0.9077183079.
```

Their average logarithm is at most `0.8972848086`, again strictly below `4`.
The quartic pair has average logarithmic bound `-0.2767581795`.

## 5. Consequence

Algebraic reparameterization, rational powers, and passage to the formal
number-field version of the existing CDT slope theorem do not close the
`log(2)log(3)` test.  The obstruction is now exact: conjugate or residual
singularities force the available average conformal size below the denominator
threshold.  A successful holonomy proof must therefore change at least one of:

1. the auxiliary G-function, so that more residual singularities overconverge;
2. the denominator type, lowering the maximal row sum below the conformal bound;
3. the global slope formalism, allowing a controlled extra weight at the chosen
   embedding without paying equally at every conjugate place.

The third option is the same controlled-atom problem recorded as obligation
`M3`; it cannot be obtained merely by extending scalars to a number field.

## 6. Exact denominator experiment

The remaining obvious escape would be a special cancellation that lowers the
generic maximal denominator row sum `sigma_m=4`. The exact script
`computations/cdt_denominator_growth.py` constructs the product-only unlikely
series for `(a,b)=(3,2)`, performs the involution symmetrization and the change to
the `y` coordinate, and then clears `4^n`.

The rate is in fact exactly `4`, not merely numerically close to it. For every
odd prime `p>3`, the coefficient with index `n=(p+1)/2` satisfies

```text
p^2 * 4^n * g_n = 48*(-1)^n (mod p).
```

Thus its denominator contains `p^2`. The common denominator through order `N`
is divisible by the square of every prime up to `2N-1`, so the prime number
theorem gives `liminf log(D_N)/N>=4`. The standard
`lcm(1,...,2N)^2` upper bound gives the reverse inequality. Hence

```text
lim_N log(D_N)/N=4>1.4598839219.
```

The proof, based on the Legendre congruence `P_{p-1}(c)=1 (mod p)` and an
exact Newton-sum formula for symmetrization, is in
`DENOMINATOR-LOWER-BOUND.md`. The computation script now also checks the
prime-square coefficient certificate.

## 7. Why the nearest second cusp cannot also overconverge

For one Legendre factor, write `I_c(x)=H(c,x)/A(c,x)`. At its two roots, the
continued connection values are

```text
eta(c),  eta(c)+i*pi
```

up to the choice of orientation. A general element of the four-dimensional
Hadamard tensor space

```text
span{A star A, H star A, A star H, H star H}
```

has a bilinear local connection coefficient

```text
F(X,Y)=c00+c10*X+c01*Y+c11*X*Y
```

with algebraic coefficients. Suppose it overconverges both at the primary cusp
`(eta(a),eta(b))` and at the adjacent cusp obtained by changing only the second
root. Subtracting the two vanishing equations gives

```text
i*pi*(c01+c11*eta(a))=0.
```

For the rational pair, `eta(a)=(1/2)log 2` is transcendental, so
`c01=c11=0`; primary vanishing then forces `c00=c10=0`. Thus no nonzero
element of the existing four-dimensional space can overconverge at both cusps.
The same argument applies when changing only the first root.

For `(a,b)=(3,2)`, the nearest non-overconvergent `y`-singularity
`-1.1399202785` is exactly such an adjacent cusp. Therefore the uniformization
obstruction cannot be removed by choosing a different linear combination
inside CDT's existing Hadamard tensor space.

There is a stronger obstruction to the most immediate enlargement. With
`I=H/A`, local monodromy at a root with connection constant `eta_r` is the
reflection `A -> -A`, `I -> 2*eta_r-I`. The two reflection centers differ by
`i*pi`, so their composition is a nonzero translation. A polynomial invariant
under that translation is constant. Using `A^2=1/Q_a(x)`, every polynomial in
`A,H` reduces to `g_0(I)+A*g_1(I)`; invariance under both reflections forces
`g_0` to lie in `C(x)` and `g_1=0`. Thus the common invariant ring is just
`C(x)` and carries no logarithmic coordinate. Hence
polynomial traces, norms, and symmetric powers do not provide the missing
period-carrying helper. The proof and its multiaffine finite-difference
generalization are in `MONODROMY-ISOLATION.md`.

A successful route needs a genuinely different local system or holonomic
extension, not merely optimized coefficients or polynomial invariants of the
same two solutions.
