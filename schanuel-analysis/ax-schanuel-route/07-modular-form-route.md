# Modular-form route

## 1. Why modular forms are genuinely relevant

The modular coordinate is already present in the logarithmic-product proof.
If `lambda` denotes the modular lambda function, then

```text
j=256(1-lambda+lambda^2)^3/(lambda^2(1-lambda)^2).
```

For the auxiliary coordinate `y=lambda^2/(lambda-1)`, this becomes

```text
1/j=y/(256(y-1)^3).
```

Thus the cubic map used in the descent test is the residual quotient from the
level-two modular curve to `X(1)`. The Calegari--Dimitrov--Tang proof also
works explicitly in a `Y_0(2)` picture. Modular geometry is therefore part of
the auxiliary differential equation, not an analogy added after the fact.

The logarithms themselves remain periods of the multiplicative group. The
modular curve enters by organizing the Hadamard-product `G`-function, its
Picard--Fuchs equation, and the analytic continuation domain.

## 2. Exact target `j`-values

For `a=3,b=2`, the two paired singular fibres have conjugate `u`-values and
correspond to the conjugate algebraic integers

```text
j_+=59264+23296 sqrt(6),
j_-=59264-23296 sqrt(6).
```

Both satisfy

```text
H(T)=T^2-118528 T+256000000.
```

This is useful even without complex multiplication: traces, norms, and height
bounds for the two singular packets can be taken over the single quadratic
field `Q(sqrt(6))`.

### RESULT MOD-CM: the target values are not CM

If either root of `H` were a singular modulus, its degree two over `Q` would
force the corresponding imaginary-quadratic order to have class number two,
and `H` would be that order's Hilbert class polynomial.

Bilu--Luca--Pizarro-Madariaga list the complete set of 29 class-number-two
discriminants and their exact polynomials `X^2+a_1 X+a_0`. None has

```text
a_1=-118528,  a_0=256000000.
```

Indeed, comparison of the exact linear coefficients already excludes every
entry. Therefore neither `j_+` nor `j_-` is a CM `j`-invariant. The CM and
ring-class-field shortcuts are unavailable for this target.

## 3. Picard--Fuchs decomposition target

Each factor

```text
A(a,x)=1/sqrt(1-2ax+x^2)
```

is algebraic and satisfies a first-order equation. Its Hadamard product with
`A(b,x)` has logarithmic local monodromy and is of elliptic-period type. The
published symmetrization produces an order-four operator.

### RESULT MOD-PF-1

The Hadamard contour formula makes the rank-two system explicit:

```text
P_A(x)=(1/(2 pi i)) integral dz /
 sqrt((z^2-2az+1)(z^2-2bxz+x^2)).
```

Thus `P_A(x)` is a period of the elliptic curve given by the double
cover of the `z`-line branched at the four roots. For `a=3,b=2`, put

```text
F=x^4-24x^3+50x^2-24x+1,
Q=x^4-24x^3+434x^2-24x+1.
```

A cross-ratio calculation gives the exact modular invariant

```text
j_E(x)=2 Q^3/(3 x^2 F^2).
```

The four product singularities are precisely the roots of `F`, where the
elliptic curve degenerates. The order-four symmetrization combines the
rank-two systems of `E_x` and `E_{x/(x-1)}`.

### RESULT MOD-PF-2: no isogeny collapse

The two elliptic families are not generically related by an isogeny of any
fixed degree. At `x=1`, the first invariant is finite because `F(1)=4`,
whereas `x/(x-1)` tends to infinity and `j_E(x/(x-1))` has a pole.

If a fixed degree `N` isogeny existed, the pair of invariants would define
a map to the compactified modular curve `X_0(N)`. At a cusp, both maps to
`X(1)` land at its cusp, so one `j`-invariant has a pole if and only if the
other does. The different behaviour at `x=1` is a contradiction.

Hence the order-four symmetrization cannot collapse to rank two through an
elliptic isogeny correspondence.

### TARGET MOD-MON

Compute the precise monodromy representation of the rank-four induction and
its cubic direct image. The output must include:

- the congruence or noncongruence group for each rank-two period system;
- the weight and multiplier of the solution bases;
- the monodromy representation at all four target singularities;
- an integral or bounded-denominator `q`-expansion at the chosen cusp;
- every proper trace subquotient of the resulting rank-twelve system.

Any smaller subquotient must still contain the unlikely `G`-function created
by the assumed period relation. The Picard--Fuchs identification alone does
not provide that preservation.

## 4. Arithmetic targets

### TARGET MOD-TRACE

Use the conjugation `sqrt(6) -> -sqrt(6)` to form a trace or norm of the two
singular packets. Test whether the resulting determinant is defined over
`Q`, has rank below twelve, and preserves a nonzero logarithmic monodromy
class.

### TARGET MOD-Q

Pull the auxiliary functions to the upper half-plane and compute the exact
cusp expansion after `u=1/j=q-744q^2+...`. Rebuild the denominator-type array
including the extra power of two caused by `b=2`, then insert it into the
arithmetic-holonomy inequality. This is the quantitative make-or-break test.

### TARGET MOD-HECKE

Check whether an Atkin--Lehner or Hecke correspondence exchanges the two
quadratic singular packets. If it does, use the correspondence before direct
image so that conjugate jets enter one determinant with controlled
multiplicity. If it does not, abandon Hecke symmetry rather than assuming it.

### COMPUTATION MOD-HECKE-LOW

Exact substitution of

```text
j_+ + j_- = 118528,
j_+ j_- = 256000000
```

into the classical modular polynomials gives

```text
Phi_2(j_+,j_-) = -9686781782274048,
Phi_3(j_+,j_-) = 220220474947140721957096390656.
```

Both values are nonzero. Hence the conjugate elliptic curves are connected
by neither a cyclic `2`-isogeny nor a cyclic `3`-isogeny. This rules out the
two lowest Hecke correspondences but does not exclude a correspondence of
higher level.

Using the exact symmetric coefficient files in Andrew Sutherland's modular
polynomial database, the same calculation has been completed for every

```text
2 <= N <= 12.
```

All eleven values `Phi_N(j_+,j_-)` are nonzero. The reproducible calculation
is `tools/check-hecke-levels.ps1`; it evaluates symmetric monomials using

```text
T_0=2, T_1=118528,
T_n=118528 T_(n-1)-256000000 T_(n-2).
```

This is a finite low-level exclusion only. It must not be cited as proof that
the two non-CM curves are not isogenous at any level.

## 5. Relation to Schanuel

Pila--Tsimerman's Ax--Schanuel theorem for `j` shows that modular functional
transcendence has the same exceptional-subvariety architecture as exponential
Ax--Schanuel. It supplies a model for classifying special loci and monodromy,
but it does not imply numerical Schanuel for the exponential function.

The transferable pattern is

```text
special-subvariety classification
-> finite monodromy packet
-> arithmetic determinant
-> analytic capacity contradiction.
```

For the main Schanuel route, modular forms are therefore a test laboratory
for `LAG-AMF` and `AMF`, not a replacement for the missing arithmetic
specialization theorem.
