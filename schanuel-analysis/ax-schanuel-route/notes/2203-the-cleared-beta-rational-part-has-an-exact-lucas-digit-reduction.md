# Note 2203. The cleared beta rational part has an exact Lucas digit reduction

## 1. Legendre and Delannoy coefficients

Write

\[
 I_n=A_nS+B_n,qquad A_n=P_n(3).
\]

The integers \(A_n\) are the central Delannoy numbers.  They satisfy the
Lucas congruence

\[
 \boxed{
 A_n\equiv\prod_jA_{n_j}\pmod p}                     \tag{1.1}
\]

when \(n=\sum_jn_jp^j\).  This follows directly from the binomial sum for
the central Delannoy numbers and Lucas's theorem.

The rational part has the exact convolution

\[
 \boxed{
 B_n=-2\sum_{r=1}^n\frac{A_{r-1}A_{n-r}}r.}          \tag{1.2}

\]

It is the standard polynomial part in
\(2Q_n(3)=P_n(3)\log2+B_n\).

## 2. Digit reduction

Let \(p\) be odd, let

\[
 q=p^e\le M<p^{e+1},qquad D_M=\operatorname{lcm}(1,\ldots,M),
\]

and write

\[
 n=aq+b,qquad0\le b<q,quad0\le n\le M.             \tag{2.1}
\]

Then \(a<p\), and

\[
 \boxed{
 D_MB_n\equiv\frac{D_M}{q}\,A_bB_a\pmod p.}         \tag{2.2}
\]

The quotient \(D_M/q\) is a \(p\)-adic unit, and the denominator of
\(B_a\) is prime to \(p\), so the right side is well-defined.

To prove (2.2), multiply (1.2) by \(D_M\).  Modulo \(p\), every term
vanishes except \(r=uq\), \(1\le u\le a\).  Lucas gives

\[
 A_{uq-1}\equiv A_{u-1},qquad
 A_{n-uq}\equiv A_bA_{a-u}.                           \tag{2.3}
\]

Since \(u<p\), division by \(u\) is legal, and the surviving sum is
exactly \((D_M/q)A_bB_a\).

Also, if \(e\ge1\),

\[
 D_MA_n\equiv0\pmod p,                               \tag{2.4}
\]

so the logarithmic coefficient disappears and the entire cleared entry
reduces to the scalar in (2.2).

## 3. Matrix meaning

For column \(j\) of the rectangular block in Note 2202 take

\[
 M_j=n_0+m-1+j,qquad q_j=p^{\lfloor\log_pM_j\rfloor}.
\]

Within every interval where \(q_j=q\), the reduced column entries split
as

\[
 \text{unit}_j\cdot
 A_{(n_0+i+j)\bmod q}\,
 B_{\lfloor(n_0+i+j)/q\rfloor}.                       \tag{3.1}

\]

This is the exact low-digit/high-digit factorization behind the rank
staircases found in Note 2202.  It turns ODBS into a finite combinatorial
rank theorem for overlapping digit windows; the analytic period \(S\)
has disappeared completely at primes below the lcm endpoint.

The remaining theorem is to show that the union of the digit windows for
\(m\le M_j<3m\) spans \(m\) rows.  Equation (3.1) is the all-order
arithmetic reduction needed for such a proof, but that final rank count is
not yet supplied here.

## 4. Verification

Run

```text
python tools/check-note2203-beta-digit-reduction.py
```

The checker verifies (2.2) exactly for every odd prime \(p\le M\le60\)
and every \(0\le n\le M\).
