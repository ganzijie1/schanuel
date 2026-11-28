# Wronskian inverse-inequality budget audit

Date: 2026-11-28

## 0. Verdict

Standard Turan--Nazarov, Remez, Cartan and zero-estimate machinery does not
currently turn the Roy-small analytic Wronskian into a subcritical lower
bound for a nonzero finite `A_fin` Pluecker coordinate.

For

```text
P in Z[Z,W],       deg_Z P<=A,       deg_W P<=B,
n=2r,
H_(P,n)(Z,W)=det(D^(i+j)P)_(0<=i,j<n),
D=partial_Z+W partial_W,                             (0.1)
```

one has the exact ambient bounds

```text
deg_Z H<=nA,             deg_W H<=nB.                (0.2)
```

After `W=e^z`, collect equal frequencies:

```text
H_(P,n)(z,e^z)=sum_(s=0)^(nB) h_s(z)e^(sz),
deg h_s<=nA.                                        (0.3)
```

Thus there are at most `nB+1` distinct frequencies, but polynomial
multiplicity gives the conservative constant-coefficient ODE order

```text
M_H=sum_(h_s!=0)(deg h_s+1)
    <=(nB+1)(nA+1).                                 (0.4)
```

On the active schedule

```text
A=N^(6/5+o(1)), B=N^(3/5+o(1)), n=N^(3/5+o(1)),
U=N^(27/20+o(1)),                                   (0.5)
```

this gives

```text
nA=N^(9/5+o(1)),       nB=N^(6/5+o(1)),
M_H<=N^(3+o(1)),        nU=N^(39/20+o(1)).           (0.6)
```

The effective degree in a black-box inverse inequality is `M_H-1`, not
merely the number `nB+1` of distinct frequencies.  Even with a fixed
interval and a fixed positive-measure subset, its logarithmic cost is
`N^(3+o(1))`, far above the available `N^(39/20+o(1))` gain.

There is one explicit low-complexity coefficient: the first origin Taylor
coefficient of the Wronskian.  It is, however, the `n`-th power of the one
leading jet of `f=P(z,e^z)`.  Its denominator cost is critical rather than
subcritical and it supplies no new independent finite owner.

```text
H_(P,n) BIDEGREE:                              (nA,nB)
DISTINCT EXPONENTIAL FREQUENCIES:              <=nB+1
BLACK-BOX ODE/REMEZ EFFECTIVE ORDER:           <=(nB+1)(nA+1)
BLACK-BOX TURAN--NAZAROV/REMEZ COST:          SUPERCRITICAL
LEADING ORIGIN COEFFICIENT:                   EXPLICIT POWER COLLAPSE
LEADING ORIGIN FACTORIAL COST:                CRITICAL AT nu~U/log U
OTHER INTEGER COEFFICIENT TO CURVE-NORM MAP:  OPEN
FINITE A_fin PLUCKER LOWER BOUND:              NOT OBTAINED
SCHANUEL PROVED:                              FALSE
```

## 1. Spectrum and polynomial multiplicity

Every entry `D^kP` in (0.1) retains `Z`-degree at most `A` and `W`-degree
at most `B`.  A determinant term is a product of `n` entries, proving
(0.2).  Since all frequencies are nonnegative integers, collecting powers
of `W` proves (0.3).

For a fixed frequency `s`, the summand `h_s(z)e^(sz)` is killed by

```text
(partial-s)^(deg h_s+1).                             (1.1)
```

Taking the product over active `s` proves (0.4).  The determinant structure
can lower individual degrees or delete frequencies, but no existing
uniform theorem in the proof establishes a better total
`sum_s(deg h_s+1)`.  A Turan--Nazarov invocation must therefore use (0.4),
unless a new structural sparsity theorem for this exact determinant is
proved first.

Nazarov's measurable-set extension, for a pure exponential sum with `M`
terms, has the schematic form

```text
sup_I |F| <= exp(|I| max Re lambda)
             (C|I|/|E|)^(M-1) sup_E |F|.            (1.2)
```

Polynomial amplitudes are repeated frequencies; coalescing frequencies or
using the annihilating ODE counts their multiplicities, giving effective
order (0.4).  The original source is
[F. Nazarov, Local estimates of exponential polynomials (1993)](https://www.mathnet.ru/links/035ada174a00aa95c9daaf9d265772bc/aa397.pdf).
The discrete/norming-set refinement changes the geometric size of `E`, not
the exponent `M-1`; see
[Friedland--Yomdin, An observation on the Turan--Nazarov inequality](https://arxiv.org/abs/1107.0039).

At fixed measure ratio the term `(M_H-1)log(C|I|/|E|)` already has exponent
three.  The frequency-width term `|I|nB` has exponent `6/5` and is harmless;
it is the polynomial multiplicity across frequencies that destroys the
ledger.

## 2. Remez and Cartan do not create arithmetic normalization

Remez inequalities propagate a known norm from a subset to a larger set.
Cartan lemmas bound the size or capacity of the set on which an already
normalized analytic function is exceptionally small.  Neither theorem
turns the statement

```text
some coefficient of H_(P,n) is a nonzero integer                 (2.1)
```

into a cheap lower bound for the restriction to the transcendental curve
`(z,e^z)`.

To use either theorem one first needs a norming inequality

```text
max_(a,s)|[Z^aW^s]H|
 <=exp(C_inv) sup_(z in I)|H(z,e^z)|.               (2.2)
```

For the full ambient space in (0.2), (2.2) is a transcendence-measure or
Hermite-interpolation inverse problem of dimension at most
`(nA+1)(nB+1)=N^(3+o(1))`.  The black-box Remez/Turan effective-order bound
therefore gives `C_inv=N^(3+o(1))`, possibly with an additional logarithm.
Cartan can be applied only after paying this normalization and cannot undo
it.

This dimension is not a bookkeeping artifact.  Exponential-polynomial
Hermite--Pade systems can vanish at the origin through almost the full
dimension, so a uniform coefficient-to-curve inverse inequality cannot in
general have a degree independent of (0.4).  The determinant subclass may
be smaller, but that would require a new theorem about its image, not a
standard inverse inequality.

## 3. Exact leading-origin coefficient and its collapse

Let

```text
f(z)=a z^nu+O(z^(nu+1)),       a=f^(nu)(0)/nu!.      (3.1)
```

For `n<=nu+1`, direct evaluation of the falling-factorial Hankel determinant
gives

```text
ord_0 W_n(f)=n(nu-n+1),                              (3.2)

[z^(n(nu-n+1))]W_n(f)
 =(-1)^(n(n-1)/2) a^n
   product_(i=0)^(n-1) i! (nu)_i.                   (3.3)
```

Here `(nu)_i=nu(nu-1)...(nu-i+1)`.  Formula (3.3) is
nonzero and completely explicit.  It is also a **power collapse**: all
`n` exterior columns have collapsed to the same scalar leading jet
`f^(nu)(0)`, raised to the `n`-th power.

For integral `P`, `f^(nu)(0)` is an integer.  Clearing (3.3) nevertheless
contains `(nu!)^n`.  At the first Cauchy boundary

```text
nu asymp U/log U,
n log(nu!)=nU(1+o(1)).                               (3.4)
```

Thus the explicit integer owner consumes the entire leading analytic gain.
It is the `n`-fold power of the old one-jet product-formula statement, not a
new determinant with `n` independent finite prime labels.  If `nu` is
larger than the Cauchy boundary, the raw factorial cost is supercritical.

The same distinction prevents a false conclusion from (3.3): the leading
Taylor coefficient proves analytic nonvanishing, but it is not the
two-channel finite determinant `det A_fin` and does not pay its Smith index.

## 4. Other coefficients

The polynomial `H_(P,n)` itself has integer coefficients, so at least one
mixed coefficient is a nonzero integer.  Its coefficient height is also
manageable in the forward direction.  From

```text
H(D^kP)<=(A+B)^k H(P)
```

and `sum_i(i+sigma(i))=n(n-1)`, one obtains

```text
log H(H_(P,n))
 <=n log H(P)+O(n^2 log(A+B)+n log((A+1)(B+1))).     (4.1)
```

On the active schedule this is at most the existing coefficient-exterior
scale `N^(8/5+o(1))`, below `nU`.  But (4.1) is an upper bound on
coefficients.  It does not lower-bound the curve restriction or identify a
coefficient with `det A_fin`.

Therefore the remaining useful target is not another generic zero estimate:

```text
DeterminantalCurveNorming:
  exploit the special Hankel determinant image of P to prove a norming
  inequality with cost o(nU), and identify the resulting integer mixed
  coefficient with the same labelled finite A_fin determinant line.
```

No Turan--Nazarov, Remez or Cartan theorem located in the cited primary
sources supplies this determinant-specific comparison.

## 5. Special subclasses do not cover the active packet

Two endpoint cases explain where the product cost comes from.

* If `A=0`, amplitudes are constant.  The Wronskian expansion uses sums of
  distinct frequencies and has no polynomial multiplicity.  Its inverse
  cost can be governed by `O(nB)`, but such a function has origin
  multiplicity at most `B`, far below the active high-contact scale.
* If only one `W`-frequency occurs, the Wronskian has one frequency and
  polynomial degree about `n(A-n+1)`.  This can be subcritical, but a
  one-frequency function cannot supply the active Roy cancellation across
  the full bidegree box.

The actual construction needs both high `Z` multiplicity and many
`W`-frequencies, precisely the regime in which (0.4) has exponent three.

## 6. Reproduction

Run

```powershell
python computations/check_t4_wronskian_inverse_inequality_budget.py
```

The checker constructs exact Hankel determinants, verifies (0.2)--(0.4),
checks the falling-factorial formula (3.2)--(3.3), and compares all active
exponents using exact rational arithmetic.
