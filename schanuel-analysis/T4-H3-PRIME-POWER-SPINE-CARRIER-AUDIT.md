# Prime-power spine carrier: a non-total-degree candidate

Date: 2026-11-28

## 0. Verdict

The fixed- and sublinear-total-degree-band carriers are excluded, but that
exclusion does not apply to a sparse collection of tall derivative spines.
Define

\[
 \mathcal P(s)=\{1\}\cup\{p^a:p\text{ prime},\ a\ge1,\ p^a\le s\}
\]

and, in confluent-exponential coordinates, put

\[
 \mathcal S_s=
 \{z^re^{jz}:0\le j,r<s,\ j+r\le s\}
 \cup
 \{z^re^{(s-q)z}:q\in\mathcal P(s),\ 0\le r<s\}.       \tag{0.1}
\]

This is an integral carrier in the original variables because

\[
 z^re^{jz}=z^r(1+y)^j.                                  \tag{0.2}
\]

Exact HNF calculations give endpoint grade one for every tested
\(3\le s\le13\). At \(s=13\), the spines \(q=7\) and \(q=1\) contain the
pair

\[
 (j,r)=(6,8),\qquad (12,2),                              \tag{0.3}
\]

and these two channels alone repair the old grade-49 class. Since no single
next-band channel repairs it, (0.3) has minimum possible cardinality.

The carrier genuinely escapes the hypothesis of the total-degree bandwidth
lower bound: the \(q=1\) spine contains \((j,r)=(s-1,s-1)\), of total degree
\(2s-2\). It would require linear total-degree bandwidth, even though the
number of added spines is only \(O(s/\log s)\).

The finite evidence does **not** prove the all-\(s\) grade theorem. More
importantly, the later full-square dual-capacity theorem applies to every
subset of the square, including this spine carrier, and rules out the
required \(o(s^2)\) height bound at contact \(N=\lfloor s^2/2\rfloor\).
The construction survives only as a sparse finite-place grade-repair tool,
not as the missing Archimedean carrier.

```text
PRIME_POWER_SPINE_GRADE_s3_TO_s13:          ONE
S13_MINIMAL_TWO_CHANNEL_PAIR:                (6,8)+(12,2)
TOTAL_DEGREE_SUBLINEAR_BAND_OBSTRUCTION:     NOT_APPLICABLE
ALL_s_GRADE_ONE:                             OPEN
SUBQUADRATIC_HEIGHT_AT_HALF_CONTACT:         IMPOSSIBLE_BY_FULL_SQUARE_DUAL
SCHANUEL_PROVED:                             FALSE
```

## 1. Why these are the p-typical channels

For a fixed prime \(p\), each selected distance is \(q=p^a\), and the spine
node is exactly \(j=s-q\). Thus the endpoint is obtained from that node by
the p-typical shift

\[
 E_q=\exp(qD)=1+qT_q,
 \qquad T_q={E_q-1\over q}.                            \tag{1.1}
\]

Both changes of coordinate

\[
 T_q={\exp(qD)-1\over q},\qquad
 D={\log(1+qT_q)\over q}                              \tag{1.2}
\]

are unitriangular over \(\mathbf Z_p\). The choice (0.1) therefore places a
complete allowed-height derivative jet precisely at every prime-power step
where the endpoint can carry higher p-adic Bockstein data. This is a support
selection rule, not a claim that (1.2) alone proves saturation: only the first
\(s\) derivatives are available at a spine, while the contact order is
\(N=\lfloor s^2/2\rfloor\).

At \(s=13,p=7\), the explicit dual certificate has order \(7^2\). The node
\(s-7=6\) contributes the missing channel \((6,8)\). Exact quotient-lattice
membership shows that it must be paired with another channel; the adjacent
spine \(s-1=12\) supplies \((12,2)\). This is the first direct match between
the higher Bockstein certificate and a sparse support repair.

## 2. Size and the hierarchy of lower bounds

The base in (0.1) has

\[
 {s^2+3s-2\over2}=N+O(s)                              \tag{2.1}
\]

columns. The number of prime powers up to \(s\) is

\[
 \pi(s)+O(\sqrt{s}\log s)=O(s/\log s),                 \tag{2.2}
\]

so, after overlaps are removed,

\[
 |\mathcal S_s|=N+O(s^2/\log s).                       \tag{2.3}
\]

Thus the extra dimension is subquadratic. The support is not
contained in any carrier

\[
 j+r\le s-1+w(s),\qquad w(s)=o(s),                     \tag{2.4}
\]

because of \((s-1,s-1)\). The earlier potential obstruction for sublinear
**total-degree bandwidth** therefore cannot be invoked against (0.1).

This distinction does not rescue the carrier. The later full-square witness
constructs one degree-`N-1` polynomial satisfying

\[
 \max_{0\le j,r<s}|P^{(r)}(j)/P(s)|
 \le \exp(-0.1s^2+O(s\log s)).
\]

It controls every jet in the square, hence also every column of the subset
`S_s`. Deleting columns can only reduce the number of terms in the exact dual
identity. Therefore every normalized relation supported on (0.1) satisfies

\[
 \log H\ge0.1s^2-O(s\log s).                         \tag{2.5}
\]

Tall spines invalidate the earlier narrow-band witness, but not the stronger
full-square witness.

## 3. Exact finite arithmetic

Let \(A_s\) have the first \(N\) jets of the columns in (0.1), and let

\[
 b_s=(s^h)_{0\le h<N}.                                \tag{3.1}
\]

The endpoint grade is the order of \(b_s\) in the torsion part of
\(\mathbf Z^N/A_s\mathbf Z^{|\mathcal S_s|}\). Row-HNF gives

| \(s\) | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| grade | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

The same exact quotient calculation at \(s=13\) gives

\[
 b_{13}\in
 L_{13}+\mathbf Z a_{6,8}+\mathbf Z a_{12,2},          \tag{3.2}
\]

where \(L_{13}\) is the old width-one lattice. Neither added column alone
works, by the complete single-column audit already recorded for that lattice.

In Fitting/Pluecker language, (3.2) says that these two contractions generate
the marked unit ideal in the old local quotient. A recursive construction
must propagate the oriented primitive Pluecker class: the scalar grade alone
does not identify which two contractions cancel.

## 4. Attained heights

For the small ranks below, the checker computes one integral lift by HNF,
LLL-reduces the exact kernel, and performs nearest-plane coordinate descent.
These are certified upper bounds, not proven minima.

| \(s\) | columns | attained \(H\) | \(\log H/s^2\) |
|---:|---:|---:|---:|
| 3 | 9 | 1 | 0.000000000 |
| 4 | 16 | 6 | 0.111984967 |
| 5 | 25 | 13 | 0.102597974 |
| 6 | 36 | 505 | 0.172904401 |
| 7 | 49 | 3840 | 0.168433217 |
| 8 | 63 | 367130 | 0.200210489 |

Additional exploratory runs gave ratios about \(0.20487\) at \(s=9\) and
\(0.21929\) at \(s=10\). This is better than the tested one-spine and
near-square prime-weight alternatives, but it is not evidence for a zero
limit by itself. Conversion from (0.2) to the monomial \(y\)-basis changes
logarithmic height by only \(O(s)\).

## 5. Remaining finite-place theorem

The candidate reduces the finite and Archimedean tasks to the following
same-object statement.

**Prime-power spine theorem.** For every \(s\), let \(L_s^{\rm pp}\) be the
integer jet lattice generated by (0.1). Then

\[
 b_s\in L_s^{\rm pp}                                  \tag{5.1}
\]

The finite part (5.1) should be attacked prime by prime with the complete
valuated Fitting/Pluecker state and the coordinates (1.2). It may be reusable
inside a future non-scalar or low-contact architecture.

A proof of (5.1) would close a useful local saturation statement, but cannot
provide the old integer-height inequality because (2.5) forbids it. The
present report proves neither the all-`s` grade theorem nor Schanuel's
conjecture.

## 6. Reproduction

Run

```powershell
python computations/check_t4_h3_prime_power_spine_carrier.py
```

The checker uses one HNF at a time, verifies grade one through \(s=13\),
checks the exact two-channel repair, and verifies the displayed attained
heights through \(s=8\).
