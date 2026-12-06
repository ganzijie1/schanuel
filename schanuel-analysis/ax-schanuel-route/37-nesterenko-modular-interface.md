# Nesterenko's modular method and the present target

## 1. What modular forms already prove

Nesterenko's 1996 theorem implies, among stronger statements, that

```
pi, exp(pi), Gamma(1/4)
```

are algebraically independent over `Q`. Its engine is not a bare modular
identity. It combines integral auxiliary polynomials in Ramanujan's
quasimodular forms, the Ramanujan differential system, a multiplicity
estimate, and very small values at a selected modular parameter.

This is direct evidence that modular forms can turn analytic smallness and
integrality into numerical algebraic independence. It is stronger than an
irrationality result, but only for constants lying on a suitable modular or
elliptic period locus.

## 2. Why it does not presently reach `pi+e`

With `q=exp(2 pi i tau)`, obtaining `q=1/e` forces

```
tau=i/(2 pi).
```

This is not a known CM point, and its modular values `E_2(tau), E_4(tau),
E_6(tau)` have no known algebraicity pattern allowing their elimination.
Nesterenko's general theorem gives large transcendence degree among the
whole modular-value packet; it does not isolate the two numbers `pi` and
`e`. At `tau=i`, by contrast, CM transformation formulae make the packet
rigid and lead to `exp(pi)` rather than `e`.

Therefore

```
Nesterenko method => algebraic independence of pi and exp(pi),
Nesterenko method -/-> irrationality of pi+e.
```

The missing arrow is an elimination theorem at the non-CM point
`i/(2 pi)`, not a stronger zero estimate of the same formal type.

## 3. Why it does not presently reach `log(2)log(3)`

Encoding `1/2` and `1/3` as modular parameters gives

```
tau_2=i log(2)/(2 pi),
tau_3=i log(3)/(2 pi).
```

Neither is known to be CM or algebraic, and the two points have no known
Hecke relation. Modular Ax--Schanuel controls functional atypical
intersections, but it does not specialize these two numerical points into
an algebraic-independence statement. Thus the product remains a valid hard
test, not a corollary of existing modular transcendence.

## 4. Exact interface with the norm-resultant route

The universal Fermat norm `R_N` from note 36 has finite content of order
`N^r`, while a naive global complex estimate may be `N^(r+1)`. A modular
input is useful only if it proves at least one of the following:

### MOD-CAP

On a modular quotient of `W`, construct modular units or cusp metrics for
which

```
log ||R_N||_infinity = O(N^r log N)
```

with an explicit leading constant strictly below the finite-place leading
constant.

### MOD-CONTENT

Use a Hasse, Hecke, or higher-congruence operator to increase
`v_p(content(R_N))` beyond the already counted local length, without paying
the same amount in trace normalization or denominators.

### MOD-ELIM

For a non-CM parameter such as `i/(2 pi)` or `i log(2)/(2 pi)`, eliminate
the auxiliary Eisenstein values while retaining a nonzero integer
auxiliary form involving only the target constants.

`MOD-ELIM` would attack `pi+e` or `log(2)log(3)` directly. `MOD-CAP` and
`MOD-CONTENT` are more plausible for the general Schanuel route because
they use modular geometry only as an arithmetic-height device.

## 5. Verdict

Modular forms are genuinely usable and should remain in the program, but
not as a direct proof of Schanuel. The most credible role is to supply a
strict archimedean/cusp norm improvement for a modular quotient of the
norm resultant. Until such a quotient and strict inequality are exhibited,
the method is a conditional module rather than the missing theorem.
