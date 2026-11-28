# Invalidation of D1-EAJLB and the corrected depth-one target

## 1. The previous lower-bound target is false

`DEPTH-ONE-EAJLB-SPEC.md` proposed a lower bound, for every nonzero Roy-box
polynomial `P`, of the form

```text
Jet_N(P;xi) >= exp(-C_K N^(u-epsilon)).        (old EAJLB)
```

This cannot hold, even for `(log 2,log 3)`.  Roy's 2001 paper invokes
Waldschmidt's auxiliary-function theorem to construct, for every tuple

```text
eta_j=exp(xi_j),
```

nonzero integer polynomials in the Roy box whose entire function
`P(z,exp z)` is small on a disc.  Cauchy inequalities then give

```text
Jet_N(P;xi) <= exp(-N^u)
```

for all sufficiently large `N`, whenever

```text
max(1,s_0,t_0,s_1+t_1) < u < (1+t_0+t_1)/2.
```

The fixed tuple

```text
t_0=1.2, t_1=0.5, s_0=1.25, s_1=0.7, u=1.3
```

satisfies these inequalities.  Since `exp(-N^u)` is eventually smaller than
`exp(-C_K N^(u-epsilon))`, the old EAJLB contradicts the unconditional
auxiliary construction.

Primary source: D. Roy, *An arithmetic criterion for the values of the
exponential function*, Acta Arith. 97 (2001), Theorem 3 and Section 5,
<https://geodesic.mathdoc.fr/articles/10.4064/aa97-2-6/>.

## 2. Roy's actual logical direction

Roy's Conjecture 2 has the form

```text
existence of a Roy-small polynomial sequence
  ==> trdeg_Q Q(xi,eta) >= l.                  (Roy criterion)
```

For `eta=exp(xi)`, the antecedent is already supplied by Waldschmidt.  The
conjectural content is the transcendence-degree conclusion.  Roy proves that
this criterion, uniformly in `l`, is equivalent to Schanuel's conjecture.

Therefore a proof cannot proceed by contradicting the small auxiliary
polynomials themselves.  They are intended inputs.

## 3. Corrected restricted target

Kirby's essential-counterexample reduction still gives useful extra
structure.  The corrected depth-one target is:

> **D1-EAAC(l), depth-one exponential-algebraic arithmetic criterion.**  Let
> `xi` be `Q`-linearly independent, put `eta=exp(xi)`, and equip `(xi,eta)`
> with a fixed depth-one nonsingular Khovanskii certificate.  Use the
> Waldschmidt--Roy auxiliary sequence.  Prove
> `trdeg_Q Q(xi,eta)>=l` by combining that sequence with the certificate,
> without assuming an equivalent period or transcendence conjecture.

This is still sufficient for Schanuel after the essential-counterexample
reduction, but it no longer asserts a false jet lower bound.

## 4. Correct arithmetic object

A valid determinant/resultant strategy must construct a *new* object
`A_N(P_N,K,V)` under the contradiction hypothesis

```text
trdeg_Q Q(xi,eta) < l,
```

where `K` is the Khovanskii certificate and `V` is controlled algebraic-locus
data for `(xi,eta)`.  It must satisfy:

1. `A_N` is nonzero for a proved multiplicity/intersection reason;
2. small Roy jets give a strong archimedean upper bound for `A_N`;
3. integrality or a product formula gives a lower bound for `A_N`;
4. all degree, height, derivative, and quotient costs leave a strict margin.

The nonzero object is not an individual jet of `P_N`.  This distinction
resolves the conflict with Waldschmidt's theorem.

## 5. What survives from the previous work

The following components remain valid and reusable:

- the Kirby reduction to finite Khovanskii certificates;
- the exponential Jacobian and local isolation formalism;
- the RH product-formula, height, saturated-quotient, and slope tools;
- the anchored-mass dilution barrier for any proposed continuous product-
  formula encoding;
- the positive-dimensional ordinary-resultant barrier;
- the axis transcendence baseline and the confluent exponential determinant.

Their role changes: they constrain or estimate `A_N`; they do not prove a
universal lower bound for Roy jets.

## 6. Immediate research gate

Before entering a claimed Schanuel proof, specify `A_N` in the two-logarithm
test and prove its nonvanishing.  The first acceptable milestone is an exact
finite determinant or intersection complex whose upper bound genuinely uses
the Roy-small auxiliary family and whose lower bound does not reduce to the
false old EAJLB.
