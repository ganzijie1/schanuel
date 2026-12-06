# A resonance triangle controls the subgroup order, not the prime

Suppose three exponent points \(z_0,z_1,z_2\in\mathbb Z^2\) satisfy

\[
 2^i3^j\equiv1\pmod p.
\]

Let

\[
 \Lambda_p=
 \{(a,b)\in\mathbb Z^2:2^a3^b\equiv1\pmod p\}.
\]

The homomorphism

\[
 \mathbb Z^2\longrightarrow\mathbb F_p^\times,\qquad
 (a,b)\longmapsto2^a3^b
\]

has image \(\langle2,3\rangle\), so

\[
 [\mathbb Z^2:\Lambda_p]
 =|\langle2,3\rangle|
 =:L_p.
\tag{2394.1}
\]

Both differences \(z_1-z_0,z_2-z_0\) belong to \(\Lambda_p\).  If they
are independent, the sublattice they generate has index equal to their
affine area

\[
 D=\left|\det(z_1-z_0,z_2-z_0)\right|.
\]

Therefore

\[
 \boxed{L_p\mid D.}
\tag{2394.2}
\]

This is the correct triangle lemma.

## Why \(p\mid D\) is false

For the first fourth-source event of Note 2393,

\[
 M=92,\qquad p=3089,
\]

take

\[
 z_0=(71,92),\quad z_1=(22,72),\quad z_2=(49,20).
\]

All three are resonance points modulo \(3089\), but

\[
 D=3088,\qquad
 L_p=3088=p-1.
\]

Thus \(L_p\mid D\), while \(p\nmid D\).

More generally,

\[
 p-1=I_pL_p,
\tag{2394.3}
\]

where \(I_p=[\mathbb F_p^\times:\langle2,3\rangle]\).  The area controls
\(L_p\), not the coindex \(I_p\).  Another residual example is

\[
 p=167,\qquad L_p=83,\qquad I_p=2.
\]

Consequently an argument replacing a residual prime by a triangle area
would silently assume a uniform bound on the subgroup coindex.  Such a
bound is Artin/primitive-root in nature and is not available
unconditionally.

The viable uses of (2394.2) are instead:

1. group residual primes by the subgroup order \(L_p\);
2. retain the coindex as a separate sieve weight;
3. or avoid prime-size estimates entirely through an interpolation
   determinant which works with the congruence lattice.

## Verification

Run

    python tools/check-note2394-area-controls-order-not-prime.py
