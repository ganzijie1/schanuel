# Literature transfer: integral Groebner/Rees tools for BIR

Date: 2026-11-25

## 1. Question

For a fixed prime ideal `p` in an integral polynomial ring, can one emit for
every Roy window

```text
F_raw, F_sat,  F_raw -> F_sat,  Smith data,
```

with a finite-place and archimedean cost small enough for the same
`CommonRoyCertificate`?

The literature supplies algorithmic existence of several ingredients.  It
does not by itself supply the required asymptotic cost or the endpoint
consumer.

## 2. Source-exact transferable statements

### 2.1 Strong Groebner bases over a PID

Norton--Salagean prove existence and constructive algorithms for strong
Groebner bases over principal ideal rings; the PID case, including `Z`, is a
special case.  Eder--Hofmann and Francis--Verron give later constructive
variants over principal ideal rings/PIDs.

Transfer:

```text
fixed ideal over Z
  -> finite strong Groebner data
  -> exact integral reduction and syzygy candidates
  -> explicit leading-coefficient/bad-prime ledger.
```

Non-transfer: termination for the fixed ideal does not bound the Smith index
of every degree-truncated image, and a strong basis need not be monic.

Sources:

- Norton--Salagean, *Strong Groebner bases for polynomials over a principal
  ideal ring*, DOI `10.1017/S0004972700019973`.
- Eder--Hofmann, *Efficient Groebner bases computation over principal ideal
  rings*, arXiv `1906.08543`.
- Francis--Verron, *A signature-based algorithm for computing Groebner bases
  over principal ideal domains*, arXiv `1802.01388`.

### 2.2 Rees strictness is a torsion question

For filtered modules, the Rees construction converts strictness into an
ordinary graded statement.  Base change to a filtered quotient is compatible
when the relevant Rees source has no `t`-torsion; flatness is a sufficient
condition.

Transfer:

```text
degreewise strict relation complex
  <-> no hidden t-torsion in the Rees complex
  -> adjacent truncations are literal graded restrictions.
```

Non-transfer: primality or torsion-freeness of the total quotient does not
imply absence of Rees `t`-torsion.  The local example
`(Y-2X^2)` with ordinary total degree remains a counterexample.

Source: Naoki Imai, filtered/Rees module notes, Section 1.4,
`https://www.ms.u-tokyo.ac.jp/~naoki/file/prish.pdf`.

### 2.3 Degree and coefficient-height bounds

Effective Groebner and arithmetic Nullstellensatz results bound degrees and
coefficient heights in terms of a fixed number of variables, input degree and
input height.  For a fixed relation ideal these constants do not themselves
grow with the Roy parameter.  They can therefore certify the finite
description of a chosen normalization or division algorithm.

Transfer: fixed relation-model preprocessing can be charged as `O_p(1)`.

Non-transfer: applying a fixed division rule to all `O(N^d)` window columns
can still create a rank-multiplied endpoint cost.  A coefficient-height bound
for one reduction is not a dimension-free determinant-line bound.

Sources:

- Liang, *Degree bounds for Groebner bases of modules*, arXiv `1905.07517`.
- Krick--Pardo--Sombra, *Sharp estimates for the arithmetic
  Nullstellensatz*.

## 3. Candidate theorem interface

The literature supports the following algorithmic interface, but not yet its
last quantitative clause.

```text
IntegralFilteredNormalForm(p, w):
  input:
    a fixed Z-saturated prime p;
    a positive weight w;
    a strong Groebner/syzygy package for the Rees homogenization;
  output for every T:
    based raw and saturated windows;
    their inclusion and Smith factors;
    a strict based Rees resolution;
    adjacent restriction maps;
  required quantitative theorem:
    the nonunit Smith data are supported on one fixed finite prime set,
    and their cyclic endpoint exponent has log=o(N^u), without a
    Hilbert-rank determinant multiplier.
```

The first four outputs are finite algorithms once bases are emitted.  The
last clause is the mathematical bottleneck.

## 4. Noether-normalization route and its risk

After a rational generic coordinate change, Noether normalization makes a
fixed affine prime finite over a polynomial subring.  Clearing the fixed
coordinate denominators introduces a fixed integer `Delta_p`.  Integral
dependence gives monic relations only after localizing at `Delta_p`.

This suggests:

```text
good primes not dividing Delta_p:
  monic weighted normal form and strict Rees windows;
bad primes dividing Delta_p:
  explicit local Smith/Rees endpoint.
```

The route is valid only if the bad-prime contribution is controlled by a
cyclic exponent or labelled contraction.  Charging `Delta_p` once per basis
column would produce a false Hilbert-rank factor.  Thus normalization reduces
the support problem to finitely many primes but does not solve the exponent
or consumer problem.

## 5. Consequence for the active proof

The next valid arbitrary-prime step is not another abstract existence claim.
It is an exact experiment and theorem on two non-WMTT primes:

1. compute a strong integral Groebner/Rees package;
2. emit the actual window inclusions and Smith factors for symbolic or
   increasing cutoff;
3. identify whether the largest elementary divisor grows polynomially,
   exponentially with linear logarithm, or with Hilbert-rank logarithm;
4. construct the cyclic endpoint map that pays that exponent once.

Only the fourth item can turn the algorithmic literature into BIR-6/BIR-7.
Until then arbitrary fixed-prime BIR remains open.
