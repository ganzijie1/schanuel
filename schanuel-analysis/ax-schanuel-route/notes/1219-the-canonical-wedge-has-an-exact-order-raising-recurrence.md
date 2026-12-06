# The canonical wedge has an exact order-raising recurrence

The primitive matrices of Note 1218 are linked across consecutive orders by
a three-term Pascal recurrence.  This supplies the missing induction
mechanism for the unimodular conjecture.

## 1. Extend the kernel off the square row set

For any integral indices, use the zero conventions and put

\[
 M^{(s)}_{r,t;j,a}=
 {1\over(2s+2+r-j-a)!}
 {2s+1-a\choose a+2j-2r+t-2}.                       \tag{1}
\]

Fix a common column of orders `s` and `s-1`, in the region where the old
Hermite level is at least one.  Write

\[
 n=2s+r-j-a,
 \qquad k=a+2j-2r+t-2.                              \tag{2}
\]

Thus order `s-1` has factorial level `n` and binomial upper index
`2s-1-a`, while order `s` has level `n+2` and upper index two larger.

## 2. Exact recurrence

Twice applying Pascal's identity gives

\[
 {N+2\choose k}={N\choose k}
   +2{N\choose k-1}+{N\choose k-2}.                 \tag{3}
\]

Since replacing `t` by `t-1` or `t-2` changes only the lower binomial
index, (1) satisfies

\[
 \boxed{
 M^{(s)}_{r,t;j,a}=
 {M^{(s-1)}_{r,t;j,a}
  +2M^{(s-1)}_{r,t-1;j,a}
  +M^{(s-1)}_{r,t-2;j,a}
  \over(n+1)(n+2)}.}                                \tag{4}
\]

The terms with `t-1<0` or `t-2<0` in (4) are **ghost boundary rows**:
they are evaluated by the same binomial formula (1), rather than declared
zero.  They can be nonzero because the shifted lower binomial index may
still be nonnegative.  Equation (4) is an identity over the rationals
whenever `n>=1`, not an experimental rank statement.  At `n=0`
the formal factorial identity has an extra level-zero boundary term; the
actual `v=1` chart omits that level, so it must be handled as part of the
new border rather than the common core.

## 3. Meaning of the two factors

Away from the two ghost boundary rows, the numerator in (4) is the unit
lower-triangular row convolution with

\[
                         1+2x+x^2=(1+x)^2.           \tag{5}
\]

The ghost contributions at `t=0,1` are part of the new border in the
induction; they cannot be silently discarded.

The denominator is the two-step reciprocal-factorial shift

\[
 {1\over(n+2)!}={1\over(n+1)(n+2)}{1\over n!}.      \tag{6}
\]

Hence increasing `s` by one is exactly the combination already suggested
by the original Hermite lowering law: a unit Pascal row operator followed
by a two-level factorial shift.

## 4. Inductive border sizes

The primitive square matrix has size

\[
 N_s=2(s-1)(s-2),
 \qquad N_s-N_{s-1}=4(s-2).                          \tag{7}
\]

The new columns are precisely:

1. the two new types `a=2s-4,2s-3` in every old source block;
2. the new source block `j=s-2`.

The new rows are precisely:

1. the formerly omitted even rows at `r=2s-6`;
2. the full layer `r=2s-5`;
3. the odd rows of the new top layer `r=2s-4`.

Both borders have size `4(s-2)`.  Therefore (4) reduces the primitive wedge
theorem to a bordered induction: conjugate the common core by the unit
Pascal operator (5), separate the polynomial factor `(n+1)(n+2)` into row
and column difference operators, and prove that the new border has unit
Schur complement.

This is now a finite, exact induction target.  The unresolved point is the
last separation of the quadratic in `n=2s+r-(j+a)`; no determinant guess is
needed to state it.

## 5. Verification

Run

```text
python tools/check-canonical-wedge-order-recurrence.py 4 5 6 7 8 9 10
```

The checker compares (4) as exact rational numbers on a rectangular window
larger than the canonical minor.
