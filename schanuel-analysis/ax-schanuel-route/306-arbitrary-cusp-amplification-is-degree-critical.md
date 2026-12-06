# Arbitrary cusp amplification is degree-critical

## Status

- `THEOREM` strengthens Note 294: one coprime common-zero pair produces
  irreducible algebraic exponential polynomials with arbitrarily large
  multiplicity at that same nonzero point.
- `GEOMETRIC TRANSLATION` turns this into arbitrary finite logarithmic
  osculation of algebraic hypersurfaces by one exponential trajectory.
- `BARRIER` shows that the hypersurface degree and Newton support grow at
  exactly the same scale as the contact order, so ordinary multiplicity,
  Gauss-map, and degree-based atypical-intersection bounds gain no surplus.

## 1. Input from the final cylinder

Let `f,g` be coprime constant-coefficient exponential polynomials over
`Qbar` and suppose

```text
f(alpha)=g(alpha)=0,             alpha!=0.                (1.1)
```

This is exactly the output of a rank-three counterexample curve in Notes
293--296.  After removing repeated Ritt factors, choose divisorial
valuations on the union of the finite frequency covers with

```text
v_f(f)=1,  v_f(g)=0,
v_g(f)=0,  v_g(g)=1.                                  (1.2)
```

Let `W` be the rational span of the frequencies of `f` and `g`, and choose

```text
gamma in Qbar \ W.                                      (1.3)
```

## 2. Arbitrary-order cusp encoding

For every integer `k>=2`, put

```text
H_k(z)=f(z)^k+exp(gamma z) g(z)^(k+1).                  (2.1)
```

### THEOREM 2.1 -- IRREDUCIBLE ARBITRARY MULTIPLICITY

For every `k>=2`, `H_k` is irreducible in the full Ritt ring of algebraic
exponential polynomials, including all finite rational subdivisions of its
frequency lattice.  Moreover

```text
ord_alpha(H_k)>=k.                                      (2.2)
```

### Proof

If `r=ord_alpha(f)>=1` and `s=ord_alpha(g)>=1`, the two summands in (2.1)
have orders `kr` and `(k+1)s`.  Their sum therefore has order at least
`min(kr,(k+1)s)>=k`, proving (2.2).  If these two integers are unequal,
the order is exactly their minimum.  The equality

```text
kr=(k+1)s
```

can hold for at most one integer `k`; at that exceptional fixed value
`H_k` is nonzero and has finite order.  Consequently there is also a
constant depending only on `f,g` with

```text
ord_alpha(H_k)<=C_(f,g) k                              (2.5)
```

for every `k>=2`.

For irreducibility, let `B` be the fraction field of the group algebra of
all rational frequencies in `W`.  The new variable

```text
T=exp(gamma z)
```

is transcendental over `B`.  Any proposed factorization occurs after one
finite subdivision `T=U^N`, so it would factor

```text
g^(k+1) U^N+f^k.
```

After division by `g^(k+1)`, this is

```text
U^N-a_k,       a_k=-f^k/g^(k+1).                        (2.3)
```

The two valuations give

```text
v_f(a_k)=k,             v_g(a_k)=-(k+1).                (2.4)
```

For every prime `ell`, the consecutive integers `k,k+1` cannot both be
divisible by `ell`; hence `a_k` is not an `ell`-th power in `B`.  If
`4|N`, Capelli's exceptional alternative `a_k in -4 B^4` is also excluded,
because `k` and `k+1` cannot both be divisible by four.  Capelli's binomial
criterion makes (2.3) irreducible for every `N`.  Ritt's support lemma
prevents a factor from introducing a frequency outside `W+Q gamma`, and
additivity of polynomial degree in `z` prevents polynomial-coefficient
factors of a constant-coefficient function.  Thus `H_k` is irreducible.
`square`

Note 294 is the special case `k=2`.

## 3. Logarithmic Gauss interpretation

Choose a basis `b_1,...,b_r` of `W+Q gamma`, write

```text
H_k(z)=P_k(exp(b_1z),...,exp(b_rz)),
b=(b_1,...,b_r),
y=(exp(b_1alpha),...,exp(b_ralpha)).                    (3.1)
```

Let

```text
D_b=sum_i b_i X_i partial_(X_i).
```

Equation (2.2) is equivalent to

```text
P_k(y)=D_b P_k(y)=...=D_b^(k-1)P_k(y)=0.                (3.2)
```

Thus the exponential curve `z |-> exp(bz)` has contact of order at least
`k` with the irreducible algebraic hypersurface `P_k=0` at `y`.  The first
polar equation says that its tangent direction lies in the logarithmic
tangent hyperplane; the later equations are the higher logarithmic Gauss
polars.

This gives arbitrary finite-order exceptional contact from a single
putative Schanuel counterexample.  It does not give one fixed hypersurface
with infinite contact: `P_k` changes with `k`.

## 4. Exact degree ledger

Let `Delta_f,Delta_g` be fixed Newton polytopes for `f,g`, and include the
new `gamma` coordinate.  Then

```text
Newt(H_k)
 subset conv(k Delta_f, e_gamma+(k+1)Delta_g).           (4.1)
```

Consequently every standard complexity measure satisfies

```text
degree(P_k)=O(k),
diameter(Newt(P_k))=O(k),
k<=ord_alpha(H_k)<=C_(f,g) k.                           (4.2)
```

The contact-to-degree ratio is bounded away from zero but does not tend to
infinity.  General zero estimates for a rank-`r` frequency packet allow
multiplicity on the scale of the number of lattice frequencies in
`k Delta`, namely `O(k^r)` in the full-dimensional case.  Even a sharp
linear degree-contact estimate is merely met at equality by (4.2).

The same criticality appears intersection-theoretically: the `k-1`
polar conditions in (3.2) are imposed on a hypersurface whose defining
section has degree `O(k)`.  Bezout or jet-bundle Chern-class bounds charge
the same linear amount that the cusp construction gains.

## 5. Why Ax--Schanuel does not fire

Ax--Schanuel controls a positive-dimensional analytic component inside a
fixed algebraic incidence variety.  For each `k`, (3.2) describes one
zero-dimensional contact jet at one numerical point.  Letting `k` vary
does not make it a positive-dimensional component, because the algebraic
hypersurface also varies and its degree tends to infinity.

If a fixed `P` satisfied `D_b^jP(y)=0` for every `j`, then
`P(exp(bz))` would vanish identically.  The `Q`-linear independence of the
frequencies would force `P=0`; equivalently functional Ax--Schanuel would
exclude the situation.  The counterexample evades this only through the
moving sequence `P_k`.

Therefore neither ordinary logarithmic Gauss variation nor arbitrary
finite osculation turns the isolated numerical relation into the
functional relation required by Ax--Schanuel.

## 6. Sharpened geometric target

Any successful osculation route must prove a **subcritical moving-target
theorem**, for example one of the following genuinely stronger statements:

```text
(A) contact(P,exp_b at alpha) <= (1-epsilon) degree(P)+O(1)
    for irreducible algebraic-frequency P;

(B) a sequence with contact comparable to degree has a fixed algebraic
    factor or a bounded-degree exceptional envelope;

(C) the normalized polar cycles of P_k have an arithmetic height surplus,
    not just a geometric degree bound.
```

Statement (A) in this unrestricted form is false because the construction
above has asymptotic ratio one.  Hence a viable theorem must use the special
two-block form in a way that forces factorization, or add arithmetic height
information.  Pure higher-Gauss/Bezout geometry is insufficient.

## Sources

- Capelli's irreducibility criterion for `X^N-a`.
- Ritt--MacColl factorization of algebraic exponential polynomials.
- Notes 293--294 for the common-zero and double-cusp constructions.
