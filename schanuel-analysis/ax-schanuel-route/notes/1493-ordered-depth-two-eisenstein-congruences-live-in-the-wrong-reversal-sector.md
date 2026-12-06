# Ordered depth-two Eisenstein congruences live in the wrong reversal sector

## 1. Outcome

The scalar oldform regulators of Note 1490 are spectrally diagonal.  This
note tests the first genuinely noncommutative replacement: keep the ordered
depth-two Eisenstein coefficients before summing them along a convolution
diagonal.  The four words

\[
                       ff,\quad fg,\quad gf,\quad gg     \tag{1.1}
\]

are distinct, and the exact logarithm-product seed has the required
interface

\[
                  Q=4ff-fg-gf.                          \tag{1.2}
\]

The result is an all-lattice no-go.  If the depth-one Eisenstein congruence
is

\[
                         g=f+Mh                         \tag{1.3}
\]

in the saturated source lattice, then the unsaturated ordered tensor has
Smith factors

\[
                         (1,M,M,M^2).                   \tag{1.4}
\]

After source saturation all four factors are units.  More decisively,

\[
 Q=2ff-M(fh+hf),\qquad
 fg-gf=M(fh-hf).                                        \tag{1.5}
\]

Thus the full Eisenstein congruence `M` survives in the antisymmetric
commutator, while the reversal-symmetric logarithm-product seed retains only
`gcd(2,M)`.  Its primitive coefficient height is `M/gcd(2,M)`, so the
discarded finite index returns exactly at the target interface.

This obstruction is different from the one-level `K_2` projection of Note
375.  Ordered words are retained here and the depth-two matrix has full
rank.  The failure is an integral source-saturation theorem: the new Smith
volume belongs to the nonsaturated tensor presentation, and its genuinely
noncommutative part lies in the wrong reversal sector.

## 2. Minimal ordered iterated-integral model

Let

\[
 f(q)=\sum_{n\ge1}a_nq^n,\qquad
 g(q)=\sum_{n\ge1}b_nq^n                              \tag{2.1}
\]

be the positive parts of two globally regulated Eisenstein series from
Note 1490.  Put

\[
 I_f(q)=\int_0^q f(t){dt\over t}
       =\sum_{n\ge1}{a_n\over n}q^n,                    \tag{2.2}
\]

and define the ordered depth-two integral by

\[
 I_{fg}(q)=\int_0^q f(t)I_g(t){dt\over t}.              \tag{2.3}
\]

Its coefficient is

\[
 [q^n]I_{fg}={1\over n}
      \sum_{r+s=n}{a_r b_s\over s}.                     \tag{2.4}
\]

The order has not disappeared: `I_fg` and `I_gf` have different summands.
Before diagonal summation, the natural trace-dual ordered simplex row is

\[
 J_{r,s}=(a_ra_s,\ a_rb_s,\ b_ra_s,\ b_rb_s).           \tag{2.5}
\]

The denominators `s(r+s)` in (2.4) are universal row normalizations.
Clearing and primitively saturating each ordered row gives (2.5), so they
cannot be credited as a column Smith gain.

The shuffle identity is exact:

\[
 I_{fg}+I_{gf}=I_fI_g,\qquad 2I_{ff}=I_f^2.            \tag{2.6}
\]

Consequently the desired endpoint coordinate from Note 375 maps to

\[
 4I_{ff}-I_{fg}-I_{gf}=2I_f^2-I_fI_g,                  \tag{2.7}
\]

so (1.2) is precisely the symmetric `log 2 log 3` seed, not a proxy for it.

## 3. The abstract source-saturation theorem

Let `L=Z f + Z h` be saturated and let

\[
                  L_0=\mathbf Z f+\mathbf Zg,
                  \qquad g=f+Mh.                       \tag{3.1}
\]

Then `[L:L_0]=M`, with Smith factors `(1,M)`.  In the ordered bases
`ff,fg,gf,gg` and `ff,fh,hf,hh`, the inclusion

\[
                    L_0\otimes L_0\longrightarrow L\otimes L           \tag{3.2}
\]

is the Kronecker square of the depth-one inclusion.  Hence its Smith
factors are exactly

\[
                         \boxed{(1,M,M,M^2)}.           \tag{3.3}
\]

This proves that the apparent depth-two volume `M^4` is entirely inherited
from applying the same nonsaturated depth-one lattice twice.  It is not a
new Rankin--Selberg extension cofactor.

Substitution in the two distinguished reversal sectors gives

\[
\begin{aligned}
4ff-fg-gf&=2ff-Mfh-Mhf,\\
fg-gf&=Mfh-Mhf.
\end{aligned}                                           \tag{3.4}
\]

Therefore

\[
 \operatorname {content}_L(Q)=\gcd(2,M),\qquad
 \operatorname {content}_L(fg-gf)=M.                   \tag{3.5}
\]

The reversal coordinate change

\[
 (ff,fg,gf,gg)\longmapsto(ff,fg+gf,fg-gf,gg)           \tag{3.6}
\]

has Smith factors `(1,1,1,2)`.  Thus the only intrinsic discriminant between
the symmetric and antisymmetric integral sectors is the fixed polarization
factor two.  No odd Eisenstein congruence can cross sectors through a
trace-dual unimodular correspondence.

## 4. Exact Eisenstein experiments

For even weight `k`, take the level-two global regulator

\[
 a_k(n)=\sigma_{k-1}(n)
 -\mathbf1_{2\mid n}2^k\sigma_{k-1}(n/2).              \tag{4.1}
\]

For a pair `(k,l)`, let `M` be the gcd of
`a_l(n)-a_k(n)` through the exact test window.  In every row below,
`h=(g-f)/M` makes the depth-one coefficient lattice saturated.

| weights | `M` | depth-one Smith | ordered depth-two Smith | symmetric content | commutator content |
|:---:|---:|:---:|:---:|---:|---:|
|2,4|6|`1,6`|`1,6,6,36`|2|6|
|4,6|24|`1,24`|`1,24,24,576`|2|24|
|8,10|24|`1,24`|`1,24,24,576`|2|24|
|8,12|240|`1,240`|`1,240,240,57600`|2|240|
|10,14|240|`1,240`|`1,240,240,57600`|2|240|
|8,18|264|`1,264`|`1,264,264,69696`|2|264|

After replacing `g` by the saturated column `h`, every ordered tensor
matrix has Smith factors `(1,1,1,1)`.  The table is an exact finite theorem
for coefficients through `q^8`; the abstract statements in Section 3 hold
for any all-order congruence satisfying (3.1).

The first total-degree ordered-simplex truncation which is already saturated
has `r+s<=4` in the first two rows and `r+s<=6` in the remaining rows.  Thus
the ordered construction reaches full rank quickly; the large `M` does not
buy extra contact.

## 5. Four ledgers

### 5.1 Source saturation

Before saturation the depth-two determinant index is `M^4`.  Every factor
is the tensor square of the depth-one inclusion.  Passing to `f,h` removes
all of it.  Crediting `M^4` as a new extension cofactor would count source
nonsaturation four times.

### 5.2 Smith ledger

The symmetric target has only `gcd(2,M)` content.  The full `M` belongs to
the commutator.  In all tested Eisenstein congruences `M` is even, so the
target gain is the fixed factor two, independent of the size and prime
support of `M`.

Any perfect integral trace-dual change of realization is unimodular and
preserves this content.  A nonunimodular trace can transfer further content
only by introducing its own discriminant, which must be charged on the
same determinant line.

### 5.3 Contact ledger

If a saturated depth-one rank-`r` evaluation lattice has a unit minor on
indices `n_1,...,n_r`, its ordered tensor has a unit `r^2` minor on the
Cartesian pairs `(n_i,n_j)`.  The largest total index is twice the largest
depth-one index.  Thus ordered depth two preserves rank and order labels but
does not simulate a long new vanishing chain.  In rank two the exact tests
close by total order four or six.

### 5.4 Height ledger

If the largest saturated depth-one coefficient is `H`, the largest ordered
tensor entry is exactly `H^2`; logarithmic height doubles.  More sharply,
after dividing the symmetric target by its content, (3.4) has coefficient
height

\[
                         {M\over\gcd(2,M)}.              \tag{5.1}
\]

Therefore the odd part of the discarded Smith index returns exactly as
target-interface coefficient height.  For `M=240`, for example, the
primitive symmetric seed has height `120`, while the commutator retains
content `240` but has zero projection to `log2 log3`.

The integration denominators in (2.4) add the usual Hasse/iterated-integral
cost; they do not offset (5.1), because they are common target-row
normalizations rather than primitive source content.

## 6. General no-go and surviving possibility

For any rank-two Eisenstein congruence whose ordered depth-two realization
is obtained by tensoring the source lattice and then applying a perfect
trace-dual correspondence, the complete statement is now rigid:

1. all growing tensor Smith volume disappears under source saturation;
2. the symmetric logarithm-product seed retains at most the polarization
   factor two;
3. the antisymmetric extension owns the growing congruence `M`; and
4. forcing the symmetric seed into the saturated basis costs height
   `M/gcd(2,M)`.

A viable Rankin--Selberg candidate must therefore be genuinely more than an
ordered tensor or shuffle extension.  It needs an integral extension class
whose connecting morphism is nonzero on the reversal-symmetric quotient
itself, with a trace-dual discriminant smaller than the transferred Smith
gain.  Standard ordered iterated integrals do not have such a connecting
morphism: their symmetric projection is the decomposable shuffle product
(2.7).

## 7. Reproducibility

Run

```text
python tools/check-ordered-eisenstein-depth-two.py
```

The checker constructs exact regulated Eisenstein coefficients, depth-one
and ordered tensor Smith forms, saturated Ferrers contact matrices, target
and commutator contents, reversal splitting, shuffle identities, and all
four height ledgers without floating-point rank decisions.
