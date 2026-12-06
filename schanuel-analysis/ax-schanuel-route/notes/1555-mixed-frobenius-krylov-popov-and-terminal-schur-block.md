# Note 1555. Mixed Frobenius/Krylov Popov reduction and the terminal Schur block

Note 1553 separates the saturated arithmetic rows at the threshold \(pr=T\):
below the threshold they are divided Fermat-quotient/Krylov rows, while above
it they are Frobenius powers, subsequently coupled by complete Newton
reduction. This note puts that mixed family into a natural shifted row
echelon form. It records both a useful predictable-leading-monomial theorem
and two obstructions to an overly rigid all-degree formulation.

The statements below are deliberately divided into an elementary theorem,
finite exact scans, counterexamples, and a proposed all-parameter target.

## 1. Shifted Newton--Schreyer order

Let \((q,v)\) denote the coefficient of \(K^qG_v\) in the central Newton
basis. On the high Ferrers window order the coordinates decreasingly by

\[
                  (q+v,\ v,\ q).                       \tag{1.1}
\]

Thus the module position \(v\) has shift \(v\), and the shifted degree of
\(K^qG_v\) is \(q+v\). Start with the saturated arithmetic rows: divide the
row indexed by \(r\) by its forced factor \(p\) when \(pr<T\), reduce modulo
\(p\), and then apply complete monic Newton reduction. Scalar Gaussian
elimination in the coordinate order (1.1) will be called the shifted
Newton row-Popov reduction.

This terminology must not be overread. The retained high Ferrers window is
not stable under multiplication by \(K\). We are reducing a finite
\(\mathbf F_p\)-row space, not proving that it is a free
\(\mathbf F_p[K]\)-module with a polynomial-matrix Popov basis.

## 2. The theorem that really follows from row reduction

**Theorem 2.1 (finite scalar PLM).** Let \(B_1,\ldots,B_s\) be the nonzero
reduced rows obtained in the order (1.1). Their leading coordinates are
distinct. For constants \(a_i\in\mathbf F_p\), not all zero,

\[
 \operatorname{LM}\!\left(\sum_i a_iB_i\right)
   =\max\{\operatorname{LM}(B_i):a_i\ne0\}.           \tag{2.1}
\]

In particular, if all saturated rows survive the reduction, the high
projection is injective.

**Proof.** Take the largest leading coordinate among the rows with nonzero
coefficient. No smaller-leading row contains that coordinate after reduced
row echelon elimination, and no other row has the same leading coordinate.
Its coefficient therefore cannot cancel. This proves (2.1). \(\square\)

The theorem is valid for every finite matrix over every field. What remains
open is a uniform description of enough of these pivots to prove survival of
all rows without carrying out the elimination separately for each \(D,p\).

## 3. Exact counterexamples to rigid formulations

Two tempting stronger statements are false.

1. **Prime-independent leading coordinates fail first at \(D=7\).** There
   is one saturated row. Its shifted Newton leading coordinate is
   \((19,1)\) at \(p=11\), but \((16,3)\) at \(p=13\). Hence even rank one
   has no fixed prime-independent coordinate pivot in the order (1.1).

2. **The raw mixed generators are not always weak Popov.** The first
   collision occurs at \((D,p)=(12,13)\). All three rows are forced-content
   rows and their raw leading coordinates are

   \[
                    (47,2),\ (44,4),\ (44,4).          \tag{3.1}
   \]

   The last two rows must be coupled before their leading coordinates
   separate.

These are exact counterexamples, not failures of a heuristic or of floating
point arithmetic. They rule out a proof based on a universal coordinate
staircase or on declaring the input rows already in weak Popov form.

## 4. The \(D=21\) boundary and coupled block

Here \(h=9\), \(T=123\), and there are \(R=5\) rows. For every prime
\(21<p<123\), the first four reduced leading coordinates are

\[
                  (129,3),\ (131,1),\ (128,3),\ (129,2).       \tag{4.1}
\]

Thus a four-row upper block is stable throughout this complete prime range.
The fifth coordinate is generically \((130,1)\), with exactly the following
exceptions:

\[
\begin{array}{c|c|c}
p&\text{fifth leading coordinate}&\text{shifted degree}\\ \hline
31&(124,0)&124\\
41&(123,0)&123\\
43&(129,0)&129\\
73&(125,5)&130.
\end{array}                                                    \tag{4.2}
\]

At \(p=41\) the ordered shifted row degrees are

\[
                      (132,132,131,131,123).           \tag{4.3}
\]

The last reduced row is \(35\) times the original third row modulo \(41\).
It is therefore precisely the boundary Frobenius pivot \(3p=T\), rather
than a hidden cancellation.

At \(p=73\) the degrees are

\[
                      (132,132,131,131,130),           \tag{4.4}
\]

and the last reduced row has input-row coefficient vector
\((0,20,0,28,0)\). This is the genuine rows-2/4 coupling observed in Note
1553. It is the smallest part of the example which cannot be explained by
the threshold pivots separately.

## 5. What is finite evidence

The assertions in Sections 3 and 4 come from exact arithmetic scans, with
all relevant primes included. They establish:

* the stated minimal failures through the ranges used to prove minimality;
* the complete \(D=21\) pattern for every \(21<p<123\);
* scalar PLM after performing the row reduction in each case.

They do **not** establish an all-\(D\) formula for the leading coordinates,
an all-\(D\) bound on the number of unstable terminal rows, or a polynomial
module Popov theorem. In particular, finite row reduction cannot by itself
replace the required uniform injectivity proof.

A subsequent exhaustive scan over every prime \(D<p<T\), for
\(5\le D\le40\), measures

\[
 b(D)=R-\bigl(\hbox{longest common prefix of all shifted-Popov
 leading-position sequences}\bigr).
\]

It finds \(b(D)\le3\) throughout this range.  The value \(3\) occurs at
\(D=14,17,28\).  At \(D=9,10,14\) the common prefix is empty; in particular,
at \(D=14\) the whole three-row matrix is the unstable block.  Thus the
stable prefix need not be nonempty in small degree.  The stronger asymptotic
possibility \(b(D)\le3\) survives through \(D=38\), but fails at
\(D=39\): there \(R=10\), the common prefix has length \(6\), and
\(b(39)=4\).  The complete scan through \(D=40\) has no larger suffix.

## 6. Revised all-parameter target: a bounded terminal Schur block

The data suggest replacing a fixed full staircase by a stable prefix plus a
prime-dependent terminal block, allowing the stable prefix to be empty in
small degree. The useful statement to seek is the following.

**Terminal-block conjecture.** There is an explicit function
\(b(D)=o(R(D))\), such that for every prime
\(D<p<T(D)\), the first \(R(D)-b(D)\) shifted Newton leading positions are
independent of \(p\). After eliminating those stable rows, the remaining
Schur complement has dimension at most \(b(D)\) and is nonsingular.

A weaker but still useful version may allow \(b(D)=o(R(D))\).  Here
\(R(D)\sim D/4\), whereas the number of active Newton layers in the high
Ferrers rim is only \(O(D^{1/3})\); these are different quantities.  The
theorem must include both parts:

1. a combinatorial/Newton-Hessenberg argument which bounds the unstable
   suffix uniformly; and
2. an arithmetic Fitting or Bezout argument proving that its terminal Schur
   determinant is a unit for every \(p>D\).

The scan disproves a constant bound of three at \(D=39\).  In view of the
growing \(O(D^{1/3})\) active Newton-layer packet from Note 1549, the revised
quantitative target is \(b(D)=O(D^{1/3})\), with an explicit constant and a
matching growing-block subresultant.  The \(D=21\) calculation gives
\(b(21)=1\) in the natural order. It explains
both the \(p=41\) boundary and the \(p=73\) coupling without pretending that
their final pivots coincide. Measuring the minimal common-prefix defect for
larger \(D\) is therefore the next computational-algebra experiment; proving
its bound is the next mathematical step.

`tools/check-mixed-frobenius-krylov-popov.py` verifies Theorem 2.1 in the
tested matrices, the two minimal counterexamples, and the complete \(D=21\)
regression including the \(p=41\) and \(p=73\) row combinations.
`tools/scan-mixed-popov-terminal-schur-block.py` performs the all-prime scan
through a user-selected degree.  It verifies \(b(D)\le3\) through \(D=38\)
and records the first four-dimensional suffix at \(D=39\).
