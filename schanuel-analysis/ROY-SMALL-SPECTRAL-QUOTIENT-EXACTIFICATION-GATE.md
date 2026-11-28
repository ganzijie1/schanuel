# Roy-small spectral quotient exactification gate

Date: 2026-11-26

## 0. Verdict

Roy-small numerical values do not, by themselves, delete an exact spectral
frequency.  Even primitivity, full `W`-support, invariant Hasse smallness and
the literal corrected Sylvester endpoint are compatible at every fixed jet
cutoff.

There is nevertheless a strict positive exactification theorem.  An
approximate annihilator becomes an exact spectral quotient if each of its
residuals has an algebraic-integer lift with controlled size at every other
embedding.  This is a direct product-formula argument.  The actual corrected
endpoint currently has no such lift: its residuals are values of nonzero
integer polynomials at `log 2`, hence transcendental in general.

The minimum missing arithmetic input is therefore one of:

1. an adelic residual lift for the selected norm-Hasse block; or
2. a maximum-type polynomial lower bound at `log 2` strong enough to
   exactify all residual polynomials within the Roy budget.

Approximate Hankel rank alone and a direct quantitative Subspace Theorem
application do not provide either input.

## 1. Fixed-cutoff counterexample to numerical deletion

Let `y` be irrational, fix `B,K>=0`, and put

```text
S_B(W)=1+W+...+W^B.
```

Choose convergents `p/q` to `y`, so `delta=qy-p` satisfies
`0<|delta|<1/q`, and choose an integer `L>2K`.  Define

```text
P_(p,q)(Z,W)=(qZ-p)^L S_B(W).                  (1.1)
```

This polynomial is primitive by Gauss's lemma and has every `W` frequency
`0,...,B`.  For `D=partial_Z+W partial_W`, Leibniz's rule gives, at `(y,w)`,

```text
D^k P_(p,q)
 =sum_(r=0)^k binom(k,r)
   (L)_r q^r delta^(L-r)
   (W partial_W)^(k-r)S_B(w).                  (1.2)
```

For fixed `B,K,w`, all terms with `k<=K` are bounded by

```text
C_(B,K,w,L) q^(2K-L),                          (1.3)
```

and therefore tend to zero along the convergents.  No coefficient of
`W^b` vanishes.  Taking `y=log 3`, `w=3` gives exactly the initial point of
the selected Roy orbit.

Moreover `P_(p,q)(Z,3)` is a nonzero polynomial, so the deterministic
specialization `m(P)` in the literal corrected endpoint may take `m=0`; its
Sylvester resultant is nonzero by the theorem in
`CORRECTED-EAAC-LITERAL-SYLVESTER-ENDPOINT.md`.  Thus small norm-Hasse data
and endpoint nonvanishing do not force exact frequency deletion.

This construction is a logical fixed-cutoff barrier, not a counterexample to
the full oversampled Waldschmidt--Roy theorem: it uses `L>2K`, whereas the
production jet cutoff can exceed the available `Z` degree.  It proves that a
successful all-window argument must use the quantitative relation among jet
count, degree, height and all places; topology of small values is
insufficient.

## 2. Adelic residual exactification theorem

Let `K_0` be a number field of degree `d_0`, choose one embedding `sigma_0`,
and let

```text
beta_0,...,beta_(T+S) in O_(K_0),
r=(r_0,...,r_S) in Z^(S+1).
```

Set

```text
eta_m=sum_(j=0)^S r_j beta_(m+j).              (2.1)
```

### Theorem 2.1 (product-formula exactification)

Suppose, for every relevant `m`,

```text
|sigma_0(eta_m)| < exp(-(d_0-1)L),
|sigma(eta_m)| <= exp(L)  for every sigma != sigma_0. (2.2)
```

Then `eta_m=0`.

Indeed, if `eta_m` were nonzero, its field norm would be a nonzero rational
integer.  Hence

```text
1 <= |Norm(eta_m)|
   =product_sigma |sigma(eta_m)| <1,
```

a contradiction.  Denominators can be allowed after multiplying (2.1) by
one common denominator and charging its logarithm once in `L`.

If the `beta_m` form an exponential-polynomial sequence and (2.1) vanishes
for at least its full confluent dimension in consecutive positions, the
confluent Vandermonde theorem makes (2.1) an identity.  Thus `r(E)` is an
exact lower-degree recurrence and defines a genuine spectral quotient.  This
is the desired implication

```text
approximate annihilator + adelic control
       => exact annihilator => exact spectral quotient. (2.3)
```

It is important that (2.2) controls all embeddings.  Smallness at one real
place alone is compatible with norm one: powers of `sqrt(2)-1` tend to zero
at one embedding while their conjugates grow reciprocally.

## 3. Why the theorem does not yet apply to the corrected endpoint

For the literal Sylvester family,

```text
A_m(U) in Z[U],
a_m=A_m(x),  x=log 2.                           (3.1)
```

An integer approximate annihilator produces

```text
R_m(U)=sum_(j=0)^S r_j A_(m+j)(U) in Z[U],
R_m(x)=sum_(j=0)^S r_j a_(m+j).                 (3.2)
```

The Roy bounds can make the distinguished complex number `R_m(x)` small.
But `R_m(x)` is not an algebraic integer unless `R_m` is constant; generally
it is transcendental.  It has no finite set of number-field conjugates and
no algebraic norm.  Therefore Theorem 2.1, Evertse's quantitative Subspace
Theorem, and Faltings--Wuestholz refinements are type-inapplicable to (3.2):
their vectors and linear-form coefficients must lie in a specified number
field with controlled heights.  Adjoining `x` does not help because
`Q(log 2)` is not a number field.

Applying a one-variable transcendence measure instead would require

```text
R_m !=0
 => log|R_m(log 2)| >= -Phi(deg R_m, log H(R_m)). (3.3)
```

To exactify inside the production argument, `Phi` must be
`o(N^u)` (including the annihilator height and all simultaneous residuals).
Known degree-times-height estimates are supercritical in the current Roy
region.  This is exactly the maximum-type gap, not a consequence of numerical
low rank.

## 4. Minimal admissible new input

The following interface is sufficient and does not presuppose Schanuel.

> **AdelicResidualLift.**  For the selected primitive `P_N`, construct a
> number field `K_N`, algebraic integers `beta_m`, and a primitive integer
> approximate annihilator `r_N` of subcritical height such that:
> 
> - at the distinguished embedding, its absolute value is bounded above by
>   `exp(o(N^u))` times the maximum of the literal Roy-controlled Sylvester
>   residuals used to construct it (equality with a transcendental value is
>   neither required nor generally possible);
> - every other embedding is bounded by `exp(o(N^u)/[K_N:Q])` after one
>   common denominator charge;
> - exact vanishing of the lifted residual descends, by a separately emitted
>   based map, to an exact identity
>   among the labelled norm-Hasse blocks and does not kill the selected
>   nonzero Sylvester endpoint;
> - enough consecutive residuals are covered to invoke confluent
>   Vandermonde uniqueness.

Under these four clauses, Theorem 2.1 proves a genuine spectral quotient and
the recurrence height barrier applies only to the smaller active quotient.
Without the first two clauses there is no product formula; without the third
the construction can annihilate the endpoint one is trying to retain; without
the fourth it gives isolated zeros rather than a recurrence.

This interface also states precisely what an adelic small-vector quotient
must add beyond the current archimedean Roy vector.  Pure Hankel numerical
low rank supplies none of the number-field, other-place, or descent clauses.

## 5. Status

```text
FIXED-CUTOFF SMALL D-JETS WITH FULL W-SPECTRUM        PROVED
PRIMITIVITY AND LITERAL ENDPOINT COMPATIBILITY         PROVED
NUMERICAL SMALLNESS IMPLIES EXACT FREQUENCY DELETION   FALSE IN GENERAL
ADELIC RESIDUAL EXACTIFICATION                         PROVED
ACTUAL RESIDUALS R_m(log 2) ARE NUMBER-FIELD ELEMENTS  NO
DIRECT QUANTITATIVE SUBSPACE THEOREM APPLICATION        TYPE-INVALID
ADELIC RESIDUAL LIFT FOR SELECTED ROY P_N              OPEN
MAX-TYPE log(2) POLYNOMIAL EXACTIFICATION               OPEN
TWO-LOGARITHM SCHANUEL CASE                             OPEN
SCHANUEL                                                 NOT CLAIMED
```

## 6. Reproduction

Run

```powershell
python computations/check_roy_small_spectral_quotient_exactification.py
```

The checker verifies a primitive full-spectrum fixed-cutoff family, exact
small-jet decay exponents, literal nonzero specialization, the sharp norm-one
warning, and the status anchors.  It uses only small exact expressions.
