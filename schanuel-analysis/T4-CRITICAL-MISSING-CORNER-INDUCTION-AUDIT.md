# T4 critical missing corner: exact difference induction

Date: 2026-11-27

## 0. Verdict

Let `B,q>=2`, put `T=B+q-1`, and let `f in Q_p[X]` have degree at
most `T`.  Then

```text
f^[i](a) in Z_p  (0<=a<B, 0<=i<q)
 => Delta^(B-1) f^[q](0) in Z_p.                  (0.1)
```

The proof is an exact induction on `B`.  It also supplies an explicit
integer Bezout certificate in the original Hasse columns.  Consequently,
for every prime `p`,

```text
alpha_B(B+q-1) <= v_p((B+q-1)!/q!),               (0.2)
z^(B+q-1)/q! belongs to M_B(B+q),                  (0.3)
```

and the critical first-tail endpoint gain is zero.

```text
GENERAL_CRITICAL_MIXED_DIFFERENCE_INTEGRALITY:      PROVED
CRITICAL_MISSING_CORNER_INTEGER_BEZOUT:             PROVED
CRITICAL_LOG_TOEPLITZ_LATTICE_MEMBERSHIP:           PROVED
GENERAL_CRITICAL_ENDPOINT_GAIN_ZERO:                PROVED
GENERAL_DIFFERENCE_ALPHA_RECURRENCE:                 PROVED
SATURATED_LAYER_EXCHANGE_LOG_BOUND:                 OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. The two-node Bezout identity

First take `B=2`, so `T=q+1`.  Write

```text
f(X)=sum_(n=0)^(q+1) c_n X^n.                      (1.1)
```

The jets at zero identify `c_i=f^[i](0)` for `i<q`.  Subtracting their
contributions from the order-zero and order-one jets at one gives

```text
u_0=f(1)-sum_(i<q) f^[i](0)=c_q+c_(q+1),
u_1=f^[1](1)-sum_(1<=i<q) i f^[i](0)
    =q c_q+(q+1)c_(q+1).                           (1.2)
```

Thus `c_(q+1)=u_1-q u_0`.  Since

```text
Delta f^[q](0)=(q+1)c_(q+1),                       (1.3)
```

we obtain the explicit integer identity

```text
Delta f^[q](0)
 =(q+1)( f^[1](1)-q f(1)+q f(0)
          +sum_(i=1)^(q-1)(q-i)f^[i](0) ).         (1.4)
```

Every jet on the right has order below `q`.  This proves the base case over
`Z_p` without division, including primes dividing `q` or `q+1`.

## 2. Difference induction

Assume (0.1) for `B-1>=2` and set

```text
g=Delta f=f(X+1)-f(X).                              (2.1)
```

Translation commutes with Hasse differentiation, so

```text
g^[i](a)=f^[i](a+1)-f^[i](a) in Z_p
          (0<=a<B-1, 0<=i<q).                      (2.2)
```

Moreover,

```text
deg(g)<=T-1=(B-1)+q-1.                             (2.3)
```

The induction hypothesis applied to `g` therefore gives

```text
Delta^(B-2)g^[q](0)
 =Delta^(B-1)f^[q](0) in Z_p.                      (2.4)
```

This closes the induction at `B=2`.  There is no need to descend to `B=1`;
indeed the one-node statement is false, but it is not a base case of this
induction.

Equivalently, apply (1.4) to

```text
h=Delta^(B-2)f,                                    (2.5)
```

whose degree is at most `q+1`.  Expanding

```text
Delta^r f^[i](a)
 =sum_(j=0)^r (-1)^(r-j) binom(r,j) f^[i](a+j)     (2.6)
```

turns (1.4) into a completely explicit integral combination of the original
jets at `0,...,B-1`.  Formula (2.6) is the promised integer Bezout
certificate; it uses only nodes in range and only orders below `q`.

## 3. Original Hasse matrix certificate

Let

```text
H_B(T+1)[n;(a,i)]=binom(n,i)a^(n-i),                (3.1)
```

with `0<=n<=T`, `0<=a<B`, and `0<=i<q`.  Evaluating the explicit
combination (1.4), (2.5), (2.6) on `X^n` gives

```text
sum_(a,i) lambda_(a,i) H_B(T+1)[n;(a,i)]
 =0                         if n<T,
 =T!/q!                     if n=T,                (3.2)
```

where every `lambda_(a,i)` is an integer.  The last value also follows
directly from

```text
Delta^(B-1)(X^T)^[q](0)
 =binom(T,q)(B-1)!=T!/q!.                           (3.3)
```

Hence `(T!/q!)e_T` belongs to the actual integral Hasse column lattice over
`Z`, not merely to its saturation or to an ambient derivative lattice.

Under the already proved integral node-to-difference column change and
falling-factorial row change, the Hasse matrix is

```text
diag(0!,1!,...,T!) C_B(T+1).                        (3.4)
```

Dividing the last coordinate of (3.2) by its genuine common row factor
`T!` gives exactly

```text
z^T/q! in M_B(T+1).                                (3.5)
```

Thus (3.5) is a same-owner consequence of an integer certificate in the
original Hasse lattice.

## 4. General difference recurrence

The same map gives a useful statement away from the critical corner.  Put

```text
P_B(T)={f in Q_p[X]: deg(f)<=T and
         f^[i](a) in Z_p for 0<=a<B, 0<=i<q}.
```

For every `T>=1`,

```text
Delta:P_B(T) -> P_(B-1)(T-1),
[X^(T-1)]Delta f=T[X^T]f.                           (4.1)
```

When both interpolation systems have full rational row rank, the definition
of the leading-coefficient denominator depth therefore yields

```text
alpha_B(T)<=alpha_(B-1)(T-1)+v_p(T).                (4.2)
```

Indeed the right side clears the leading coefficient of `Delta f`, and
(4.1) then clears the leading coefficient of `f`.  Under this simultaneous
shift the tail offset is invariant:

```text
T-(B+q-1)=(T-1)-((B-1)+q-1).                       (4.3)
```

Thus (4.2) can propagate estimates along a fixed log-Toeplitz tail.  It does
not by itself close the general exchange problem: iterating it incurs the
sum of the valuations of all crossed degrees, while the required endpoint
comparison needs cancellation between adjacent node systems.

## 5. Consequences and boundary

The last-coordinate duality gives (0.2).  The critical first-tail formula

```text
alpha_(B+1)(T)
 =min(alpha_B(T),v_p(T!/q!))                        (5.1)
```

therefore reduces to `alpha_(B+1)(T)=alpha_B(T)`: the critical endpoint
gain vanishes at every prime.

This settles only the first omitted log-Toeplitz corner `T=B+q-1`.  It does
not prove the general noncritical saturated-layer exchange bound, where
several tail rows survive simultaneously.  Accordingly the Schanuel proof
gate remains open.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_critical_missing_corner_induction.py
```

The checker constructs the integer coefficients in (2.6), verifies (3.2)
coefficient by coefficient for a broad exact range, checks the operator
induction on exact rational polynomials, and cross-checks (0.2) and zero
critical gain against independent DVR saturation data.
