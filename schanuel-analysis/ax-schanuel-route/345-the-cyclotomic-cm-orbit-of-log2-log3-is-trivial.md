# The cyclotomic CM orbit of log 2 log 3 is trivial

## The tempting CM realization

Let

\[
i=\zeta_4,qquad \zeta=\zeta_3.
\]

With principal logarithms,

\[
\begin{aligned}
a&=\log(1-i)=\frac12\log2-\frac{\pi i}{4},
&\bar a&=\log(1+i)=\frac12\log2+\frac{\pi i}{4},\\
b&=\log(1-\zeta)=\frac12\log3-\frac{\pi i}{6},
&\bar b&=\log(1-\bar\zeta)=\frac12\log3+\frac{\pi i}{6}.
\end{aligned}
\]

Hence

\[
x=\log2=a+\bar a,
\qquad
y=\log3=b+\bar b.
\]

This embeds both logarithms into the abelian CM field
\(E=\mathbb Q(\zeta_{12})\), so it is the most direct possible attempt
to import the Galois-orbit mechanism of the new abelian-CM theorem.

## The orbit calculation

Complex conjugation in \(\mathbb Q(i)\) exchanges \(a\) and \(\bar a\),
while complex conjugation in \(\mathbb Q(\zeta_3)\) exchanges \(b\) and
\(\bar b\).  Therefore the trace vectors

\[
a+\bar a,
\qquad
b+\bar b
\]

are fixed by every element of

\[
G=\operatorname{Gal}(E/\mathbb Q).
\]

Consequently

\[
(a+\bar a)(b+\bar b)-q
\]

is also fixed.  Its finite Galois orbit spans a one-dimensional space;
it does not contain either Betti translate

\[
(x+2\pi i)y-q,
\qquad
x(y+2\pi i)-q.
\]

The explicit formulas show why there is no hidden translate.  Galois
conjugation sends \(a\) to \(\bar a\), but it simultaneously conjugates
the coefficient \(i\) in

\[
x=2a+\frac{\pi i}{2}.
\]

The two changes cancel, leaving \(x\) fixed.  The same cancellation
holds for \(y=2b+\pi i/3\).

## Why the abelian-CM group-ring lemma cannot act

Krisman's proof uses the odd part

\[
\mathbb Q[G]^-
\]

of the CM group algebra.  A nonzero stable character relation in that
part contains a simple constituent, and the \(\{0,\pm1\}\) lemma turns
it into a difference of two CM weights.

The vectors \(a+\bar a\) and \(b+\bar b\) are instead trace vectors in
the trivial, complex-conjugation-even constituent.  Moreover Kummer
logarithms transform affinely by Tate periods under Betti monodromy;
they are not multiplicative characters of the Mumford--Tate torus of a
CM abelian variety.  Thus neither the representation nor the starting
stable lattice required by the CM proof is present.

## Consequence

**THEOREM.**  Rewriting \(\log2\) and \(\log3\) as logarithms of norms
from cyclotomic CM fields produces no nontrivial finite Galois orbit of
the hypothetical relation \(\log2\log3=q\).  Every conjugate is the same
trace relation.

**BARRIER.**  Fermat Jacobians and abelian CM periods can contain the
relevant cyclotomic coefficient fields, but the logarithms live in a
mixed Kummer extension and in the even trace direction.  The new
de Rham--Betti theorem for pure CM \(H^1\) does not move this relation
into its odd character module.

**TARGET.**  Any successful modular or CM construction must make a
Betti branch translation into an arithmetic conjugation, not merely
replace \(2\) and \(3\) by cyclotomic norms.  This points to a genuinely
mixed Shimura or regulator family with nontrivial extension monodromy.
