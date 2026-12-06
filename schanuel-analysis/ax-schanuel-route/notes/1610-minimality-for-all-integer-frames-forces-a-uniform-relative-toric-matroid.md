# Note 1610. Minimality for all integer frames forces a uniform relative toric matroid

## 1. Setup and theorem

Continue in the algebraic-direction branch

\[
a_i=\alpha_i\lambda,\qquad \alpha_i\in\overline{\mathbf Q},
\]

where the \(\alpha_i\) are \(\mathbf Q\)-linearly independent,
\(\lambda\) is transcendental, and

\[
b_i=e^{\alpha_i\lambda},\qquad
\operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\lambda,b_1,\ldots,b_n)=n-1.       \tag{1.1}
\]

Minimality applies after every integral change of frame, not merely after
deleting one original coordinate.

### Theorem 1.1 (frame-uniform relative rank)

Let \(M\in\operatorname {Mat}_{n-1,n}(\mathbf Z)\) have row rank \(n-1\),
and write

\[
b^M=\left(\prod_i b_i^{M_{1i}},\ldots,
          \prod_i b_i^{M_{n-1,i}}\right).
\]

Then

\[
\operatorname {trdeg}_{\overline{\mathbf Q}(\lambda)}
 \overline{\mathbf Q}(\lambda,b^M)=n-2,                 \tag{1.2}
\]

and

\[
\operatorname {trdeg}_{\overline{\mathbf Q}(\lambda)}
 \overline{\mathbf Q}(\lambda,b_1,\ldots,b_n)=n-2.       \tag{1.3}
\]

Thus every rank-\((n-1)\) character projection already has the full
relative toric transcendence degree.

## 2. Proof

Put \(\beta=M\alpha\).  Since \(M\) has rational row rank \(n-1\) and the
entries of \(\alpha\) are rationally independent, the \(n-1\) entries of
\(\beta\) are rationally independent.  The transformed exponential tuple is

\[
(\beta_j\lambda,e^{\beta_j\lambda})_{1\le j<n}
       =(\beta_j\lambda,(b^M)_j)_{1\le j<n}.             \tag{2.1}
\]

Lower-arity Schanuel gives

\[
\operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\beta\lambda,b^M)\ge n-1.         \tag{2.2}
\]

Any nonzero \(\beta_j\lambda\) generates
\(\overline{\mathbf Q}(\lambda)\), because \(\beta_j\) is algebraic.
The field in (2.2) is a subfield of
\(\overline{\mathbf Q}(\lambda,b)\), whose transcendence degree is \(n-1\)
by (1.1).  Equality holds, and subtracting the one degree contributed by
\(\lambda\) proves (1.2).  Inclusion \(b^M\subset\overline{\mathbf Q}(b)\)
gives the lower bound \(n-2\) in (1.3), while (1.1) gives the upper bound.

## 3. Consequences

Let

\[
K=\overline{\mathbf Q}(\lambda),\qquad
\mathcal B_\lambda=\operatorname {Zcl}_{K}(b)\subset\mathbf G_{m,K}^n.
\]

Then

\[
\dim\mathcal B_\lambda=n-2,                              \tag{3.1}
\]

and every rank-\((n-1)\) torus homomorphism
\(\pi_M:\mathbf G_m^n\to\mathbf G_m^{n-1}\) satisfies

\[
\dim\overline{\pi_M(\mathcal B_\lambda)}=n-2.            \tag{3.2}
\]

Thus every codimension-one character projection is generically finite on
\(\mathcal B_\lambda\).

Set

\[
\Lambda_{\rm alg}
=\{m\in\mathbf Z^n:b^m\in\overline{K}^{\,\rm alg}\}.
\]

Assume \(n\ge3\).  If
\(\operatorname {rank}\Lambda_{\rm alg}\ge2\), extend two independent
members to a rank-\((n-1)\) matrix \(M\).  Its character field has
transcendence degree at most \(n-3\) over \(K\), contradicting (1.2).
Therefore

\[
\operatorname {rank}\Lambda_{\rm alg}\le1\qquad(n\ge3). \tag{3.3}
\]

For \(n=2\), the relative dimension is zero, so all characters are
algebraic over \(\overline K\); no rank-one conclusion is possible.  This
is exactly the low-dimensional one-parameter core rather than an exception
to the ledger.

## 4. Why this still does not yield recurrence

The relative variety \(\mathcal B_\lambda\) is defined over the
transcendental base \(K\).  The fixed toric projection

\[
B=\operatorname {Zcl}_{\overline{\mathbf Q}}(b)
\]

from Note 1608 has dimension \(n-2\) or \(n-1\).  The first case means that
\(\lambda\) is transcendental over \(\overline{\mathbf Q}(b)\); the second
means that \(\lambda\) is algebraic over it.

Condition (3.2) controls every character projection, but it does not make
\(B\) stable under a power map.  A generic codimension-two toric subvariety
can have finite codimension-one character projections and trivial
stabilizer.  Along the scalar orbit, every fixed Laurent equation of \(B\)
is a nonzero exponential polynomial unless it is a character identity.
By Note 1608 its zero at \(q=1\) is then isolated.  Since (3.3) supplies no
new character identity, frame minimality alone gives no nearby recurrence.

## 5. Refined surviving target

An exceptional-intersection theorem sufficient for this branch may assume
the strong input (3.2).  It only needs to prove:

> A toric locus arising from a minimal exponential counterexample, whose
> relative dimension is \(n-2\) and whose every codimension-one character
> projection is generically finite, must either be a torus coset of its
> full dimension or recur under infinitely many rational power
> correspondences.

Either conclusion finishes this branch: a codimension-two torus coset gives
two independent constant characters, contradicting (3.3) for \(n\ge3\),
while recurrence contradicts Note 1608.  A merely positive-dimensional
stabilizer is not enough: its quotient may still vary.  The displayed
statement is stronger than ordinary Ax--Schanuel and is not proved here.

The checker tools/check-uniform-relative-toric-matroid.py verifies the rank
ledger and the character-lattice bound.
