# Note 1574. Minimal terminal recurrences have nonunit endpoints, but the \(D=45\) resonance has an order-five localized rescue

Note 1570 proposed transporting adjacent rescue minors by a reversible column
recurrence in the quotient by the stable Popov prefix. This note tests the
actual fully Newton-reduced, first-Bockstein-saturated matrices. The most
optimistic version of that proposal is false: the minimal recurrence can have
a zero endpoint modulo \(p\), and even a recurrence reversible modulo \(p\)
can have nonunit endpoints in the canonical integer lift. Nevertheless, the
specific hidden resonance \((D,p)=(45,59)\) admits a longer exact recurrence
over \(\mathbf Z[1/45!]\).

## 1. Exact quotient used in the scan

For fixed \(D\), let \(P_D\) be the longest common prefix of the shifted
row-Popov leading-position sequences for all primes \(D<p<T_D\). For a
particular \(p\), the columns indexed by \(P_D\) form a matrix \(B\). On the
total-degree diagonal containing the last Popov pivot, write the consecutive
columns as \(c_0,c_1,\ldots\). We search for

\[
 a_0c_j+a_1c_{j+1}+\cdots+a_sc_{j+s}\in\operatorname{im}B.       \tag{1.1}
\]

The relation is reversible over \(\mathbf F_p\) if \(a_0a_s\ne0\). It is
reversible over \(\mathbf Z[1/D!]\) only if the full column identity can be
written over that ring and both endpoint coefficients are units. These are
different requirements.

The integer calculations below use the canonical entrywise lift
\(\{0,\ldots,p-1\}\). This lift is useful for exact obstruction and
certificate calculations, but it is not a characteristic-zero family as
\(p\) varies.

## 2. The first literal and arithmetic failures

For \(D=5,6\), the common prefix already has full row rank, so the quotient
recurrence question is vacuous. The first literal failure occurs at
\((D,p)=(7,11)\). The stable prefix is empty, and the relevant one-row packet
is

\[
       \begin{pmatrix}0&9\end{pmatrix},\qquad
       c_0=(17,3),\quad c_1=(19,1).                             \tag{2.1}
\]

Its unique relation has tail \((1,0)\). Thus no recurrence covering this
whole packet is reversible even modulo \(11\).

More significantly, the first nondegenerate arithmetic failure is
\((D,p)=(9,11)\). Here the stable prefix is empty, the quotient dimension is
two, and the first three diagonal columns are

\[
 C=
 \begin{pmatrix}
 3&7&8\\
 10&3&10
 \end{pmatrix}.                                                \tag{2.2}
\]

The unique primitive integer relation is

\[
             -46c_0-50c_1+61c_2=0.                             \tag{2.3}
\]

Both endpoints are nonzero modulo \(11\), so this is the minimal reversible
order-two recurrence over \(\mathbf F_{11}\). But

\[
             -46=-2\cdot23,\qquad 61=61,                       \tag{2.4}
\]

and neither endpoint is a unit of \(\mathbf Z[1/9!]\). Since the kernel in
(2.2) is one-dimensional, there is no alternative minimal-order relation
whose endpoints are localized units.

The exact discovery scan through \(D=20\) finds many repetitions of both
phenomena. Thus neither the quotient dimension nor the live-layer count by
itself controls localized endpoint units.

## 3. The \(D=45,p=59\) minimal relation also fails

At the hidden resonance of Notes 1568 and 1570, the true all-prime stable
prefix has length eight:

\[
\begin{split}
P_{45}=(& (549,3),(551,1),(548,3),(549,2),\\
        & (550,1),(551,0),(545,5),(547,3)).
\end{split}                                                     \tag{3.1}
\]

The row rank is \(11\), so the stable-prefix quotient has dimension three.
For

\[
             c_j=(544+j,5-j),\qquad0\le j\le5,                  \tag{3.2}
\]

the first four columns have a unique primitive relation modulo the prefix.
Its diagonal coefficients are

\[
\begin{split}
(&36435697030683126,
 -53182077833095524,\\
 &-236765365317451614,
 148375755136944210).
\end{split}                                                     \tag{3.3}
\]

The left endpoint contains the prime \(541\), and the right endpoint contains
the prime \(67\). Both exceed \(45\). Therefore the natural minimal
order-three recurrence is not reversible over \(\mathbf Z[1/45!]\), even
though its endpoints are nonzero modulo \(59\).

This explains why the two-minor gcd certificate of Note 1570 did not
immediately reveal a short column recurrence: determinant gcd and primitive
column-lattice saturation are distinct data.

## 4. An exact order-five localized rescue

The failure of the minimal recurrence is not the end of the route. Using all
six diagonal columns, there is an exact identity

\[
 c_0+c_5+\sum_{i=1}^{8}\alpha_i b_i
             +\sum_{j=1}^{4}\beta_jc_j=0,                      \tag{4.1}
\]

where \(b_1,\ldots,b_8\) are the prefix columns in (3.1), and

\[
\begin{array}{c|r}
i&\alpha_i\\ \hline
1&-11302424496050923/24\\
2& 82089049305005489/264\\
3&-1450013270216122/99\\
4&-72000413483962657/792\\
5& 21438929972491579/792\\
6& 17287364780350279/198\\
7& 34903067424075971/396\\
8& 1998764386349069/36
\end{array}
\qquad
\begin{array}{c|r}
j&\beta_j\\ \hline
1&-5591601674900765/44\\
2&-45587503833693493/132\\
3& 10814467261575149/66\\
4& 108392806651803.
\end{array}                                                     \tag{4.2}
\]

Every denominator in (4.2) factors over \(2,3,11\). Hence every coefficient
lies in \(\mathbf Z[1/45!]\), while the two endpoint coefficients in (4.1)
are exactly \(1\). In the stable-prefix quotient,

\[
 [c_5]=-[c_0]-\sum_{j=1}^{4}\beta_j[c_j],                      \tag{4.3}
\]

which is the reversible-window identity required by Lemma 2.1 of Note 1570
for this particular six-column packet.

The identity was found by fixing the endpoint coefficients to \(1\), solving
the resulting underdetermined rational system, and choosing its free
parameter by simultaneous congruences at the two large denominator primes.
One admissible parameter is

\[
                         108392806651803.                       \tag{4.4}
\]

This cancellation step is precisely what is unavailable in the unique
minimal-order relation.

## 5. Relation to Note 1573 and the corrected target

Note 1573 remains a correct conditional height theorem: whenever a scalar
recurrence has localized-unit endpoints, companion transport preserves the
window ideal and adds only linear height. What fails here is its scalar input
hypothesis, not its transport or height estimate. Equations (2.3) and (3.3)
show that the minimal scalar recurrence need not supply the required unit.

The next object should therefore be a **matrix of relations** for an
overlength packet. Extra middle columns create free parameters that can
cancel large Smith primes, as (4.1) demonstrates. The corrected uniform
target is:

> a bounded overlength terminal packet has a relation matrix over
> \(\mathbf Z[1/D!]\) whose two endpoint blocks are unimodular.

Its exterior powers would give the multi-minor transport needed by the
Fitting problem, while a matrix-companion version of Note 1573 would control
height. This is strictly broader than selecting the unique relation at the
quotient dimension.

No all-parameter relation matrix is proved here. In particular, (4.1) is a
finite exact certificate for \(D=45,p=59\), not a proof that every isolated
large prime in every degree has a neighboring unit minor. The scan also does
not prove that order five is the shortest localized recurrence: order three
is excluded by (3.3), while order four with arbitrary \(45\)-smooth endpoint
units is an \(S\)-unit problem not settled here.

The checker check-terminal-prefix-recurrence-obstruction.py reconstructs
(2.1)--(2.3), verifies the bad endpoint factors in (3.3), and checks the full
vector identity (4.1) together with the denominator support in (4.2). The
companion exploration script explore-terminal-prefix-recurrence.py performs
the exact small-degree scan.
