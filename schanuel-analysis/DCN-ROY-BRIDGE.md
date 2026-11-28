# From a projective certificate ratio to the Roy contradiction

## 1. Two-logarithm pressure test

Assume an irreducible primitive relation

```text
G(log 2,log 3)=0.
```

Waldschmidt--Roy supplies primitive auxiliary polynomials `P_N` whose growing
orbit jets have size `exp(-N^(u+o(1)))`. With the optimized parameters

```text
(t0,t1,kappa,u)=(1.2,0.5,1.225,1.3),
```

the exact certificate quotient has the lower bound

```text
log covol(Q_N) >= N^(u+o(1)).                              (1)
```

Column monotonicity permits retaining only `L=N^(0.475+o(1))` early nodes.
The sufficient but over-strong `(DCN)` would give

```text
log covol(Q_N)
 <= log ||x_N||
 <= N^(1.225+o(1)).                                       (2)
```

The sharper target uses a homogeneous certificate family. If `(F)` and `(A)`
of `PROJECTIVE-SYZYGY-RATIO-LEMMA.md` hold, then

```text
log covol(Q_N)
 <= log a(P_N)-h(P_N)+log(C_x/delta_E)+O(log R)
 <= N^(1.225+o(1)),                                      (3)
```

and (1) contradicts (3). Thus the projective syzygy-ratio theorem, without
the stronger small-vector assertion, would prove that `log 2` and `log 3`
are algebraically independent.

## 2. Exact missing theorem

The unproved assertion is the arithmetic syzygy-resultant bound `(ASR)`: it
must simultaneously bound the adjacent Smith index and the projective
condition number. The earlier PD-saturation proposal does not prove its
finite part, because the mixed direction has no integral divided-power flag.
Low-degree computations support `(ASR)`, but they are not an asymptotic
proof.

## 3. Extension required for full Schanuel

The two-logarithm curve case is only the first pressure test. For Roy's
criterion with `ell` logarithms, a hypothetical counterexample has a prime
relation ideal whose generic dimension may be any `d<ell`, not just one.
Full Schanuel requires a higher-dimensional version:

```text
(PSR_ell)
in the coordinate ring of every such relation variety, the orbit-jet
Macaulay map has a projectively basepoint-free certificate family whose
finite index and structural condition number are exp(o(N^u)).
```

The bound must remain independent of the bulk Hilbert rank after adjacent
determinant-line cancellation. A curve theorem cannot simply be iterated:
cutting a higher-dimensional generic point down to a curve introduces
coefficient fields and heights not controlled over `Q`.

Therefore proving `(ASR)` on curves would establish a major new
two-logarithm case and validate the mechanism, but it would not alone prove
the full Schanuel conjecture. The subsequent task is an arithmetic
minimal-basis theorem for relation varieties of arbitrary dimension, with
the same rank-one boundary cost.
