# Note 1656. Irrational binomial germs lie outside arithmetic Gevrey and Nilsson--Gevrey value theory

## 1. The proposed repackaging

Let \(b\in\overline{\mathbf Q}^{\,*}\setminus\{1\}\), choose a logarithm

\[
 \lambda=\log b,
\]

and let \(\alpha\in\overline{\mathbf Q}\setminus\mathbf Q\).  At the algebraic
point \(x=b-1\), the two functions

\[
 L(x)=\log(1+x),\qquad U(x)=(1+x)^\alpha                 \tag{1.1}
\]

take the desired values \(L(b-1)=\lambda\) and
\(U(b-1)=b^\alpha\).  They satisfy the very small differential system

\[
 (1+x)L'=1,\qquad (1+x)U'=\alpha U.                      \tag{1.2}
\]

Moreover, \(L\) and \(U\) are algebraically independent over
\(\mathbf C(x)\).  Indeed, around \(t=1+x=0\), one turn sends

\[
 (\log t,t^\alpha)\longmapsto
 (\log t+2\pi i,e^{2\pi i\alpha}t^\alpha).              \tag{1.3}
\]

The multiplier in (1.3) is not a root of unity.  Applying all integral
powers of this monodromy to a putative polynomial relation and using the
linear independence of exponential-polynomial sequences forces every
coefficient to vanish.  Thus the obstruction below is not functional
algebraic dependence.  It is arithmetic.

## 2. The logarithm is a \(G\)-function but the irrational power is not

At \(x=0\),

\[
 L(x)=\sum_{n\geq1}\frac{(-1)^{n+1}}n x^n,\qquad
 U(x)=\sum_{n\geq0}{\alpha\choose n}x^n.                 \tag{2.1}
\]

The common denominator of the first \(N\) logarithm coefficients divides
\(\operatorname {lcm}(1,\ldots,N)\), whose logarithm is \(N+o(N)\).
Consequently \(L\) is a \(G\)-function.

The second series behaves completely differently.  Put
\(K=\mathbf Q(\alpha)\), let \(M\) be the normal closure of \(K\), and set
\(G=\operatorname {Gal}(M/\mathbf Q)\).  Define \(d_N\) to be the least
positive integer such that

\[
 d_N{\alpha\choose n}\in\mathcal O_K
 \quad(0\leq n\leq N).                                  \tag{2.2}
\]

Then

\[
 \boxed{\displaystyle
   \log d_N=\left(1-\frac1{|G|}+o(1)\right)N\log N.}     \tag{2.3}
\]

In particular, \(\log d_N=\Theta(N\log N)\), rather than \(O(N)\).

Here is the prime-ideal mechanism behind (2.3).  Discard the finite set of
primes dividing a denominator of \(\alpha\), the discriminant, or the index
of \(\mathbf Z[\alpha]\).  If the Frobenius of \(p\) in \(M\) is not the
identity, its permutation of the conjugates of \(\alpha\) has a cycle of
length \(f>1\).  The corresponding prime ideal \(\mathfrak p\mid p\) has
residue degree \(f\), and

\[
 \alpha-k\not\equiv0\pmod{\mathfrak p}
 \quad\hbox{for every }k\in\mathbf Z.                    \tag{2.4}
\]

Therefore

\[
 v_{\mathfrak p}\!\left({\alpha\choose N}\right)
       =-v_p(N!),
 \qquad v_p(d_N)=v_p(N!).                                \tag{2.5}
\]

For a completely split prime, a root of the minimal polynomial lifts
\(p\)-adically.  Counting integers in its residue class modulo \(p^j\)
shows that the remaining denominator exponent is only
\(O(\log_p N)\).  The finitely many discarded primes contribute \(O(N)\).
More explicitly, for the lift \(r_j\pmod {p^j}\),

\[
 v_{\mathfrak p}\!\left(\prod_{k=0}^{n-1}(\alpha-k)\right)
 =\sum_{j\geq1}\#\{0\leq k<n:k\equiv r_j\pmod {p^j}\}.    \tag{2.6}
\]

For \(p^j\leq n\), each count differs from
\(\lfloor n/p^j\rfloor\) by at most one; for \(p^j>n\), it cannot create
a denominator deficit because the corresponding term in \(v_p(n!)\) is
zero.  Hence the deficit is at most \(\lfloor\log_p n\rfloor\), uniformly
for \(n\leq N\).
Chebotarev gives density \(1-1/|G|\) for the nonidentity Frobenius primes,
and the prime number theorem applied to (2.5) gives (2.3).

There is also a simple upper bound which already proves the correct
scale.  Choose \(A\geq1\) with \(A\alpha\in\mathcal O_K\).  Since

\[
 {\alpha\choose n}
 =\frac{\prod_{k=0}^{n-1}(A\alpha-Ak)}{A^n n!},           \tag{2.7}
\]

one has \(d_N\mid A^N N!\).  Formula (2.3) says that a positive-density
part of this factorial denominator cannot cancel.

The same conclusion follows structurally from the minimal operator

\[
 ((1+x)D-\alpha)U=0.                                    \tag{2.8}
\]

Its exponent at \(x=-1\) is \(\alpha\).  The
André--Chudnovsky--Katz theorem says that a \(G\)-operator has rational
local exponents.  Since (2.8) is the minimal operator and \(\alpha\) is
irrational, it cannot be a \(G\)-operator and \(U\) cannot be a
\(G\)-function.  The denominator calculation identifies the exact
arithmetic failure, rather than merely detecting it from monodromy.

## 3. It does not belong to another arithmetic Gevrey order

For a rational \(s\), André calls \(f=\sum a_nx^n\) arithmetic Gevrey of
order \(s\) when both the conjugates and the common denominators of

\[
                         a_n/(n!)^s                       \tag{3.1}
\]

grow at most exponentially.  An infinite arithmetic Gevrey series of
order \(s\) has precise analytic Gevrey order \(s\).

The binomial series has radius exactly \(1\) for every conjugate of the
irrational algebraic \(\alpha\), so its precise analytic Gevrey order is
\(0\).  Hence order \(0\) is the only possible arithmetic Gevrey order.
But (2.3) violates its denominator condition.  Equivalently:

* for \(s<0\), (3.1) has factorial archimedean growth;
* for \(s=0\), (2.3) is superexponential;
* for \(s>0\), division by \((n!)^s\) adds a factorial denominator and
  cannot satisfy the required exponential common-denominator bound.

Thus

\[
 \boxed{(1+x)^\alpha\text{ belongs to no standard arithmetic Gevrey
 class of rational order.}}                              \tag{3.2}
\]

Calling it an ``order-one'' object is therefore incorrect.  Multiplying
the coefficient by \(n!\) merely moves the same cost: for algebraic-integral
\(\alpha\), \(n!{\alpha\choose n}=\alpha(\alpha-1)\cdots
(\alpha-n+1)\) is integral, but its conjugates have factorial size.

## 4. Nilsson--Gevrey and \(E/G\)-operator extensions still exclude it

André's arithmetic Nilsson--Gevrey class consists of finite sums

\[
 \sum c_{\rho,k,j}\,z^\rho(\log z)^k f_{\rho,k,j}(z),    \tag{4.1}
\]

where **\(\rho\in\mathbf Q\)** and the \(f_{\rho,k,j}\) are arithmetic
Gevrey series of the specified order.  At the singular point \(x=-1\),
our function is exactly \(t^\alpha\), with irrational algebraic exponent.
It is not in (4.1).  At the ordinary point \(x=0\), its coefficient series
fails the arithmetic condition by (2.3).  Changing the centre therefore
does not put it into the standard Nilsson--Gevrey category.

The same rational-exponent restriction occurs for local solutions of
\(G\)-operators and \(E\)-operators.  Finite ramification replaces
\(t^\alpha\) by \(u^{m\alpha}\); it never makes the exponent rational.
Manjra--Remmal's \(p\)-adic work proves structural statements about
minimal operators of genuine \(E\)-functions.  It does not enlarge the
coefficient class to irrational binomial germs and contains no theorem
asserting algebraic independence of the two values in (1.1).
In fact, their local-radius analysis explicitly finds a positive-density
set of primes with maximal \(p\)-adic obstruction whenever a regular
singular system has an irrational exponent.  This is the operator-level
counterpart of the non-split-prime calculation (2.4)--(2.5), not a way
around it.

## 5. No available value theorem gives the anchored pair

Even membership in a differential class must be kept separate from a
value theorem.

1. Siegel--Shidlovsky--Beukers applies to \(E\)-functions at nonzero
   algebraic points.  \(U\) is not an \(E\)-function.
2. André's algebraic-independence theorem for holonomic arithmetic Gevrey
   series applies to negative order.  Our germ has no arithmetic Gevrey
   order at all.
3. There is no general Siegel--Shidlovsky specialization theorem for
   \(G\)-functions; such an analogue is false in general.  In any event,
   only \(L\), not \(U\), is a \(G\)-function.
4. André explicitly notes that his structural theorem for arithmetic
   Nilsson--Gevrey series did not yield the corresponding value theorem;
   the broader algebraic-independence statement was posed as a
   conjecture.  Our irrational exponent is outside even that class.
5. Recent work on values of order \(+1\) arithmetic Gevrey series uses
   Borel--Laplace sums and, for its strongest independence consequences,
   states additional conjectures.  It does not apply to the convergent
   series (2.1), which is not arithmetic Gevrey of order \(+1\).

At \(x=b-1\), Gel'fond--Schneider proves that \(b^\alpha\) is
transcendental, and Lindemann proves that every nonzero \(\log b\) is
transcendental.  These are two one-coordinate statements.  They do not
prove

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}
       \overline{\mathbf Q}(\log b,b^\alpha)=2.           \tag{5.1}
\]

The genuine positive family from Note 1648---root-of-unity \(b\) and
nonreal quadratic \(\alpha\)---comes from Nesterenko's modular theorem,
not from arithmetic Gevrey specialization.

## 6. What direct Padé construction pays

The low-rank system (1.2) is still a legitimate source of Padé
approximants.  However, an order-\(T\) Taylor construction using \(U\)
must clear the coefficients

\[
 {\alpha\choose0},\ldots,{\alpha\choose T}.
\]

By (2.3), this costs

\[
 \log d_T=\left(1-\frac1{|G|}+o(1)\right)T\log T.        \tag{6.1}
\]

In the usual \(G/E\)-function Padé setting the corresponding arithmetic
cost is only \(O(T)\).  Replacing the binomial basis by falling factorials
does not remove (6.1); it transfers it to archimedean coefficient size.
Consequently the standard determinant/product-formula ledger acquires a
positive \(T\log T\) height term.  It supplies no negative term and no
\(o(D^2h)\) improvement over the critical Roy--Waldschmidt scale.

This is not a theorem that every imaginable Padé construction must fail.
It identifies what a successful new construction has to do: exploit
cancellation simultaneously at the positive-density set of non-split
primes in (2.5), without recreating the same factorial growth at the
archimedean places, and then provide a two-value specialization theorem.
No audited André--Chudnovsky--Manjra result supplies that cancellation.

## 7. Conclusion

The repackaging (1.1) gives an elegant rank-three differential system and
functional algebraic independence, but it does not enter the existing
arithmetic Gevrey machinery.  The exact obstruction is

\[
 \boxed{
 \log\operatorname {den}\left({\alpha\choose0},\ldots,
 {\alpha\choose N}\right)
 \sim\left(1-|G|^{-1}\right)N\log N.}                    \tag{7.1}
\]

Hence this route currently stops strictly before the desired value
statement.  A useful new theorem would have to be an arithmetic
specialization theory for regular singular systems with algebraic
irrational exponents and factorial-density denominators, not merely an
extension of the vocabulary of Nilsson series.

## 8. Primary sources

* Y. André, *Séries Gevrey de type arithmétique, I. Théorèmes de
  pureté et de dualité*, Annals of Mathematics **151** (2000), 705--740,
  https://doi.org/10.2307/121046.
* Y. André, *Séries Gevrey de type arithmétique, II. Transcendance sans
  transcendance*, Annals of Mathematics **151** (2000), 741--756,
  https://doi.org/10.2307/121047.
* Y. André, *Arithmetic Gevrey Series and Transcendence: A Survey*,
  Journal de Théorie des Nombres de Bordeaux **15** (2003), 1--10,
  https://doi.org/10.5802/jtnb.383.
* S. Manjra and S.-E. Remmal, *Équations différentielles \(p\)-adiques et
  séries Gevrey arithmétiques*, Mathematische Annalen **334** (2006),
  37--64, https://doi.org/10.1007/s00208-005-0696-5.
* S. Fischler and T. Rivoal, *Relations between values of arithmetic
  Gevrey series, and applications to values of the Gamma function*,
  Journal of Number Theory **261** (2024), 36--54,
  https://doi.org/10.1016/j.jnt.2024.02.016.
