# Compressed curvature flattening costs linear degree in the contact order

## 1. Question left by Note 1487

Note 1487 shows that the terminal split Mahler block does not survive a
general excess-normal quadratic bend inside the same ambient degree box.
There is nevertheless an exact analytic flattening.  The question is
whether truncating only the **whole Mahler block**, rather than a complete
formal coordinate system, can retain

\[
 \deg=O(D),\qquad h=O(D^2),\qquad T\asymp D^2.          \tag{1.1}
\]

This note gives a sharp answer for a natural family of transverse curves.
Compressing before truncation improves the naive degree cost from
\(\Theta(sT)\) in the normalization coordinate to
\(\Theta(s+T)\), but \(\Theta(T)\) remains unavoidable.  Hence a quadratic
contact order forces quadratic transported degree and cannot meet (1.1).

## 2. Exact analytic flattening of a transverse curve

Let \(k\) have characteristic zero and let \(g\in k[u]\) be a square-free
polynomial of degree \(r\ge1\).  On the open set \(g(u)\ne0\), consider

\[
 V_g:\quad(x_1,x_2,y_1,y_2)=(u,u,1,g(u))              \tag{2.1}
\]

in \(\mathbf G_a^2\times\mathbf G_m^2\).  It is smooth and transverse to

\[
 \delta_i=\partial_{x_i}+y_i\partial_{y_i}.
\]

Along the leaf through parameter \(u\),

\[
 (x_1,x_2,y_1,y_2)
 =(u+z_1,u+z_2,e^{z_1},g(u)e^{z_2}).                   \tag{2.2}
\]

Put, formally near \(y_1=1\),

\[
 U=x_1-\log y_1,\qquad
 X=y_1,\qquad Y={y_2\over g(U)},\qquad A=x_2-x_1.       \tag{2.3}
\]

On (2.2) these become

\[
                         (U,X,Y,A)=(u,e^{z_1},e^{z_2},z_2-z_1). \tag{2.4}
\]

Thus (2.3) is the exact formal gauge carrying every split Mahler polynomial
\(H(A,X,Y)\) to the curved family.  Note 1485 proves that this gauge cannot
be rational to all orders.  We now measure its optimal finite truncation.

## 3. Exact pole order of the truncated gauge

Write \(b=y_1-1\), \(t=\log(1+b)\), and define

\[
 C_{k,q}(x)=[b^q]\,g(x-\log(1+b))^{-k}.               \tag{3.1}
\]

**Lemma 3.1.**  If \(k\ge1\), then at every root \(\alpha\) of \(g\),

\[
                         \operatorname {ord}_\alpha C_{k,q}=-(k+q). \tag{3.2}
\]

**Proof.**  Expand first in \(t\):

\[
 g(x-t)^{-k}=\sum_{j\ge0}{(-t)^j\over j!}
                    {d^j\over dx^j}g(x)^{-k}.          \tag{3.3}
\]

At a simple root of \(g\), the \(j\)-th summand has pole order exactly
\(k+j\), with nonzero leading coefficient.  Since
\(t=b+O(b^2)\), the coefficient of \(b^q\) receives from \(j=q\) a term
of pole order \(k+q\); every \(j<q\) contribution has smaller pole order.
It cannot cancel the leading pole.  \(\square\)

Consequently, for \(1\le k\le s\) and \(0\le q<N\), the least common
polynomial denominator is exactly

\[
                         \boxed{g(x)^{s+N-1}.}          \tag{3.4}
\]

This is both an upper and a lower bound, not merely a denominator produced
by one algorithm.

## 4. Compress the whole homogeneous Mahler block

Let

\[
 H(A,X,Y)=\sum_{k=0}^s X^{s-k}Y^k A_k(A),              \tag{4.1}
\]

where \(A_0A_s\ne0\) and \(\deg H\le D\).  All terminal blocks in Notes
1476--1482 have this form.  Instead of first truncating \(g(U)^{-1}\) and
then taking its \(k\)-th powers, define the compressed truncation

\[
 \mathscr H_{<N}=
 \sum_{k=0}^s y_1^{s-k}y_2^kA_k(x_2-x_1)
 \sum_{q=0}^{N-1}C_{k,q}(x_1)(y_1-1)^q.               \tag{4.2}
\]

For \(k=0\), take \(C_{0,0}=1\) and \(C_{0,q}=0\) for \(q>0\).  Put

\[
 P_{H,N}=g(x_1)^{s+N-1}\mathscr H_{<N}.                \tag{4.3}
\]

By (3.4), (4.3) is a polynomial.  It agrees with

\[
 g(x_1)^{s+N-1}
 H\left(x_2-x_1,y_1,{y_2\over g(x_1-\log y_1)}\right) \tag{4.4}

modulo \((y_1-1)^N\).  Since \(y_1-1=e^{z_1}-1\) has leaf order one,
all restricted jets of total order below \(N\) agree.  Taking \(N=T\)
therefore transports membership in \(J_T\); taking \(N=T+1\) also
transports the first order-\(T\) symbol.

### Theorem 4.1 (sharp degree ledger)

The compressed lift satisfies

\[
 r(s+N-1)
 \le \deg P_{H,N}
 \le r(s+N-1)+(N-1)+D.                                \tag{4.5}
\]

The lower bound remains true for every polynomial representative of the
same truncated rational section.

**Proof.**  Lemma 3.1 proves that the pole divisor of (4.2) has the exact
component

\[
                         (s+N-1)\operatorname {div}(g). \tag{4.6}
\]

It must be cleared by any polynomial representative, proving the intrinsic
lower bound.  Alternatively, in (4.3) the \(y_2^0\) term is

\[
 g(x_1)^{s+N-1}y_1^sA_0(x_2-x_1),                     \tag{4.7}
\]

and cannot cancel against a term of positive \(y_2\)-degree.

After the common denominator is cleared, every coefficient has
\(x_1\)-degree at most \(r(s+N-1)\), its truncation has
\((y_1-1)\)-degree at most \(N-1\), and the remaining Mahler factor has
degree at most \(D\).  This gives the upper bound.  \(\square\)

The naive route--truncate \(g(U)^{-1}\) with denominator \(g(x)^N\), then
raise it to powers through \(s\)--would clear \(g(x)^{Ns}\).  Thus direct
block compression is a genuine improvement:

\[
                         Ns\quad\rightsquigarrow\quad N+s-1.     \tag{4.8}
\]

The remaining linear dependence on \(N\) is nevertheless sharp.

## 5. Height upper bound

Assume \(g\in\mathbf Z[u]\) is primitive, and use primitive coefficient
height.  Expansion (3.3), followed by the classical identity

\[
 {\log(1+b)^j\over j!}
   =\sum_{q\ge j}{s(q,j)\over q!}b^q                 \tag{5.1}
\]

with signed Stirling numbers, gives after clearing the denominator (3.4)
and a scalar dividing \((N-1)!\):

\[
 h(P_{H,N})\le h(H)+
 O_r\left((s+N)(h(g)+\log(s+N+1))\right).             \tag{5.2}
\]

This bound includes the powers of \(g\), derivatives in (3.3), binomial
convolutions, and the change from powers of \(\log(1+b)\) to powers of
\(b\).  It is an upper bound; it does not claim that the factorial scalar is
always primitive.  In special families the true correction height can be
only \(\Theta(N)\).

The degree obstruction below is therefore stronger and does not depend on
settling the sharp primitive height of this transition.

## 6. Quadratic contact is incompatible with linear transported degree

For a balanced terminal Mahler block,

\[
                         s=\Theta(D),\qquad T=\Theta(D^2). \tag{6.1}
\]

To preserve its first nonzero symbol, take \(N=T+1\).  Theorem 4.1 gives

\[
                         \boxed{\deg P_{H,T+1}\ge r(s+T)
                         =\Omega_g(D^2).}              \tag{6.2}
\]

The constructive upper bound is also \(O_g(D^2)\), so the optimal degree
scale of this curvature-flattening method is exactly quadratic.  Its height
bound is

\[
                         h(P_{H,T+1})\le h(H)+O_g(D^2\log D). \tag{6.3}
\]

Thus compressed finite-order flattening avoids the cubic cost predicted by
full coordinate substitution in Note 1485, but it still cannot supply the
linear degree hypothesis of Note 1478.  Inserting
\(D_M=\Omega(D^2)\), \(S=O(D)\), and \(V=O(D^2\log D)\) into Massold's
quotient gives, for \(d=\dim V\ge1\),

\[
 {S^dV\over D_M^d(D_M+H)}
 \ll {D^dD^2\log D\over D^{2d}D^2}
 ={\log D\over D^d}\longrightarrow0.                 \tag{6.4}
\]

Even an ideal \(O(D^2)\) primitive height would not repair this degree
loss.

## 7. Scope and remaining positive exit

The theorem applies to the explicit but broad algebraic family (2.1) and
to the natural exact flattening forced by its leaf invariant
\(U=x_1-\log y_1\).  The pole lower bound is intrinsic for the resulting
truncated rational section; it is not an artefact of expanding coordinates
one at a time.

It does not prove that every conceivable auxiliary on a minimal Schanuel
locus must be obtained by flattening a split Mahler block.  The remaining
positive possibility is more rigid:

> construct the terminal kernel directly in the degree-filtered map
> \(j^{<T}_{V,D}\), with cancellations involving the actual higher Gauss
> jets of \(V\), rather than conjugating those jets to the split model.

Such a construction would have to use special exceptional-intersection
identities of the actual minimal locus.  General formal Frobenius,
restricted Rees symbols, and compressed curvature correction do not retain
the required \(O(D)\) degree.

## 8. Exact checker

`tools/check-compressed-curvature-flattening.py` verifies, for exact
rational examples, the pole law \(k+q\), the optimal common exponent
\(s+N-1\), the improvement over the naive exponent \(sN\), preservation of
the truncated leaf series, and the degree bounds in Theorem 4.1.
