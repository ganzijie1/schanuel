# A nonalternating local norm ideal for the Fermat jets

## 1. Truncated horizontal jets

Let `xi` be a smooth `F_q`-point of the good special fiber of `W^circ`.
After a finite unramified extension, choose a characteristic-zero lift of
`xi` and formal parameters `t_1,...,t_r`. For `T=p^s`, put

```text
A_T=O[[t_1,...,t_r]]/(t_1,...,t_r)^T.
```

This is finite free over the local coefficient DVR `O`, of rank

```text
L(T,r)=binom(T+r-1,r).
```

## 2. Multiplication norms

Let `f_(i,N)=y_i^N(y_i^N-1)` with `N=T(q-1)`. The closed-point jet theorem
implies that every coefficient of total parameter degree below `T` is
divisible by `p`. Hence

```text
f_(i,N) belongs to p A_T.
```

For each `i`, let

```text
Norm_T(f_i)=det(multiplication by f_i on A_T).
```

### THEOREM 2.1 (local norm-ideal valuation)

Define

```text
J_(xi,T)=(Norm_T(f_1),...,Norm_T(f_m)) subset O.
```

Then `J_(xi,T)` is nonzero and

```text
v_p(J_(xi,T))>=L(T,r).
```

### Proof

Since `f_i` belongs to `pA_T`, every column of its multiplication matrix is
divisible by `p`. Therefore every nonzero norm has valuation at least the
rank `L(T,r)`.

The chosen lift remains in `W^circ`. By Theorem 3.1 of `33`, the functions
`f_1,...,f_m` have no common characteristic-zero zero there. Thus at least
one `f_i` has nonzero value at the lifted center. In the Artin algebra over
the fraction field, that element is a unit, so its multiplication determinant
is nonzero. Hence the generated ideal is nonzero. QED.

The ideal formulation is essential: the index `i` of a nonzero norm may vary
with `xi` and with the prime, but the ideal and its valuation are canonical.

## 3. No Koszul cancellation

`J_(xi,T)` uses ordinary determinants of multiplication on one finite free
jet algebra and then takes their content ideal. It does not alternate
homology groups. Therefore the cancellation in
`34-koszul-cancellation-and-resultant.md` does not occur.

This is a local resultant norm: it detects that all functions are p-adically
small on the jet while at least one is generically invertible.

## 4. Aggregate finite scale

For a geometrically irreducible good fiber, the number of retained points is

```text
q^r+O(q^(r-1/2)).
```

Taking the product of the local norm ideals gives total normalized valuation
at least

```text
(q^r+O(q^(r-1/2))) binom(T+r-1,r).
```

For large `T`, this is

```text
q^r T^r/r! + O(q^r T^(r-1)+q^(r-1/2)T^r).
```

With `N=T(q-1)`, the main scale is `N^r/r!`. This is the exact finite-place
normalization that the global resultant/capacity calculation must beat.

## 5. Exact model check

The checker

```text
python ax-schanuel-route/tools/check-local-jet-norm.py
```

enumerates the truncated monomial basis, verifies its binomial rank, and
checks that multiplication by `p` times a unitriangular local function has
determinant valuation exactly `L(T,r)`.

## 6. Remaining globalization

The horizontal lifts and the locally nonzero indices are not canonical.
Their product ideals must be realized as a Fitting/norm ideal of one global
finite jet algebra over the closed-point scheme. Its archimedean counterpart
must then be related to the simultaneous radial norm on `U`.

### TARGET GLOBAL-JET-NORM

Construct a global norm/Fitting ideal `J_(p,f,s)` satisfying:

1. localization at each retained closed point recovers `J_(xi,T)`;
2. its finite valuation is the sum in Section 4, including residue degrees;
3. its generic nonzero trivialization follows from Laurent saturation;
4. its degree, discriminant, lift, and boundary costs are explicit;
5. its complex norm is bounded by a resultant or capacity functional of the
   Fermat--radial sections on the fixed neighborhood `U`.

Theorem 2.1 proves the nonalternating local finite lower bound. Clause 5 is
the remaining bridge to the complex exponential point.
