# Note 2002. Small signed Ferrers packets have no primitive MKAS window

## 1. Verdict

The two-full-functional packet of Notes 1910 and 2000 is the correct
non-Hankel object to search.  We tested the signed, finite-feature extension

\[
 C_{rk}(s)=\sum_{m\in M}\Lambda_s(P_rx^m)B(m+b_1+k+1,q_1+1)
 +\epsilon\sum_{m\in M}\Lambda_s(D_rx^m)
 B(m+b_2+k+1,q_2+1),                                  \tag{1.1}
\]

where \(\epsilon=\pm1\), the Taylor set \(M\) may be nonconsecutive, and
the two beta weights are independent.  This contains Note 2000's packet
when \((b_2,q_2)=(b_1+1,q_1)\), \(\epsilon=1\).

Every candidate was charged arithmetically before comparison.  If
\(\delta_k\) is the exact lcm of all beta denominators in column \(k\), put

\[
 F(s)=\det\bigl(C(s)\operatorname {diag}(\delta_k)\bigr),\qquad
 f(s)=F(s)/\operatorname {cont}F.                      \tag{1.2}
\]

The searched energy was

\[
 E={1\over n^2}\log|f(e+\pi)|,                         \tag{1.3}
\]

not the raw or merely column-cleared determinant.  Zero determinants,
constant polynomials, and one-term polynomials were discarded.

There is no negative energy in the following exact finite window:

\[
\begin{gathered}
 3\le n\le6,quad 0\le g<n,quad0\le h\le2,\\
 C\in\{d_{\max}+1,d_{\max}+2,d_{\max}+3\},\\
 (b_i,q_i)\in\{0,1,2\}^2,quad(b_1,q_1)\ne(b_2,q_2),
 \quad\epsilon=\pm1,                                  \tag{1.4}
\end{gathered}
\]

with every \(n\)-element subset \(M\subset\{0,\ldots,n+1\}\).  This is
\(470448\) exact parameter tuples before removal of degeneracies.  For
\(n=3,4\), the larger sets \(n\le|M|\le n+2\) were also exhausted and do
not improve the minimum.

This is a bounded no-go, not an asymptotic impossibility theorem.  Its useful
conclusion is sharper: within the smallest natural window, neither a global
channel sign nor a nonconsecutive Ferrers set creates MKAS after exact
content reduction.  The minima are attained on the boundary \(h=0\) and by
consecutive \(M\), so the genuinely gapped shapes perform worse.

## 2. Exact minima

The best primitive records at each order are:

| \(n\) | \((g,h,C)\) | \(M\) | left/right beta weights | \(E\) |
|---:|---:|---|---|---:|
| 3 | \((1,0,3)\) | \((1,2,3)\) | \((1,2)/(0,2)\) | 0.16648663296209615 |
| 4 | \((1,0,3)\) | \((0,1,2,3)\) | \((0,0)/(0,1)\) | 0.7592276943993516 |
| 5 | \((2,0,3)\) | \((0,1,2,3,4)\) | \((2,1)/(2,2)\) | 0.7061824115785845 |
| 6 | \((2,0,4)\) | \((0,1,2,3,4,5)\) | \((0,0)/(0,1)\) | 0.8227961557641386 |

The lowest record has the complete exact ledger

\[
 \prod_k\delta_k=889056000,qquad
 \operatorname {cont}F=12,                            \tag{2.1}
\]

and

\[
 \boxed{f(s)=840-356s+s^2+6s^3.}                      \tag{2.2}
\]

Thus its small value is already measured after dividing by the full content
12.  The earlier diagnostic number 31 is only the sum of the bit lengths of
the three column denominators; it is not the content and not the denominator
product.

For comparison, the primitive polynomials at orders four through six are

\[
\begin{aligned}
f_4(s)={}&-2360-36612s+38628s^2-13085s^3+1452s^4,\\
f_5(s)={}&-252000+1611420s-2784307s^2+1867471s^3\\
          &\quad-541396s^4+57240s^5,\\
f_6(s)={}&28374312960+333040896000s-462658404186s^2\\
 &+204049412356s^3-23119625639s^4-5343554358s^5
 +1095202296s^6.
\end{aligned}                                         \tag{2.3}
\]

Their cleared contents are respectively \(432,3360,215040\); these have
already been divided out in (2.3).

## 3. The apparent order-three lead does not scale

The only unusually low record is a boundary packet: \(h=0\), and its
Taylor set is consecutive rather than genuinely Ferrers-gapped.  Its most
literal proportional continuation is

\[
 n=3N,quad g=N,quad h=0,quad C=3N,quad
 M=\{N,\ldots,4N-1\},                                 \tag{3.1}
\]

with weights \((N,2N)\) and \((0,2N)\).  Exact primitive reconstruction
gives

\[
 E_1=0.16648663296209615,quad
 E_2=2.1210326956890504,quad
 E_3=2.6002186232807816.                               \tag{3.2}
\]

Hence the sole low-order lead moves rapidly in the wrong direction.  It is
not a viable proportional MKAS candidate.

## 4. Consequence for the next search

Notes 1999--2000 remain the correct arithmetic and analytic framework, but
the next search must leave at least one restriction in (1.4).  The most
meaningful options are:

1. a feature count \(L-n\) growing proportionally with \(n\), rather than a
   minimal or bounded redundant Taylor set;
2. row- or feature-dependent mixing of the two phases, rather than one
   global sign \(\epsilon\);
3. beta parameters growing in a saddle-tuned nontrivial ratio and an
   analytic proof of phase cancellation in Note 2000's signed Andreief
   integral.

Simply enlarging the small integer beta box or inserting one Taylor gap is
not supported by the exact primitive data.  Note 2001's fixed-weight phase
audit points in the same direction: a successful family needs an
order-dependent phase balance, not a fixed local sign trick.

Run

```text
python tools/check-note2002-signed-ferrers-mkas.py
python tools/search-note1998-signed-ferrers-mkas.py --min-n 3 --max-n 6
```

The first command reproduces the exact winning ledgers and the failed
proportional continuation.  The second is the exhaustive search engine; the
full window takes several minutes.
