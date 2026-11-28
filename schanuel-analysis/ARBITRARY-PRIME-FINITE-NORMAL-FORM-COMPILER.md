# Arbitrary-prime finite normal-form compiler

Date: 2026-11-26

## 1. Result

Fix one relation prime and one finite production window.  At this finite
level the integral saturated normal-form map is not an additional existence
hypothesis.  It is obtained canonically, up to a unimodular target basis, by
intersecting the rational relation subspace with the labelled monomial
lattice and taking Smith normal form.

More precisely, let `L=Z^s` be the finite labelled polynomial lattice, let
`K_Q` be the subspace of `L_Q` consisting of the relations that vanish in the
chosen quotient, and put

```text
K_Z=L intersect K_Q,             R=L/K_Z.                 (1.1)
```

Then `K_Z` is primitive in `L`, `R` is free, and Smith reduction emits an
integral based quotient map

```text
rho:L -> R.                                               (1.2)
```

Every finite production, multiplier, orbit-jet and returned-face column can
therefore be reduced by the same literal `rho`.  Every integral lowering map
`D:L_N -> L_M` satisfying `D(K_Q,N) subset K_Q,M` descends to an integral
matrix `D_bar:R_N -> R_M` and obeys

```text
D_bar rho_N = rho_M D.                                    (1.3)
```

This closes finite-window object emission for an already specified rational
relation subspace.  It does not bound the Smith basis, the window transition,
the four-face halo, or the metric.

There is one essential correction to the previous interface.  The labelled
constant need not be primitive in `R`.  If `e_0` is the constant monomial,
define

```text
kappa_N=content_R(rho(e_0)).                              (1.4)
```

After a unimodular target change,

```text
rho(e_0)=kappa_N f_0.                                     (1.5)
```

Thus the constant is primitive exactly when `kappa_N=1`.  In general it is
primitive after localization at `kappa_N`, and evaluation on the primitive
generator has denominator `kappa_N`.  Any CommonRoy certificate must charge
`log kappa_N` on the same finite-owner line; it may not assume (1.5) has
coefficient one.

## 2. Proof of the compiler theorem

If `n x` belongs to `K_Z` for a nonzero integer `n` and `x` belongs to `L`,
then `n x` belongs to the rational vector space `K_Q`, hence so does `x`.
Therefore `x` belongs to `L intersect K_Q=K_Z`.  This proves that `K_Z` is a
primitive sublattice of `L`, so the finitely generated group `R=L/K_Z` is
torsion free and hence free.

Choose a Smith basis for the primitive inclusion `K_Z subset L`.  All its
nonzero Smith factors are one.  Deleting the relation-basis coordinates gives
the integral quotient matrix `rho`.  This is a literal matrix on the original
labels, not an abstract rational isomorphism.

If `D(K_Q,N) subset K_Q,M`, then integrality gives

```text
D(K_Z,N) subset L_M intersect K_Q,M=K_Z,M.
```

Consequently `D` descends uniquely to the quotient and (1.3) follows.  The
same argument handles inclusions between nested windows and every signed
four-face map once its source and target labels are declared.

Finally, the coordinate gcd of a vector in a free lattice is invariant under
unimodular basis change.  Bezout/Smith completion sends `rho(e_0)` to
`kappa_N f_0`, proving (1.5).  No primitivity conclusion follows without
showing `kappa_N=1`.

## 3. Non-coordinate linear-prime family

Let

```text
p_(a,b)=(a V-b U),       gcd(a,b)=1,       a>0.           (3.1)
```

In the quotient `V=(b/a)U`.  On the total-degree-`d` monomial window choose
the target basis

```text
f_n=U^n/a^n,             0<=n<=d.                         (3.2)
```

Then every labelled monomial has the integral normal form

```text
rho(U^i V^j)=a^i b^j f_(i+j).                            (3.3)
```

The formula is saturated because the integers `a^i b^j` with `i+j=n`
have gcd one.  The constant satisfies `rho(1)=f_0`, so `kappa=1` for this
homogeneous prime.  The Euler lowering operator

```text
E=U partial_U+V partial_V
```

preserves the prime and descends to `E_bar(f_n)=n f_n`.  Equations
(3.2)--(3.3) therefore give a non-coordinate, all-degree, coefficient-bearing
normal-form and lowering family.  Contracting the tensor of
`ROY-COEFFICIENT-FUNCTORIAL-PRODUCTION-ENDPOINT.md` with any selected `p_N`
now produces a same-polynomial endpoint for this complete prime family.

This is stronger than the earlier `(V)` prototype but is not an arbitrary
prime height theorem.

## 4. Constant-primitivity counterexample

Take the prime

```text
p=(2U-1)
```

and the window `L=Z<1,U>`.  The quotient image is the lattice
`(1/2)Z` with primitive basis `f=1/2`, and

```text
rho(1)=2f,        rho(U)=f,        kappa=2.                (4.1)
```

The quotient is torsion free and the normal-form map is saturated, but the
labelled constant is not primitive.  Hence

```text
saturated quotient  ==> primitive labelled constant
```

is false.  Localizing at two repairs the primitive-coordinate interface and
necessarily introduces evaluation denominator two.  This example forbids
silently changing `R_N^sat` or rescaling the constant after the endpoint has
been bound to Roy evaluation.

## 5. Consequence for the active Gate-I chain

The first CRC-1 obstruction can now be split into an algebraic emission part
and an effective part:

```text
finite rational relation kernel K_Q,N                     INPUT;
K_Z,N=L_N intersect K_Q,N is saturated                    PROVED;
finite based normal-form rho_N                            EMITTED;
relation-preserving lowering/window maps descend          PROVED;
constant index kappa_N                                    COMPUTABLE;
uniform log kappa_N=o(N^u) for a fixed Groebner package   PROVED;
subcritical height of Smith bases/window transitions      OPEN;
complete production/four-face labels                      OPEN;
same-object weighted T2 metric                            OPEN;
CommonRoyCertificate / Gate I                             OPEN;
Schanuel                                                  NOT CLAIMED.
```

Thus `ARBITRARY-PRIME SATURATED TENSOR` is no longer an existence problem
once the finite rational relation kernel and labels are explicitly supplied.
The remaining arbitrary-prime burden is effective: emit those kernels and
labels uniformly in the production windows, and prove that `kappa_N`, basis
changes, halo and lowering transitions have total logarithmic cost
`o(N^u)`.

`CONSTANT-INDEX-GROBNER-DENOMINATOR-BOUND.md` now proves the `kappa_N` part:
for a fixed relation prime, `kappa_T` divides `D_p^O_p(T)`, and
`T=N^(6/5+o(1))` is subcritical against `u=27/20`.  The basis, halo,
complete-label and lowering-transition terms in the preceding sentence remain
open.

## 6. Verification

Run

```text
python computations/check_arbitrary_prime_finite_normal_form_compiler.py
```

The checker verifies primitive kernel intersections on exact rational test
spaces, the whole family (3.3) through degree six, Euler intertwining,
nested-window compatibility, and the constant-index-two counterexample.
