# Acyclic activation gives the missing tail-filtered projection

> **LOCAL SCOPE (Note 1328).**  This note closes the filtration issue for
> the displayed critical tail block.  It does not embed the full
> \(B_s=s^2+3s+1\) all-height inverse into the nonstable global width
> \(L=2s+1\).

## 1. The gap left in Note 1289

For the critical tail columns

\[
                       c_j=(0,j,1,s),\qquad 3\le j\le L,
\]

the two oriented first depths are

\[
 w_+(c_j)=L+j+2s,\qquad w_-(c_j)=L-j+2.          \tag{1.1}
\]

Thus the relevant first depth is

\[
                       \nu(c_j)=L-j+2.            \tag{1.2}
\]

Note 1289 proved that the raw current restriction is triangular at the
distinct depths \(2,\ldots,L-1\), but left open whether correction by old
rows can introduce a smaller depth.  This is the tail-filtered projection
problem.

## 2. Filtered acyclic right-inverse lemma

Let a finite correction system be ordered by an activation index, and
suppose:

1. every source string and target string is a complete prefix up to its
   finite endpoint;
2. after its leading common shift is removed, the pivot coordinate is a
   unit;
3. eliminating a state produces corrections only at strictly later
   activation; and
4. the terminal obstruction map has a right inverse preserving arbitrary
   prescribed zeros on all earlier blocks.

Then the back substitution has a right inverse preserving the activation
filtration.  Indeed, solve states in decreasing activation as in
Note 1274.  At a given state the unit pivot changes only that state and
later ones.  The induction hypothesis has already fixed the later states,
and clause 4 solves the terminal class without changing an earlier block.
Consequently a datum vanishing before activation \(m\) has a preimage
vanishing before \(m\).

Equivalently, if \(A_{\rm old}\) is the old-row map, there is a right
inverse \(R\) on its image such that

\[
 \Pi=I-RA_{\rm old},\qquad
                       \Pi(F^mV)\subseteq F^mV,   \tag{2.1}
\]

for every activation suffix \(F^mV\).

## 3. Identification with first depth

For the endpoint system, the identification is literal on the tail, not
only an analogy between two filtrations.  Reflect
\(c_j=(0,j,1,s)\) to the positive fan:

\[
                         \bar c_j=(j,0,s,1).
\]

The dictionary of Note 1284 has \(e=L-a\) and \(r=\min(i,j)\).
Consequently \(\bar c_j\) has RGL type

\[
                 (u,a,r,v)=(s,L-j,0,1).          \tag{3.1}
\]

Its honest cap is therefore

\[
                 a+r+2v=L-j+2=\nu(c_j),          \tag{3.2}
\]

exactly the first depth in (1.2).

Each of the three adjacent-cap arrows of Note 1121 raises this cap by
exactly one:

\[
\begin{array}{c|c}
S:(u,a,r,v)\mapsto(u+1,a+1,r,v)&
 (a+r+2v)\mapsto(a+r+2v)+1,\\
R:(u,a,r,v)\mapsto(u,a,r+1,v)&
 (a+r+2v)\mapsto(a+r+2v)+1,\\
H:(u,a,r,v)\mapsto(u,a-1,r,v+1)&
 (a+r+2v)\mapsto(a+r+2v)+1.
\end{array}                                      \tag{3.3}
\]

Thus every excess term created by the split recurrence has strictly
larger first depth on this string.  At the source endpoint, Note 1274(3)
uses the saturated closed chart of Note 1079 specifically without
decreasing its filtration; for the pure-\(a\) terminal axis that
filtration is the same honest cap.  The sparse rational-sector inverse of
Note 1273 permits arbitrary zeros on all earlier blocks, so the terminal
step cannot lower (3.2) either.

The generating identity of Note 1291,

\[
 \mathcal F_c(t,y)=
 y^{L-e+r}t^r(1+ty)^{|e|}(2+ty)^r
 (e^{ty^2}-1)^v(e^t-1)^u,                       \tag{3.1}
\]

independently checks the same statement on rows: the common shift removed
in Note 1274 is precisely one increase of the leading \(y\)-power, and
every excess term has larger \(y\)-degree.  The finite-wall compatibility
is the complete-prefix assertion in Notes 1120--1122.

Applying (2.1) to \(c_j\) therefore gives

\[
                   \Pi(c_j)-c_j\in F^{\nu(c_j)}V. \tag{3.2}
\]

No correction of first depth below \(L-j+2\) occurs.  This is exactly the
FILTERED ENDPOINT PROJECTION requested in Note 1289.

## 4. Consequences for the critical quotient

The first symbol of every corrected tail column is unchanged.  Ordering
the columns as \(j=L,L-1,\ldots,3\), Note 1289(2.2)--(2.4) therefore
descends from the raw matrix to the old-row quotient.  In both reflection
signs its tail block is triangular with nonzero diagonal

\[
                         \pm q\,s!\,S(q-1,s).     \tag{4.1}
\]

At the separated width \(L=2s+1\), the complete quotient profile is
\((a,b,c)=(0,1,2s-1)\).  Hence the only nontail block is the exceptional
FACE-2 unit of Note 1307.  Together with the pointed amplitude argument of
Note 1314, the critical old/current system has a kernel vector on which the
rational anchor is nonzero.  Thus the existence part of Note 1322 no
longer depends on the formerly missing tail projection.

This does not prove the norm assertion PAS of Note 1323.  Filtration
preservation prevents backflow, but a quantitative bound must still show
that the collected filtered inverse is used once, rather than paying its
worst norm separately at every depth.

## 5. Finite regression

The quotient checker now reports, for every selected tail column, its
first depth and the minimum first depth among old pivot columns used in
its correction.  At the separated widths \((s,L)=(2,5),(3,7)\), in both
reflection signs, every report has

\[
              \hbox{minimum correction depth}\ge
              \hbox{candidate depth}.
\]

Run

    python tools/check-general-endpoint-reflection-blocks.py 2 5 --witness
    python tools/check-general-endpoint-reflection-blocks.py 3 7 --witness

The computations only audit indices and filtration direction; the
all-order proof is Sections 2--3.
