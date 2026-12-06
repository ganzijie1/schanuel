# Note 1498. Scalar semisimple projectors spend the terminal contact

## 1. Scope and conclusion

Note 1495 shows that, on the actual saturated contact lattice \(K_T\) with
\(T\geq s+1\), the Fermat--Jordan operator has no exceptional Smith
directions: a Vandermonde argument gives
\[
       (K_T/pK_T)\cap\ker N=0.
\]
Thus a semisimple projection does not extract an already present exceptional
subspace of \(K_T\).  It necessarily moves the vector out of the high-contact
lattice.  This note computes the exact cost for every *single scalar
polynomial* in \(D\).

Write \(q=s+1\),
\[
 B(X)=\prod_{j=0}^{q-1}(X-j),\qquad P(X)=B(X)^m,
 \qquad H(X)=B(X)^{m-1}.
\]
On \(E_{s,m}=\bigoplus_j\mathbb Z[z]_{<m}e^{jz}\), the minimal scalar
semisimple projector is \(H(D)\), of degree
\[
                    d=q(m-1).                                \tag{1.1}
\]
For terminal contact \(T=qm-1\), it leaves exactly
\[
                    T-d=q-1=s                                \tag{1.2}
\]
orders of contact.  The familiar \(P'(D)\) is a nonminimal projector of
degree \(T\) and leaves none.  If \(p>q-1\), applying and integrally
normalizing \(D^p-D\) to the minimal projector also has canonical degree
exactly \(T\), so it consumes the remaining contact and leaves no
\(p-1\)-wide jet window.

The statement is intentionally limited to one scalar polynomial acting
uniformly on all frequency blocks.  It does not exclude a block-dependent
construction, a matrix-valued projector, or an enlarged module with new
integral structure.  Such an input would have to carry its own height,
saturation, and contact analysis.

## 2. Exact action of \(P'(D)\)

On the \(j\)-th block put \(D=jI+N\), where \(N^m=0\).  Factor
\(P(X)=(X-j)^mR_j(X)\), with
\[
             R_j(j)=\prod_{\ell\ne j}(j-\ell)^m.
\]
Then
\[
 P'(X)=m(X-j)^{m-1}R_j(X)+(X-j)^mR_j'(X).
\]
Substitution gives the exact identity
\[
 P'(j+N)=m\prod_{\ell\ne j}(j-\ell)^mN^{m-1}\pmod {N^m}.     \tag{2.1}
\]
Its image is the line \(\ker N=\mathbb Ze_{j,0}\).  Consequently, for every
prime \(p\),
\[
 (D^p-D)P'(D)|_{E_j}=(j^p-j)P'(D)|_{E_j}equiv0\pmod p.       \tag{2.2}
\]
The divisibility is real, but \(\deg P'=qm-1=T\): this projector has already
spent all terminal contact before (2.2) is used.

## 3. Classification and degree lower bound

### Theorem 3.1

Let \(S\in\mathbb Q[X]\).  The following are equivalent:

1. \(S(j+N)E_j\subseteq\ker N\) for every \(0\leq j<q\);
2. \(S^{(a)}(j)=0\) for every \(j\) and \(0\leq a<m-1\);
3. \(H(X)\mid S(X)\).

If the action on every block is required to be nonzero, then every \(j\) is
a zero of order exactly \(m-1\).  In particular every nonzero uniform scalar
projector satisfies
\[
                  \deg S\geq q(m-1),                         \tag{3.1}
\]
and equality forces \(S=cH\).

### Proof

Taylor expansion in the nilpotent variable gives
\[
 S(j+N)=\sum_{a=0}^{m-1}\frac{S^{(a)}(j)}{a!}N^a.            \tag{3.2}
\]
Apply this matrix to \(e_{j,m-1}\), and compare the independent basis
vectors \(e_{j,m-1-a}\).  Its image lies in \(\ker N\) precisely when the
coefficients for \(a<m-1\) vanish.  These are exactly the stated root
multiplicities, hence exactly divisibility by \(H\).  The remaining claims
follow from degrees. \(\square\)

For the terminal perfect-contact vector \(f\), one has
\(f^{(0)}(0)=\cdots=f^{(T-1)}(0)=0\) and \(f^{(T)}(0)\ne0\).  Since \(H\) is
monic of degree \(d\),
\[
 (H(D)f)^{(r)}(0)=0\ (r<T-d),\qquad
 (H(D)f)^{(T-d)}(0)=f^{(T)}(0)\ne0.                           \tag{3.3}
\]
Thus (1.2) is an equality, not merely a lower bound.  No scalar semisimple
projector can leave more terminal contact.

## 4. Primitive height and small-prime content

Both \(B\) and \(H=B^{m-1}\) are monic and primitive.  Because their roots
are nonnegative and their coefficients alternate in sign,
\[
 ((q-1)!)^{m-1}\leq \operatorname{ht}(H)\leq(q!)^{m-1}.       \tag{4.1}
\]
The lower bound is the coefficient of \(X^{m-1}\); the upper bound is the
sum of the absolute coefficients, \(|H(-1)|=(q!)^{m-1}\).  Hence
\[
             \log\operatorname{ht}(H)=\Theta(mq\log q).      \tag{4.2}
\]

For completeness, the standard falling-factorial content lemma is
\[
 \operatorname{cont}(B')=c_q:=\frac{q}{\operatorname{rad}(q)}.             \tag{4.3}
\]
Indeed, for each prime \(\ell\), grouping the factors of \(B\) by residues
modulo \(\ell\), differentiating, and iterating the grouping through
\(v_\ell(q)\) levels gives
\[
 v_\ell(\operatorname{cont}(B'))=\max(v_\ell(q)-1,0).
\]
At the last level the derivative is nonzero modulo \(\ell\), proving
equality rather than only divisibility.  Therefore
\[
 \operatorname{cont}(P')=m c_q,
 \qquad (P')_{\rm prim}=H\frac{B'}{c_q}.                      \tag{4.4}
\]
The primitive height obeys the similarly sharp factorial sandwich
\[
 \frac{((q-1)!)^m}{c_q}
 \leq\operatorname{ht}((P')_{\rm prim})
 \leq\frac{(q!)^m}{c_q}\sum_{a=1}^{q}\frac1a.                \tag{4.5}
\]

There is a useful distinction between polynomial content and the content of
the induced block matrix.  Put
\[
 g_q=\gcd_{0\leq j<q}j!(q-1-j)!
     =\frac{(q-1)!\,q}{\operatorname{lcm}(1,\ldots,q)}.       \tag{4.6}
\]
The nonzero block weights of \(H(D)\) have common divisor
\(g_q^{m-1}\), while those of \(P'(D)\) have common divisor \(m g_q^m\).
All their prime divisors are at most \(q\).  Thus these possibly large
factorial contents are small-prime contents; they do not supply the desired
large primes \(p>s\).  Dividing the polynomial \(P'\) by its primitive
content leaves block-matrix content \(g_q^m/c_q\).

## 5. Normalized Fermat action has terminal degree

Let \(p>s=q-1\) be prime and define
\[
              a_p(j)=\frac{j^p-j}{p}\in\mathbb Z.
\]
There is a unique interpolation polynomial \(A_{p,1}\) of degree at most
\(s\) with \(A_{p,1}(j)=a_p(j)\) for \(0\leq j\leq s\).  Newton expansion
and \(X^p=\sum_k {p\brace k}X^{\underline{k}}\) give
\[
 A_{p,1}(X)=\sum_{k=2}^{s}\frac{{p\brace k}}pX^{\underline{k}}
 \in\mathbb Z[X].                                            \tag{5.1}
\]
For \(2\leq k<p\), the Stirling number \({p\brace k}\) is divisible by
\(p\).  If \(s\geq2\), every displayed coefficient is positive and the
last is nonzero, so
\[
                       \deg A_{p,1}=s.                        \tag{5.2}
\]

As endomorphisms of \(E_{s,m}\), or equivalently modulo \(P(D)\),
\[
        (D^p-D)H(D)=pH(D)A_{p,1}(D).                          \tag{5.3}
\]
For \(s\geq2\), the normalized operator on the right has degree
\[
 q(m-1)+s=qm-1=T.                                             \tag{5.4}
\]
Therefore its value on the terminal vector is already a nonzero multiple of
the first nonzero terminal jet.  It leaves contact zero, whereas retaining a
genuine Fermat difference would require another \(p-1\) jet levels.  The
budget deficit is exact.

The cases \(s=0,1\) are degenerate: every frequency is \(0\) or \(1\), so
\(j^p-j=0\) identically and the Fermat action after projection is zero.

## 6. Parallel powers do not reopen the window

For \(r\geq1\), let \(A_{p,r}\) be the degree-at-most-\(s\) interpolant of
\(a_p(j)^r\) on \(0,\ldots,s\).  Since \(A_{p,1}\in\mathbb Z[X]\), it is
the remainder of \(A_{p,1}^r\) modulo the monic polynomial \(B\), hence
\(A_{p,r}\in\mathbb Z[X]\).  Moreover the falling-factorial structure
constants are nonnegative.  The positive \(X^{\underline2}\) and
\(X^{\underline s}\) coefficients in (5.1) imply
\[
                  \deg A_{p,r}=s\qquad(s\geq2).               \tag{6.1}
\]
Thus on the exponential-polynomial module
\[
       (D^p-D)^rH(D)=p^rH(D)A_{p,r}(D),                       \tag{6.2}
\]
and the normalized representative again has degree exactly \(T\), for
every \(r\geq1\).

So parallel Fermat powers merely change the terminal block weights from
\(a_p(j)\) to \(a_p(j)^r\).  Before normalization they exhibit the tautological
factor \(p^r\); after exact normalization they are still terminal functionals
and provide no contact or jet window.  No further \(p\)-content of
\(A_{p,r}\) is forced uniformly: such a claim would depend on Fermat
quotients (and possible Wieferich phenomena), not on the projector algebra.

## 7. Route consequence

For scalar uniform functional calculus, the ledger is definitive:

| operator | degree | terminal contact left |
|---|---:|---:|
| minimal projector \(H(D)\) | \(q(m-1)\) | \(q-1=s\) |
| derivative projector \(P'(D)\) | \(qm-1\) | \(0\) |
| normalized \((D^p-D)^rH(D)/p^r\) | \(qm-1\) | \(0\) |

Since the relevant Fermat primes satisfy \(p>s\), even the minimal projector
leaves fewer than \(p\) contact levels, and the normalized arithmetic
operator consumes the rest.  Hence it cannot furnish the first nonzero jet
with a retained \(p-1\) difference window.

The surviving research question is narrower: can a genuinely block-dependent
or matrix-valued integral projector beat degree \(q(m-1)\) without paying the
same cost in denominators, source-lattice index, or height?  Nothing in this
note rules that out, but it is new structure rather than a scalar refinement
of \(P'(D)\).

The checker `tools/check-scalar-semisimple-projector.py` verifies (2.1), the
degree obstruction in finite linear systems, the content and height formulas,
the interpolation identities, and the exact terminal degrees of Fermat
powers.
