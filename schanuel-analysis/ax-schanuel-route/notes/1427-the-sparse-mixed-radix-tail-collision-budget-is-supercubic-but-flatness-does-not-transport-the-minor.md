# The sparse mixed-radix tail/collision budget is supercubic, but flatness does not transport the minor

## 1. The deliberately weakened combinatorial ledger

Keep the triangular packet of Note 1425, with

\[
 S_D=\{(i,j):i+j\leq D\},\qquad L=D+1,\qquad
 T=L+1=D+2,
\]

and

\[
 N=|S_D|={D+1\choose2}+D+1={D+2\choose2},\qquad
 I_D={D+2\choose3}.
\]

Write \(G_L=\log(1+t)+\tau_L\), where
\(\operatorname {ord}_0\tau_L=T\).  In a term of the determinant expansion,
let \(a_r\) be the terminal tail type of row \(r\): that row has used
\(a_r\) powers of \(\tau_L\).  Grouping the expansion by terminal type, as
in Note 1423, gives two unavoidable formal-order contributions.

* A row of type \(a\) has paid at least \(Ta\) tail order.
* If \(n_a\) rows have the same terminal type, alternation forces their
  surviving Taylor orders to be distinct.  The least possible sum is
  \(0+1+\cdots +(n_a-1)={n_a\choose2}\).

Thus every nonzero grouped term obeys

\[
 W(\boldsymbol n)
   \geq \sum_{a\geq0}\left(Ta n_a+{n_a\choose2}\right),
 \qquad \sum_{a\geq0}n_a=N.                         \tag{1.1}
\]

This statement uses the standard exterior-power collision lemma: the wedge
of \(n\) analytic Taylor flags in one terminal class starts no earlier than
orders \(0,1,\ldots,n-1\).  Any additional source-degree restriction,
missing Taylor coefficient, or row cap can only remove assignments.  We
therefore drop all of them in (1.1).  The result is a universal lower bound
for the tail/collision ledger, not an assertion that every relaxed assignment
is actually realized by the determinant.

For reference, the genuine row \(s=iL+j\) has the cap

\[
 a\leq\left\lfloor {i(D+1)+j\over D+2}\right\rfloor
 =\begin{cases}i,&j\geq i,\\ i-1,&j<i,
 \end{cases}                                             \tag{1.2}
\]

with the second case absent when \(i=0\).  Dropping (1.2) only lowers the
minimum and is therefore safe for the desired lower estimate.

## 2. Exact relaxed minimum

Adding the \((k+1)\)-st row to terminal type \(a\), with \(k\) rows already
there, costs

\[
                              Ta+k.                    \tag{2.1}
\]

Consequently the exact relaxed minimum \(C_T(N)\) is the sum of the \(N\)
smallest members, with multiplicity, of

\[
                    \{Ta+k:a,k\in\mathbf Z_{\geq0}\}. \tag{2.2}
\]

Put

\[
 Q_T(h)=\#\{(a,k):Ta+k\leq h\}
       =\sum_{a=0}^{\lfloor h/T\rfloor}(h-Ta+1).       \tag{2.3}
\]

If \(h\) is the least integer with \(Q_T(h)\geq N\), and
\(m=\lfloor(h-1)/T\rfloor\), then

\[
\boxed{
 C_T(N)=
 \sum_{a=0}^{m}\left((h-Ta)Ta+{h-Ta\choose2}\right)
 +(N-Q_T(h-1))h .}                                    \tag{2.4}
\]

Lattice-point summation also gives

\[
 C_T(N)={2\sqrt2\over3}\sqrt T\,N^{3/2}+O(TN+N).
                                                               \tag{2.5}
\]

For the triangular packet define

\[
 C_D=C_{D+2}\!\left({D+2\choose2}\right).
\]

Then

\[
                         C_D={1\over3}D^{7/2}+O(D^3). \tag{2.6}
\]

This is already one half-power above the arithmetic loss

\[
                         A_D=I_D\log(D+1)
                            ={1\over6}D^3\log D+O(D^3). \tag{2.7}
\]

## 3. A strict all-\(D\) comparison

In fact

\[
\boxed{C_D>I_D\log(D+1)\quad(D\geq1).}                \tag{3.1}
\]

For \(1\leq D<100\), formula (2.4), together with the rational upper bound
\(\log(D+1)\leq H_D\), is an exact finite check.  The least checked ratio is

\[
             \min_{1\leq D<100}{C_D\over I_DH_D}>2.014. \tag{3.2}
\]

Here is a coarse proof for every \(D\geq100\).  Let
\(h=\lfloor\sqrt{NT}/2\rfloor\).  The number of costs in (2.2) strictly
below \(h\) is at most

\[
                         {h^2\over T}+h.               \tag{3.3}
\]

For \(D\geq100\), one has \(h\geq\sqrt{NT}/3\),
\(h^2/T\leq N/4\), and \(h<N/12<N/3\).  Hence at least \(2N/3\) of the
chosen costs are at least \(h\), so

\[
 C_D\geq {2\over9}N\sqrt{NT}
      \geq {2\over9\sqrt2}ND^{3/2}.                  \tag{3.4}
\]

Since \(I_D=DN/3\), (3.1) now follows from

\[
 {2\over3\sqrt2}\sqrt D>\log(D+1).                   \tag{3.5}
\]

It holds at \(D=100\); its left side minus its right side is increasing
thereafter because \((D+1)^2>18D\).

## 4. What the comparison does, and does not, buy analytically

Formal order is not yet logarithmic smallness.  Suppose a proved analytic
estimate pays at least \(\kappa_{\rm tail}\) units of negative logarithm per
tail order and at least \(\kappa_{\rm coll}\) per collision order, after all
Cauchy and coefficient-extraction losses.  With

\[
                    \kappa=\min(\kappa_{\rm tail},
                                \kappa_{\rm coll}),
\]

the exact acceptance window is

\[
 \boxed{\kappa>\rho_D:={I_D\log(D+1)\over C_D}.}       \tag{4.1}
\]

The window tends to zero:

\[
                       \rho_D\sim{\log D\over2\sqrt D}. \tag{4.2}
\]

For orientation, the maximum over \(1\leq D\leq10^4\) occurs at \(D=8\)
and is approximately \(0.396492\).  Thus every fixed \(\kappa>0\) wins
eventually.  This conclusion is conditional on a uniform positive
\(\kappa\).  A purely formal vanishing order, or a Cauchy extraction whose
loss consumes it, gives \(\kappa=0\) and proves no analytic contradiction.

## 5. Rees and Gröbner degeneration do not carry the chosen minor

One might interpolate

\[
 G_{L,\varepsilon}(t)
 =G_L(t)+\varepsilon\bigl(\log(1+t)-G_L(t)\bigr),      \tag{5.1}
\]

so that \(\varepsilon=0\) is the mixed-radix triangular point and
\(\varepsilon=1\) is the true logarithm.  A finite jet of the desired minor
is a polynomial (or regular function) \(p_S(\varepsilon)\).  The calculation
at zero proves only

\[
                 p_S(0)\ne0\quad\Longrightarrow\quad
                 p_S\text{ is not identically zero}. \tag{5.2}
\]

It follows that the minor is nonzero for generic \(\varepsilon\), not that
it is nonzero at the specified point \(1\).

This failure persists in a completely flat family.  The line

\[
                   V_\varepsilon=\langle(1-\varepsilon,
                                             \varepsilon)\rangle
                   \subset\mathbf A^2                  \tag{5.3}
\]

has constant rank one.  Its first Plücker coordinate is nonzero at zero and
vanishes at one, while its second coordinate takes over.  Likewise

\[
       \mathbf k[\varepsilon,x]/(x-(1-\varepsilon))   \tag{5.4}
\]

is free of rank one over \(\mathbf k[\varepsilon]\): every fibre has local
length one and the monic leading term \(x\) is fixed, but the chosen constant
coefficient \(-(1-\varepsilon)\) vanishes at one.

Therefore Rees/Gröbner flatness can preserve a Hilbert polynomial, a local
intersection length, or total rank.  It does **not** preserve the
nonvanishing of one named Plücker coordinate.  If flatness is strengthened
to say that the exact square map defining this exact determinant is an
isomorphism in every fibre, then nonvanishing follows, but that strengthened
claim already contains the desired result.

Nor does qualitative flatness provide size.  The regular function

\[
                         p_\delta(\varepsilon)
                         =1-(1-\delta)\varepsilon      \tag{5.5}
\]

equals one at zero and the arbitrarily small nonzero number \(\delta\) at
one.  Heights or analytic zero-free control are indispensable for a lower
bound.

Finally, (5.1) is an infinite power-series family.  Truncating to every
finite jet makes algebraic deformation legitimate, but the exceptional set
of \(\varepsilon\)'s can depend on the jet order.  Passing to the full germ
requires uniformity absent from ordinary flatness.

## 6. What would make deformation useful

A deformation route must add at least one genuinely coordinate-level input:

1. a unique initial monomial of the specified Plücker coordinate, with a
   no-cancellation rule valid all the way to \(\varepsilon=1\);
2. total positivity or sign regularity along the real interval
   \([0,1]\); or
3. an explicit differential equation or determinant identity proving that
   this minor has no zero on that interval, together with quantitative
   height/size control.

Absent such an input, the robust usable result is the tail/collision budget
(3.1) and its analytic window (4.1), not transport of the mixed-radix minor
by flatness.

## 7. Verification

`tools/check-sparse-mixed-radix-tail-collision.py` verifies the exact
marginal-cost formula against enumeration, the row-cap identity, the finite
rational range in (3.2), the large-\(D\) inequalities, the numerical window,
and the flat-family counterexamples.
