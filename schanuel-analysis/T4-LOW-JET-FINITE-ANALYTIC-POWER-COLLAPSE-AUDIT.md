# Low-jet finite/analytic attachment: exact power-collapse audit

Date: 2026-11-28

## 0. Verdict

There is a literal finite/analytic attachment on the first `r` coefficients
of each high-precision channel.  It is stronger than mere Wronskian
nonvanishing: its determinant is explicit.  It also proves that this
particular attachment cannot create the missing gain.

Let

```text
f(z)=P(z,e^z),       ord_0 f=nu,       n=2r,
T=nu-2r+1,           I=f^(nu)(0) in Z\{0}.            (0.1)
```

For `Q_h=D^hP`, apply `D^r`, substitute `z=log(1+X)`, divide by
`X^(T-r)`, and split the result into the clean block of degrees `<r` and
the deep block `X^r E_h`.  Retain only degrees `0,...,r-1` of `E_h` and of
the clean block.  The resulting `n x n` coefficient matrix `A_low` is block
anti-triangular and

```text
det A_low
 = I^n / product_(h=0)^(n-1)(nu-r-h)!.               (0.2)
```

Hasse translation from zero to a selected prime has determinant one on
these degree-`<r` polynomials.  Restoring the removed powers with
`M_T(p)` and `M_(T-r)(p)` gives an integral finite owner after the common
clearing `F_L=nu!`, with

```text
v_p(det A_fin,low)=2rT-r^2                           (0.3)
```

when `p` avoids the cleared low determinant.  Thus the low-jet packet has
the same exact selected-prime depth and attaches to the same repeated actual
T2 lines as the full-tail packet.

However, after the explicit rational transition in (0.2), its analytic
exterior is exactly `I^n`, the `n`-th power of one nonzero integer.  The
Roy/Cauchy estimate on this coordinate is just the individual inequality

```text
1<=|I|<=nu! rho^(-nu) exp(-U).                       (0.4)
```

raised to the `n`-th power.  The selected factor `p^(2rT-r^2)` occurs at
infinity in the determinant of the same multiplication matrices and
cancels by the product formula.  Hence this low-origin coordinate supplies
no new rank amplification beyond the Cauchy integrality boundary.

```text
LOW-JET TWO-CHANNEL FULL RANK:                       PROVED
EXACT LOW-JET DETERMINANT FORMULA:                   PROVED
SELECTED-PRIME DEPTH 2rT-r^2:                        PROVED
ACTUAL REPEATED-T2-LINE ATTACHMENT:                  PROVED
FINITE/ANALYTIC PLUECKER TRANSITION:                 EXPLICIT
TRANSITION-NORMALIZED EXTERIOR:                      I^(2r)
NEW GAIN BEYOND INDIVIDUAL CAUCHY INTEGRALITY:       FALSE
NONORIGIN WRONSKIAN/T4 ROUTE RULED OUT:               FALSE
SCHANUEL PROVED:                                     FALSE
```

## 1. Anti-triangular coefficient identity

Write `f(z)=a_nu z^nu+...`, so `I=nu! a_nu`.  For `0<=h<n`, the analytic
series before the clean/deep split is

```text
b_h(X)=X^(-(T-r)) f^(r+h)(log(1+X)).                 (1.1)
```

Its first nonzero term has degree

```text
nu-r-h-(T-r)=n-1-h                                  (1.2)
```

and coefficient

```text
c_h=I/(nu-r-h)!.                                     (1.3)
```

For `h<r`, (1.2) is at least `r`, so `b_h=X^rE_h` and the first nonzero
coefficient of `E_h` has degree `r-1-h`.  For `h>=r`, the clean truncation
has first nonzero degree `n-1-h`.  Both `r x r` diagonal blocks are
anti-triangular.  The two reversal signs multiply to one, proving (0.2).
All coefficients used here occur below precision `L=nu+1`, so the truncated
logarithm agrees literally with the analytic substitution.

This is a same-object statement.  No generic choice of a complex evaluation
point and no lower bound for a Wronskian value is involved.

## 2. Finite owner on low jets

Let `U_p` be Hasse translation on `Poly_(<r)`.  It is upper unitriangular.
Let `M_a(p)` be multiplication by `X^a` on length-`r` Hasse jets.  Then

```text
det U_p=1,       det M_a(p)=p^(ar).                  (2.1)
```

Therefore

```text
A_fin,low
 =diag(M_T(p),M_(T-r)(p)) diag(U_p,U_p) F_L A_low   (2.2)
```

is integral and has the valuation in (0.3) whenever
`p` is a unit on `F_L A_low`.  Every integral full-rank matrix attaches to
the direct sum of `n` copies of the actual `B=5` primitive T2 line.  Its
pullback Gram is `q_* A_fin,low^t A_fin,low`, and the complete bottom return
is `delta_* A_fin,low`.  Thus no finite or endpoint rank is missing.

## 3. Why the gain collapses

Multiplying (0.2) by the displayed factorials gives

```text
det A_low product_(h=0)^(n-1)(nu-r-h)! = I^n.       (3.1)
```

Consequently the primitive analytic datum in this chart is not `n`
independent arithmetic small values.  It is one integer repeated in a power.
The product formula for (3.1) is the `n`-fold product formula for `I`; it
cannot be stronger than (0.4).  Likewise the determinant of (2.2) contains
the positive real factor `p^(2rT-r^2)`.  Its finite divisibility is not a
surplus unless another literal comparison removes that real factor while
retaining the Roy estimate.

This does not invalidate the nonorigin analytic Hankel-Wronskian.  That
Wronskian is nonzero and Roy-small, but its transition to the finite T4/T2
determinant remains the active Pluecker/metric comparison.  The present
result only closes and rejects the tempting low-origin shortcut.

## 4. Reproduction

Run

```powershell
python computations/check_t4_low_jet_finite_analytic_power_collapse.py
```

The checker verifies (0.2)--(0.3), integrality, Hasse translation, the
actual repeated-line commuting square, and the exact `I^(2r)` collapse on
three independent finite packets.
