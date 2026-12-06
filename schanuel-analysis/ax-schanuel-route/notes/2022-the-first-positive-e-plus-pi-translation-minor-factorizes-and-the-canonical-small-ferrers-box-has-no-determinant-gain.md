# Note 2022. The first positive e-plus-pi translation minor factorizes, and the canonical small Ferrers box has no determinant gain

## 1. Exact family and verdict

Put \(s=e+\pi\) and retain the coefficient-matched functional

\[
 \Lambda_s(R)=sA(R)-B(R),
 \qquad
 A(R)=\sum_{q\geq0}(-1)^qR^{(q)}(1),
 \quad
 B(R)=\sum_{q\geq0}(-1)^qR^{(q)}(0).                  \tag{1.1}
\]

To test translation and multiplication simultaneously, choose strictly
increasing degree sets

\[
 I=(i_0<\cdots<i_{n-1}),\qquad
 J=(j_0<\cdots<j_{n-1})                                \tag{1.2}
\]

and integer row translations \(T=(t_0,\ldots,t_{n-1})\), and form

\[
 K_{rc}(s)=\Lambda_s\bigl((x+t_r)^{i_r}x^{j_c}\bigr).  \tag{1.3}
\]

Increasing degree sets are exactly the generalized moment minors indexed
by two Ferrers partitions, after subtracting the staircases
\((0,1,\ldots,n-1)\).  Thus (1.3) contains every row and column Ferrers
shape in the stated finite degree boxes, not only consecutive flags.

The exact bounded verdict is:

1. in the canonical endpoint-translation box \(t_r\in\{0,1\}\), the
   first positive selected gain occurs already at rank one and is only the
   fixed approximation \(11-2s\);
2. no rank \(2,3,4\) determinant in the boxes of Section 5 has positive
   primitive gain;
3. if arbitrary small integer translations are allowed, there is one
   positive rank-two packet in the audited box, but its primitive
   determinant is

\[
                         -(s-1)(s-6),                    \tag{1.4}
\]

   a product of two scalar approximations already present in the kernel.

This is a low-complexity no-go, not an asymptotic theorem and not a search
over the full two-channel Catalan beta packet of Notes 1999--2002.

## 2. Closed entry formula

The moments from Note 1889 are

\[
 \mu_k=\Lambda_s(x^k)=(-1)^k\bigl(!k\,s-k!\bigr).       \tag{2.1}
\]

Consequently every entry of (1.3) is an integral affine polynomial:

\[
 K_{rc}(s)=
 \sum_{q=0}^{i_r}\binom{i_r}{q}t_r^{,i_r-q}\mu_{q+j_c}
 \in\mathbf Z[s].                                      \tag{2.2}
\]

No denominator estimate is hidden here.  Translation is a Pascal change
of the multiplication moments, and all arithmetic cost is visible in the
integer coefficients of (2.2).

There is an immediate warning.  Since

\[
 \mu_1=1,\qquad \mu_2=s-2,
\]

one has

\[
 \boxed{\Lambda_s(x(x+t))=s+t-2.}                       \tag{2.3}
\]

Thus unrestricted integer translation can manufacture \(s-k\) by taking
\(t=2-k\).  In particular, \(t=-4\) gives \(s-6\), whose absolute value
is less than one.  This is merely the nearest-integer approximation to
\(e+\pi\), not Hermite amplification.

## 3. Primitive determinant and height ledger

Write

\[
 F_{I,J,T}(s)=\det K(s),\qquad
 c=\operatorname {cont}F,qquad F=cf,quad f\in\mathbf Z[s]
 \text{ primitive}.                                    \tag{3.1}
\]

The quantities used in the audit are

\[
 d=\deg f,qquad
 H=\log\max_k|[s^k]f|,qquad
 G=-\log|f(e+\pi)|.                                    \tag{3.2}
\]

Positive selected gain means \(G>0\), equivalently
\(|f(e+\pi)|<1\), only after complete content removal.

If hypothetically \(s=a/b\) in lowest terms and \(f(s)\ne0\), then

\[
 b^df(a/b)\in\mathbf Z\setminus\{0\},
 \qquad
 |\det K(a/b)|\ge c b^{-d}.                             \tag{3.3}
\]

Thus a scale-indexed proof needs

\[
                         G_N-d_N\log b\longrightarrow+\infty. \tag{3.4}
\]

A fixed positive \(G\), or tensor powers of one fixed polynomial, only
exclude a bounded set of denominators because the gain and degree scale
together.  Coefficient height \(H\) is also recorded to compare with the
Note 2013 auxiliary-polynomial ledger, but the exact rational lower bound
(3.3) is sharper here.

Column sorting creates no arithmetic gain.  Reordering \(J\) by a
permutation \(\sigma\) multiplies \(F\) and \(f\) by
\(\operatorname {sgn}\sigma\), while \(c,d,H,G\) remain unchanged.
The same holds for row sorting.  The checker therefore searches each
Ferrers degree set only in increasing order and separately verifies the
sorting sign.

## 4. The minimal positive records

### 4.1 Canonical endpoint translations

For \(t\in\{0,1\}\), the unique positive-gain scalar in the audited
degree-eight box is

\[
 \Lambda_s((x+1)^5)=4(11-2s).                            \tag{4.1}
\]

After primitive reduction,

\[
 |11-2(e+\pi)|=0.7197489640\ldots,
 \quad G=0.3288527887\ldots,
 \quad H=\log11.                                       \tag{4.2}
\]

It only excludes the already impossible integral case in (3.3); for every
denominator \(b\ge2\), its gain is smaller than \(\log b\).

### 4.2 Allowing translations from minus three to three

In the complete rank-two degree-three box, the unique positive primitive
determinant occurs at

\[
 I=(1,3),\qquad J=(0,2),\qquad T=(3,3).                 \tag{4.3}
\]

The matrix and determinant are

\[
 K(s)=
 \begin{pmatrix}
 3s-2&s\\
 34s-12&10s+12
 \end{pmatrix},
 \qquad
 \det K=-4(s-1)(s-6).                                  \tag{4.4}
\]

Hence

\[
 f(s)=-s^2+7s-6,
 \quad |f(e+\pi)|=0.6809924289\ldots,
 \quad G=0.3842040904\ldots,
 \quad H=\log7.                                        \tag{4.5}
\]

But the two factors in (4.4) are themselves the rank-one values

\[
 \Lambda_s(x(x+1))=s-1,
 \qquad
 \Lambda_s(x(x-4))=s-6.                                \tag{4.6}
\]

The determinant has therefore multiplied the trivial scalar channel; it
has not produced a new irreducible cancellation.  Moreover
\(G<2\log2\), so even the smallest nonintegral denominator is not
contradicted by (3.3).

## 5. Exhaustive low-complexity no-go

All computations use exact integer polynomials and certified rational
intervals for \(e+\pi\), obtained from the exponential series and Machin's
formula.  The canonical search \(t_r\in\{0,1\}\) gives:

| rank \(n\) | degree box for \(I,J\) | tuples searched | nondegenerate primitive packets | packets with \(G>0\) | smallest absolute primitive value |
|---:|---:|---:|---:|---:|---|
| 1 | \(0\le i,j\le8\) | 162 | 157 | 1 | \(11-2s\), value \(0.719748\ldots\) |
| 2 | \(0\le i,j\le8\) | 5184 | 5184 | 0 | \(s-2\), value \(3.859874\ldots\) |
| 3 | \(0\le i,j\le6\) | 9800 | 9800 | 0 | \(4s^3-35s^2+70s-12\), value \(1.225202\ldots\) |
| 4 | \(0\le i,j\le5\) | 3600 | 3600 | 0 | value \(9437.0485\ldots\) |

For rank two with \(0\le i,j\le3\) and
\(-3\le t_r\le3\), all 1764 tuples are nondegenerate after the stated
discard rules, and (4.3) is the unique packet with \(G>0\).

The search discards zero determinants, constants, and one-term monomials,
because none represents selected cancellation.  It includes every
nonconsecutive row and column degree set in the boxes, so isolated Ferrers
gaps and column sorting have been exhausted there.  It does not include
confluent derivative rows, beta weights, ranks above four, or degrees and
translations outside the displayed ranges.

## 6. Consequence for the Hermite/Catalan route

The exact \(e+\pi\) kernel does provide cancellation that the pure
translation and pure multiplication packets of Note 2011 do not see.
However, at the first finite levels it has only two forms:

1. a fixed scalar rational approximation such as \(11-2s\) or \(s-6\);
2. a determinant which factors into those scalar channels.

Neither is the scale-indexed, locally isolating auxiliary family required
by the Philippon--Nesterenko criteria audited in Note 2013.  Within the
canonical small Ferrers box, determinant amplification actually removes
the sole positive scalar gain.

The next justified search must add structure not present in (1.3): a
growing redundant feature count with beta weights as in Notes 1999--2002,
confluent rows with a proved collective divisor, or a scale-dependent
two-phase balance.  Enlarging integer translations alone is meaningless
because (2.3) can encode any chosen integer approximation in advance.

Run

    python tools/check-note2022-translation-multiplication-ferrers.py

The checker reproduces all tuple counts, primitive polynomials, contents,
certified gain inequalities, sorting signs, and the unique factorized
rank-two record.
