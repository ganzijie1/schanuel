# Note 1925. The compressed kernel pairing has rank-six diagonal displacement

## 1. Canonical tail coordinates

Let \(m=L+1=n+d\), and split the two full-row-rank matrices from Note 1920
at the first \(n\) coefficient positions:

\[
 \overline U=[U_0\ U_1],\qquad
 H^{\mathsf T}=[V_0\ V_1].
\]

In every packet audited here, \(U_0,V_0\) are nonsingular.  The canonical
kernel graphs are therefore

\[
 K=\begin{bmatrix}-X\\I_d\end{bmatrix},\quad
 X=U_0^{-1}U_1,\qquad
 J=\begin{bmatrix}-Y\\I_d\end{bmatrix},\quad
 Y=V_0^{-1}V_1.
\]

Thus the basis-dependent pairing of Note 1920 has the canonical form

\[
 \boxed{\mathcal P=J^{\mathsf T}K=I_d+Y^{\mathsf T}X.} \tag{1.1}
\]

It uses the unused high coefficients as coordinates and introduces no
nullspace-basis choices.

## 2. The observed displacement theorem

For a rectangular matrix \(Z\), define its diagonal displacement by

\[
 (\nabla Z)_{ij}=Z_{i+1,j+1}-Z_{ij}.                  \tag{2.1}
\]

Exact rational arithmetic gives, for the actual \(N=1\) packet

\[
 (n,g,h,b,q,L,d)=(48,4,2,7,4,59,12),
\]

the ranks

\[
 \boxed{\operatorname {rank}\nabla X=4,\qquad
 \operatorname {rank}\nabla Y=2,\qquad
 \operatorname {rank}\nabla\mathcal P=6.}             \tag{2.2}
\]

The \(12\)-square pairing is completely dense, so this is not hidden
bandedness.  It is a genuine displacement-rank-six structure.

The same result persists in proportional toys:

\[
\begin{array}{c|c|c|c|c}
 (n,g,h,b,q)&d&\operatorname {rank}\nabla X&
 \operatorname {rank}\nabla Y&
 \operatorname {rank}\nabla\mathcal P\\ \hline
 (12,1,1,2,1)&4&3&2&3\\
 (24,2,1,4,2)&7&4&2&6\\
 (36,3,2,5,3)&9&4&2&6\\
 (48,4,2,7,4)&12&4&2&6.
\end{array}                                            \tag{2.3}
\]

Additional exact scans with \(n=8,12,16\), \(1\le g\le4\),
\(0\le h\le3\), and several \(b,q\) show that the ranks are independent
of \(n,h\) once the matrices are large enough:

\[
 \operatorname {rank}\nabla Y=2,\qquad
 \operatorname {rank}\nabla X=
 \begin{cases}3,&g=1,\\4,&g\ge2.\end{cases}             \tag{2.4}
\]

The pairing rank is the sum, truncated only by its size.

## 3. Why ranks two and four are the natural all-scale target

The \(Y\)-graph comes from one Jacobi moment functional.  Consecutive
Jacobi orthogonal polynomials obey a three-term recurrence.  In tail
coordinates, its two boundary states give exactly the rank-two
displacement in (2.2).

The \(X\)-graph comes from the two endpoint moment channels in Note 1920:
the \(A\)-channel and the shifted \(B\)-channel with one boundary
functional.  The corresponding type-II multiple-orthogonality system has
a four-state nearest-neighbour recurrence.  Its four boundary states give
the rank-four displacement.

This identifies a concrete all-scale theorem to prove:

> In canonical tail coordinates, the Jacobi kernel graph has diagonal
> displacement rank at most two, the endpoint multiple-orthogonality graph
> has rank at most four, and their pairing has rank at most six.

The first two assertions should follow by writing the Jacobi three-term
and the two-measure nearest-neighbour recurrences directly on the graph
bases.  Substitution in (1.1) then yields a six-generator displacement
for \(\mathcal P\).

This is stronger and more useful than another modular nonzero
certificate.  Matrices of fixed displacement rank admit a generalized
Schur/Bareiss elimination driven by a fixed number of generators.  The
all-\(N\) determinant can therefore be reduced to a product of scalar
pivots produced by a six-state rational recurrence, rather than an
\((11N+1)\)-dimensional elimination.

## 4. Bareiss and pivot audit

All leading principal minors in canonical tail coordinates are nonzero in
the four packets (2.3), so unpivoted \(LDU\) exists.  For the actual
\(12\times12\) packet the rational pivots have numerator/denominator digit
lengths

\[
\begin{aligned}
 &(1324,1264),(1405,1344),(1487,1427),(1571,1510),\\
 &(1655,1594),(1738,1677),(1822,1761),(1906,1844),\\
 &(1989,1927),(2072,2010),(2155,2092),(2237,2173).
\end{aligned}                                          \tag{4.1}
\]

Their signs are

\[
 +,+,+,+,\; -,-,-,-,\; +,+,+,+.                       \tag{4.2}
\]

The toy sign strings are \(++++\), \(----+++\), and
\(++----+++\) at compressed sizes \(4,7,9\), respectively.  Thus positivity
of every pivot is false, but the signs occur in short coherent blocks rather
than irregularly.

There is no credible small closed product in this raw normalization: the
growth is regular but the primitive numerators contain large cofactors.
The structural result is instead the fixed displacement rank.  A
generator-preserving \(LDU\) is the appropriate normalization in which to
seek a product formula.

## 5. Next exact step

The next proof packet is finite and explicit:

1. write the two Jacobi boundary generators from its three-term
   recurrence;
2. write the four endpoint generators from the coupled \(A/B\)
   nearest-neighbour recurrence, retaining the rank-one \(c_0\) boundary;
3. verify algebraically that (1.1) transports them to six generators of
   \(\nabla\mathcal P\);
4. run fraction-free generator elimination and prove that its scalar
   pivots never vanish.

Steps 1--3 would convert the empirical rank-six observation into an
all-scale theorem.  Step 4 is then a bounded-state sign or resultant
problem, rather than the original growing determinant.

Run

    python tools/check-note1925-compressed-pairing-displacement.py
