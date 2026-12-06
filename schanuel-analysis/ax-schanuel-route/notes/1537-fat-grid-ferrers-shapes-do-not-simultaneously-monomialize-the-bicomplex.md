# Fat-grid Ferrers shapes do not simultaneously monomialize the bicomplex

## 1. The two edge schemes

For the triangular jet grid of Note 1536, the horizontal-edge and
vertical-edge annihilator ideals are
\[
 I_D^K=\bigcap_{s=1}^D
 \left(S-s,\prod_{k=0}^{s-1}(K-k)^{D-s+1}\right),
 \tag{1.1}
\]
\[
 I_D^S=\bigcap_{s=0}^{D-1}
 \left(S-s,\prod_{k=0}^{s}(K-k)^{D-s}\right).
 \tag{1.2}
\]
Their fibre lengths are respectively
\[
 a_s=s(D-s+1)\quad(1\le s\le D),
\qquad
 b_s=(s+1)(D-s)\quad(0\le s<D).
\]
They are the same multiset, since \(b_s=a_{s+1}\). In fact (1.1) and
(1.2) differ by translating \(S\) by one. After this translation both
are exactly the \(D-1\) fat triangular scheme of Note 1483.

Let \(\mu_0\ge\cdots\ge\mu_{D-1}\) be the centrally ordered lengths. If
\(D=2d\), then
\[
 \mu_{2j}=\mu_{2j+1}=d(d+1)-j(j+1),
 \qquad 0\le j<d.
 \tag{1.3}
\]
If \(D=2d+1\), then
\[
 \mu_0=(d+1)^2,\qquad
 \mu_{2j-1}=\mu_{2j}=(d+1)^2-j^2,
 \quad1\le j\le d.
 \tag{1.4}
\]
Thus, over \(R_D=\mathbf Z[1/D!]\), both ideals have the monic Ferrers
initial ideal
\[
 \boxed{
 J_{D-1}=
 \langle K^{\mu_v}S^v:0\le v<D\rangle+\langle S^D\rangle.}
 \tag{1.5}
\]
This is an all-\(D\) statement: it is Note 1483 applied to \(D-1\);
the translation does not change leading monomials. The square grid is,
similarly, a translate of the \(D-2\) scheme and has initial Ferrers
shape \(J_{D-2}\).

Hence the horizontal and vertical fat-grid ideals separately have the
desired Ferrers descriptions. The obstruction is compatibility with the
two differentials.

## 2. Why the three Ferrers degenerations are not one bicomplex

Write \(\sigma^D\) for the source central order. The natural target
orders are
\[
 \sigma^K=(\sigma^{D-1}_0+1,\ldots,\sigma^{D-1}_{D-1}),
 \qquad
 \sigma^S=\sigma^{D-1}.
 \tag{2.1}
\]
The vertical order first differs from the restriction of \(\sigma^D\)
at \(D=2\). At \(D=3\), both target orders differ from the corresponding
source restrictions:
\[
 \sigma^3=(1,2,0,3),\quad
 \sigma^K=(2,1,3),\quad
 \sigma^S=(1,0,2).
 \tag{2.2}
\]

Each separate Newton--Groebner construction is degree nonincreasing, but
some of its correction terms have the same total degree as its leading
term. Those terms disappear under the additional monomial term-order
degeneration, while they remain in the ordinary total-degree associated
graded. Therefore one cannot replace the true graded difference maps by
\[
 \partial_K,\partial_S:
 R_D[K,S]/J_D\longrightarrow R_D[K,S]/J_{D-1}
 \tag{2.3}
\]
followed by monomial truncation. Independent Ferrers initial ideals do
not define a simultaneous Groebner degeneration of the bicomplex.

## 3. The minimal two-sided counterexample

At \(D=3\), the source and edge Ferrers lengths are
\[
 \lambda=(6,6,4,4),\qquad \mu=(4,3,3).
\]
The degree-five source monomials are, in order,
\[
 K^5,\quad K^4S,\quad K^3S^2,\quad K^2S^3.
 \tag{3.1}
\]
If one independently replaces both maps by truncated partial
derivatives, the degree-five common kernel is
\[
 \langle K^5,K^4S\rangle.                            \tag{3.2}
\]
Exact transport through the horizontal and vertical evaluation bases
instead gives the kernel
\[
 \left\langle
 \frac65K^5-2K^4S+K^3S^2,\ 
 \frac85K^5-2K^4S+K^2S^3
 \right\rangle.
 \tag{3.3}
\]
Thus the dimensions happen to agree, but the subspaces do not:
\(K^5\) is a cycle in (3.2) and is not a cycle for the true transported
graded map.

The compatible jet \(e_2\) has leading form
\[
 -\frac12K^4S+K^3S^2-\frac34K^2S^3.
 \tag{3.4}
\]
It is killed by both true graded differences, but not by the two
independently truncated partial derivatives. This gives a minimal exact
counterexample to the direct monomial Koszul/matching argument.

There is a second failure. The true graded common kernel at \(D=3\) has
dimensions
\[
 1\text{ in degree }0,\qquad
 2\text{ in degree }5,\qquad
 2\text{ in degree }6.
 \tag{3.5}
\]
Its total dimension is five, whereas the genuine unfiltered \(H^0\) has
dimension \(D+1=4\). The leading forms of the four actual compatible
classes occupy only a four-dimensional subspace. Hence one class in
(3.5) is a nonliftable graded cycle which must be removed by a higher
filtration differential. Ordinary associated-graded \(H^0\) is not
computed by a direct Koszul exactness argument.

## 4. The monomial minimum-degree bound is only linear

It is still useful to record what the invalid independent monomial model
would prove. A source standard monomial \(K^qS^v\) is killed by both
truncated derivatives exactly when
\[
 q=0\ \text{or}\ v=D\ \text{or}\ q-1\ge\mu_v,
 \qquad
 v=0\ \text{or}\ q\ge\mu_{v-1}.
 \tag{4.1}
\]
Substitution of (1.3)--(1.4) gives the all-\(D\) minimum
\[
 \boxed{\delta_D^{\rm mon}
 =\min\left\{\left\lfloor\frac{(D+1)^2}{4}\right\rfloor+1,\ 2D\right\}.}
 \tag{4.2}
\]
The two boundary cycles attaining it are \(K^{\mu_0+1}\) and \(K^DS^D\)
when the corresponding term is the smaller one. In particular,
\(\delta_D^{\rm mon}=2D\) from \(D=5\) onward. This is far below the
quadratic cutoff \(\tau_D-O(D^{2/3})\).

Nor can any minimum-degree theorem for all positive compatible jets be
quadratic. The top jet has the explicit representative
\[
 \boxed{
 P_D(K,S)=\frac{(-1)^D}{(D!)^2}K^D\prod_{t=1}^D(S-t).}
 \tag{4.3}
\]
It has total degree \(2D\). On every fibre \(s=1,\ldots,D\) it vanishes;
at \(s=0\) it equals \(K^D/D!\), so its only nonzero available derivative
is the order-\(D\) derivative at \(K=0\), equal to one. Thus (4.3)
represents \(e_D\) for every \(D\).

This does not refute the desired lower bound for the selected low jets
\(e_1,\ldots,e_R\): (4.3) is the opposite endpoint of the jet flag. It
does prove that an unrefined \(H^0\) or monomial-matching bound cannot
establish the filtered theorem of Note 1536. Any successful argument
must retain the jet-order flag and the equal-total-degree Newton transfer.

## 5. Consequence

The useful all-\(D\) result is the separate ideal identity (1.5). The
proposed shortcut after it fails:

* source, horizontal, vertical, and square schemes each admit monic
  Ferrers bases;
* their independently chosen central orders do not make the difference
  maps monomial;
* the first genuine two-sided failure is \(D=3\);
* the resulting monomial minimum-degree estimate is only \(O(D)\);
* even the true first associated-graded page contains nonliftable cycles.

The remaining filtered theorem therefore requires the actual
same-total-degree transfer matrices, or equivalently the coupled
Toeplitz/Andreief Bezout problem from Notes 1530 and 1535. Ferrers
capacity and direct Koszul matching alone cannot prove it.

The checker tools/check-fat-grid-associated-graded-h0.py verifies the
edge shapes through \(D=100\), the first order mismatches, the exact
\(D=3\) transported maps and leading form (3.4), formula (4.2), and the
all-\(D\) jet representative (4.3).
