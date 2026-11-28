# T4 six-term primitive cofactor Bezout norm audit

Date: 2026-11-27

## 0. Verdict

For the complete actual cofactor cover of

```text
A=[B;c]:Z^n -> Z^(s+1),       rank(B)=s,       rank(A)=s+1,
```

the primitive Bezout synthesis exists, but no bound using only matrix rank,
entry height, the number of charts, or determinantal contents can make its
norm subcritical at the current Roy parameters.

The obstruction is sharp.  For every `s>=1` and `H>=2`, let

```text
B_(s,H)[i,i]=1,          B_(s,H)[i,i+1]=-H,
c=e_s^T.                                                   (0.1)
```

Then

```text
Delta_s(B_(s,H))=Delta_(s+1)([B_(s,H);c])=1,
a=1,
ker_Z(B_(s,H))=Z*(H^s,H^(s-1),...,H,1)^T.                (0.2)
```

Thus the unique primitive certificate `y` satisfying `By=0`, `cy=1` has

```text
||y||_infinity=H^s,        log ||y||=s log H.             (0.3)
```

This family already has unit Smith contents and its complete cofactor cover
has only its genuine full chart, so saturation, more accurate gcd accounting,
Bombieri--Vaaler, random chart selection and arithmetic Nullstellensatz
cannot improve (0.3) from the stated generic data.

For the present fixed-curve Common--Roy envelope,

```text
s=Theta_G(A),        A=N^(6/5+o(1)),
log H_entry=N^(1+o(1)),        u=27/20.                 (0.4)
```

The generic scale is therefore

```text
s log H_entry=N^(11/5+o(1)),
11/5-27/20=17/20.                                      (0.5)
```

So the generic primitive-Bezout route is supercritical by a power margin of
`17/20`.  This is a method no-go, not a lower bound for the special actual
orbit--jet matrix: that matrix could beat (0.5) only through its unproved
Rees/common-bulk structure.

There is, however, an exact and strictly weaker replacement which removes
primitive Bezout synthesis from the proof obligation.  For every
`(s+1)`-column chart `J`, let `x_J` be the signed boundary-cofactor vector and

```text
E_J=c x_J=det(A_J).
```

Cauchy--Binet gives

```text
sum_J E_J^2=det(A A^T),
sum_J ||x_J||_2^2=(n-s)det(B B^T).                      (0.6)
```

Hence some nonzero chart satisfies

```text
a ||x_J||_2/|E_J|
 <=sqrt(n-s) a sqrt(det(BB^T)/det(AA^T))
 =sqrt(n-s) covol(Q).                                  (0.7)
```

The integer `E_J` may be a nonprimitive multiple of `a`, but this is enough:
evaluating `Bx_J=0`, `cx_J=E_J` at the Roy point uses the same actual source
columns and `|E_J|>=1`.  The standard multiplier evaluation comparison is

```text
log ||x_J||_(log 2,log 3)
 <=log ||x_J||_2+O_G(E+log n),                         (0.7a)
```

where the multiplier cutoff has exponent `t_0=6/5<u`.  Therefore an
adelic/Rees bound in the displayed Euclidean coefficient metric

```text
log covol(Q)=o(N^u)                                    (0.8)
```

implies the literal one-chart FREA estimate with only
`(1/2)log(n-s)+O_G(E+log n)=o(N^u)` extra cost.  No Bezout coefficients are
required.

```text
PRIMITIVE_BEZOUT_SYNTHESIS_EXISTENCE:             PROVED
GENERIC_SUBCRITICAL_PRIMITIVE_NORM:               IMPOSSIBLE
SHARP_GENERIC_LOG_NORM_SCALE:                     s log H
CURRENT_GENERIC_EXPONENT:                         11/5
ROY_EXPONENT:                                     27/20
GENERIC_EXCESS_MARGIN:                            17/20
ACTUAL_STRUCTURED_PRIMITIVE_y_N_BOUND:            OPEN
CAUCHY_BINET_NONPRIMITIVE_CHART_SELECTOR:          PROVED
CHART_LOCALIZATION_COST_OVER_COVOL_Q:              (1/2)log(n-s)
PRIMITIVE_a_N_RETURN_NEEDED_FOR_CONTRADICTION:     FALSE
MINIMAL_REMAINING_FIELD:                          SAME_OBJECT_COVOL_Q_BOUND
SCHANUEL_PROVED:                                  FALSE
```

## 1. Exact primitive lower family

Index coordinates by `0,...,s`.  The equations `B_(s,H)y=0` are

```text
y_i=H y_(i+1),            0<=i<s.                     (1.1)
```

Thus every integral kernel vector is a multiple of

```text
v_(s,H)=(H^s,H^(s-1),...,H,1)^T.                      (1.2)
```

The last coordinate of `v_(s,H)` is one, so it is primitive.  The minor of
`B_(s,H)` obtained by deleting its last column is the identity determinant
one.  Appending `c=e_s^T` gives an upper-triangular square matrix with
determinant one.  This proves every assertion in (0.2), including that the
Common--Roy generator is already `a=1` and no finite-place content remains
to cancel.

Because `ker B` has rank one, adding a random selector or choosing a
different cofactor chart cannot change its primitive direction.  Equation
(0.3) is therefore a lower bound for the actual primitive certificate, not
only for one construction algorithm.

The same example is also a sharp test for Siegel-lemma language.  A
homogeneous short-kernel theorem controls a product of successive minima;
here there is only one minimum and it is exactly `Theta(H^s)`.  Smith factors
are all units, so local saturation does not see the Archimedean growth.

## 2. Bezout coefficients themselves also have a sharp height loss

Even after the normalized cofactor values have been computed, taking their
gcd need not admit bounded coefficients.  For odd `H`, the primitive integer
row

```text
k=(2,H),             gcd(2,H)=1                        (2.1)
```

has solutions of `2u+Hv=1`, but every solution has odd `v`.  The choices
`v=+1` and `v=-1` give `u=(1-H)/2` and `(1+H)/2`, and every other odd `v`
is worse.  Hence

```text
min_(2u+Hv=1) max(|u|,|v|)=(H-1)/2.                   (2.2)
```

Thus a gcd-one value row can itself require logarithmic coefficient cost
`Theta(log H)`.  More charts do not remove this in general: redundant
entries may be copies or integer combinations of (2.1).  Arithmetic
Nullstellensatz and Hermite/Smith algorithms can certify existence, but
their generic height terms reflect a real obstruction.

For the full cofactor matrix, Hadamard gives the safe scale

```text
log |E_J|, log ||x_J||
 <=s(log H_entry+(1/2)log(s+1))+O(log n).              (2.3)
```

Combining (2.3) with any generic integer-Bezout bound cannot improve the
leading `s log H_entry`.  The bidiagonal family proves that this leading
product cannot be replaced by `s+log H_entry` on the basis of generic data.

## 3. Parameter specialization to the actual endpoint envelope

For a fixed hypothetical curve `G`, the saturated target rank at cutoff
`T=Theta_G(A)` is `Theta_G(A)`.  The selected Roy polynomial has coefficient
height

```text
log H(P_N)<=N^(1+o(1)),                                (3.1)
```

and orbit substitution and the permitted jet halo add only the already
recorded lower structural terms to an entrywise generic height estimate.
Consequently a rank-times-height cofactor or arithmetic-Nullstellensatz
estimate has exponent

```text
t_0+1=6/5+1=11/5.                                     (3.2)
```

Since

```text
11/5=44/20,       u=27/20,       44/20-27/20=17/20,  (3.3)
```

it is not close to the acceptance boundary.  Polynomial chart count,
Hadamard square-root factors, or logarithmic random-selection losses do not
alter this power comparison.

This calculation does not assert that the actual orbit--jet matrix contains
the bidiagonal family.  It establishes the exact limit of methods which
forget its translation, relation, and common-bulk structure.  A positive
primitive result must first prove the same-object Rees contraction and then
control the returned boundary; applying Bombieri--Vaaler before that
cancellation necessarily retains the forbidden rank factor.

## 4. Cauchy--Binet eliminates primitive synthesis from FREA

Assume `B` is represented by `s` independent rows and `A=[B;c]`.  For every
chart `J` of size `s+1`, Laplace expansion gives

```text
B x_J=0,                   c x_J=E_J.                  (4.1)
```

The first identity in (0.6) is ordinary Cauchy--Binet.  For the second,
each `s`-column minor of `B` appears as one coordinate of `x_J` for exactly
`n-s` choices of the additional column in `J`.  Therefore

```text
sum_J ||x_J||_2^2
 =(n-s) sum_(|K|=s) det(B_K)^2
 =(n-s)det(BB^T).                                     (4.2)
```

If every nonzero chart had ratio larger than the quotient of the two sums,
summing would give a contradiction.  Thus

```text
min_(E_J!=0) ||x_J||_2^2/E_J^2
 <=(n-s)det(BB^T)/det(AA^T).                          (4.3)
```

Multiplication by `a^2` and the exact adjacent quotient identity

```text
covol(Q)^2=a^2 det(BB^T)/det(AA^T)                    (4.4)
```

prove (0.7).

This also closes the localization clause left separate in the earlier
finite-cutoff FREA specification: once the **same actual row pair** has the
adelic covolume bound, one of its literal source-column charts realizes it
with only a square-root source-corank loss.  The selector is existential but
fully finite and requires no random distribution theorem.  It can be made
deterministic by scanning the nonzero charts; the proof uses the sum of
squares and does not charge their number.

Dependent target rows must first be replaced by one integral basis of their
rational row module on both sides.  Any Smith/index cost of that based row
replacement belongs to the same covolume comparison and cannot be omitted.
After that common replacement, (4.1)--(4.4) apply literally and `x_J` is
still supported on actual source columns.

## 5. Why a nonprimitive integer is sufficient

Let `lambda_(x,y)` be the actual relation-descended evaluation functional on
the source columns.  For a selected chart from Section 4,

```text
E_J=cx_J=lambda_(x,y)(x_J).                            (5.1)
```

If every allowed source column has Roy-small value, then

```text
1<=|E_J|
 <=exp(-N^u+o(N^u)) ||x_J||_eval.                     (5.2)
```

The left inequality uses only that `E_J` is a nonzero integer.  It does not
use `E_J=a`.  Dividing `x_J` by its content or Bezout-combining charts until
the value is the primitive generator can only add obligations; it is not
needed for (5.2).

Accordingly the corrected endpoint target is

```text
ActualAdjacentCovolumeBound(N,p,P_N):
  endpoint_key       same selected P_N and saturated actual A=[B;c];
  row_basis          common integral independent-row presentation;
  covolume_bound     log covol(Q)=o(N^u) in the same Euclidean coefficient
                     metric used by the actual endpoint;
  chart_selector     the Cauchy--Binet chart promised by (0.7);
  evaluation_binding the selected x_J uses those same Roy-small columns,
                     with (0.7a) charged once.
                                                               (5.3)
```

The chart selector is now a theorem, not an additional asymptotic field.
The only unresolved quantitative field is the same-object covolume bound,
equivalently the Rees/common-bulk primitive-Pluecker cancellation.  The full
Wronskian may help prove that determinant-line bound, but primitive Bezout
synthesis is no longer on the critical path.

## 6. Reproduction

Run

```text
python computations/check_t4_sixterm_primitive_cofactor_bezout_norm.py
```

The checker verifies the exact lower family, the sharp two-integer Bezout
loss, both Cauchy--Binet sums and the deterministic chart inequality, and the
current exponent margin.
