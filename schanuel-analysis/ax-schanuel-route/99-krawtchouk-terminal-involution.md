# The Krawtchouk involution on the terminal kernel

## 1. A finite frequency involution

Put `N=2L` and let `P_N` be the polynomials in `U` of degree at most `N`.
Define

```text
(sigma_N P)(U)=(1+U)^N P(-U/(1+U)).              (1.1)
```

This is a linear involution of `P_N`.  Indeed the Mobius transformation
`s(U)=-U/(1+U)` satisfies `s(s(U))=U` and
`1+s(U)=1/(1+U)`.

Write the binomial-frequency source as

```text
V_L=span{e_(i,j):0<=i,j<=L} tensor P_N tensor P_N. (1.2)
```

On it define

```text
S(e_(i,j) tensor P tensor Q)
 =(-1)^(i-j)e_(i,j) tensor sigma_N(P) tensor sigma_N(Q). (1.3)
```

Then `S^2=1`.

## 2. Exact intertwining with angular reflection

Let `E` be the generating-series map

```text
E(e_(i,j) tensor P tensor Q)
 =z^(i-j)(1+t)^(i+j)
  P(exp(tz)-1) Q(exp(t/z)-1).                    (2.1)
```

### THEOREM 2.1 -- KRAWTCHOUK REFLECTION IDENTITY

For every source vector `v`,

```text
E(Sv)(t,z)=exp(Nt(z+z^(-1))) E(v)(t,-z).         (2.2)
```

### Proof

For `U=exp(tz)-1`,

```text
1+U=exp(tz),
-U/(1+U)=exp(-tz)-1.
```

Thus `sigma_N(P)(U)=exp(Ntz)P(exp(-tz)-1)`, and similarly for the
second frequency variable.  The sign in (1.3) changes `z^(i-j)` into
`(-z)^(i-j)`, proving (2.2).

## 3. The induced terminal parity splitting

Let

```text
K_L(T)={v in V_L:E(v)=O(t^T)}.                   (3.1)
```

Equation (2.2) shows that `K_L(T)` is `S`-stable.  If

```text
E(v)=t^T f_T(z)+O(t^(T+1)),                      (3.2)
```

then the exponential unit in (2.2) has constant term one, so

```text
E(Sv)=t^T f_T(-z)+O(t^(T+1)).                    (3.3)
```

Consequently the `+1` eigenspace of `S` maps at the terminal crossing only
to even angular exponents, and the `-1` eigenspace only to odd exponents.
This is an exact source of the parity splitting observed in note 96.

## 4. Exact dimensions from the central interval

Let `T=T_L` be the last nonsaturated order and `c=M^2-G_L(T)`.  At order
`q<T`, put

```text
a_q=-L-q+floor((3 floor(q/B)+1)/2),
b_q= L+q-floor((3 floor(q/B)+1)/2).               (4.1)
```

Define

```text
tau_L=sum_(q<T) sum_(n=a_q)^(b_q) (-1)^n.        (4.2)
epsilon_L=1 if L is even, and 0 if L is odd.      (4.3)
```

### THEOREM 4.1 -- TERMINAL PARITY TRACE

The dimensions of the two eigenspaces of the terminal kernel are

```text
k_even=(c+epsilon_L-tau_L)/2,
k_odd =(c-epsilon_L+tau_L)/2.                    (4.4)
```

### Proof

The involution `sigma_N` is the action on binary forms `Sym^N` of the
two-dimensional involution `(X,Y)->(-X,X+Y)`.  Since `N=2L`, its eigenvalue
multiplicities are `L+1,L`, and its trace is one.  The trace of the additive
sign in (1.3) is

```text
(sum_(i=0)^L (-1)^i)^2=epsilon_L.                (4.5)
```

Hence `tr(S|V_L)=epsilon_L`.

Filter the image through order `T-1` by radial order.  The unit in (2.2) is
upper triangular for this filtration, with diagonal action `z^n->(-1)^n`.
By the central-interval theorem of note 94, its order-`q` associated graded
has basis `z^n`, `a_q<=n<=b_q`.  Its trace is therefore `tau_L`.  The exact
sequence from the terminal kernel to the source and its truncated image gives

```text
tr(S|K_L(T))=epsilon_L-tau_L.                    (4.6)
```

Together with `dim K_L(T)=c`, this proves (4.4).

## 5. Values and a new obstruction

The first values are

| `L` | `T_L` | `c` | `k_even` | `k_odd` |
|---:|---:|---:|---:|---:|
| 1 | 5 | 9 | 5 | 4 |
| 2 | 14 | 17 | 9 | 8 |
| 3 | 27 | 23 | 11 | 12 |
| 4 | 44 | 13 | 7 | 6 |
| 5 | 64 | 116 | 58 | 58 |
| 6 | 89 | 114 | 58 | 56 |

The first four rows agree with the exact or modular crossing ranks in note
96.  For `L=5`, a computation modulo `1000003` gives crossing rank `116`,
even/odd ranks `58/58`, and full-rank quota-comb pivots `-61,...,54`.
This is evidence, not a characteristic-zero proof.  At `L=6`, every
consecutive window of length `114` has `57` even and `57` odd exponents, so
its determinant must vanish.  Thus the former
all-degree two-consecutive-window target was false; its success through
`L=4` was a low-degree accident.

## 6. Corrected terminal row set

Let `a=a_(T_L)` be the left endpoint of the predicted terminal central
interval and put `theta=epsilon_L-tau_L=k_even-k_odd`.  Define a base
exponent `s_L` by

```text
s_L=a,       if theta=0 or (-1)^a has the sign of theta,
s_L=a+1,     otherwise.                           (6.1)
```

Starting at `s_L`, take the first `k_even` even exponents and the first
`k_odd` odd exponents.  Call their union the parity-adapted quota comb
`C_L`.  It has exactly `c` rows.  For `L=1,2,3,4`, it gives respectively
the exact pivot intervals

```text
[-4,4], [-12,4], [-25,-3], [-42,-30].            (6.2)
```

For `L=6`, it contains 58 even and 56 odd teeth and is not consecutive.

### TARGET KRAWTCHOUK-COMB-POSITIVITY

Adjoin `C_L` to all lower central-interval rows and scale every order-`q`
row by `q!`.  Prove that the resulting integral `M^2` by `M^2` determinant
is positive.

This target retains the Bessel--Motzkin network mechanism of note 97, but
uses the exact terminal parity quotas and the boundary-compatible base
`s_L`, rather than a consecutive window.  The trace theorem proves the
quotas; proving that (6.1) is the first reachable boundary weight is part of
the positivity target.

The scripts `terminal-parity-formula.py`,
`check-krawtchouk-terminal-involution.py`, and
`check-signed-grid-homogeneous-formula.py` independently check the trace,
the involution identities, and the centered orbit-entry formula.

## 7. Exact transport of the pointed anchor

For a frequency polynomial `P`, evaluation of (1.1) gives

```text
(sigma_N P)(alpha)
 =(1+alpha)^N P(-alpha/(1+alpha)).                (7.1)
```

The centered log-product anchor of note 80 is

```text
(alpha,beta)=(-1/2,-2/3).                         (7.2)
```

Its two Mobius images are

```text
-alpha/(1+alpha)=1,
-beta /(1+beta )=2.                               (7.3)
```

### THEOREM 7.1 -- POSITIVE ANCHOR TRANSPORT

On the lowest Hamiltonian component of the terminal kernel,

```text
A_(-1/2,-2/3)(Sv)=6^(-N) A_(1,2)(v).             (7.4)
```

Consequently the original anchor survives on `K_L(T)` if and only if the
positive centered-frequency evaluation `(1,2)` survives.

### Proof

The involution `S` preserves every additive pair `(i,j)`, so its action on
the `(0,0)` component is exactly `sigma_N tensor sigma_N`.  Apply (7.1) in
the two variables.  The scalar is `(1/2)^N(1/3)^N=6^(-N)`.  Since `S`
bijects the terminal kernel, nonvanishing of one restricted functional is
equivalent to nonvanishing of the other.

Under the centered-to-modular transport of note 79, the positive nodes
`(1,2)` are precisely the centered coordinates of `(J_1,J_2)=(2,3)`.

They should not be confused with one column labelled by the exponential
frequency indices `(k,l)`.  In the binomial spectral basis

```text
P(U,V)=sum_(k,l) d_(k,l)(1+U)^k(1+V)^l,          (7.5)
```

evaluation at `(U,V)=(1,2)` is

```text
P(1,2)=sum_(k,l) 2^k 3^l d_(k,l),                (7.6)
```

a strictly positive weighted functional on all spectral columns.

The positive weights in (7.6) do not by themselves prevent cofactor
cancellation: note 100 gives exact counterexamples to sign-definiteness.
The corrected pointed target is
`TERMINAL-KRAWTCHOUK-KRYLOV-COVARIANCE` there.  It combines this anchor
transport with the cyclic modular Wronskian of note 95 after unpointed
finite-source saturation has been proved.
