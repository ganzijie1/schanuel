# Split Frobenius jet divisibility is exactly factorial content

## Status

- `THEOREM`: vanishing of the first `S` moments forces `S!`-divisibility
  of the first surviving ordinary derivative at every degree-one prime.
- `IDENTIFICATION`: the congruence `D_a^p=D_a` is the first residue layer
  of the scalar Bhargava factorial already measured in Note 242.
- `BARRIER`: after passage to divided derivatives, this finite gain merely
  cancels the existing factorial denominator and supplies no strict surplus.

## 1. The split-prime operator identity

After clearing a fixed denominator, put the algebraic frequencies in the
ring of integers `O_K`:

```text
lambda_nu=sum_i a_i nu_i in O_K,
D_a(y^nu)=lambda_nu y^nu.
```

Let `pfrak` be an unramified degree-one prime above `p`.  Reduction gives

```text
lambda^p=lambda mod pfrak
```

for every `lambda in O_K`, and therefore on the Laurent polynomial ring

```text
D_a^p=D_a mod pfrak.                                    (1.1)
```

This is stronger-looking than the general projected p-curvature of Notes
39--41 because it is an identity on the toric frequency operator itself.

## 2. Exact first-survival divisibility

Let

```text
f(z)=sum_nu c_nu exp(lambda_nu z),       c_nu in O_K,
B_q=f^(q)(0)=sum_nu c_nu lambda_nu^q.
```

Assume

```text
B_0=...=B_(S-1)=0.                                      (2.1)
```

Write the falling factorial

```text
(X)_S=X(X-1)...(X-S+1).
```

It is monic of degree `S`, while all other terms have degree `<S`.  Hence
(2.1) gives the exact identity

```text
B_S=sum_nu c_nu (lambda_nu)_S.                           (2.2)
```

At a degree-one prime, `O_(K,pfrak)` has residue field `F_p`.  Among every
`p^r` consecutive rational integers, one is congruent to a given
`p`-adic integer modulo `p^r`.  Consequently

```text
v_pfrak((lambda)_S)>=v_p(S!)
```

and (2.2) proves

```text
v_pfrak(B_S)>=v_p(S!).                                   (2.3)
```

Thus the divided derivative

```text
A_S=B_S/S!
```

is integral at every good degree-one prime.

Identity (1.1) is the first `p`-level shadow of this theorem.  Iterating
the residue classes through `p^r` recovers the full Legendre valuation in
(2.3); it does not produce a second independent divisor.

## 3. Global size of the cancellation

Let `g_1(p)` be the number of degree-one primes of `K` above `p`.  By the
Chebotarev--Burnside calculation of Note 242,

```text
sum_(p<=S) g_1(p) v_p(S!) log p
    =(1+o_K(1)) S log S.                                 (3.1)
```

On the other hand,

```text
log Norm_K/Q(S!)=[K:Q] log(S!)
                 =([K:Q]+o(1))S log S.                   (3.2)
```

Therefore split Frobenius cancels one asymptotic copy of the factorial.
If `[K:Q]>1`, the higher-residue-degree primes leave the remaining copies;
their relation is `lambda^(p^f)=lambda`, whose step `p^f-1` is too long to
recover the missing leading terms.  If `K=Q`, the unique factorial copy is
cancelled, but there is still no positive surplus beyond integrality.

## 4. Galois symmetrization does not improve the factorial

One may multiply conjugate exponential polynomials to make every Taylor
coefficient rational.  Rationality alone does not imply `S!`-integrality of
the divided coefficient.

For example, take

```text
f(z)=2 cosh(z)-4 cosh(sqrt(2)z)+2 cosh(sqrt(3)z).
```

Its exponent/coefficient multiset is Galois invariant and

```text
B_0=B_1=B_2=B_3=0,       B_4=4,
A_4=B_4/4!=1/6.                                           (4.1)
```

Thus even a rational first-survival coefficient can retain a factorial
denominator.  Conjugate packets permute the non-split residue classes but
do not turn them into independent zeros at the selected complex embedding.

## 5. Relation to the cylinder jet kernel

Modulo a split prime, the rows

```text
D_a^q P|_Y
```

repeat with period `p-1` for positive `q`.  This creates a large rank drop
in the raw jet matrix.  Lifting that drop to characteristic zero uses the
polynomials `(lambda)_S` or equivalently a Newton/Vandermonde comparison.
Its determinant is precisely the factorial ideal in Sections 2--3.

Hence crediting both

```text
split-Frobenius rank drop
and
factorial cancellation in the Hasse rows
```

would double-count the same finite-place content.  The phenomenon cannot
repair the missing weighted complementary Plucker estimate of Note 271.

## 6. Consequence

The congruence `D_a^p=D_a` is useful for identifying the correct integral
Newton lattice, but it does not supply the required second smallness source.
Any strict improvement must use arithmetic restrictions of the global
`Y`-jet kernel beyond the universal moment conditions (2.1), for example a
genuine bound on its complementary Plucker slope.  Split p-curvature by
itself is exhausted by the scalar factorial ledger.

## References

- M. Bhargava, *P-orderings and polynomial functions on arbitrary subsets
  of Dedekind rings*, J. Reine Angew. Math. 490 (1997), 101--127.
- `242-invariant-slicing-and-bhargava-factorial-barrier.md`.
- `271-terminal-hasse-saturation-counteraudit.md`.
- `285-radial-degree-conservation-for-all-confluent-minors.md`.
