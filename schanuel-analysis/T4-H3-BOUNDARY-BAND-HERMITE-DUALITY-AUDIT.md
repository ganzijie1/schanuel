# Hermite-dual reduction of the width-one boundary-band gate

Date: 2026-11-28

## 0. Verdict

Put

\[
 N=\lfloor s^2/2\rfloor,
 \qquad
 \mathcal C_s=\langle z^r y^k:0\le r,k<s,\ k+r\le s\rangle_{\mathbf Z}.
\]

After the integral binomial change (y=e^z-1), the contact matrix has
columns

\[
 v_{j,r}=\bigl((h)_rj^{h-r}\bigr)_{0\le h<N}
\]

with multiplicities

\[
 m_0=s,\qquad m_j=s-j+1\quad(1\le j<s).                 \tag{0.1}
\]

The literal endpoint grade is one **if and only if** the following
integer-valued Hermite extrapolation statement holds:

> Every (P\in\mathbf Q[x]) with (deg P<N) and
> (P^{(r)}(j)\in\mathbf Z) for (0\le j<s, 0\le r<m_j)
> also satisfies (P(s)\in\mathbf Z).

This equivalence is exact for every (s).  It replaces a large Smith
calculation by a local problem in the theory of integer-valued
polynomials with derivatives.  It does not yet prove the extrapolation
statement for all (s).

```text
WIDTH_ONE_GRADE_ONE_TO_HERMITE_EXTRAPOLATION:  EQUIVALENT
PRIME_BY_PRIME_REDUCTION:                       EXACT
ALL_s_HERMITE_EXTRAPOLATION:                    OPEN
SUBQUADRATIC_PRIMAL_HEIGHT:                     OPEN
SCHANUEL_PROVED:                                FALSE
```

## 1. Integral change to confluent exponential columns

For fixed (r), the maps

\[
 z^r(e^z-1)^k
 =z^r\sum_{j=0}^k(-1)^{k-j}\binom kj e^{jz}
\]

and binomial inversion are integral unitriangular in (k).  In the
width-one support, the allowed (k)'s are (0\le k\le\min(s-1,s-r)).
Consequently the transformed labels are

\[
 (j,r):quad 0\le j<s,quad
 0\le r<\begin{cases}s,&j=0,\\s-j+1,&j>0.\end{cases}
\]

This proves (0.1), including the exceptional missing (r=s) channel at
the zero node.

The (h)-th derivative at zero of (z^re^{jz}) is

\[
 \left. D^h(z^re^{jz})\right|_{z=0}=(h)_rj^{h-r}.       \tag{1.1}
\]

The anchor (y^s), after the same binomial change on the complete
expression, is equivalently the endpoint column (e^{sz}), whose jet is
((s^h)_{h<N}).

## 2. Dual-lattice theorem

Let (A_s) be the integer matrix with columns (1.1), and let
(b_s=(s^h)_{h<N}).  It has rational row rank (N): choose any
nonnegative (n_j\le m_j) with \(\sum n_j=N\); the corresponding
confluent Vandermonde determinant is nonzero.

For a full-row-rank integral matrix, reflexivity of lattices gives

\[
 b_s\in A_s\mathbf Z^Q
 \Longleftrightarrow
 \bigl[\lambda^TA_s\in\mathbf Z^Q
       \Longrightarrow \lambda^Tb_s\in\mathbf Z\bigr]
 \quad(\lambda\in\mathbf Q^N).                         \tag{2.1}
\]

Associate to (lambda) the polynomial

\[
 P_\lambda(x)=\sum_{h=0}^{N-1}\lambda_hx^h.
\]

Direct differentiation gives

\[
 \lambda^Tv_{j,r}=P_\lambda^{(r)}(j),
 \qquad \lambda^Tb_s=P_\lambda(s).                    \tag{2.2}
\]

Substitution of (2.2) in (2.1) proves the verdict.

The triangular core has instead (m_j=s-j).  Its known failure at
(s=7) therefore says exactly that the top derivative at each nonzero
node is not cosmetic: those (s-1) derivative conditions destroy a
genuine nonintegral Hermite extrapolator.

## 3. Exact prime-local form

Because

\[
 \mathbf Z=\mathbf Q\cap\bigcap_p\mathbf Z_p,
\]

the remaining grade statement is equivalent to the family

\[
 \begin{split}
 &P\in\mathbf Q_p[x],\quad \deg P<N,\\
 &P^{(r)}(j)\in\mathbf Z_p\quad(0\le j<s,\ 0\le r<m_j)
 \quad\Longrightarrow\quad P(s)\in\mathbf Z_p           \tag{3.1}
 \end{split}
\]

for every prime (p).  The Hermite interpolation nodes and their
multiplicities may be selected differently for each (p).  In
particular, an all-primes proof does **not** require one globally
unimodular square minor.

Choose integers (0\le n_j\le m_j) with \(\sum n_j=N\), and let

\[
 W(x)=\prod_{j=0}^{s-1}(x-j)^{n_j}.
\]

Hermite interpolation expresses, uniquely,

\[
 P(s)=\sum_j\sum_{r<n_j}c_{j,r}^{(n)}(s)P^{(r)}(j).      \tag{3.2}
\]

Thus a concrete sufficient local certificate is

\[
 c_{j,r}^{(n)}(s)\in\mathbf Z_p
 \quad\text{for every }j,r.                             \tag{3.3}
\]

The choice (n=n(p,s)) is allowed.  Searching for and then proving a
closed formula for such a prime-adaptive multiplicity profile is the
next finite combinatorial problem.  Failure of (3.3) for one profile is
not a counterexample to (3.1), because redundant derivative conditions
outside that square subsystem may still enforce integrality.

## 4. Why this also clarifies the height problem

Statement (3.1) proves only that the affine primal lattice is nonempty.
It gives no bound for its shortest representative.  The Archimedean
target remains

\[
 \min\{\log\|c\|_\infty:A_sc=b_s, c\in\mathbf Z^Q\}=o(s^2). \tag{4.1}
\]

However, (3.2) identifies the correct local data to propagate in a PM
recursion: prime-adaptive Hermite weights, or equivalently the primitive
oriented Pluecker/Fitting class.  A scalar determinant or one selected
anchor row loses precisely this information.

## 5. Reproduction

Run

```powershell
python computations/check_t4_h3_boundary_hermite_duality.py
```

The checker verifies the support multiplicities and the two pairings in
(2.2) exactly for (2\le s\le14).  The lattice-reflexivity argument is
the mathematical proof; finite computation is used only to guard the
indexing and endpoint conventions.
