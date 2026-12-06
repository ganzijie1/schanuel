# Graded theta carriers do not telescope

> **Correction (Note 421).**  The target-line indices below are not net Smith
> gain: the same von Staudt divisor already divides the saturated source
> exterior line (P_k\wedge S_k).  The bracket gain is (d_k/g_k), not
> (d_k), and the guaranteed divisor contributes zero after source
> saturation.

## 1. The saturated relation lattice

Under the hypothetical rational relation, write it integrally as

\[
 \mathscr H=d(2A^2-AB)-a,
 \qquad \gcd(a,d)=1,quad a\ne0.                           \tag{1.1}
\]

Note 400 proves that the \(\mathscr H\)-adic filtration in

\[
 \mathcal R=\mathbb Z[\lambda,A,B]
\]

is saturated.  Its degree-\(m\), order-\(s\) associated-graded quotient has
rank

\[
 q_{m,s}=(m-2s+1)^2.                                     \tag{1.2}
\]

Denote its integral lattice by \(Q_{m,s}\).  Saturation makes each
\(Q_{m,s}\) torsion-free, hence free over \(\mathbb Z\).

## 2. Primitive carrier lines

Let \(W_{2s+4}(\lambda)\in\mathbb Z[\lambda]\) be the balanced theta
Wronskian of Note 410, and write

\[
 W_{2s+4}=d_s w_s,
 \qquad
 d_s=\operatorname{content}(W_{2s+4}),                   \tag{2.1}
\]

with \(w_s\) primitive.  Let

\[
 C_s=\mathbb Z W_{2s+4}
 \subset C_s^{\rm sat}=\mathbb Z w_s.                    \tag{2.2}
\]

Then

\[
 [C_s^{\rm sat}:C_s]=d_s.                               \tag{2.3}
\]

The variable \(\lambda\) is independent of the relation variables \(A,B\).
Equivalently,

\[
 \mathcal R/(\mathscr H,w_s)
 \simeq
 \mathbb Z[A,B]/(\mathscr H)
 \otimes_{\mathbb Z}\mathbb Z[\lambda]/(w_s).            \tag{2.4}
\]

Both factors are torsion-free: \(\mathscr H\) and \(w_s\) are primitive, so
Gauss's lemma makes their principal ideals saturated.  Over the PID
\(\mathbb Z\), torsion-free modules are flat, hence the tensor product is also
torsion-free.  Thus primitive carrier multiplication introduces no hidden
integer torsion beyond the explicit scalar \(d_s\).

## 3. Exact graded Smith volume

Form the associated-graded carrier lattice

\[
 \mathcal C_m=
 \bigoplus_{1\le s\le m/2}Q_{m,s}\otimes C_s
 \subset
 \mathcal C_m^{\rm sat}=
 \bigoplus_{1\le s\le m/2}Q_{m,s}\otimes C_s^{\rm sat}.  \tag{3.1}
\]

### THEOREM 3.1

\[
 \boxed{
 [\mathcal C_m^{\rm sat}:\mathcal C_m]
 =\prod_{1\le s\le m/2}d_s^{(m-2s+1)^2}.}                \tag{3.2}
\]

In particular, Theorem 2.1 of Note 410 gives the unconditional divisibility

\[
 [\mathcal C_m^{\rm sat}:\mathcal C_m]
 \quad\text{is divisible by}\quad
 \prod_s
 \operatorname{den}_{\rm odd}(B_{2s})^{(m-2s+1)^2}.      \tag{3.3}
\]

### Proof

Since \(Q_{m,s}\) is free of rank \(q_{m,s}\), tensoring (2.2) with it raises
the line index \(d_s\) to the power \(q_{m,s}\).  Indices multiply in a direct
sum, giving (3.2).  Equation (3.3) follows from Note 410. \(\square\)

By Proposition 3.1 of Note 410, the logarithm of the guaranteed divisor in
(3.3) is

\[
 \frac13m^3\log m+O(m^3).                                \tag{3.4}
\]

## 4. Why this avoids ordinary telescoping

In Note 378 all Eisenstein vectors occupy one moving boundary line.  Adjacent
weight transitions compare two lattices in that same line, so their content
ratios telescope.

Here the carrier at order \(s\) lies in a distinct associated-graded summand
\(Q_{m,s}\).  The saturated \(\mathscr H\)-flag keeps these summands independent.
There is no map identifying the line \(C_s\) with \(C_{s+1}\), and the direct-sum
index (3.2) cannot telescope.

This proves the *graded Smith independence* part of Target 4.1 in Note 410.

## 5. The remaining lift problem

The associated-graded lattice is not yet the analytic interpolation determinant.
To use (3.2), one must lift its basis to actual separated-weight sections and show
that:

1. the jet-evaluation matrix is block upper triangular with the graded carrier
   map on its diagonal;
2. the primitive polynomials \(w_s\), whose coefficients still contain large
   Eisenstein numerator heights, admit a complementary Pluecker normalization
   of total height \(O(m^3)\), rather than \(m^4\log m\); and
3. the local analytic determinant retains the quadratic-relation collision
   saving after this normalization.

Clause 1 is a separated-weight interpolation/strictness theorem.  Clause 2 is
the genuine remaining arithmetic cancellation.  The Smith divisor itself is no
longer conjectural once the carriers are placed on the saturated graded flag.
