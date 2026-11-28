# Common--Roy second-moment selector transfer audit

Date: 2026-11-26

## 1. Verdict

The RH second-moment selector theorem cannot be applied verbatim to the
current Common--Roy multiplier orbit.  Its translates come from a unitary
finite-group representation, so all translated maps have the same Gram
operator.  The Roy multiplier operator has spectral moduli

```text
1,2,...,2^B
```

already at `U=0`.  No positive-definite change of metric makes this operator
unitary when `B>=1`, and no scalar normalization depending on the multiplier
node removes the relative expansion between two colours.

This is a strict structural no-go, not a height estimate.  The transferable
RH tool must be reformulated as a rational weighted-frame theorem rather than
as a unitary orbit theorem.

## 2. Exact obstruction

The selector state is

```text
V=direct_sum_(j=0)^B Q[U][N]/(N^(A+1)),
A_U=2^S exp(UN).
```

At `U=0`, each colour block has eigenvalue `2^j`.  If a positive-definite
Hermitian matrix `H` made `A_0` unitary, then

```text
A_0^* H A_0=H.                                        (2.1)
```

Restricting (2.1) to one vector in each colour gives

```text
(2^(i+j)-1) H_(i,j)=0.                                 (2.2)
```

Every entry involving a positive colour must vanish.  Hence `H` is singular,
contradicting positive definiteness.  Equivalently, an operator similar to a
unitary matrix must have all eigenvalues on the unit circle, while `A_U` has
eigenvalues `2^j` for every `U` because the factor `exp(UN)` is unipotent.

Allowing one scalar `c_m` for each orbit vector does not help.  On colours
`i` and `j`, the squared component ratio of

```text
c_m A_0^m v
```

is `2^(2m(i-j))`; the scalar cancels.  For two different `m` this ratio
changes whenever `i!=j`.  Therefore these vectors cannot be a scalar-
normalized orbit of one unitary representation in any fixed metric.

The same argument rules out applying `isSpread_of_second_moment` by merely
renaming multiplier nodes as group elements.  It does not rule out a more
general weighted-frame spread theorem.

## 3. Why arbitrary whitening is not yet a solution

For a finite family of Roy maps `B_m`, real linear algebra can always form

```text
G=sum_m B_m^* B_m,
widehat B_m=B_m G^(-1/2),
sum_m widehat B_m^* widehat B_m=I                         (3.1)
```

when `G` is invertible.  But (3.1) is not a valid Common--Roy supplier:

1. `G^(-1/2)` is generally irrational and changes the integral relation
   lattice;
2. it is chosen after seeing the complete family and has no current
   lowering/window compatibility;
3. its Archimedean condition number and finite-place denominator are exactly
   the costs that Gate I must bound;
4. it does not carry the `BOUNDARY` versus `PRODUCTION_COLUMN` owner labels
   exposed by the folded-face audit.

Thus numerical tight-frame normalization would hide, rather than solve, the
finite-owner problem.

## 4. Correct replacement target

The RH argument suggests the following nonunitary supplier.

```text
RationalWeightedRoyFrame(A,B):
  there are rational positive weights w_m and P in GL_n(Q) such that

  (i)  sum_m w_m (B_m P)^* (B_m P) is within epsilon of I;
  (ii) the corresponding fourth/HS moment satisfies the spread bound;
  (iii) P and all w_m commute with relation quotient, lowering and windows;
  (iv) log ||P||, log den(P), sum log den(w_m) are o(N^u);
  (v) the integral presentation retains every folded-face owner label and
      either hits or explicitly retains the new 2-primary defects.
```

Conditions (i)--(ii) replace unitary invariance by direct frame estimates;
the proof of the abstract `IsSpread` conclusion only needs the resulting
near-isometry and moment inequalities.  Conditions (iii)--(v) prevent the
whitening matrix from changing the Roy polynomial or hiding `D_N`.

For geometric nodes, the natural candidate weights are rational Christoffel
weights from the confluent Vandermonde Gram matrix, preferably after the
already proved logarithmic stride.  Their height and adjacent Smith behavior,
not mere positivity, are the new quantitative target.

## 5. Consequences for the proof programme

The RH batch-4 selector transfer remains useful, but its role is now precise:

```text
unitary RH translates                     not available verbatim;
fixed-metric unitary similarity           impossible for B>=1;
scalar normalization of Roy orbit         impossible;
arbitrary real whitening                  algebraically inadmissible;
rational weighted-frame spread theorem    OPEN and correctly typed.
```

This reframes G1.  The growing-`A` problem is not only a polynomial right-
inverse degree problem; it is to construct a rational approximate Parseval
frame whose metric and finite-place costs remain subcritical on the same
production endpoint.  Until that is proved, the second-moment route does not
close Common--Roy, CRC-1, Gate I, or Schanuel.

## 6. Status

```text
ROY MULTIPLIER ORBIT UNITARY IN A FIXED POSITIVE METRIC     FALSE
SCALAR-NORMALIZED UNITARY ORBIT                              FALSE
VERBATIM RH SECOND-MOMENT SELECTOR TRANSFER                  REFUTED
RATIONAL WEIGHTED-FRAME REPLACEMENT                          DEFINED
WEIGHTED FRAME HEIGHT / SMITH OWNER                          OPEN
G1 / CRC-1 / GATE I / SCHANUEL                               OPEN
```

Machine check:
`computations/check_commonroy_second_moment_selector_transfer.py`.

