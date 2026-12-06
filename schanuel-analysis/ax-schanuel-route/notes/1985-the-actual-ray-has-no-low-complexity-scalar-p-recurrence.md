# Note 1985. The actual ray has no low-complexity scalar P-recurrence

## 1. Exact sequence on the endpoint ray

On the actual ray

\[
 n=4N,\qquad K=66N,\qquad B=118N,
\]

put

\[
 D=B-n=114N,\qquad A=K-n+1=62N+1.
\]

The endpoint defect polynomial from Note 1982 is

\[
 f_N(z)=\sum_{r=0}^{4N}w_{N,r}z^r,
 \qquad
 w_{N,r}=(-1)^r{\binom{4N}{r}^2(1+r/(114N))\over(62N+1)_r}.
                                                               \tag{1.1}
\]

Write \(\theta=z\,d/dz\).  The determinant whose positivity is needed is

\[
 \boxed{H_4(N)=
 \det[\theta^{i+j}f_N(1)]_{0\leq i,j<4}.}                    \tag{1.2}
\]

The positive ground term is

\[
 G_4(N)=\Delta(0,1,2,3)^2\prod_{r=0}^3w_{N,r}>0.             \tag{1.3}
\]

Thus we test both the raw sequence \(H_4(N)\) and the sign-equivalent
normalized sequence \(R_4(N)=H_4(N)/G_4(N)\).

## 2. Modular generation is exact

For a prime \(p\) avoiding the displayed denominators, the weights are
generated without factorials by

\[
 {w_{N,r+1}\over w_{N,r}}=
 -{(4N-r)^2(114N+r+1)\over
 (r+1)^2(114N+r)(62N+1+r)}.                                  \tag{2.1}
\]

The seven moments

\[
 \mu_s(N)=\sum_{r=0}^{4N}w_{N,r}r^s,
 \qquad 0\leq s\leq6,                                      \tag{2.2}
\]

then give \(H_4(N)=\det[\mu_{i+j}(N)]\) exactly in \(\mathbf F_p\).
No floating-point approximation or asymptotic truncation enters this test.

## 3. The scalar P-recursive ansatz

For order at most \(q\) and polynomial degree at most \(e\), consider

\[
 \sum_{j=0}^{q}P_j(N)a_{N+j}=0,
 \qquad \deg P_j\leq e.                                     \tag{3.1}
\]

There are \((q+1)(e+1)\) unknown scalar coefficients.  For fixed sample
values of \(N\), (3.1) is a homogeneous linear system whose columns are

\[
 N^d a_{N+j},\qquad0\leq j\leq q,\quad0\leq d\leq e.        \tag{3.2}
\]

We computed this matrix for

\[
 \boxed{q=15,\qquad e=30,\qquad496\text{ columns}.}          \tag{3.3}
\]

Two differently placed windows were tested:

\[
 N=1,\ldots,504,
 \qquad
 N=101,\ldots,604.                                           \tag{3.4}
\]

For each of the primes \(1000003\) and \(1000033\), and for each of
\(a_N=H_4(N)\) and \(a_N=R_4(N)\), all four matrices have rank

\[
 \boxed{496.}                                                 \tag{3.5}
\]

Because every smaller order/degree ansatz is a subset of these columns,
the same calculation excludes every box

\[
 q\leq15,\qquad e\leq30                                    \tag{3.6}
\]

on either sample window.  Reduction modulo just one of these primes already
excludes a rational-coefficient relation on that window: after clearing
coefficient denominators, a primitive integer relation cannot reduce to the
zero coefficient vector modulo a prime.  The second prime is an independent
transcription and arithmetic check.

## 4. What this rules out, and what it does not

This is a quantitative low-complexity no-go.  It says that the most direct
plan

\[
 \text{one scalar recurrence}
 +\text{ finitely many initial values}
 +\text{ coefficientwise-positive induction}
\]

does not occur at order at most 15 and coefficient degree at most 30, even
after removal of the natural ground hypergeometric factor.

It does **not** prove that \(H_4(N)\) is non-holonomic, nor does it exclude:

1. a substantially larger scalar recurrence;
2. a recurrence valid only after the tested windows;
3. a low-dimensional *coupled* contiguous system with auxiliary minors;
4. a recurrence after a less obvious gauge transformation;
5. the two-saddle analytic estimate isolated in Note 1980.

The useful conclusion is strategic.  Blind guessing of a short scalar
P-recurrence should stop here.  The next computational-algebra target should
be a coupled creative-telescoping system retaining the seven moments or the
four Andreief columns.  Such a system may preserve total positivity even
when its scalar elimination has very high order and degree.

## 5. Reproducibility

Run

```text
python tools/check-note1985-h4-p-recursive-no-go.py
```

The checker regenerates both sequences from (2.1), constructs all four
rank tests, and requires full rank in the \((15,30)\) box.
