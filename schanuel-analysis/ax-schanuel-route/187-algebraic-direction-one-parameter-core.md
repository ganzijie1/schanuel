# The algebraic-direction one-parameter core

## 1. Reduction in the minimal-envelope branch

In the minimal radial-envelope branch of note 186, write

```text
c=alpha a,
a=(a_1,...,a_m) in K_0^m,
rank_Q{a_1,...,a_m}=m.                          (1.1)
```

Schanuel's inequality for `c` becomes

```text
trdeg_Q Q(alpha,exp(a_1 alpha),...,exp(a_m alpha))>=m. (1.2)
```

Multiplying all `a_i` by `a_1^(-1)` and `alpha` by `a_1` normalizes
`a_1=1` without changing the field in (1.2).

This is the exact numerical specialization problem left after the
Ax--Schanuel/exceptional-envelope geometry. It is not a functional
transcendence problem: as functions of `u`, the exponentials are already
algebraically independent by note 186.

## 2. The algebraic-scale case is closed

### THEOREM 2.1

If `alpha` is nonzero algebraic, then

```text
exp(a_1 alpha),...,exp(a_m alpha)
```

are algebraically independent over `Qbar`. Hence (1.2) holds with equality
at least `m`.

### Proof

Suppose a polynomial relation with algebraic coefficients exists. Expanding
it into monomials gives

```text
sum_(nu in S) b_nu
 exp(alpha (nu_1a_1+...+nu_ma_m))=0,            (2.1)
```

with finite `S subset N^m` and algebraic `b_nu`. Distinct `nu` give
distinct algebraic exponents because the `a_i` are rationally independent.
Lindemann--Weierstrass says exponentials of distinct algebraic numbers are
linearly independent over the algebraic numbers. Thus every `b_nu=0`, a
contradiction. QED.

### COROLLARY 2.2

Every counterexample in the minimal-envelope branch has

```text
alpha transcendental.                           (2.2)
```

## 3. The rank-two core

For `m=2`, normalize `a=(1,beta)` with
`beta in Qbar\Q`. The remaining assertion is

```text
trdeg_Q Q(alpha,e^alpha,e^(beta alpha))>=2.     (3.1)
```

Equivalently, the three displayed numbers cannot all lie in a field of
transcendence degree one.

Known exponential theorems do not prove (3.1):

1. Lindemann--Weierstrass proves it only when `alpha` is algebraic.
2. If `e^alpha` is algebraic, Gelfond--Schneider proves
   `e^(beta alpha)` transcendental, but does not prove its algebraic
   independence from the transcendental logarithm `alpha`.
3. Six-exponentials theorems force transcendence in a rank-two by
   rank-three grid. Here there is one specialization parameter and the
   desired conclusion is transcendence degree two, not merely one
   transcendental entry.
4. Waldschmidt--Philippon criteria require a family of auxiliary values
   with a lower bound/nonvanishing condition of exactly the kind represented
   by the primitive terminal coefficient in notes 184--186.

Thus even the rank-two minimal-envelope branch remains a genuine open
arithmetic specialization problem.

## 4. Structured partial results and their limit

When the algebraic directions have special form

```text
1,beta,beta^2,...,beta^(d-1)                    (4.1)
```

and `e^alpha` is algebraic, results of Brownawell--Waldschmidt and Diaz
give algebraic independence for roughly half of the corresponding powers.
They do not reach the full `d-1` predicted by Schanuel, and arbitrary
algebraic direction vectors do not have the power-basis structure (4.1).

This explains why importing those theorems can strengthen lower-dimensional
strata but cannot close TARGET 4.1 of note 186.

## 5. Arithmetic target in normalized form

The remaining auxiliary construction may now be stated without ambient
group notation.

### TARGET 5.1 -- ALGEBRAIC-DIRECTION SPECIALIZATION DETERMINANT

For every rationally independent `a_1,...,a_m in K_0` and transcendental
`alpha`, assume for contradiction that the field in (1.2) has
transcendence degree at most `m-1`. Construct algebraic-coefficient
exponential polynomials

```text
F_N(u)=sum_nu P_(N,nu)(u) exp((nu dot a)u)       (5.1)
```

such that:

1. their values or a primitive determinant at `u=alpha` vanish to the
   radial multicenter order supplied by the algebraic locus;
2. the first nonzero value at the algebraic anchor `u=0` is a nonzero
   algebraic number;
3. its logarithmic height is `o(NT log(T/L))`;
4. the disk estimate contributes `-NT log(T/L)` at the chosen complex
   embedding.

The product formula then contradicts the assumed algebraic dependence.
The geometry in notes 182--186 supplies the dimension and zero-density
parts. Clauses 2--3 are exactly the primitive terminal-boundary problem.

## 6. Consequence for method selection

Modular forms, spectral theory, or symplectic geometry can contribute only
by constructing or controlling the determinant in TARGET 5.1:

```text
spectral theory:  terminal zero-mode and nonvanishing;
conormal geometry: support and primitive boundary class;
modular forms:     integral lattice and height improvement.             (6.1)
```

None of their standard transcendence theorems directly implies (3.1).

