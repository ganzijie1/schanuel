# T4 finite Hasse endpoint: literature boundary audit

Date: 2026-11-27

## 0. Verdict

None of the checked sources proves, or directly controls the cyclic truncation
kernel needed for, the finite-window saturated endpoint estimate

```text
alpha_{E_-}(T)-alpha_{E_+}(T)
 <= v_p(floor(T/B)!/floor(T/(B+1))!)+ceil(log_p(max(2,T))).
```

Nor does any checked theorem act directly on the quotient obtained after
removing the factorial baseline.  The nearby results have different owners:

1. Farhi gives the optimal `lcm(1,...,T)` clearing for one derivative on the
   global module of polynomials integer-valued on every integer.
2. Bhargava and Johnson compute characteristic sequences for polynomials whose
   mixed divided differences through a prescribed order are integral.
3. Klingler--Villanueva treat nodewise ordinary derivatives on a finite set,
   but prove Hermite interpolation and ideal-generator bounds, not
   bounded-degree characteristic or endpoint Smith bounds.

The T4 owner is a bounded-degree saturated row lattice of nodewise Hasse
derivatives.  No audited source identifies its cyclic truncation kernel or its
factorial-baseline endpoint quotient with any of the first three objects.

```text
FARHI_GLOBAL_ONE_DERIVATIVE_LCM:                    PROVED
BHARGAVA_MIXED_DIVIDED_DIFFERENCE_BASIS:            PROVED
JOHNSON_ARBITRARY_SUBSET_RESIDUE_SHUFFLE:           PROVED
FINITE_SET_ORDINARY_DERIVATIVE_HERMITE_GLUE:        PROVED
NODEWISE_HASSE_EQUALS_MIXED_DIVIDED_DIFFERENCE:     FALSE
ORDINARY_JETS_EQUALS_HASSE_JETS_AT_SMALL_P:         FALSE
CYCLIC_TRUNCATION_KERNEL_BOUND_IN_LITERATURE:        NOT_FOUND
FACTORIAL_BASELINE_QUOTIENT_BOUND_IN_LITERATURE:    NOT_FOUND
FINITE_WINDOW_SATURATED_LOG_BRIDGE:                 OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. The four owners

### 1.1 Mixed divided differences: Bhargava--Johnson

Bhargava's Definition 5 uses

```text
Int^{\{r\}}(E,D)
 ={f : Phi_k(f)(x_0,...,x_k) in D
       for every x_0,...,x_k in E and 0<=k<=r}.
```

Bhargava's Theorem 7 constructs a basis from an `r`-removed ordering.  Chabert,
Evrard and Fares restate these facts on local-PDF pp. 22 and 25 as (7.1),
Proposition 7.2 and Proposition 7.9.  Repeated arguments recover Hasse jets,

```text
Phi_k(f)(a,...,a)=f^{[k]}(a),
```

but the definition also imposes every cross-node mixture.  It is strictly
stronger than nodewise Hasse integrality.  For `E={0,2}` over `Z_2`, put

```text
f(X)=(-X^3+3X^2)/4.
```

Then the values and first Hasse derivatives at both nodes are integral, while
`Phi_1(f)(0,2)=1/2`.  Thus the mixed-difference characteristic sequence cannot
be transferred to the T4 owner without a new comparison theorem.

Johnson Proposition 2.2 (printed p. 35) proves the residue-class shuffle for an
arbitrary subset.  For `S=Z`, Propositions 3.1--3.2 (printed pp. 35--36) give

```text
alpha_r(n)=alpha_r(floor(n/p))+floor(n/p)-r
```

and its iteration.  Corollary 3.16 (printed p. 38) compares this owner with the
finite-difference algebra.  None of these statements mentions a bounded-degree
cyclic truncation kernel, an endpoint saturation, or a quotient after a separate
factorial baseline has been removed.

An `r`-removed ordering is not simply an ordinary ordering that uses each node
once.  Removing `r` factors allows repeated-node/confluent behavior.  The actual
obstruction is that its owner still includes all mixed cross-node divided
differences.

### 1.2 Nodewise ordinary derivatives: Klingler--Villanueva

Klingler--Villanueva define on journal pp. 245--246

```text
Int^(r)(E,D)={f : f^(k)(E) subset D for 0<=k<=r}.
```

Theorem 2.2 (p. 247) is ordinary Hermite interpolation: arbitrary jet data at
`|E|` nodes are realized by a polynomial of degree less than `(r+1)|E|`.
Theorem 2.6 (pp. 248--249) uses this to glue localized ideals.  Theorem 3.3
(pp. 250--251) proves an `(r+1)m` ideal-generator bound.

These theorems do not bound coefficients of the interpolant, compute a
degree-`T` characteristic ideal, or compare an endpoint Smith depth.  They also
use ordinary rather than Hasse derivatives.  At a prime `p<=r`,

```text
f^(k)(a)=k! f^[k](a),
```

so ordinary-jet integrality does not imply Hasse-jet integrality.

Hermite interpolation does not repair the degree cutoff.  With `r=q-1`, its
generic degree is below `q(B+1)`, whereas the active cutoff is only `T`; under
`q>=2 ceil(T/B)` the generic interpolant can be far above `T`.  It proves
unrestricted rational surjectivity, not controlled integral extension inside
the same truncated lattice.

### 1.3 Global derivative clearing: Farhi

Farhi Theorem 2.1 (local-PDF p. 4) says the least positive `c_T` such that

```text
P in Int(Z,Z), deg(P)<=T  implies  c_T P' in Int(Z,Z)
```

is `lcm(1,...,T)`.  Hence `v_p(c_T)=floor(log_p T)`.  Theorem 3.4
(local-PDF pp. 9--12) gives the simultaneous all-derivative clearing

```text
lambda_T=product_(p prime) p^floor(T/p).
```

The one-derivative result has the desired numerical scale, but the global
module is stable under every translate and finite difference.  A finite window
is not: boundary differences require values outside the old node set.  Farhi
therefore provides a candidate annihilator, not its descent to the cyclic
truncation kernel or the saturated endpoint quotient.

### 1.4 The actual T4 owner

The T4 rows are

```text
v_n(E)=(binom(n,i) a^(n-i))_(a in E, 0<=i<q), 0<=n<=T,
```

followed by saturation in their rational span.  The adjacent invariant is

```text
[Lambda_E(T+1):Lambda_E(T)+Z_p v_T(E)].
```

This retains rational lower-degree corrections and arbitrary derivative-order
minors.  No checked theorem treats this rank-one quotient, its cyclic
truncation kernel, or the comparison left after subtracting the proposed
factorial quotient.

## 2. Exact remaining literature gap

The checked results justify only the following new research interface:

```text
FiniteWindowSaturatedLogBridge(A,B,T,p):
 after removing the factorial baseline, the cyclic endpoint cokernel comparing
 the primitive adjacent classes for E_- and E_+ is killed by lcm(1,...,T).
```

If this is proved, Farhi gives logarithmic `p`-depth.  Bhargava--Johnson suggest
a residue-class filtration and finite Hermite interpolation supplies rational
surjectivity, but neither controls the integral saturated comparison.  Thus the
`ceil-log` finite-window Hasse bound is not a corollary of the audited papers.

## 3. Sources and exact boundaries

- M. Bhargava, *On P-orderings, rings of integer-valued polynomials, and
  ultrametric analysis*, JAMS 22 (2009), 963--993: Definition 5, Theorem 7,
  Theorem 22.  The AMS article page and the independent restatement below were
  checked; the AMS PDF endpoint returned HTTP 403 in this environment.
  DOI: https://doi.org/10.1090/S0894-0347-09-00638-9.
- K. Johnson, *Computing r-removed P-orderings and P-orderings of order h*,
  Actes des rencontres du CIRM 2 (2010), 33--40: Proposition 2.2,
  Propositions 3.1--3.2, Corollary 3.16.
- J.-L. Chabert, S. Evrard and Y. Fares, *Regular subsets of valued fields and
  Bhargava's v-orderings*, Math. Z. 274 (2013), 263--290: local-PDF pp. 22--26,
  especially (7.1), Proposition 7.2 and Proposition 7.9.
- B. Farhi, *On the derivatives of the integer-valued polynomials*, 2018,
  arXiv:1810.07560: Theorem 2.1 (local-PDF p. 4), Theorem 3.4
  (local-PDF pp. 9--12).
- L. Klingler and Y. Villanueva, *Rings of integer-valued polynomials and
  derivatives on finite sets*, Arch. Math. 100 (2013), 245--254: definition on
  pp. 245--246, Theorem 2.2, Theorem 2.6 and Theorem 3.3.  Publisher metadata
  and an independently indexed full-text rendering were checked; the direct
  publisher PDF is subscription-gated.
  DOI: https://doi.org/10.1007/s00013-013-0495-2.
