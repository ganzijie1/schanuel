# Note 1865. The full mixed dilation orbit is a typical exponential cylinder

## 1. Setup and verdict

Continue in the algebraic-direction branch

\[
 a=\lambda\alpha,\qquad
 \alpha=(\alpha_1,\ldots,\alpha_n)\in
   \overline{\mathbf Q}^{\,n},qquad
 b=e^a,                                                \tag{1.1}
\]

where \(\lambda\ne0\) and the \(\alpha_i\) are linearly independent over
\(\mathbf Q\).  Let

\[
 L_\alpha=\{t\alpha:t\in\mathbf A^1\}\subset\mathbf G_a^n
\]

and consider the complete integer mixed-dilation orbit

\[
 \mathcal O(a,b)=\{(ra,b^r):r=1,2,3,\ldots\}.        \tag{1.2}
\]

Its Zariski closure has an exact description:

> **Mixed-orbit theorem.**
> \[
> \operatorname {Zcl}_{\overline{\mathbf Q}}\mathcal O(a,b)
>   =L_\alpha\times\mathbf G_m^n                    \tag{1.3}
> \]
> if and only if there is no nonzero \(m\in\mathbf Z^n\) such that
> \(b^m\) is a root of unity.

In particular, the no-ACE hypothesis implies (1.3), since every root of
unity is algebraic.  The converse with ACE is false: a non-torsion
algebraic character does not prevent the orbit from being dense.

The closure (1.3) does not contradict Ax--Schanuel.  Its intersection with
the standard exponential graph is the one-dimensional radial exponential
curve

\[
 E_\alpha=\{(t\alpha,e^{t\alpha}):t\in\mathbf C\},   \tag{1.4}
\]

and

\[
 \dim(L_\alpha\times\mathbf G_m^n)+dim\Gamma_{\exp}-2n
 =(n+1)+n-2n=1=\dim E_\alpha.                         \tag{1.5}
\]

Thus the full mixed-orbit closure meets the exponential graph with exactly
the expected dimension.  It is a **typical cylinder**, not the
positive-dimensional atypical component needed by weak CIT.

For the original minimal locus \(V=\operatorname {Loc}_{\overline{\mathbf
Q}}(a,b)\), one still has \(\dim V=n-1\) and \(V\subset
L_\alpha\times\mathbf G_m^n\).  Its intersection with \(E_\alpha\) at the
selected point is isolated, with untruncated expected dimension

\[
 (n-1)+1-(n+1)=-1.                                   \tag{1.6}
\]

This is the same isolated excess-one specialization as before.  Taking the
closure of all integer dilations enlarges \(V\) so far that the excess is
exactly absorbed.

## 2. Linear independence of polynomial-exponential sequences

The only algebra needed for the orbit theorem is the following standard
lemma.

### Lemma 2.1

Let \(z_1,\ldots,z_h\in\mathbf C^*\) be pairwise distinct and let
\(q_j(R)\in\mathbf C[R]\).  If

\[
 \sum_{j=1}^h q_j(r)z_j^r=0                          \tag{2.1}
\]

for every sufficiently large integer \(r\), then all \(q_j\) are zero.

### Proof

Let \(E\) denote the forward shift.  On a single term,

\[
 (E-z_i)(q(R)z_j^R)
 =z_j^R\bigl(z_jq(R+1)-z_iq(R)\bigr).                \tag{2.2}
\]

If \(i=j\), this lowers the polynomial degree by one.  If \(i\ne j\), it
preserves the degree and multiplies the leading coefficient by
\(z_j-z_i\ne0\).  Fix \(j\) and apply

\[
 \prod_{i\ne j}(E-z_i)^{\deg q_i+1}                 \tag{2.3}
\]

to (2.1).  Every term with index \(i\ne j\) is killed, while a nonzero
\(q_j(R)z_j^R\) would remain nonzero.  Hence \(q_j=0\).  This holds for
every \(j\). \(\square\)

Equivalently, finitely many initial values form a confluent Vandermonde
system.  No Skolem--Mahler--Lech theorem is required.

## 3. Proof of the mixed-orbit theorem

The coordinate ring of the cylinder is

\[
 \overline{\mathbf Q}[L_\alpha\times\mathbf G_m^n]
 \simeq\overline{\mathbf Q}[T,Y_1^{\pm1},\ldots,Y_n^{\pm1}], \tag{3.1}
\]

where \(T\mapsto T\alpha\).  Let

\[
 P(T,Y)=\sum_{m\in M}p_m(T)Y^m                       \tag{3.2}
\]

vanish on \(\mathcal O(a,b)\).  Evaluation at its \(r\)-th point gives

\[
 0=P(r\lambda,b^r)
   =\sum_{m\in M}p_m(r\lambda)(b^m)^r                \tag{3.3}
\]

for every \(r\ge1\).  If \(b^{m-m'}\) is never a root of unity for
\(m\ne m'\), then in particular the numbers \(b^m\), \(m\in M\), are
pairwise distinct.  Lemma 2.1 gives

\[
 p_m(r\lambda)=0\quad\text{as a polynomial in }r
\]

for every \(m\).  Since \(\lambda\ne0\), each \(p_m=0\).  Thus the orbit
has no nonzero equation in the cylinder coordinate ring, proving (1.3).

The absence of root-of-unity characters is equivalent to the absence of
nonzero \(k\) with \(b^k=1\): if \(b^\ell\) has finite order \(N\), then
\(b^{N\ell}=1\). Thus it is exactly what makes all bases \(b^m\) in every
finite Laurent support distinct. Conversely, if

\[
 b^\ell=\zeta,qquad \zeta^N=1,qquad \ell\ne0,       \tag{3.4}
\]

then every orbit point satisfies

\[
 Y^{N\ell}=1,                                        \tag{3.5}
\]

so the closure is proper. This proves both directions.

## 4. Relation to the toric power envelope

Let \(B=\operatorname {Loc}_{\overline{\mathbf Q}}(b)\) and

\[
 W=\operatorname {Zcl}_{\overline{\mathbf Q}}
       \bigcup_{r\ge1}[r]B.                           \tag{4.1}
\]

Note 1861 proved, by a finite Vandermonde argument, the exact equivalence

\[
 W=\mathbf G_m^n
 \quad\Longleftrightarrow\quad
 B\text{ is contained in no proper torsion-character kernel}. \tag{4.2}
\]

Because \(b\) is the generic point of \(B\), the right side is equivalent
to the absence of a nonzero \(m\) with \(b^m\) a root of unity.  Therefore
the following three conditions are equivalent:

1. the toric total-power envelope \(W\) is the full torus;
2. the cyclic semigroup \(\{b^r:r\ge1\}\) is Zariski dense in the full
   torus;
3. the full mixed orbit has closure \(L_\alpha\times\mathbf G_m^n\).

No-ACE implies all three.  They do not imply no-ACE, because they detect
torsion characters, not non-torsion algebraic character values.

## 5. Exact intersection dimensions

Write

\[
 C_\alpha=L_\alpha\times\mathbf G_m^n,
 \qquad
 \Gamma_{\exp}=\{(x,e^x):x\in\mathbf C^n\}.          \tag{5.1}
\]

The graph is an \(n\)-dimensional complex analytic manifold in the
\(2n\)-dimensional ambient algebraic group.  Since membership in
\(C_\alpha\) imposes only \(x\in L_\alpha\),

\[
 C_\alpha\cap\Gamma_{\exp}=E_\alpha.                 \tag{5.2}
\]

The dimension ledger is exactly (1.5), so this intersection is typical.
Moreover, rational independence of the \(\alpha_i\) makes the frequencies
\(m\cdot\alpha\), \(m\in\mathbf Z^n\), pairwise distinct.  The continuous
analogue of Lemma 2.1 (replace the shift factors by
\(d/dt-m\cdot\alpha\)) then gives linear independence of

\[
 t^k e^{(m\cdot\alpha)t}
 \quad\text{for finitely many pairs }(k,m).           \tag{5.3}
\]

Indeed, the factor belonging to one frequency lowers the degree of its
polynomial coefficient, whereas every other factor preserves its leading
degree and multiplies its leading coefficient by a nonzero frequency
difference.  Thus no nonzero polynomial
\(P(T,Y)\) vanishes identically after
\((T,Y)=(t,e^{t\alpha})\), and \(E_\alpha\) is Zariski dense in
\(C_\alpha\).  This is the equality case of the one-parameter
Ax--Schanuel dimension bound, not a violation of it.

Now let \(V\subset C_\alpha\) be the minimal defect-one locus.  Since
\(\dim V=n-1<n+1=\dim C_\alpha\), at least one equation of \(V\) restricts
to a nonzero analytic exponential polynomial on \(E_\alpha\).  Its zeros
are discrete.  Therefore \(V\cap E_\alpha\) has no positive-dimensional
germ at the selected point.  The actual local dimension is zero, while
the relative expected dimension is (1.6).

This separates the two intersections:

\[
\begin{array}{c|c|c|c}
\text{algebraic locus}&\text{analytic locus}&
 \text{actual dimension}&\text{expected dimension}\\
\hline
C_\alpha&\Gamma_{\exp}&1&1\\
V&E_\alpha&0&-1
\end{array}                                            \tag{5.4}
\]

Weak CIT and BMZ constrain already-existing positive-dimensional atypical
components.  The first row is positive-dimensional but typical; the
second is atypical only as an isolated point.  Neither row supplies the
missing character.

One must also not replace the discrete set \(\mathcal O(a,b)\) by an
analytic germ merely because its Zariski closure is \(C_\alpha\).  Zariski
density carries no analytic continuation between the integer parameters.

## 6. Canonical height supplies no contradiction

Assume the minimal branch, so \(B\) is proper.  Absence of a torsion
character means that \(B\) is not a torsion translate of a subtorus.
The toric Bogomolov theorem used in Note 1854 therefore gives

\[
 \widehat\mu_{\rm ess}(B)>0,
 \qquad
 \widehat h(B)>0.                                    \tag{6.1}
\]

This is fully compatible with the full power envelope and mixed-orbit
closure.  The points \(b^r=e^{ra}\) are generally transcendental, so they
have no global Weil height and are not small algebraic points of \(B\) or
\([r]B\).  Even if a displayed exponential value happens to be algebraic,
standard exponentiation does not make its height zero, as
\(e^{\log2}=2\) shows.

The power-envelope assertion concerns Zariski density of algebraic cycles
or transcendental selected points.  The essential minimum concerns the
height distribution of \(B(\overline{\mathbf Q})\).  There is no conflict:

\[
 W=\mathbf G_m^n
 \quad\text{and}\quad
 \widehat\mu_{\rm ess}(B)>0                           \tag{6.2}
\]

can, and in the hypothetical no-ACE branch must, hold simultaneously.
Thus canonical height remains only the correct torsion-coset detector from
Note 1854.  It supplies no exponential-to-small-points transfer.

## 7. New exact frontier

The mixed-orbit construction yields the sharp no-go

\[
\begin{array}{c}
\text{no ACE}\
\Downarrow\\
\operatorname {Zcl}\{(ra,b^r):r\ge1\}=C_\alpha\\
\Downarrow\\
C_\alpha\cap\Gamma_{\exp}=E_\alpha
\text{ with expected dimension }1.
\end{array}                                            \tag{7.1}
\]

Consequently a successful exceptional-intersection proof cannot use the
unmarked closure of the complete dilation orbit.  It must retain bounded
complexity or selected-sheet data strong enough to keep a proper algebraic
locus while making one subgroup direction repeat, exactly the TFDC
interface of Note 1861.  Forgetting that data produces the full cylinder
and returns Ax--Schanuel equality.

## 8. Reproducibility

Run

```text
python tools/check-note1865-mixed-orbit-cylinder.py
```

The checker audits polynomial-exponential independence in finite confluent
Vandermonde examples, root-of-unity residue-class separation, and all
dimension and implication ledgers.  It does not prove Ax--Schanuel,
Bogomolov, ACE, or Schanuel's conjecture.
