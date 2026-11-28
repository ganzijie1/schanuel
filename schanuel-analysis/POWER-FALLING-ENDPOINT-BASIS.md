# Power--falling-factorial endpoint basis

Date: 2026-11-25

## 1. Integral triangular change of basis

For `k>=0`, write `(x)_s=x(x-1)...(x-s+1)`.  The two standard expansions are

```text
x^k=sum_(s=0)^k S(k,s)(x)_s,
(x)_k=sum_(s=0)^k s(k,s)x^s,                         (1)
```

where `S(k,s)` and `s(k,s)` are Stirling numbers of the second and signed
first kind.  Both coefficient matrices are integral upper triangular with
diagonal one.  Hence the change between power bands and falling-factorial
bands is unimodular over `Z`, simultaneously at every prime.

For `0<=k,s<=A+1`, crude combinatorial bounds give

```text
|S(k,s)|<=s^k/s!<= (A+1)^(A+1),
|s(k,s)|<=k!<=(A+1)!.                                (2)
```

Thus either change of basis has logarithmic coefficient height
`O(A log(A+2))` and does not spend a factor proportional to the number of
colors.

## 2. Endpoint vectors

The finite-translation anomaly from
`FINITE-JET-TRANSLATION-BOUNDARY-LEMMA.md` is

```text
(u_j)_r=(-1)^(A-r)binom(A+1,r)j^(A+1-r).             (3)
```

If `k=A+1-r`, then (1) rewrites its color dependence as

```text
(u_j)_(A+1-k)
 =(-1)^(k-1)binom(A+1,k)
   sum_(s=0)^k S(k,s)(j)_s.                          (4)
```

Therefore ordering the endpoint bands by distance `k` from the top jet and
then applying the Stirling basis makes every finite-translation write map
triangular in the falling-color order.  Formula (4) is uniform; whether the
other factors in a selector/Feshbach complex preserve this triangular order
is the remaining identification problem.

## 3. Evaluation and Smith form

At consecutive colors `j=0,...,B`, the square falling-evaluation matrix is

```text
E_B=((j)_s)_(0<=j,s<=B).
```

Since `(j)_s=s! binom(j,s)` and the Pascal matrix
`(binom(j,s))` is unit lower triangular,

```text
E_B=Pascal_B diag(0!,1!,...,B!),
SNF(E_B)=diag(0!,1!,...,B!).                         (5)
```

In particular, its cokernel exponent divides `B!`.  Direct sums over endpoint
bands do not repeat this exponent.  A two-step filtered extension with two
such diagonal subquotients is killed by `(B!)^2`, regardless of its integral
off-diagonal block.

## 4. Joint T1--T3 role

This basis provides one common candidate for the unresolved endpoint complex:

1. **T1:** prove the cokernel-relative compatibility map is block triangular
   in `(k,s)` and has the required nonzero diagonal blocks;
2. **T2:** use (2), barycentric balancing, and the diagonal inverse to obtain
   logarithmic norm `O(A log A+A log(B+1))`;
3. **T3:** use (5) on the same diagonal subquotients to obtain the two `B!`
   endpoint factors without a rank multiplier.

The integral basis change, its height bound, and (5) are proved.  The claim
that the full moving-mode/Duhamel Feshbach operator respects this order is not
yet proved and must not be inferred from (4) alone.

`computations/power_falling_endpoint_basis.py` checks (1), (4), and (5) on a
bounded exact grid.  The proofs above are uniform.
