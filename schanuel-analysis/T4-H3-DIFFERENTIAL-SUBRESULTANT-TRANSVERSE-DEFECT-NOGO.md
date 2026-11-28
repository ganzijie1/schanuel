# Differential subresultants and the transverse-defect common-factor barrier

Date: 2026-11-28

## 0. Verdict

Removing a common analytic or polynomial factor before forming a Wronskian,
resultant, subresultant, primitive Pluecker coordinate, or differential
annihilator does remove a genuine artificial height.  It also removes exactly
the common contact that the proposed cross-object zero estimate must bound.

For analytic germs

\[
 f_j=g u_j\quad(1\le j\le L)
\]

one has the exact identity

\[
 W(f_1,\ldots,f_L)=g^L W(u_1,\ldots,u_L).          \tag{0.1}
\]

Consequently

\[
 \operatorname{ord}_0W(\boldsymbol f)
 =L\operatorname{ord}_0g+
   \operatorname{ord}_0W(\boldsymbol u).           \tag{0.2}
\]

Every invariant formed only after primitive reduction sees the second term,
not the first.  Retaining the first term requires recording the divisor of
`g`, or equivalently an operator/order/degree contribution of its size.  That
is the original Hilbert/contact charge, not a subcritical replacement for it.

```text
COMMON_FACTOR_WRONSKIAN_IDENTITY:                  PROVED
PRIMITIVE_SUBRESULTANT_DETECTS_COMMON_SHIFT:       FALSE
TRANSVERSE_DEFECT_DETECTS_TOTAL_CONTACT:           FALSE
LOW_CONTACT_EXPONENTIAL_POLYNOMIAL_COUNTERFAMILY:  PROVED
RAW_DIFFERENTIAL_RESULTANT_AVOIDS_ORDER_CHARGE:    FALSE
FIXED_NODE_SAME_P_PRIMITIVE_QUOTIENT:              STILL_POSSIBLE
SCHANUEL_PROVED:                                   FALSE
```

This is a no-go for common-factor-invariant, cross-object arithmetic
Wronskian bounds.  It is not a theorem about every conceivable differential
invariant, and it does not refute the additive primitive certificate target
for the derivatives of one fixed polynomial.

## 1. Exact common-factor theorem

Write the derivative matrix of `(g u_1,...,g u_L)` as a product of two
matrices.  Leibniz gives

\[
 D^i(gu_j)=\sum_{k=0}^i {i\choose k}D^{i-k}g\,D^ku_j.
\]

Thus

\[
 (D^i(gu_j))_{0\le i<L,1\le j\le L}
 =B_g(D^iu_j)_{0\le i<L,1\le j\le L},             \tag{1.1}
\]

where `B_g` is lower triangular and all its diagonal entries are `g`.
Taking determinants proves (0.1).  No error term involving derivatives of
`g` survives.

Let `G` be the greatest common local divisor of the tuple and set
`u_j=f_j/G`.  Natural transverse data include

\[
 \delta_\perp(\boldsymbol f)=\operatorname{ord}_0W(\boldsymbol u),
 \qquad
 A_\perp(\boldsymbol f)=\operatorname{lc}_0W(\boldsymbol u),              \tag{1.2}
\]

or the primitive content/Fitting ideal of the derivative matrix of the
`u_j`.  All such data are invariant under simultaneous multiplication by a
new scalar germ `g`.  Equation (0.2) proves that no bound using only these
data can control the original Wronskian order.

More abstractly, any tuple invariant `I` satisfying

\[
 I(gf_1,\ldots,gf_L)=I(f_1,\ldots,f_L)             \tag{1.3}
\]

cannot imply an upper bound for `ord_0 W(gf_1,...,gf_L)` independent of
`ord_0 g`: replace `g` by `z^T` and let `T` tend to infinity.

## 2. Shifted monomials: subresultants lose the shift

Let distinct nonnegative integers `a_j` include `a_1=0` and put

\[
 f_j=z^{T+a_j},\qquad G=z^T,\qquad u_j=z^{a_j},
 \qquad R={L\choose2}.                             \tag{2.1}
\]

Then

\[
 W(\boldsymbol f)
 =z^{LT}W(\boldsymbol u)
 =V(\boldsymbol a)z^{LT+\sum_ja_j-R}.              \tag{2.2}
\]

The primitive Wronskian coefficient `V(a)` and transverse order
`sum a_j-R` are independent of `T`.  For `a_j=j-1`, the transverse order is
zero while the raw order is `LT`.

The two-object polynomial subresultant calculation is even more literal.
For

\[
 f=z^T,\qquad h=z^{T+d},                            \tag{2.3}
\]

the last nonzero raw subresultant is their gcd `z^T`.  After division by the
gcd the pair is `(1,z^d)`, its resultant is `1`, and its entire primitive
subresultant sequence is independent of `T`.  Hence:

* keep the gcd: its degree is `T` and the contact is explicitly charged;
* remove the gcd: the primitive invariant contains no trace of `T`.

There is no intermediate saving supplied by ordinary subresultants in this
family.

## 3. Counterfamily inside the low-contact exponential-polynomial space

The obstruction is not confined to monomials.  In

\[
 \mathcal E_{m,d}
 =\left\{\sum_{j=0}^{m-1}\sum_{r=0}^{d-1}
 x_{j,r}z^re^{jz}:x_{j,r}\in\mathbf Z\right\},     \tag{3.1}
\]

choose

\[
 L=t,\qquad T=t^3,\qquad m=t,\qquad d=T+1,
 \qquad f_j=z^T e^{jz}\quad(0\le j<t).             \tag{3.2}
\]

These are linearly independent primitive integer exponential polynomials of
coefficient height one.  Their ambient dimension is

\[
 Q=md=t(t^3+1)=t^4+t,
 \qquad {T\over Q}\sim {1\over t},                 \tag{3.3}
\]

so this is exactly a low-contact window of the same powers as the current
`L=t, N=t^3, Q=t^4` construction.  Every object has contact exactly `T`.

With `u_j=e^{jz}`, (0.1) gives

\[
 W(\boldsymbol f)
 =z^{tT}W(1,e^z,\ldots,e^{(t-1)z})
 =\left(\prod_{k=1}^{t-1}k!\right)
   z^{t^4}e^{t(t-1)z/2}.                           \tag{3.4}
\]

Therefore

\[
 \operatorname{ord}_0W(\boldsymbol f)=t^4,
 \qquad \delta_\perp=0,
 \qquad \log|A_\perp|=O(t^2\log t)=o(t^4).        \tag{3.5}
\]

This family already has unit coefficient height, primitive coefficient
vectors, distinct exponential frequencies, and a nonzero Wronskian.  A
transverse arithmetic invariant of subquadratic/exterior size cannot recover
the missing `t^4` common contact.

The same construction works with any independent base tuple `u_j`: multiply
all objects by `z^T`.  Thus subgroup exclusion alone is not enough here;
the functions in (3.2) have distinct frequencies, but share a polynomial
divisor.

## 4. Differential annihilators show where the charge returns

The primitive function `u_j=e^{jz}` has minimal constant-coefficient
annihilator

\[
 D-j.                                               \tag{4.1}
\]

The untrimmed function `f_j=z^T e^{jz}` has minimal annihilator

\[
 (D-j)^{T+1}.                                      \tag{4.2}
\]

For two distinct integer frequencies `i,j`, the commutative symbol
resultants are

\[
 \operatorname{Res}_X(X-i,X-j)=i-j,                \tag{4.3}
\]

\[
 \operatorname{Res}_X((X-i)^{T+1},(X-j)^{T+1})
 =(i-j)^{(T+1)^2}.                                 \tag{4.4}
\]

Primitive reduction makes (4.3) independent of `T`.  Retaining the raw
annihilators makes their orders `T+1`, their joint least common annihilator
order `L(T+1)`, and the resultant multiplicity `(T+1)^2`.  A differential
resultant therefore has the same dichotomy: erase the common-contact layer,
or pay for it through operator order/multiplicity.

Formula (4.4) is only a constant-coefficient model, so it does not classify
all Ore or differential resultants.  It is sufficient to reject the claim
that differential elimination automatically gives a `T`-free arithmetic
certificate while still retaining the `T`-dependent contact.

## 5. Compatibility with the fixed-node primitive quotient program

`DIFFERENTIAL-SUBRESULTANT-QUOTIENT-EXPERIMENT.md` concerns

\[
 q_k(Z)=(D^kP)(Z,c)
\]

for one common polynomial `P` at a fixed node.  Its target is an additive
height bound for the primitive certificate after dividing the derivative
gcd.  The same-`P` syzygies can cancel powers appearing in a generic
resultant, and the finite experiments supporting that target remain valid.

The present no-go says only that the resulting primitive certificate cannot
be promoted, without extra input, to a cross-object bound on the total
Wronskian contact.  If the removed gcd carries order `s`, the exact ledger
must retain `Ls` as in (0.2).  In the fixed-node route this is acceptable only
if a separate theorem bounds the gcd divisor and the final same-`P`
elimination amortizes its cost.

## 6. What a surviving new invariant must do

A viable non-Hilbert-charged invariant cannot be merely primitive under
simultaneous scalar multiplication.  It must add genuinely new information
that forbids or controls the common divisor before taking the quotient.  At
least one of the following is required:

1. a uniform primitivity condition in the local analytic ring, with a
   quantitatively bounded Bezout certificate for the tuple;
2. marked values or jets at another point that bound the common divisor by a
   same-object product-formula ledger;
3. a differential module in which the scalar divisor has bounded conductor
   independently of contact;
4. a same-source syzygy identity coupling the removed divisor to a primitive
   certificate at additive, rather than degree-times-height, cost.

Items 1--3 are absent from the current independent low-contact existence
theorem.  Item 4 is precisely the still-open special structure in the
fixed-node derivative family.

## 7. Reproduction

Run

```powershell
python computations/check_t4_h3_differential_subresultant_transverse_defect.py
```

The checker verifies the common-factor Wronskian identity on exact symbolic
samples, the shifted-monomial formulas and subresultants, the explicit
low-contact exponential-polynomial family, and the differential-annihilator
resultant power law.

