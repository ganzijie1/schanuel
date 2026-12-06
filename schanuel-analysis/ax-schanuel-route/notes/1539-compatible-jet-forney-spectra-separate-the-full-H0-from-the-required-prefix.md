# Note 1539. Compatible-jet Forney spectra separate the full H0 from the required prefix

## 1. The filtered invariant

Let \(P_0,\ldots,P_D\) be the Ferrers normal forms of the universal
compatible jets \(U_0,\ldots,U_D\) from Notes 1509 and 1536.  Give the
standard Ferrers monomial \(K^qS^v\) weight \(q+v\).  For a row subspace
\(W\), let \(M_{>t}(W)\) be its coefficient matrix restricted to columns
of weight greater than \(t\).  Then

\[
 \dim(W\cap F_{\le t})=dim W-\operatorname {rank}M_{>t}(W).       \tag{1.1}
\]

Consequently there is a unique nondecreasing Forney spectrum
\(d_1(W),\ldots,d_{\dim W}(W)\) characterized by

\[
 \#\{i:d_i(W)>t\}=\operatorname {rank}M_{>t}(W).                  \tag{1.2}
\]

This definition computes the minimum degrees after all row cancellations;
it is not the list of raw degrees of the individual \(P_r\).

Two spaces must be distinguished:

\[
 {cal H}_D=\operatorname {span}(U_0,\ldots,U_D),\qquad
 W_{D,R}=\operatorname {span}(U_1,\ldots,U_R).                    \tag{1.3}
\]

The normal-symbol theorem needs the minimum index \(d_1(W_{D,R})\), not
the full spectrum of \({\cal H}_D\).

## 2. Exact and modular computation

The checker constructs every \(P_r\) by Note 1509's central Newton
recursion and obtains (1.2) from exact tail ranks.  The calculation was
performed over \(\mathbf Q\) for \(D\le12\), and independently modulo
the primes \(1000003\) and \(1000033\) for \(D\le20\).  All results agree.

The positive spectra for \(3\le D\le20\) are:

```text
 D   spectrum of span(U1,...,UD)
 3   5,6,6
 4   8,8,8,9
 5   10,11,11,12,12
 6   12,15,15,15,15,16
 7   14,17,19,19,19,20,20
 8   16,21,23,24,24,24,24,25
 9   18,23,28,28,29,29,29,30,30
10   20,27,32,34,34,35,35,35,35,36
11   22,29,36,39,40,41,41,41,41,42,42
12   24,33,40,45,47,47,47,48,48,48,48,49
13   26,35,44,49,54,54,54,55,55,55,55,56,56
14   28,39,48,55,60,62,62,62,62,63,63,63,63,64
15   30,41,52,59,66,69,70,70,70,71,71,71,71,72,72
16   32,45,56,65,72,77,79,79,79,79,79,80,80,80,80,81
17   34,47,60,69,78,83,87,88,88,88,88,89,89,89,89,90,90
18   36,51,64,75,84,91,96,97,98,98,98,98,98,99,99,99,99,100
19   38,53,68,79,90,97,104,107,107,108,108,108,108,109,109,109,109,110,110
20   40,57,72,85,96,105,112,117,118,118,119,119,119,119,119,120,120,120,120,121
```

In every computed degree,

\[
 \operatorname {Forney}({\cal H}_D)
 =(0)\sqcup\operatorname {Forney}(\operatorname {span}(U_1,\ldots,U_D)).
                                                                    \tag{2.1}
\]

The zero is the constant compatible jet \(U_0\).  Thus quoting the minimum
degree of the entire \(H^0\) would give the irrelevant answer zero.

## 3. A closed low-degree branch and parity

Write \(\tau=\lfloor(D+2)^2/4\rfloor\), and list the positive spectrum
in increasing order as \(d_1,\ldots,d_D\).  The computations give the
following exact candidate formulas for its initial branch.

For \(D=2d\),

\[
 d_i=\tau-(d-i)^2,\qquad 1\le i\le d-2.              \tag{3.1}
\]

For \(D=2d+1\),

\[
 d_i=\tau-\left((d-i)(d-i+1)+[i\text{ even}]\right),
 \qquad1\le i\le d-2.                                \tag{3.2}
\]

The checker verifies (3.1)--(3.2) in both modular characteristics and
over \(\mathbf Q\) in the exact range.  They are currently a conjectural
all-degree formula, not a proof.  The remaining upper part of the spectrum
has plateaux at \(\tau,\tau-1,\tau-2,\ldots\), with a visible dependence
on \(D\bmod4\); no honest uniform closed formula has yet been extracted.

Already this refutes the tempting diagonal guess that \(U_r\) itself has
the \(r\)-th Forney degree.  For example at \(D=8\), the positive spectrum
is

\[
 (16,21,23,24,24,24,24,25),                           \tag{3.3}
\]

whereas the one-dimensional prefix \(\langle U_1\rangle\) has minimum
degree \(25\).  The lower indices in (3.3) appear only after cancellations
using later compatible jets.

## 4. The specified prefix does give the desired cutoff in the tested range

Set, as in the current corrected route,

\[
 h=\lceil D^{2/3}\rceil+1,qquad T=\tau-h,qquad
 R=\left\lfloor{T-1\over D+1}\right\rfloor.            \tag{4.1}
\]

For every nonvacuous case \(5\le D\le20\), exact tail-rank computation
gives

\[
 \boxed{d_1(W_{D,R})\ge T.}                            \tag{4.2}
\]

The records are:

```text
 D : (h,T,R,d_min, d_min-T)
 5:(4, 8,1,12,4)    6:(5,11,1,15,4)    7:(5,15,1,20,5)
 8:(5,20,2,24,4)    9:(6,24,2,29,5)   10:(6,30,2,35,5)
11:(6,36,2,41,5)   12:(7,42,3,48,6)   13:(7,49,3,55,6)
14:(7,57,3,63,6)   15:(8,64,3,71,7)   16:(8,73,4,80,7)
17:(8,82,4,89,7)   18:(8,92,4,99,7)   19:(9,101,5,109,8)
20:(9,112,5,119,7)
```

Thus the prefix spectrum directly proves the desired cutoff for all tested
degrees, with substantial slack.  Equivalently,

\[
 W_{D,R}\cap F_{<T}=0,                                 \tag{4.3}
\]

which is exactly Note 1536's filtered statement before the prescribed
large-prime horizontal saturations.

This is finite evidence, not an all-degree proof.  To promote it, one needs
a predictable-degree theorem for the Newton recursion showing that the
prefix tail ranks remain full.  Formulas (3.1)--(3.2) concern the full
positive space and by themselves do not prove that prefix theorem.

`tools/analyze-compatible-jet-forney-spectrum.py` performs the construction,
tail-rank extraction, rational/modular comparison, parity-formula audit,
and cutoff check.
