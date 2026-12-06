# Note 1835. Divided powers turn multiplicity into carry-free digit lifting

## 1. The correct algebra modulo a prime

Ordinary monomials hide the factorial filtration of Notes 1831--1834.
Over \(\mathbf F_p\), use the abstract divided-power algebra with basis
\((e_n)_{n\geq0}\) and multiplication

\[
 e_a e_b={a+b\choose a}e_{a+b}.                  \tag{1.1}
\]

Lucas' theorem gives the exact dichotomy

\[
 e_a e_b\ne0
 \quad\Longleftrightarrow\quad
 \text{the base-\(p\) addition of \(a\) and \(b\) is carry-free}.
                                                            \tag{1.2}
\]

Thus a lost pivot at one multiplicity is not mysterious: it is a carry.
The next Bockstein layer records how far that carry can be lifted.

## 2. Digit decomposition

Put \(x_r=e_{p^r}\).  If

\[
 n=\sum_{r\geq0}n_rp^r,\qquad 0\leq n_r<p,
\]

then repeated use of (1.1) and Lucas' theorem yields

\[
 x_r^p=0,
 \qquad
 e_n=\left(\prod_r n_r!\right)^{-1}
       \prod_r x_r^{n_r}.                         \tag{2.1}
\]

Consequently

\[
 \Gamma_{\mathbf F_p}\simeq
 \bigotimes_{r\geq0}\mathbf F_p[x_r]/(x_r^p)     \tag{2.2}
\]

as a graded algebra.  Formula (2.2) is the precise multi-level
decomposition suggested by theta lifting: level \(r\) handles the
\(p^r\)-digit, and a repeated-root block is crossed one digit at a time.

## 3. Application to the mixed exponential--logarithmic columns

Retain

\[
 U=e^{2t}-1,\qquad V=-\log(1-t),
\]

and normalize the column \(U^iV^j\) by \(i!j!\).  In derivative-jet
coordinates its first nonzero entry occurs in row \(i+j\), where it is

\[
 2^i {i+j\choose i}.                              \tag{3.1}
\]

For odd \(p\), the factor \(2^i\) is a unit.  Therefore the initial
pivot of the normalized column is a \(p\)-adic unit exactly when the
addition \(i+j\) is carry-free in base \(p\).  This is the same carry
criterion as (1.2).  Since both substitutions have unit linear term at
odd \(p\), they are triangular divided-power coordinate changes; they
do not alter the digit-level obstruction.

The prime \(2\) is genuinely different: the linear term of \(U\) is
not a unit.  It cannot be folded into the odd-prime argument, matching
the anomalous \(2\)-primary behavior already observed in Note 1833.

## 4. What this proves about the proposed multi-level lift

The preceding identities prove three structural facts.

1. Multiplicity loss modulo an odd prime is organized by base-\(p\)
   carries, rather than by total degree alone.
2. The levels are finite truncated-polynomial factors, so a multi-level
   lift must process digits \(1,p,p^2,\ldots\), not merely repeat the
   same mod-\(p\) rank argument.
3. Any unit Ferrers determinant must admit a pivot matching whose
   digit additions are carry-free after the preceding levels have been
   eliminated.

This explains why ordinary rational nonvanishing did not control the
Smith exponents, and why the local failures in Note 1831 appear only at
higher Bockstein depth.

## 5. The remaining theorem is a carry-lift matching statement

For a relevant Ferrers row set and a minimum factorial-weight column
set, form the bipartite pivot graph at digit level \(r\): an edge means
that the corresponding normalized coefficient is a unit after all
lower digit levels have been eliminated.  What is still needed is:

> **Carry-lift matching theorem (open here).**  At every odd prime and
> every digit level required by the jet truncation, the residual
> Ferrers graph has a full matching; moreover adjoining the inverse
> target does not lower the total factorial-plus-residual valuation.

Hall's condition for this graph would produce the unit normalized basis
required in Note 1834.  The digit decomposition proves the local shape
of the graph, but it does **not** by itself prove Hall's condition.  In
particular, it would be circular to infer a full matching merely from
the already-known nonzero determinant over \(\mathbf Q\).

## 6. Exact audit

The checker verifies (1.1)--(2.1), the Lucas carry criterion, and the
mixed leading coefficient (3.1) for several primes and finite ranges.
It also checks directly that the odd-prime unit criterion agrees with
carry-freeness.

```text
python tools/check-divided-power-carry-lifting.py
```

The audit is finite; the displayed identities follow in general from
Lucas' theorem and the leading terms of \(U,V\).

The companion Lean source states the two arithmetic identities directly
against Mathlib's Lucas theorem and factorial/binomial library:

```text
cd lean_checks
lake env lean DividedPowerCarryCheck.lean
```

In the present Windows run, the missing Lucas dependency was built
successfully, but the project loader then stalled before returning a
result for this file.  Thus `DividedPowerCarryCheck.lean` is a prepared
formalization target, not yet counted as a completed Lean certificate.
