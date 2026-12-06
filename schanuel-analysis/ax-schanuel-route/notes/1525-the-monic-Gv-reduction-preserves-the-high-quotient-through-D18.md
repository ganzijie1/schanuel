# The monic \(G_v\) reduction preserves the high quotient through \(D=18\)

## 1. The filtered Gröbner formulation

Work over
\[
A_D=\mathbf Z[1/D!]
\]
with the graded lexicographic order \(K>S\), and give a monomial the
weight
\[
w(K^iS^v)=i+v.
\]
Note 1483 constructs monic relations
\[
G_v(K,S)=\sum_{q=v}^Dc_q(K)B_q(S),\qquad
\operatorname {LM}(G_v)=K^{\lambda_v}S^v.
\]
Every other monomial \(K^iS^j\) occurring in \(G_v\) satisfies
\[
i+j\le\lambda_v+v.
\tag{1.1}
\]
If equality holds, then \(j>v\), so the monomial is strictly below the
leading monomial in graded lexicographic order.

Thus the \(G_v\) form a monic filtered Gröbner basis: its reduction
matrix, with rows indexed by border monomials and columns ordered first
by weight and then by graded lexicographic order, is block triangular.

## 2. The exact high-quotient criterion

Fix
\[
h=\lceil D^{2/3}\rceil+1,\qquad T=\tau_D-h.
\]
Split the standard Ferrers basis into
\[
L_{D,T}=\langle K^iS^v:i+v<T\rangle,\qquad
H_{D,T}=\langle K^iS^v:i+v\ge T\rangle.
\]
Equation (1.1) implies:

> If the leading border monomial of a reduction row has weight below
> \(T\), every nonleading entry in that row also has weight below \(T\).

Consequently the low-to-high block of the \(G_v\) reduction matrix is
zero.  The low filtered module is invariant, and normal form induces a
well-defined reduction on the quotient by \(L_{D,T}\).  High monomials
may reduce partly into the low block, but those terms vanish in the
quotient; this is allowed and is distinct from low-to-high leakage.

The fast Newton construction of the periodic-Hermite top matrix is the
dual form of this induced reduction.  Namely,
\[
C_{D,T}=U B_D^{-1}|_{H_{D,T}}
\]
is obtained by applying the same fibre-by-fibre Newton corrections and
retaining only the high standard-monomial coefficients.

## 3. Exact finite reduction matrices

The complete rational \(G_v\) relations were expanded in the monomial
basis for every \(1\le D\le18\).  In every case:

1. the border coefficient was exactly \(1\);
2. all denominators were supported on primes at most \(D\);
3. every nonleading term obeyed (1.1);
4. the equal-weight terms were strictly lower in graded lexicographic
   order; and
5. the low-to-high block at the chosen \(T\) was exactly zero.

For orientation, the expanded sparse border matrices contain \(2386\)
nonzero terms at \(D=10\), \(7806\) at \(D=14\), and \(19378\) at
\(D=18\).  These are exact rational computations, not reductions modulo
selected primes.

No filtration counterexample occurs through \(D=18\).  Therefore there
is no “first escaping monomial” in this range.

## 4. Primitive normal rows and the unit block

After the filtered reduction, clear the common denominator of
\(C_{D,T}\) and divide row \(r\) by the complete forced content
\[
M_{T,r}^{>D}=\prod_{\substack{p>D\\pr<T}}p.
\]
Call the resulting integer matrix \(\overline C_{D,T}\).

For every nonvacuous case \(5\le D\le18\), exact Smith reduction shows:

\[
\begin{array}{c|c|c}
D&\text{shape}&\operatorname {SNF}(\overline C_{D,T})\\ \hline
5&1\times23&(1)\\
6&1\times28&(1)\\
7&1\times29&(7)\\
8&2\times28&(1,980)\\
9&2\times36&(1,308700)\\
10&2\times35&(1,6615)\\
11&2\times36&(11,646800)\\
12&3\times42&(11,363825,6112260000)\\
13&3\times44&(143,45405360,201839538700800)\\
14&3\times42&(143,3153150,12459230784000)\\
15&3\times52&(13,2497294800,228442539124800000)\\
16&4\times49&(13,1248647400,7675669314593280000,
20479069514800600704000000)\\
17&4\times52&(221,1286485200,3744443823120000,
23737103301246150816000000)\\
18&4\times49&(221,1684683,201741463123200,
2055160458982350720000).
\end{array}
\]

Every displayed Smith factor has all prime divisors at most \(D\).
Therefore, in each tested degree, there are invertible matrices over
\(A_D\) which transform the primitive normal matrix to
\[
(I_R\ \ 0).
\]
The product of the first \(R-1\) Smith factors is also a unit in \(A_D\),
so the adjacent determinantal ideal passes the same test.

This unit block is generally non-coordinate.  In particular, it is
consistent with Note 1519's \(D=14\) proof that no single coordinate
minor works at all relevant primes.

## 5. Scope of the result

The filtered Gröbner statement itself follows from the all-degree
inequality in Note 1483.  The new computation verifies its explicit
reduction matrices and their compatibility with the chosen high window.

The primitive unit-block assertion in this note is only an exact finite
statement for \(D\le18\).  It must not be extrapolated to all \(D\).
Smith form proves existence of a non-coordinate transformation in each
tested degree, but the calculation does not provide:

* a uniform formula for the transformation;
* a proof that its height is controlled;
* an all-\(D\) compatibility with the primitive row filtration; or
* a Spencer chain-level lift.

The next genuine theorem would have to show that the dual \(G_v\)
recursion intertwines forced-content saturation with a uniform
unimodular block elimination.  The present audit establishes that no
finite obstruction to that statement appears through \(D=18\).

The checker tools/check-filtered-Gv-primitive-unit-block.py constructs
the exact sparse border reduction matrices and recomputes all Smith
certificates.
