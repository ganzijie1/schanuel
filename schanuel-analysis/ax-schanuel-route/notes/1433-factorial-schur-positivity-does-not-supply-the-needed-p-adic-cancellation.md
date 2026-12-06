# Note 1433: factorial-Schur positivity does not supply the needed p-adic cancellation

## 1. The exact divisibility target

Keep the notation of Note 1430 and put

\[
 Q_D={K_D\over V_D}\in\mathbf Z_{>0},qquad
 \det A_D=\pm {\Psi_D\over Q_D},qquad \Psi_D\in\mathbf Z_{>0}.  \tag{1.1}
\]

The reduced denominator is

\[
 B_D={Q_D\over\gcd(Q_D,\Psi_D)},qquad
 \log B_D=\sum_p[v_p(Q_D)-v_p(\Psi_D)]_+\log p.                  \tag{1.2}
\]

The explicit ledger gives

\[
                  \log Q_D={5\over24}D^4\log D+O(D^4).          \tag{1.3}
\]

To recover a cubic-logarithmic endpoint cost one would need the genuinely
strong simultaneous divisibility statement

\[
 \boxed{
 \log\gcd(Q_D,\Psi_D)=\log Q_D-O(D^3\log D),}                    \tag{1.4}
\]

or equivalently `log B_D=O(D^3 log D)`.  Integrality and positivity of
`Psi_D` say nothing close to (1.4) by themselves.

## 2. Exact p-adic computation without constructing `Psi_D`

For each prime dividing `Q_D`, Note 1430's integer confluent matrix `M_D`
satisfies

\[
                         \det M_D=\pm V_D\Psi_D.                 \tag{2.1}
\]

It is therefore enough to compute `v_p(det M_D)` up to precision
`v_p(K_D)+1`.  This can be done over the discrete valuation ring without
forming the enormous determinant:

1. in the current square block, find the minimum entry valuation `a`;
2. divide the whole block by `p^a`, adding `a` times the block size to the
   determinant valuation;
3. a unit entry now exists, pivot on it and take its Schur complement modulo
   the remaining `p`-adic precision;
4. iterate.

Unit row and column operations preserve determinant valuation.  If the
available precision is exhausted, the resulting lower bound already
exceeds `v_p(K_D)` and is sufficient for (1.2).  The checker validates this
DVR computation against exact integer determinants through `D=6`, then
uses it through `D=8`.

## 3. Exact finite data

The following table is exact, apart from decimal display of logarithms.
`cancel support` lists

\[
             p:\min\{v_p(\Psi_D),v_p(Q_D)\};                    \tag{3.1}
\]

primes not listed contribute no cancellation to the denominator.

| `D` | `N` | `log Q_D` | `log B_D` | `log B_D/log Q_D` | cancel support |
|---:|---:|---:|---:|---:|:---|
| 1 | 3 | 0.693 | 0.693 | 1.000 | none |
| 2 | 6 | 9.470 | 9.470 | 1.000 | none |
| 3 | 10 | 45.226 | 42.741 | 0.945 | `2:2, 3:1` |
| 4 | 15 | 140.485 | 130.546 | 0.929 | `2:8, 3:4` |
| 5 | 21 | 342.885 | 307.439 | 0.897 | `2:26, 3:10, 5:4` |
| 6 | 28 | 716.328 | 649.372 | 0.907 | `2:44, 3:20, 5:9` |
| 7 | 36 | 1341.913 | 1202.484 | 0.896 | `2:84, 3:36, 5:15, 7:9` |
| 8 | 45 | 2318.722 | 2054.768 | 0.886 | `2:157, 3:63, 5:31, 7:17, 19:1` |

The normalization relevant to the proposed cubic bound is

| `D` | `log B_D/(D^4 log D)` | `log B_D/(D^3 log D)` |
|---:|---:|---:|
| 2 | 0.854 | 1.708 |
| 3 | 0.480 | 1.441 |
| 4 | 0.368 | 1.471 |
| 5 | 0.306 | 1.528 |
| 6 | 0.280 | 1.678 |
| 7 | 0.257 | 1.802 |
| 8 | 0.241 | 1.930 |

At this range the quartic normalization is moving toward the explicit
`5/24` constant, while the cubic normalization is increasing rather than
stabilizing.  The cancellation is real but small: at `D=8` it removes only
about `11.4%` of `log Q_D`.

The exact small values also explain why the sheer size of `Psi_D` is
misleading:

\[
 \begin{aligned}
 \Psi_2&=11,\\
 \Psi_3&=2^2\,3\,71\,2383,\\
 \Psi_4&=2^8\,3^4\,127\,677\,48449\,36280337.
 \end{aligned}                                                    \tag{3.2}
\]

Most large prime factors of `Psi_D` do not divide `Q_D` and cancel no
denominator at all.  For example, at `D=3` only the factors `2^2*3` are
useful; `71*2383` are irrelevant to (1.2).

## 4. What tableaux and flagged paths prove

The factorial-Schur tableau formula has the form

\[
 s_\lambda(x|a)=\sum_T\prod_{\alpha\in\lambda}
       \bigl(x_{T(\alpha)}-a_{T(\alpha)+c(\alpha)}\bigr).        \tag{4.1}
\]

The column-crossing lemma and explicit nonzero tableau of Note 1432 show
that every nonzero tableau weight at the staircase specialization has one
sign.  This proves

\[
                              \Psi_D\in\mathbf Z_{>0}.            \tag{4.2}
\]

It does not prove a prime divisor.  A `p`-adic lower bound from (4.1) would
require every surviving tableau/path weight to contain the relevant power
of `p`, or a separate congruence forcing their sum to vanish modulo that
power.  Positivity over the ordered integers prevents ordinary sign
cancellation; it does not prevent or force cancellation modulo `p`.

The standard factorial-Schur vanishing theorem is also not enough.  At its
canonical interpolation nodes it gives either zero or an explicit product
of parameter differences.  The repeated staircase multiset `X_D` in Note
1430 is not such a single vanishing-node specialization for the large
partition `lambda`; the theorem proves the alternant factor and
nonvanishing structure already used in `V_D`, not the near-total
divisibility (1.4) of the residual value.

Likewise, ordinary hook-content and principal-specialization products apply
to different Schur specializations.  The appearance of primes such as
`71`, `2383`, and `36280337` in (3.2) confirms that the present residual is
not an omitted elementary hook product whose factors can simply be matched
against `Q_D`.

Thus the current theorem-level conclusion is negative but limited:

> **Known factorial-Schur positivity, tableau, flagged-path, vanishing, and
> hook-content structures prove integrality and nonvanishing, but do not
> imply the simultaneous p-adic divisibility needed for (1.4).**

This is not a proof that (1.4) is false asymptotically.  The computations
through `D=8` are evidence against it, not a theorem.  A definitive no-go
would require, for example, a positive-density family of primes for which
`v_p(Psi_D)` is too small; a positive result would require a new congruence
or a Smith-normal-form description of the factorial-Schur evaluation map.

## 5. Practical verdict

For the present proof route one must continue to budget the safe

\[
                         \log Q_D=\Theta(D^4\log D)               \tag{5.1}
\]

endpoint cost.  The exact finite data permit replacing it by `log B_D` for
each fixed `D`, but provide no uniform cubic theorem.  The promising next
arithmetic target is not another positivity proof; it is a p-adic/Smith
theorem controlling the residual factorial-Schur evaluation simultaneously
at the primes occurring in `Q_D`.

## 6. Verification

`tools/check-factorial-schur-padic-gap.py`:

* checks exact integer determinants and `Psi_D` through `D=6`;
* validates the DVR valuation algorithm against those determinants;
* computes every prime exponent in the reduced denominator through `D=8`;
* reproduces both tables above and checks that the observed cancellation is
  far short of the amount required to certify a cubic-logarithmic bound.

References for the structural boundary are the factorial-Schur tableau and
vanishing formulas of Molev--Sagan and the standard
Lindstroem--Gessel--Viennot interpretation of flagged Schur functions.
