# p-typical Witt--Newton coordinates for derivative jets

Date: 2026-11-28

## 0. Verdict

There is an exact local coordinate change that links the prime-full
Kawashima layers with finite differences.  Let `D` be the formal derivative
operator, let `E_q=exp(qD)` be shift by `q`, and put

```text
T_q=(E_q-1)/q.
```

If `p|q`, then both strict formal series

```text
T_q=phi_q(D)=(exp(qD)-1)/q,
D=psi_q(T_q)=log(1+qT_q)/q
```

belong to `Z_p[[D]]` and `Z_p[[T_q]]`, respectively.  Consequently every
finite jet module has a unitriangular `Z_p`-automorphism between derivative
jets and divided `q`-step difference jets.

This is a useful local tool, not the missing global height theorem.  The
inverse coefficients can have Archimedean logarithmic size `O(s log s)` at
jet order `s`, and different primes require different steps `q`.  No current
argument glues these local coordinates into one endpoint-one whole row of
height `o(s^2)`.

```text
P_TYPICAL_DERIVATIVE_DIFFERENCE_AUTOMORPHISM:       PROVED
FINITE_JET_ZP_UNIMODULARITY:                        PROVED
PRIME_ADAPTIVE_LOCAL_COORDINATES:                   AVAILABLE
ARCHIMEDEAN_SHORT_GLOBAL_GLUE:                      OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. The strict coordinate pair

The forward series is

```text
phi_q(X)=sum_(n>=1) q^(n-1) X^n/n!.
```

Its compositional inverse is

```text
psi_q(Y)=sum_(n>=1) (-1)^(n+1)q^(n-1)Y^n/n.
```

The identities

```text
psi_q(phi_q(X))=X,
phi_q(psi_q(Y))=Y
```

hold over `Q[[X]]`; both linear coefficients are one.

## 2. p-integrality

Write `a=v_p(q)>=1`.  For the coefficient of `X^n` in `phi_q`,

```text
v_p(q^(n-1)/n!)=a(n-1)-v_p(n!)>=0,
```

because `v_p(n!)<=n-1`.  For the inverse coefficient,

```text
v_p(q^(n-1)/n)=a(n-1)-v_p(n)>=0,
```

because `v_p(n)<=n-1`.  Hence both series are `p`-integral.

Truncating modulo degree `r+1` gives mutually inverse unitriangular matrices
over `Z_p`.  In operator language,

```text
span_Zp{1,D,...,D^r}=span_Zp{1,T_q,...,T_q^r}.       (2.1)
```

Thus changing from derivatives to divided `q`-step differences consumes no
`p`-adic determinant or Smith content.

## 3. Relation to prime-full layers

At a prime-full layer, a largest relevant power `p^a` divides the layer
index `q`, while every old-node distance has `p`-valuation at most `a`.
The coordinate theorem isolates the same mechanism at operator level:
division by the step is harmless in `Z_p` after the exponential shift is
expressed in derivative jets.  The remaining factors
`binom(q,h)^s(q-h)^(s-1)` in the explicit local row provide the extra powers
needed when a particular distance has valuation below `a`.

This does not replace the prime-full coefficient proof; it packages its
unitriangular part and suggests using prime-adaptive Newton steps rather than
ordinary monomials in a future whole-row convolution theorem.

## 4. Archimedean limitation

For `n<=r`, the inverse coefficient has size

```text
|[Y^n]psi_q|=q^(n-1)/n.
```

When `q,r` are both comparable with `s`, its logarithm can be
`Theta(s log s)`.  Repeating the transformation independently in `s`
channels can therefore reintroduce `Theta(s^2 log s)`.  The local
`Z_p`-unimodularity is not an Archimedean norm bound.

The missing global statement must choose the prime-adaptive steps inside one
fraction-free recurrence and prove cancellation before expanding all inverse
coordinate changes.

## 5. Reproduction

Run

```powershell
python computations/check_t4_h3_p_typical_witt_newton.py
```

The checker verifies the valuation inequalities and the two truncated
compositions for a range of primes, multiples, and jet orders.
