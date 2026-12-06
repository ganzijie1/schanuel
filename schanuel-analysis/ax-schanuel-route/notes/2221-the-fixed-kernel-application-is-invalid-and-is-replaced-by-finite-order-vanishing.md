# Note 2221. The fixed-kernel application is invalid and is replaced by finite-order vanishing

## 1. Audit of Note 2215

The rank lemma of Note 2215, Section 1, is valid.  Its proposed
application is not.  If \(c_P\) is the coefficient vector of a polynomial
\(P\) and \(P(a)=0\), only the value row is known to kill \(c_P\).
Derivative rows generally do not.

For example, take \(P(X)=X-a\).  In the basis \((1,X)\),

\[
 c_P=(-a,1)^t,qquad (1,a)c_P=0,qquad(0,1)c_P=1.    \tag{1.1}
\]

Thus a matrix containing the derivative row cannot have \(c_P\) in its
kernel.  Generic labelled complement rows fail for the same reason.
Consequently the fixed-kernel propagation and monodromy exit of Notes
2215--2216 do not presently follow from BPP.

## 2. The correct finite-order alternative

Assume that a nonzero \(P\in\mathbf Q[X_1,\ldots,X_n]\) satisfies
\(P(a)=0\).  Let \(r\ge1\) be the least total Taylor degree for which the
homogeneous part \(P_r\) at \(a\) is nonzero.  Since a nonzero homogeneous
polynomial cannot vanish on all of \(\mathbf Q^n\), choose
\(v\in\mathbf Z^n\) with

\[
 \varepsilon_r=\frac1{r!}D_v^rP(a)\ne0.             \tag{2.1}
\]

On the line \(a+zv\), write

\[
 P(a+zv)=\varepsilon_rz^r+\sum_{q>r}\varepsilon_qz^q.
                                                               \tag{2.2}
\]

For \(0\le i,j<m\), use the columns \(z^jP(a+zv)\) and the coefficient
rows \([z^{r+i}]\).  Their matrix is

\[
 F^{(r)}_{i,j}=[z^{r+i-j}]P(a+zv).                  \tag{2.3}
\]

It is lower triangular: if \(j>i\), then \(r+i-j<r\), so the entry is
zero by minimality of \(r\); on the diagonal it equals
\(\varepsilon_r\).  Hence

\[
 \boxed{\det F^{(r)}=\varepsilon_r^m.}              \tag{2.4}
\]

Translation from \(z^jP(a+zv)\) back to global multiplier columns is
unitriangular, as in Note 2134.  The global columns are rational
polynomial multiples of the original rational polynomial \(P\); the
transcendental point \(a\) occurs only in the analytic evaluation.

## 3. Proposed contradiction at the first nonzero order

The corrected global step should use the nested factor-preserving
completion of Notes 2136, 2163, 2186, and 2187:

1. prescribe the shifted Ferrers block \(F^{(r)}\);
2. inside its saturated kernel place the labelled beta packet of
   Note 2220;
3. complete by the ordinary labelled interpolation quotient.

If the required columns are integral/algebraic columns of the original
interpolation module, the resulting determinant has the exact form

\[
 \Delta_H=\varepsilon_r^m\,\det Z(\log2)\,\det D_H. \tag{3.1}
\]

The three factors on the right are nonzero: (2.1), positivity of the
beta Hankel determinant, and the quotient completion.  On the other hand,
BPP supplies a strict \(-\eta m^2\) all-place term, while the fixed
number \(\varepsilon_r\) costs only \(O(m)\).  The product formula would
force \(\Delta_H=0\), a contradiction.

This would show that no first nonzero Taylor order \(r\) exists, hence
that \(P\) is the zero polynomial.

## 4. The new exact gate

Equation (3.1) is not yet licensed merely by abstract completion over
\(\mathbf C\).  The preimage columns must belong to the algebraic
interpolation lattice before the analytic logarithmic rewrite, and their
common denominator and all-embedding height must be within the already
declared ledger.

Call this statement **algebraic shifted-Ferrers completion (ASFC)**:

> For every fixed first nonzero order \(r\), realize the columns in
> (3.1) inside the cleared conjugate-tuple interpolation lattice, with the
> beta restriction of Note 2220, quotient determinant nonzero, and total
> transition height \(o(m^2)\).

ASFC is now the active global gate.  It is strictly different from the
invalid fixed-kernel claim: it preserves one explicitly nonzero local
factor instead of asserting that the coefficient vector is already in a
large derivative kernel.

## 5. Verification

Run

```text
python tools/check-note2221-shifted-ferrers-audit.py
```

The checker exhibits the fixed-kernel counterexample and verifies (2.4)
for symbolic first nonzero orders and arbitrary higher Taylor terms.
