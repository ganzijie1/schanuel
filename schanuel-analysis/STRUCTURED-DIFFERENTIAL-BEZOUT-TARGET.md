# Structured differential Bezout target

## 1. An optimized subfamily

Let

```text
A=floor(N^t_0),  B=floor(N^t_1),
K=floor(N^kappa),  M=floor(N^mu),
```

where

```text
t_0 < kappa < min(u,s_0),
t_1 < mu < s_1,
mu+t_1 < kappa.                               (1)
```

For the standard tuple, `kappa=1.225` and `mu=0.6` work.  Define

```text
q_(m,k)(U,V)
 =(D^kP_N)(mU+V,3*2^m),
0<=m<=M, 0<=k<=K.                             (2)
```

At `(U,V)=(x,y)=(log2,log3)`, every element of `(2)` has absolute value at
most `exp(-N^u)`.

## 2. Qualitative unit-ideal theorem

For all sufficiently large `N`, the polynomials `(2)` have no common zero in
`C^2`.  Hence they generate the unit ideal in `C[U,V]`.

### Proof

Suppose `(u,v)` is a common zero.  In `Ga x Gm`, put

```text
gamma=(u,2),
gamma_0=(v,3).
```

Translation by `gamma_0` commutes with the invariant derivation.  Therefore a
translate of `P_N` and all its first `K` invariant derivatives vanish at

```text
0,gamma,2gamma,...,M gamma.
```

Take `Sigma={0,gamma,...,L gamma}` with `2L<=M`, and take `2S<=K`.  The
vanishing holds on `Sigma+Sigma` through derivative order `2S`.  The
bihomogeneous Philippon multiplicity estimate in Ghidelli's Theorem 2.1.5
gives

```text
min(|Sigma|,
    A |pi_2(Sigma)|,
    2B |pi_1(Sigma)|)
 <= 4AB/(S+1).                                (3)
```

The powers `2^j` are distinct, so `|pi_2(Sigma)|=|Sigma|`.  If `u!=0`, also
`|pi_1(Sigma)|=|Sigma|`, and the left side of `(3)` has power at least
`N^mu`.  If `u=0`, it has power `min(mu,t_1)=t_1`.  The right side has power

```text
t_0+t_1-kappa < t_1
```

by `kappa>t_0`.  Both cases contradict `(3)` for large `N`.

Primary source for `(3)`: L. Ghidelli, *On small values of the exponential
function and its derivatives*, thesis (2015), Theorem 2.1.5, which specializes
Philippon's multiplicity estimate to `Ga x Gm` with separate bidegrees.  The
local source is `literature/ghidelli-2015-thesis.txt`.

## 3. Arithmetic consequence

Because the generators have integer coefficients and no common complex zero,
the arithmetic Nullstellensatz supplies a nonzero integer `a_N` and integer
polynomials `b_(m,k)` such that

```text
a_N=sum_(m,k) b_(m,k)(U,V)q_(m,k)(U,V).       (4)
```

Evaluating `(4)` at `(x,y)` gives a contradiction as soon as

```text
log sum_(m,k)|b_(m,k)(x,y)| < N^u.            (5)
```

The size of `a_N` is irrelevant to the lower bound: it is a nonzero integer,
so `|a_N|>=1`.

## 4. Generator height

On the optimized subbox `(1)`, elementary differentiation and substitution
give

```text
log H(q_(m,k))
 =O(N+K log(A+B)+MB)
 =O(N^kappa log N),                           (6)
```

because `mu+t_1<kappa` and `kappa>t_0>1`.  The Roy margin is therefore real
at the generator level: `kappa<u`.

## 5. The relation-free quantitative target is false

Standard arithmetic Nullstellensatz bounds multiply `(6)` by a positive power
of the degree and are supercritical.  It is tempting to ask for an integral
identity `(4)` satisfying

```text
log sum_(m,k)|b_(m,k)(x,y)|
  =O(N^kappa polylog N).                       (7)
```

This tempting statement, formerly called `SDB(kappa,mu)`, is **false**.  The
reason is logical, not merely a failure of the available proof.  Waldschmidt's
auxiliary-function theorem produces nonzero primitive `P_N` whose jets `(2)`
are Roy-small at the actual point `(log 2,log 3)`, without assuming any
algebraic relation between those two numbers.  The qualitative unit-ideal
theorem above is also relation-free.  Therefore `(4)` and `(7)` would give

```text
1 <= |a_N|
   <= exp(O(N^kappa polylog N)-N^u),
```

an unconditional contradiction for `kappa<u`.  Thus orbit structure alone
cannot yield the required maximum-height certificate.  The small finite
certificates in Section 6 do not extrapolate to such a theorem.

## 6. Correct curve-conditioned target

Assume instead that an irreducible primitive polynomial `G` satisfies

```text
G(x,y)=0,  (x,y)=(log 2,log 3).                (8)
```

The only logically admissible Bezout target must use `(8)` in the algebraic
object itself.  A sufficient form is an integral mapping-cone identity

```text
a_N=c_N(U,V)G(U,V)
    +sum_(m,k)b_(m,k)(U,V)q_(m,k)(U,V),        (9)
```

with `a_N` a nonzero integer and

```text
log sum_(m,k)|b_(m,k)(x,y)| < N^u.            (10)
```

Call this target `SDB_G(kappa,mu)`.  Unlike the rejected statement, its
construction and its bound are allowed to depend essentially on the curve
module `Q[U,V]/(G)`.  Merely adding an unused `G` term to a relation-free
certificate is not enough: the proof of `(10)` must exploit quotient torsion,
curve intersection, or a mapping-cone determinant that disappears when `G`
is removed.

The qualitative theorem shows that `(9)` exists even with `c_N=0`; it does
not provide the quantitative bound `(10)`.  The current gate is precisely a
curve-conditioned height improvement unavailable in the ambient plane.

## 7. Finite exact evidence

`computations/structured_curve_bezout_experiment.py` computes bounded-degree
integer certificates in `Z[U,V]/(V^2-U-1)`.  In the base quadratic example,
the shortest unit-certificate max coefficient drops from `156` with two jets
to `2` with three jets and to `1` with the full short orbit.  Models with
`B=2`, `m=0,1,2`, and about `A` jets produce small integer constants
`2,2,6,6` for `A=2,3,4,5`.

These computations show that short orbit certificates can be arithmetically
small in low degree, but unit-certificate coefficient size is not the correct
asymptotic invariant because `(9)` permits any nonzero integer `a_N`.
`computations/curve_certificate_comparison.py` now compares the exact
rank-one certificate quotient for the same multiplier space `span_Z{1,V}` in
the plane and modulo `G`.  The ambient/curve covolumes are approximately
`209.423/0.0729`, `0.0785/0.0518`, and `0.01635/0.01542` as the jet set grows.
The curve advantage is large only in the smallest sample and nearly disappears
thereafter.  The Smith--Cauchy--Binet formula and the correct primitive
Plucker-ratio invariant are in `CURVE-CERTIFICATE-QUOTIENT-LATTICE.md`.

## 8. Scope

The qualitative unit-ideal statement is proved.  Relation-free `SDB` is
disproved.  The corrected two-logarithm gate is `SDB_G`, where `G` must enter
the certificate and the height proof essentially.  Even after such a theorem
is proved, extending the method from this pressure test to arbitrary
Khovanskii certificates remains necessary for full Schanuel.
