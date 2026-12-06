# Note 1814. The full-simplex mixed exp--log determinant is unipotent but has no resultant slope

## 1. A genuinely mixed simplex

Put
\[
 E(z)=e^z,\quad G(z)=\log(1+z),\quad
 \mathcal C_H=\{(k,i,j)\in\mathbf N^3:k+i+j\le H\}.       \tag{1.1}
\]
Use the columns \(z^kY^iX^j\), evaluated at \((Y,X)=(E(z),G(z))\).  This
is a total-degree simplex, not Note 1812's rectangular Kronecker packet:
\[
 N_H=|\mathcal C_H|=\binom{H+3}{3}={H^3\over6}+O(H^2).   \tag{1.2}
\]
Functional algebraic independence says only that a nonzero column
combination is not the zero function.  It does not imply independence of
the specialized values \(e,\log2\), and no such inference is used here.

Make the integral change to adapted columns
\[
 C_{s,a,b}(Z,Y,X)=Z^s(Y-1-Z)^a(X-Z)^b,\quad s+a+b\le H. \tag{1.3}
\]
Together with translating \(Y^i\) to \((Y-1)^i\), this is a unitriangular
integral change inside the same simplex.

## 2. The complete mixed-jet determinant is one

Introduce transverse variables by
\[
 Z=t,\qquad Y=e^t+u,\qquad X=\log(1+t)+v.                 \tag{2.1}
\]
Writing
\[
 A(t)=e^t-1-t\in t^2\mathbf Q[[t]],\qquad
 B(t)=\log(1+t)-t\in t^2\mathbf Q[[t]],                  \tag{2.2}
\]
gives
\[
 C_{s,a,b}(t,e^t+u,\log(1+t)+v)=t^s(u+A(t))^a(v+B(t))^b. \tag{2.3}
\]
Let rows be all coefficients \([t^ru^pv^q]\) with \(r+p+q\le H\),
ordered by total degree.  A nonzero entry satisfies
\[
 r-s\ge2((a-p)+(b-q)),\qquad r+p+q\ge s+a+b.             \tag{2.4}
\]
Equality in total degree forces \((r,p,q)=(s,a,b)\), and that entry is
one.  Hence the matrix is total-degree triangular with identity diagonal:
\[
 \boxed{\det J_H=1.}                                     \tag{2.5}
\]
This proves all-order mixed jet-surjectivity, fixes the column-order sign,
and supplies a primitive minor for every lower total-degree row simplex.
It also exposes the limitation: the determinant is a unimodular local
coordinate change, not yet a small auxiliary value.

The triangular statement is actually shape-independent in the adapted
basis.  Let \(S\subset\mathbf N^3\) be any finite set, use the rows
\([t^ru^pv^q]\) and adapted columns \(C_{s,a,b}\) indexed by the same
set \(S\), and order both copies by total degree.  Inequality (2.4) still
puts every off-diagonal nonzero entry strictly on the larger-row-degree
side of the diagonal, so

\[
 \boxed{\det J_S=1}                                      \tag{2.6}
\]

for every finite \(S\), whether or not it is a simplex or Ferrers set.
This assertion concerns the shifted adapted columns.  To identify their
span with a prescribed raw monomial shape, one needs closure under the
finite shift-expansion moves

\[
 (s,a,b)\longmapsto
 (s+(a-i)+(b-j),i,j),\qquad 0\le i\le a,\quad 0\le j\le b. \tag{2.7}
\]

If raw powers \(Y^i\), rather than \((Y-1)^i\), are required, one also
needs closure under binomial lowering of the \(Y\)-index.  The full simplex
has both properties.  More general shifted Ferrers shapes satisfying these
closures inherit the same unit determinant and positive sign.

This separates the contribution to the Ferrers problem pursued in Note
1818.  Equation (2.6) proves nonvanishing and sign for every *matched*
adapted row/column shape.  It does not prove that an economic raw Ferrers
column set is closed under (2.7), nor that an unmatched row shape admits a
unit pivot assignment.  Those are combinatorial shape/ordering questions,
not analytic exp--log nonvanishing questions.

In particular, \(J_S\) is a **multivariate matched Hasse-jet matrix** in
\((t,u,v)\).  It is not the univariate Wronskian/Hermite matrix obtained by
restricting first to \(u=v=0\).  The latter conflates all transverse labels
and can have additional collisions; its nonvanishing and ordered sign are
the separate content required in Note 1818.  Thus (2.6) is an input to that
Ferrers analysis, not a proof of its univariate determinant theorem.

## 3. Dimensions versus scalar zero multiplicity

For \(T\le H+1\), impose all rows \(r+p+q<T\).  Exact rank gives
\[
 M_T=\binom{T+2}{3}={T^3\over6}+O(T^2),\qquad
 S_{H,T}=\binom{H+3}{3}-\binom{T+2}{3}.                  \tag{3.1}
\]
For \(T=\lfloor\theta H\rfloor\), the row and kernel proportions tend to
\(\theta^3\) and \(1-\theta^3\).  Every kernel polynomial satisfies
\[
 \operatorname{ord}_{z=0}P_H(z,e^z,\log(1+z))\ge T.       \tag{3.2}
\]
The cubic number of conditions does not give cubic scalar order: only rows
\((r,0,0)\) measure longitudinal vanishing.  Indeed,
\[
 \operatorname{ord}_0 z^s(E-1-z)^a(G-z)^b=s+2a+2b\le2H. \tag{3.3}
\]
Using instead \(\asymp H^3\) ordinary scalar Taylor rows can force cubic
order, but then uses derivatives through order \(H^3\) and pays the
matching factorial height.  It is the opposite anisotropic endpoint.

## 4. Integer height

For a raw monomial, a nonzero mixed entry has the form
\[
 \binom{i}{p}\binom{j}{q}[z^{r_0}]
 e^{(i-p)z}\log(1+z)^{j-q},\qquad r_0=r-k.               \tag{4.1}
\]
Signed Stirling numbers give
\[
 r_0![z^{r_0}]e^{cz}\log(1+z)^d
 =d!\sum_{n=d}^{r_0}\binom{r_0}{n}s(n,d)c^{r_0-n}
 \in\mathbf Z.                                           \tag{4.2}
\]
Thus multiplying the row with longitudinal index \(r\) by \(r!\) makes
all entries integral.  Elementary binomial and Stirling bounds give
\[
 \log\|r!\,\mathrm{row}_{r,p,q}\|_\infty=O(H\log H).    \tag{4.3}
\]
Siegel's lemma and the positive kernel proportion yield a nonzero integral
kernel vector with
\[
 h(c_H)=O_\theta(H\log H).                                \tag{4.4}
\]
Since the adapted columns have integral height \(O(H)\),
\[
 \deg P_H\le H,qquad h(P_H)=O_\theta(H\log H).           \tag{4.5}
\]
This is a generic upper bound, not a lower bound excluding exceptionally
primitive kernels.

Changing every complete Hasse row to the ordinary derivative row gives
\[
 \det J_H^{\rm der}=\prod_{r+p+q\le H}r!,                 \tag{4.6}
\]
and Stirling summation yields
\[
 \log|\det J_H^{\rm der}|
 =\sum_{r=0}^H\binom{H-r+2}{2}\log(r!)
 ={H^4\log H\over24}+O(H^4).                             \tag{4.7}
\]
Hasse normalization removes this factor from the determinant; derivative
normalization restores it.  It cannot be charged twice or ignored twice.

## 5. Exact OpenAI collision ledger

For a polynomial column define
\[
 f_{p,q;P}(z)=[u^pv^q]P(z,e^z+u,\log(1+z)+v).             \tag{5.1}
\]
These vectors are holomorphic on common disks avoiding \(-1\).  Rows with
the same \((p,q)\) test the same vector, so distinct Taylor degrees give
OpenAI's quadratic saving.  Here
\[
 n_{p,q}=H-p-q+1,                                        \tag{5.2}
\]
and exactly
\[
 \sum_{p+q\le H}n_{p,q}^2
 =\sum_{d=0}^H(d+1)(H-d+1)^2
 ={(H+1)(H+2)^2(H+3)\over12}
 ={H^4\over12}+O(H^3).                                  \tag{5.3}
\]
Thus \(N_H\asymp H^3\), there are \(\asymp H^2\) transverse types, and
collision is \(\asymp N_HH\).

This does not contradict \(\det J_H=1\).  Holomorphic column growth is
\(O(H)\) per row on a fixed larger domain, hence also \(O(H^4)\).  The
exact unit determinant forces every valid choice of constants to leave no
negative net exponent.  With derivative rows the exact factorial term is
larger by a logarithm:
\[
 {\log|\det J_H^{\rm der}|\over\sum n_{p,q}^2}
 ={1\over2}\log H+O(1).                                  \tag{5.4}
\]
The collision mechanism is real but supplies no independent arithmetic
surplus here.

## 6. Analytic decay and resultant slope

Use
\[
 w={\sqrt{1+z}-1\over\sqrt{1+z}+1},\qquad w(1)=3-2\sqrt2. \tag{6.1}
\]
For fixed \(|w(1)|<\rho<1\), (3.2) and the maximum principle give
\[
 \log|P_H(1,e,\log2)|
 \le h(P_H)+C_\rho H
 -T\log{\rho\over3-2\sqrt2}+O(\log H).                  \tag{6.2}
\]
The generic height is \(O(H\log H)\), while zero decay is only \(O(H)\),
so the construction does not guarantee values tending to zero.

Even if a new primitive-content theorem improved the height to \(O(H)\),
smallness would remain \(O(H)\).  In Note 1808's resultant target,
\[
 {\sigma_H\over d_Hh_H+d_H^2\log(d_H+2)},\qquad d_H\asymp H, \tag{6.3}
\]
the numerator is linear while the denominator is at least quadratic (and
is \(O(H^2\log H)\) in the generic ledger).  The ratio tends to zero, not
infinity.  There is no strict resultant slope surplus.

## 7. Anisotropic endpoints

| packet | scalar zero order | mixed rows | entry height | collision |
|---|---:|---:|---:|---:|
| isotropic full jet simplex | \(H\) | \(\asymp H^3\) | \(O(H\log H)\) | \(\asymp H^4\) |
| scalar Taylor packet | \(\asymp H^3\) | none | \(O(H^3\log H)\) | none |

The first has collision but spends almost all conditions transversely.  The
second has cubic scalar order but pays factorial height and has no type
collision.  Intermediate weights interpolate between these deficits; no
new arithmetic decay appears.

This negative verdict is only for the raw full-simplex packet and standard
integer normalization.  A successful mixed Hermite--Pade or theta
extension would need an arithmetic congruence, trace, or norm not generated
by local-coordinate unipotence and Taylor antisymmetry alone.

## 8. Exact checker

Run
```text
python tools/check-full-simplex-exp-log-determinant.py
```
The exact-rational checker verifies through \(H=6\) the dimension,
triangular support, unit determinant, full rank, and row-factorial
integrality.  It also checks (5.3) and the normalized collision/factorial
asymptotics.  The all-order statements follow from the displayed proofs,
not from the finite experiment.
