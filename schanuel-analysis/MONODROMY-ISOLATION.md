# Monodromy isolation for logarithmic Hadamard auxiliaries

This note records two exact local obstructions to enlarging the logarithmic
Hadamard construction by changing coefficients, taking traces or norms, or
passing to polynomial symmetric powers. They do not prove Schanuel's
conjecture. They identify what any successful replacement must escape.

## 1. The two local reflections

Put

```text
Q_a(x)=1-2ax+x^2,
A(a,x)=Q_a(x)^(-1/2),
I_a(x)=H(a,x)/A(a,x)=integral_0^x Q_a(t)^(-1/2) dt.
```

The roots are `r_- = a-sqrt(a^2-1)` and
`r_+ = a+sqrt(a^2-1)`. Direct substitution in the logarithmic formula for
`I_a` gives connection constants

```text
eta_- = (1/2) log((a+1)/(a-1)),
eta_+ = eta_- + epsilon*i*pi,       epsilon in {+1,-1}.
```

Around `r` the square root changes sign. Since `I_a-eta_r` changes sign as
well, local monodromy is

```text
A -> -A,
I_a -> 2*eta_r-I_a,
H=A*I_a -> H-2*eta_r*A.
```

This also proves directly that `H-eta_r A=A(I_a-eta_r)` is holomorphic and
single-valued at that root.

## 2. Multiaffine cusp-isolation lemma

Let `K=Qbar`, let `z=(z_1,...,z_d)` be minimally algebraically dependent over
`K`, and let `F` be multiaffine over `K`. If `F` genuinely depends on `X_j`,
then, for every nonzero complex `c`,

```text
F(z)=0  implies  F(z+c*e_j) != 0.
```

Indeed, write `F=A(X_hat_j)+X_j B(X_hat_j)` with nonzero `B`. If both values
vanished, subtraction would give `c*B(z_hat_j)=0`. But every proper subtuple
of a minimally dependent tuple is algebraically independent, so
`B(z_hat_j)` cannot vanish.

For the four-dimensional two-factor Hadamard tensor space, the connection
coefficient is precisely multiaffine:

```text
F(X,Y)=c00+c10*X+c01*Y+c11*X*Y.
```

Consequently a relation attached to a minimal algebraic dependence cannot
remove both the primary cusp and an adjacent cusp in any active factor. The
argument is insensitive to the fact that the shift is `i*pi`; only its
nonvanishing is used.

There is also a degree version. If `F` has degree exactly `m` in `X_j`, it
cannot vanish at all `m+1` points

```text
z, z+c*e_j, ..., z+m*c*e_j.
```

The `m`-th finite difference is `m!*c^m B_m(z_hat_j)`, where `B_m` is the
nonzero leading coefficient in `X_j`. Thus higher symmetric powers may buy
only finitely many consecutive cancellations; they do not give unrestricted
single-valuedization.

## 3. Polynomial trace/norm no-go for one factor

Work over `C(x)`. Since `A^2=1/Q_a(x)` and `H=A I`, every polynomial in
`A,H` has a unique reduced form

```text
g_0(I)+A*g_1(I),
```

with `g_0,g_1` polynomial over `C(x)`. Invariance under the reflection centered
at `eta_r` is equivalent to

```text
g_0(2*eta_r-I)=g_0(I),
g_1(2*eta_r-I)=-g_1(I).
```

If these identities hold at both roots, compose the two reflections. Their
centers differ by `epsilon*i*pi`, so both polynomials have the nonzero period
`2*epsilon*i*pi`. A polynomial with a nonzero period is constant. The odd
reflection law then forces `g_1=0`, while `g_0` may be only an element of
`C(x)`. Hence the common invariant ring is exactly

```text
C(x)[A,H]^(M_- and M_+) = C(x).
```

In particular it contains no dependence on the logarithmic coordinate `I`.
Allowing connection constants as scalar coefficients does not alter this
invariant-ring calculation; it merely leaves such constants multiplying
rational functions and does not create a rational-coefficient auxiliary
series without an additional arithmetic relation.

Therefore polynomial traces, norms, and symmetric-power invariants cannot
produce a nontrivial logarithmic-coordinate helper that is single-valued at
both roots of one Legendre factor. A successful construction must use a genuinely
different local system or a non-polynomial operation whose arithmetic and
denominator growth remain controllable.

## 4. Scope

The last theorem concerns ordinary polynomial constructions in the local
solutions `A,H`. It does not by itself classify all Hadamard convolutions,
extensions of differential modules, or auxiliary systems with new periods.
Hadamard's multiplication theorem and the local monodromy formula show why
products of factor singularities are the correct candidate singular set, but
a full no-go theorem for arbitrary holonomic extensions would require a
Tannakian or differential-Galois classification not supplied here.
