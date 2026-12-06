# Note 2205. One threshold window does not prove odd-prime beta saturation

## 1. The valid local window

Let \(p\) be odd and let \(q\) be a power of \(p\) with
\(m\le q\le2m\).  Selecting the \(m\) columns beginning at \(q-m\),
Note 2203's digit formula gives, after unit column scalings, the matrix

\[
 \mathbf1_{i+c\ge m-1}A_{i+c-(m-1)}B_1.              \tag{1.1}

\]

It is anti-triangular with anti-diagonal \(A_0B_1=-2\ne0\pmod p\).
Thus this local window is an unconditional full-rank certificate whenever
the next \(p\)-power lies in \([m,2m]\).

## 2. The tempting extension fails

Two natural attempts outside that range were tested:

1. if \(2m<q\le3m\), take the first \(m-1\) columns and the first column
   crossing the threshold \(q\);
2. if \(q>3m\), take the first \(m\) columns inside the stable digit
   interval.

Even after allowing every specialization \(S\in\mathbf F_p\), these
choices fail in many small cases, including

\[
 (m,p)=(8,5),(8,7),(9,5),(12,3),(13,3),(30,3).       \tag{2.1}

\]

The full width-\(2m\) matrix is nevertheless of full rank in the ranges
of Note 2202; it uses a more complicated union of digit windows.  Hence
the valid anti-triangular lemma of Section 1 is only one induction block,
not the complete ODBS proof.

## 3. Correct remaining task

An all-order proof must track the rank contribution of every interval on
which \(v_p(D_M)\) is constant, and glue adjacent intervals using the
low/high digit factorization

\[
 A_{n\bmod p^e}B_{\lfloor n/p^e\rfloor}.              \tag{3.1}

\]

The overlap can have deficiency greater than one because some
\(B_a\pmod p\) vanish; for example \(B_{p-1}\equiv0\pmod p\), with
additional zeros at some primes.  Any proof assuming all high-digit
coefficients nonzero is therefore invalid.

Run

```text
python tools/scan-note2205-explicit-odd-prime-windows.py
```

The script records the counterexamples to the one-threshold selection.
