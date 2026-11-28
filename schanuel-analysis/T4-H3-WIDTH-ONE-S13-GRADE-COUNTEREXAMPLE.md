# Width-one carrier: the exact `s=13` endpoint counterexample

Date: 2026-11-28

## 0. Verdict

Put

\[
 \mathcal C_s=\langle z^r y^k:0\le r,k<s,\ k+r\le s\rangle_{\mathbf Z},
 \qquad N=\lfloor s^2/2\rfloor,
\]

and let the coefficient of the separate marker \(y^s\) be one.  The
width-one conjecture that this marked contact problem has endpoint grade one
for every \(s\) is false.  Exact row-HNF arithmetic gives

\[
 \boxed{g_{13}=49}.                                           \tag{0.1}
\]

Thus no polynomial

\[
 y^{13}+\sum_{k+r\le13}c_{k,r}z^ry^k,
 \qquad c_{k,r}\in\mathbf Z,
\]

has contact order \(N=84\) on \(y=e^z-1\).  Multiplying the marker by
\(49\) is both necessary and sufficient.

Adding the complete next antidiagonal restores primitivity:

\[
 \operatorname{grade}\langle z^ry^k:k+r\le14,\ k,r<13\rangle=1. \tag{0.2}
\]

No single column on \(k+r=14\) restores grade one.  Consequently the
minimum bandwidth at \(s=13\) is exactly two, and at least two channels of
the second added antidiagonal are necessary.  The minimum number of such
channels was not determined.

```text
WIDTH_ONE_GRADE_s13:                         49
WIDTH_ONE_ALL_s_GRADE_ONE:                   FALSE
MINIMUM_REPAIR_BANDWIDTH_s13:                2
SINGLE_COLUMN_REPAIR_IN_SECOND_BAND_s13:     NONE
FULL_SECOND_BAND_GRADE_s13:                  1
SCHANUEL_PROVED:                             FALSE
```

## 1. Equivalent confluent-exponential lattice

For fixed \(r\), the substitution

\[
 y^k=(e^z-1)^k
\]

is an integral unitriangular change between the columns \(z^ry^k\) and
\(z^re^{jz}\).  The carrier is therefore equivalent to the columns

\[
 a_{j,r}(h)=(h)_rj^{h-r},
 \quad 0\le j,r<13,\quad j+r\le13,\quad 0\le h<84.             \tag{1.1}
\]

The lower exponential terms already present in \(y^{13}\) belong to this
lattice, so the marked class is equivalently

\[
 b(h)=13^h.                                                   \tag{1.2}
\]

If \(A\) has the columns (1.1), then (0.1) is the exact statement

\[
 49b\in A\mathbf Z^{103},\qquad b\notin A\mathbf Z^{103}.     \tag{1.3}
\]

It was computed from the denominators of \(H^{-T}b\), where the rows of
\(H\) are a row-HNF basis of \(A^T\).  This is an order computation in the
actual integral cokernel, not a rank test over a field.

## 2. Short finite certificate for the lower bound

There is a particularly transparent higher-Bockstein certificate.  Set

\[
 M=7^{10}=282475249.
\]

The checker contains an explicit vector \(\ell\in(\mathbf Z/M)^{84}\)
and verifies

\[
 \ell^Ta_{j,r}\equiv0\pmod M
 \quad(j+r\le13),                                             \tag{2.1}
\]

whereas

\[
 \ell^Tb\equiv46118408=8\cdot7^8\pmod {7^{10}}.              \tag{2.2}
\]

The character induced by \(\ell\) sends the endpoint class to an element
of exact order \(7^2=49\).  Hence the endpoint grade is divisible by 49.
The HNF inclusion \(49b\in A\mathbf Z^{103}\) supplies the matching upper
bound.

This obstruction cannot be detected modulo a prime.  More generally:

* if \(p\le s\), then with \(j\equiv s\pmod p\), \(0\le j<s\), one has
  \(s^h\equiv j^h\pmod p\), and the latter is already the \((j,0)\)
  carrier column;
* if \(p>s\), choose any \(N\) prefix-closed confluent columns.  Their
  confluent Vandermonde determinant is a product of factorials below \(p\)
  and node differences of absolute value below \(p\), hence is a
  \(p\)-adic unit.

Therefore every possible prime divisor of a width-one grade is at most
\(s\), but the endpoint always passes the first mod-\(p\) test.  The
\(s=13\) failure is genuinely a higher \(7\)-power saturation defect; this
explains why modular rank scans alone incorrectly suggest primitivity.

## 3. The next antidiagonal

The second added band consists of the eleven columns

\[
 z^ry^k,\qquad k+r=14,\qquad 2\le k\le12.
\]

For each one separately, the checker solves the exact affine congruence in
the HNF quotient and finds no multiplier that sends its class to the marked
class.  With all eleven columns present, a fresh exact HNF computation gives
grade one.  Thus

\[
 2\le m_{13}^{\min}\le11,                                    \tag{3.1}
\]

where \(m_{13}^{\min}\) is the minimum number of second-band columns needed
after the complete width-one carrier.

This changes the proposed all-\(s\) proof target: a fixed one-band carrier
cannot work.  Any recursive carrier theorem must either permit adaptive
bandwidth, prove that width two suffices for every \(s\), or propagate the
missing \(p\)-power Fitting data and add only the channels that kill it.

## 4. Reproduction

Run

```powershell
python computations/check_t4_h3_width_one_s13_counterexample.py
```

The checker performs the exact grade computations, verifies the explicit
modulo-\(7^{10}\) dual certificate, audits every single second-band column,
and verifies the complete width-two repair.
