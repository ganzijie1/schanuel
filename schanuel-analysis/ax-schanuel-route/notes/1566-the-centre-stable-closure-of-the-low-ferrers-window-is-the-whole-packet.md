# Note 1566. The centre-stable closure of the low Ferrers window is the whole packet

Note 1565 proved that complete exponential-polynomial jets are centre
equivariant, but that the low Ferrers subspace is not invariant under centre
translation.  A possible repair was to enlarge that low subspace by the
few escaping states and then take a stable quotient.  This note rules out
that repair completely: from degree four onward the smallest
centre-stable subspace containing the prescribed low window is the entire
Ferrers packet.

## 1. Translation is one nilpotent Jordan chain at every fat node

Retain the source columns

\[
 e_{s,k,i}=a^ix^{s-k}y^k,qquad
 0\le s\le D,quad0\le k\le s,quad0\le i\le D-s.                  \tag{1.1}
\]

Additive translation acts by

\[
 G_c e_{s,k,i}
 =\sum_{j=0}^i{i\choose j}c^{i-j}e_{s,k,j}.                        \tag{1.2}
\]

Let \(N=(d/dc)_{c=0}G_c\).  On row vectors in the block \((s,k)\),

\[
                    e_i^*N=(i+1)e_{i+1}^*.                         \tag{1.3}
\]

Thus every fat node contributes one nilpotent Jordan chain of length
\(D-s+1\).  The quotient by the image of \(N\) is read by the order-zero
coordinate \(e_0^*\).

For a Ferrers polynomial \(P(K,S)\), the evaluation row of Note 1509 is

\[
 \bigl(\partial_K^iP(k,s)\bigr)_{s,k,i}.                            \tag{1.4}
\]

Its image in the Jordan-head quotient is therefore exactly

\[
                              \bigl(P(k,s)\bigr)_{0\le k\le s\le D}.\tag{1.5}
\]

## 2. The low window already interpolates all Jordan heads

Put

\[
 T_D=\left\lfloor{(D+2)^2\over4}\right\rfloor
       -\bigl(\lceil D^{2/3}\rceil+1\bigr).                        \tag{2.1}
\]

Directly, \(T_4=5\).  For \(D\ge5\),

\[
 T_D\ge {D^2\over4}+D-D^{2/3}-2\ge D+1.                           \tag{2.2}
\]

Hence for every \(D\ge4\), the low window \(q+v<T_D\) contains every
bivariate polynomial of total degree at most \(D\).

Those polynomials interpolate the triangular node set

\[
                          \{(k,s):0\le k\le s\le D\}.              \tag{2.3}
\]

Indeed put \(r=s-k\).  The polynomials

\[
 (K)_a(S-K)_b,qquad a,b\ge0,quad a+b\le D,                       \tag{2.4}
\]

form a square evaluation matrix on \((k,r)\in\mathbf Z_{\ge0}^2\),
\(k+r\le D\).  Ordered by the product order, it is triangular with
diagonal entries \(a!b!\ne0\).  Thus (1.5) maps the low window onto every
Jordan head.

Nakayama's lemma for the finite \(\mathbf Q[N]\)-module, or elementary
back substitution along (1.3), now gives

\[
 \boxed{
 \sum_{n\ge0}L_{D,T_D}N^n
 =\sum_{c\in\mathbf Z}L_{D,T_D}G_c
 =V_D\qquad(D\ge4).}                                                \tag{2.5}
\]

Here \(V_D\) is the complete square Ferrers/source packet.  Only powers
through \(D\) are ever needed because \(N^{D+1}=0\).

## 3. No nonzero stable high quotient remains

Let \(W\) be any subspace satisfying

\[
                         L_{D,T_D}\subseteq W,qquad G_cW=W         \tag{3.1}

for one nonzero symbolic translation parameter, equivalently
\(NW\subseteq W\).  Equation (2.5) forces \(W=V_D\).  Therefore

\[
                 \boxed{V_D/W=0.}                                  \tag{3.2}

\]

In particular, no Rees filtration, degree filtration, or enlargement by
\(O(D^{1/3})\) boundary states can simultaneously

1. retain the old low window as the kernel;
2. be invariant under all integer dilation centres; and
3. leave a nonzero high quotient carrying the correction \(X_D\).

This is stronger than the single low-to-high entry in Note 1565.  The
failure is not repaired by adding finitely many successive leakage shells:
the stable closure eventually consumes every shell.

## 4. The first leakage block is already large

Write the centre matrix in the low/high row convention as

\[
 L_c=\begin{pmatrix}
 L_{LL}&L_{LH}\\ L_{HL}&L_{HH}
 \end{pmatrix}.                                                     \tag{4.1}
\]

The obstruction is \(L_{LH}\), since it sends old low rows into high
coordinates.  Exact modular ranks (at a prime larger than all displayed
degrees) give

\[
 \operatorname {rank}[L,LG_1]-\dim L=\dim H                        \tag{4.2}
\]

for every \(5\le D\le12\).  Thus one unit translation already surjects
onto the entire high quotient in every audited arithmetic degree.  The
infinitesimal block itself has full quotient rank for \(6\le D\le12\);
at \(D=5\) it has rank \(22\) against \(\dim H=23\), while the finite
translation has rank \(23\).

These last range statements are finite evidence, not all-degree theorems.
The all-degree conclusion (2.5) is enough for the no-go result: even if the
first leakage were occasionally smaller, its iterates cannot leave a
nonzero quotient.

There is also no useful height saving in conjugating the leakage directly.
With \(L_c=B_DG_cB_D^{-1}\), Note 1562's unconditional cofactor estimate
only gives

\[
 h_{\rm op}(L_c)=O(D^5\log D)
 +O\bigl(Dh(c)+D\log\max(2,|c|)\bigr),                              \tag{4.3}

before any cancellation.  More importantly, (4.2) shows that a one-step
low homotopy can have rank \(\dim H=\Theta(D)\), not the desired terminal
\(O(D^{1/3})\) state count.

## 5. Revised multicentre target

The old high quotient cannot be made centre equivariant by saturating its
kernel.  A viable construction must instead do one of the following:

* keep the complete centre-equivariant packet and prove that its correction
  has small height without passing to the old quotient;
* choose a different centre-stable quotient from the outset and reprove
  Ferrers normality there; or
* use a derived mapping cone in which the low leakage is retained as data,
  not killed by an invariant kernel, and prove a genuinely smaller
  quasi-isomorphic arithmetic packet.

None of these follows from the existing \(X_D\).  In particular, the
one-payment hypothesis of Note 1564 remains conditional, and no Schanuel
conclusion is obtained.

`tools/check-centre-stable-low-closure.py` audits (2.2) through degree
10000, verifies the triangular interpolation matrices, and computes the
one-step and infinitesimal leakage ranks through \(D=12\).
