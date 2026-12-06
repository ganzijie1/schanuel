# Pointed Plucker first survival

## 1. Algebraic anchor-jet functionals

Work in the minimal-envelope branch and let

```text
V=B_L=K[E_R(W)]_L,
K_rad=ker J^E_(L,N,T).                           (1.1)
```

For `s>=0`, define

```text
ell_s(P)=c_1^(-s)[t^s]P(tc,exp(tc)).            (1.2)
```

By Theorem 1.1 of note 189, every `ell_s` is a `K`-linear functional on
`V`, despite the transcendence of the common scalar `alpha` in
`c=alpha a`.

The scalar exponential curve is Zariski dense in the envelope by note 186.
Therefore

```text
intersection_(s>=0) ker ell_s={0}.              (1.3)
```

The elementary exponential-polynomial zero estimate of note 26 makes this
finite: for a rectangular source box there is

```text
Q_L=(mL+1)(2L+1)^m=O_m(L^(m+1))                (1.4)
```

such that `ell_0,...,ell_(Q_L-1)` already separate `V`.

## 2. First surviving anchor order

Since note 188 gives `K_rad!=0`, define

```text
S=min{s: ell_s|_(K_rad) !=0}.                   (2.1)
```

Then `0<=S<Q_L` and

```text
ell_s belongs to im((J^E)^*)       for s<S,
ell_S does not belong to im((J^E)^*).           (2.2)
```

### Proof

For a linear map `J`, a functional vanishes on `ker J` exactly when it
belongs to `im J^*`. Minimality gives the first assertion in (2.2), and
the definition of `S` gives the second. Finiteness follows from (1.3)--
(1.4). QED.

### COROLLARY 2.2 -- ALGEBRAIC AFFINE NORMALIZATION

There exists `P in K_rad` over the number field `K` such that

```text
ell_s(P)=0       (s<S),
ell_S(P)=1.                                      (2.3)
```

For this `P`, the analytic function `f(t)=P(tc,exp(tc))` has exact anchor
order `S`, and

```text
f(t)/(c_1t)^S ->1       as t->0.                (2.4)
```

Thus existence, nonvanishing, and field-of-definition of a normalized
leading anchor coefficient are unconditional in the minimal-envelope
branch. Only its coefficient height remains.

## 3. Intrinsic pointed Plucker line

Let

```text
r=rank J^E_(L,N,T)
```

and choose independent rows `j_1,...,j_r` spanning `im((J^E)^*)`. The
first pointed Plucker tensor is

```text
Pi_S=j_1 wedge ... wedge j_r wedge ell_S
     in wedge^(r+1)V^*.                         (3.1)
```

It is nonzero by (2.2). Replacing the row basis multiplies it by a nonzero
scalar, so after saturating the row determinant lattice, (3.1) defines an
intrinsic rank-one arithmetic line. Cramer's rule applied to a nonzero
coordinate of `Pi_S` gives (2.3).

The earlier anchor problem can therefore be stated exactly as a height
problem for this one line:

```text
pointed height = normalized Arakelov degree of K Pi_S. (3.2)
```

## 4. Factorial content and saturation

The raw row `ell_S` contains the factorial denominators and frequency
powers displayed in (3.1) of note 189. A raw coordinate minor of `Pi_S`
therefore has the scalar height obstruction of that note.

However, the rows `ell_0,...,ell_S` are the same confluent exponential
Vandermonde packet whose full determinant content is factored in note 176.
Moreover, (2.2) says the lower rows have already been absorbed into the
jet row lattice. Thus the relevant object is not the raw `ell_S`, but its
primitive class

```text
[ell_S] in V^*/Sat(im((J^E)^*)+sum_(s<S)K ell_s). (4.1)
```

The lower sum is redundant over `K` but not on integral lattices; retaining
it records the exact factorial content that must be divided out.

### TARGET 4.1 -- POINTED PLUCKER SATURATION BOUND

Prove

```text
h_sat(Pi_S)=o(G(S)),                             (4.2)
```

where `G(S)` is the optimized analytic gain (2.4) of note 189, uniformly
for the parameters of note 188.

It is enough to prove the sharper structural statement that the primitive
quotient class (4.1) has height

```text
O_K(L log L+T log N+log(S+1))                   (4.3)
```

per effective row, because the row-rank ratio in note 188 tends to zero
and the analytic gain is of order `NT log(T/L)` or larger.

## 5. Relation to spectral and conormal methods

The class (4.1) is the first zero-mode boundary class of note 184. Its
associated graded support is the radial conormal characteristic variety;
its coordinate matrix is the terminal frequency operator of notes
166--170. Consequently:

```text
conormal geometry identifies the quotient line;
spectral terminal injectivity proves it is primitive/nonzero;
integral Wronskian saturation supplies the height bound.                (5.1)
```

This unifies the three previously separate gates into TARGET 4.1.
