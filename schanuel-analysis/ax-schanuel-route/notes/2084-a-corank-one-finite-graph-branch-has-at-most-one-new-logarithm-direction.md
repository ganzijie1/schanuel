# Note 2084. A corank-one finite graph branch has at most one new logarithm direction

## 1. Setup

Let
\[
 \mathcal C\subset G_n\times G_m
\]
be an irreducible algebraic correspondence, finite over \(G_n\).  Let
\[
 \mathcal A\subset
 \mathcal C\cap(\Gamma_n\times\Gamma_m)                \tag{1.1}
\]
be an analytically irreducible branch of dimension
\[
                         r=n-1,                        \tag{1.2}
\]
whose projection to the source graph has rank \(r\).

Write the additive functions on \(\mathcal A\) as
\[
                         (x,x').
\]
Assume
\[
 \operatorname {ldim}_{\mathbf Q}
 \langle x_1,\ldots,x_n\rangle/\mathbf C=n.           \tag{1.3}
\]
Thus the source branch is not contained in a rational affine hyperplane.

Let
\[
 W=\overline{\pi(\mathcal A)}^{\,\mathrm {Zar}}\subset G_n,
\qquad
 Z=\overline{\mathcal A}^{\,\mathrm {Zar}}\subset\mathcal C. \tag{1.4}
\]
Finiteness of \(\mathcal C\to G_n\) gives
\[
                         \dim Z=\dim W=:s.             \tag{1.5}
\]

## 2. The source closure has only two possible dimensions

Apply differential Ax--Schanuel to the source tuple \(x\).  Its rational
linear rank modulo constants is \(n\), and its differential rank is
\(r=n-1\).  Therefore
\[
                         s\ge n+r=2n-1.                \tag{2.1}
\]
Since \(W\subset G_n\),
\[
                         s\le2n.                       \tag{2.2}
\]
Consequently
\[
 \boxed{s\in\{2n-1,\,2n\}.}                           \tag{2.3}
\]

This is the first rigidity: a corank-one analytic graph branch with full
rational source rank is either contained in one algebraic hypersurface of
\(G_n\), or is already Zariski dense in all of \(G_n\).

## 3. Ax bounds the new target directions

Let
\[
 \ell=\operatorname {ldim}_{\mathbf Q}
 \langle x_1,\ldots,x_n,x'_1,\ldots,x'_m\rangle/
 \mathbf C.                                           \tag{3.1}
\]
The differential rank of the combined tuple is still \(r=n-1\), because
\(\mathcal A\) has that dimension and the source projection has full rank.
Ax--Schanuel gives
\[
                         s=\dim Z\ge\ell+r.            \tag{3.2}
\]
Hence
\[
                         \ell\le s-(n-1).              \tag{3.3}
\]

### Hypersurface-closure branch

If \(s=2n-1\), then
\[
                         \ell\le n.                    \tag{3.4}
\]
The source functions already have rank \(n\), so equality holds and every
target function is a rational affine combination of them:
\[
 \boxed{x'=Qx+b,\qquad
 Q\in\operatorname {Mat}_{m,n}(\mathbf Q),\
 b\in\mathbf C^m.}                                    \tag{3.5}
\]
Thus this branch contains no new logarithm direction at all.

### Dense-source branch

If \(s=2n\), then
\[
                         \ell\le n+1.                  \tag{3.6}
\]
Modulo the rational span of \(x\) and constants, all target coordinates
therefore span at most one dimension.  If that quotient is nonzero, choose
one representative \(t\).  Then
\[
 \boxed{x'=Qx+q\,t+b}                                 \tag{3.7}
\]
with
\[
 Q\in\operatorname {Mat}_{m,n}(\mathbf Q),\qquad
 q\in\mathbf Q^m,\qquad b\in\mathbf C^m.              \tag{3.8}
\]

## 4. Meaning of the rank-one parameter

After clearing denominators in (3.7), exponentiation shows that suitable
integral powers of the target toric coordinates have the form
\[
 (y')^d=y^N\,e^{v t}\,e^{db}.                         \tag{4.1}
\]
Thus every non-Kummer part of the corank-one correspondence is carried by
the single exponential pair
\[
                         (t,e^t).                      \tag{4.2}
\]
There is no higher-rank hidden theta or spectral packet at this stage.

If the quotient in (3.6) is zero and the analytic branch is Zariski dense
in a correspondence defined over \(\overline{\mathbf Q}\), the descent
argument of Note 2083 removes \(b\) and recovers a rational Kummer
correspondence.  If the quotient has rank one, eliminating \(t\) is the
only remaining functional problem.

## 5. Consequence for a boundary marked correspondence

A corank-one boundary family capable of producing a second excess conormal
must therefore satisfy all of the following:

1. its source branch is Zariski dense in \(G_n\), not contained in an
   algebraic hypersurface;
2. it carries exactly one new logarithm direction \(t\);
3. its marked normal residue depends nontrivially on that direction;
4. after specializing to the isolated minimal point, the \(t\)-direction
   must not be absorbed by the Kodaira--Spencer cancellation of Note 2069.

This converts the vague search for a nonlinear boundary correspondence into
a rank-one problem.  The next target is to compare the residue of \(t\) with
the unique excess covector of Note 2076.  Equality would reduce the family
to Kummer; an independent residue would give the second conormal and close
the Frobenius contradiction.

