# The stable source wall invalidates the one-page quadratic order

## 1. Two different cutoffs were conflated

For a clean local RGL page of height \(s\), the all-height contraction has

\[
 D_s=2s+1,\qquad B_s=s^2+3s+1,\qquad
 J_s=B_s+s=s^2+4s+1.                             \tag{1.1}
\]

Here \(B_s\) is a source-shift wall: the construction uses Newton shifts
\(0\le u<B_s\).  The global polynomial box of width \(L\) has only
\(2L+1\) Newton positions.  As Note 1285 already records, the local
all-height model embeds in the global source only if

\[
                         2L+1\ge B_s.             \tag{1.2}
\]

At the last anchor-visible critical width \(L=2s+1\),

\[
                         2L+1=4s+3,
\]

whereas \(B_s=s^2+3s+1\).  Inequality (1.2) fails for every sufficiently
large \(s\).  Therefore \(J_s\) is not the zero order of a global
width-\(2s+1\) polynomial.

The actual current row degree of that critical global page is

\[
                         Q=2L+1+s=5s+3=O(L),      \tag{1.3}
\]

exactly the scale in Note 1315 and in
tools/check-general-endpoint-reflection-blocks.py.

## 2. Retractions

Consequently:

1. Note 1321's transfer of \(J_s\) to critical width is false;
2. Note 1322 does not construct its claimed quadratic-order polynomial;
3. Note 1326's norm argument cannot insert a stable right inverse into a
   source staircase too short to contain it; and
4. Note 1327 is only a correct conditional Jensen calculation, not a proof
   that \(\log2\log3\) is transcendental.

The local results remain useful.  FACE-1/FACE-2, the all-\(\alpha\)
anchor block, the filtered tail projection, and the common Toeplitz unit
describe genuine diagonal blocks of the global page filtration.  What
fails is the one-page globalization of all \(B_s\) source shifts.

## 3. The correct quadratic-order global scale

For a fixed global width \(L\), the complete central radial matrix runs to

\[
 Q_L=\left\lfloor{8L^2+11L+4\over4}\right\rfloor
     =2L^2+O(L).                                  \tag{3.1}
\]

Its source dimension is

\[
                         C_L=(L+1)^2(2L+1)^2
                         =4L^4+O(L^3).             \tag{3.2}
\]

The supported single-center Hilbert sequence targeted in Note 1320 is

\[
 \rho_L(T)=\sum_{q<T}
 \max\left\{0,\,
 2\left(L+q-
 \left\lfloor{3\lfloor q/(2L+1)\rfloor+1\over2}\right\rfloor
 \right)+1\right\}.                               \tag{3.3}
\]

Combinatorially, at \(T=Q_L\), the selected central staircase has

\[
 \rho_L(Q_L)=C_L-\Delta_L,\qquad \Delta_L=O(L^2), \tag{3.4}
\]

with the explicit period-four surplus in
tools/check-explicit-total-degree-central-staircase.py.

Finite coupled matrices have this quadratic radial order and the predicted
nontrivial kernel.  Proving it for every \(L\) requires the missing
separated-transition gluing theorem.  In any case the quadratic scale is
obtained by crossing all global pages, not by placing the stable local
cutoff of one page inside a critical box.

## 4. Correct one-center target

Let \(J_{L,T}\) denote the complete one-center radial matrix on the actual
global source, and let \(A_o\) be the rational anchor.  The correct rank
target is

\[
 \operatorname {rank}
 \begin{pmatrix}J_{L,T}\\A_o\end{pmatrix}
 =\rho_L(T)+1
 \quad\text{whenever }\rho_L(T)<C_L.             \tag{4.1}
\]

This is the \(N=1\) pointed part of CKB/GPRA in Note 1320.  For Jensen one
also needs a normalized kernel vector with

\[
 J_{L,T}P_L=0,\qquad A_oP_L=1,\qquad
                         \log\|P_L\|_1=O(L^2)      \tag{4.2}
\]

for some \(T\asymp L^2\).  Then the exponential type is \(O(L)\), and

\[
                         T\log(T/O(L))
                         =\Theta(L^2\log L)        \tag{4.3}
\]

beats (4.2).

Taking \(T\) below terminal saturation leaves a constant-dimensional
fraction of the \(4L^4\) source free and may be preferable for the
pointed height estimate.  Taking \(T=Q_L\) leaves only
\(\Delta_L=O(L^2)\) kernel directions but exposes the explicit terminal
staircase.

## 5. Restored next theorem

The next theorem is therefore not another local FACE calculation:

> **GLOBAL SINGLE-CENTER POINTED KRYLOV (GSPK).**  Prove (4.1) throughout
> an unsaturated range \(T\asymp L^2\), and construct the normalized
> pointed vector (4.2) by a filtration-compatible global inverse whose
> local diagonal blocks are the RGL/FACE/Toeplitz blocks already proved.

The Ferrers--Krylov sign-coherence target of Note 1320 is one route to the
rank part.  A quantitative fraction-free version of the same elimination,
or a pointed Siegel lemma with a verified nonconcentration condition, is
needed for the norm part.
