# Note 1543. Computational-algebra certificate for the `D=21` seventh column

This note replaces the modular statement “the seventh pairing is nonzero”
by an exact two-term Bezout identity over `ZZ`.  It also compares the
exceptional central-Pascal resonances through `D=40`.  The conclusion is
positive for computational algebra but negative for the proposed single-root
explanation: exact minors give a very short certificate, while the resonance
polynomials have no uniform factorization pattern.

## 1. Integral matrix and determinantal divisors

Use the exact primitive matrix and central Pascal frame of Notes 1528 and
1540.  Write its first seven columns as

\[
 M_7=(c_0,c_1,\ldots,c_6),\qquad c_j\leftrightarrow (123+j,0),
 \qquad M_w=(c_0,\ldots,c_{w-1}).                 \tag{1.1}
\]

Thus `c_6` is the seventh column in ordinary numbering.  Put

\[
 d_w=\gcd\{\det M_w[J]: |J|=5\}.                 \tag{1.2}
\]

Exact fraction-free determinants give

\[
\begin{aligned}
d_7={}&2^{62}3^{43}5^{16}7^{37}11^{22}13^{37}17^5 19^5,\\
d_6={}&(2^4\,7\,11\,23)d_7.                       \tag{1.3}
\end{aligned}
\]

In particular `d_7` is a unit in
\(A_{21}=\mathbf Z[1/21!]\), whereas the large-prime part of `d_6` is
exactly `23`.  This gives the requested exact integral refinement of

\[
 I_5(M_6)A_{21}=(23),\qquad I_5(M_7)A_{21}=A_{21}. \tag{1.4}
\]

## 2. A two-minor integer Bezout identity

For a four-subset \(I=(i_1<i_2<i_3<i_4)\subset\{0,\ldots,5\}\), define

\[
 \Delta_I=\det(c_{i_1},c_{i_2},c_{i_3},c_{i_4},c_6). \tag{2.1}
\]

Only two seventh-column minors are needed.  For

\[
 I_0=(0,3,4,5),\qquad I_1=(1,2,4,5),              \tag{2.2}
\]

put \(a=\Delta_{I_0}/d_7\) and \(b=\Delta_{I_1}/d_7\).  Their exact values
are

```text
a = 1023562766346945473840358238943182163862127510912467019053627875288080895594304826332674003054601267486397088939666397245091362391789681574689359328534743930596648477642234941245795776518804847587053132154927987749508699709311611369798621560006075864525707768047408082928115089082101619228767872849742856728440089875873664217335371478758023083314234580765328411471467917529489932525087116798675612340096661680242606978941637186084

b = 895942984384162353074372917769812831419367979419459244815104079540067433820082336082584593863007912615560506071940418558511979636494376943277161834575260088482949282535656263653805148082018606742200366581463374647843396071917915322004530104848752600755232173779937853683792702651376815209520197534165991241849168327637242126395242871644495173520748745630872333660244875903877562480327311953653060648695360876008112149118240974675.
```

They are coprime.  The extended-Euclidean coefficients

```text
x = -171574712010581250975766741231115419162893183521577115038270564563159924575693192177901170535739580723737712547376869051665181126337617961790656759105325941724838037839311191288619023411881303467468738011653503049100189395342014878301567143797971834144629397300156493006974760391391282045486494814387017908443677967082857347609894597746201168540385801572588010859381565168148250771315970783461313719837934426839621402042314632211

y = 196014132508045607837370358252149717726880404360598320544722466859666492719957356007536012068794898079166366285017179056238852403950114089484172532857652421780812040939833376540949958746887499177117674143029289276913553229384750167351194062519914762165961668886510773445476932863056417595313180802934926608422959640220454233452413563524835609329450877412419439098162944831032389963906684098063807099471687463411069476088316530687
```

satisfy the literal integer identities

\[
 xa+yb=1,
 \qquad
 x\Delta_{I_0}+y\Delta_{I_1}=d_7.                  \tag{2.3}
\]

This is stronger than merely finding one maximal minor nonzero modulo `23`.
It proves that the seventh-column maximal minors themselves generate their
full integral determinantal divisor; none of the six old maximal minors is
needed in (2.3).

## 3. Compression as two scalar observations

Let \(B_I=(c_i)_{i\in I}\) and define its integral cofactor covector by

\[
 (\lambda_I)_r=(-1)^{r+4}\det (B_I)_{\widehat r},
 \qquad 0\le r<5.                                  \tag{3.1}
\]

Laplace expansion gives

\[
 \lambda_I^tB_I=0,
 \qquad
 \lambda_I^tc_6=\Delta_I.                         \tag{3.2}
\]

Consequently the entire Bezout certificate is the compressed observability
identity

\[
 x\lambda_{I_0}^{t}c_6+y\lambda_{I_1}^{t}c_6=d_7. \tag{3.3}
\]

After reduction modulo `23`, the unique surviving left relation for the
first six columns is

\[
 \lambda=(14,10,13,1,0),\qquad
 \lambda^tc_j=0\ (0\le j<6),\qquad
 \lambda^tc_6=7.                                  \tag{3.4}
\]

Equation (3.4) explains the local rank jump; equation (3.3) is the exact
integer certificate that (3.4) alone did not provide.

## 4. Comparison with all exceptional samples through `D=40`

The complete scan of 1036 pairs in Note 1532 found fourteen singular square
prefixes.  For the last left-kernel polynomial in each case, record the
prefix excess, its multiplicity at \(Z=T+1\), and the number of distinct
linear factors over the residue field:

\[
\begin{array}{c|c|c|c|c}
D&p&\text{excess}&\operatorname {ord}_{T+1}\lambda(Z)&
 \#\{\text{linear factors}\}\\ \hline
6&7&1&0&0\\
9&23&1&0&1\\
12&23&1&0&0\\
12&29&1&2&1\\
21&23&2&1&1\\
21&109&1&0&0\\
24&37&1&0&1\\
24&73&1&0&1\\
27&37&1&0&0\\
27&59&1&0&2\\
32&73&1&0&2\\
33&73&1&0&3\\
37&59&1&0&0\\
40&73&2&0&0
\end{array}                                       \tag{4.1}
\]

Every sample obeys the taut but important observability pattern

\[
 \lambda^tc_0=\cdots=\lambda^tc_{w-2}=0,
 \qquad \lambda^tc_{w-1}\ne0,                     \tag{4.2}
\]

where `w` is the first full-rank width.  However there is no common spectral
factor behind (4.2): the two excess-two cases are already incompatible.
At `(21,23)` the resonance has a simple root at `T+1`; at `(40,73)` it has
no linear factor at all.  The excess-one case `(12,29)` even has a double
root at `T+1`.

Thus neither root multiplicity nor factor count predicts platform length.
The uniform object, if it exists, must be an integral ideal statement about
several cofactor observations, not a formula involving one distinguished
root.

## 5. What computational algebra has genuinely added

The exact output is stronger than the previous modular audit in three ways:

1. it computes the complete determinantal divisors before and after the
   seventh column;
2. it supplies a two-minor integer Bezout identity, hence a checkable
   certificate in `ZZ` and in every localization;
3. it identifies the appropriate all-degree target: bound the number of
   consecutive columns for which every cofactor observation lies in a
   vertical prime, rather than search for a universal root of one kernel
   polynomial.

What it does **not** prove is a uniform bound on that number.  Formula (2.3)
is a degree-21 certificate; the scan (4.1) remains finite evidence.  A proof
still needs a parameterized Bezout/subresultant identity or a bounded-order
integral recurrence for the cofactor observations.

`tools/check-D21-seventh-column-bezout.py` reconstructs the exact matrix,
verifies (1.3), (2.3), and (3.2)--(3.4), and rechecks the comparison data for
all fourteen exceptional pairs.  Completeness of the exceptional list among
all `D<=40` pairs is independently checked by
`tools/scan-central-pascal-resonances.py`.
