# Note 2181. The truncated theta jet has exactly one rank-one connection leak

## 1. Directional jet system

Let (g(t)) be a polynomial of degree (delta), and use divided jets

\[
 j_q(t)={g^{(q)}(t)\over q!},\qquad0\le q\le K.       \tag{1.1}
\]

Put (J_K=(j_0,\ldots,j_K)^t).  If (N_K) is the weighted upper shift

\[
 (N_K)_{q,q+1}=q+1,                                   \tag{1.2}
\]

then direct differentiation gives the exact identity

\[
 \boxed{
 {dJ_K\over dt}=N_KJ_K+(K+1)j_{K+1}e_K.}             \tag{1.3}
\]

The failure of connection closure is therefore one scalar in one boundary
row.  It has rank one independently of (K).

For the branch polynomial

\[
 g(t)=F(a+t\tau k),                                   \tag{1.4}
\]

equation (1.3) is the ordinary-jet form of the multilevel theta lowering
chain.  The factor (	au^{q}D_k^qF) changes only the diagonal
normalization and not the rank-one nature of the leakage.

## 2. Exact closure thresholds

There are only two intrinsic ways for the raw chain to close.

1. **Full degree:** if (K\ge\delta), then (j_{K+1}=0) identically and
   (1.3) is a homogeneous nilpotent connection.
2. **Directional invariance:** if (j_{K+1}=0) on a germ for some
   (K<\delta), then (g) has degree at most (K) on that germ; iterating
   the same statement down to the selected multiplicity budget gives the
   finite return/degree-drop conclusion of Note 2047.

At one selected point, the conditions

\[
 j_0(0)=\cdots=j_K(0)=0                               \tag{2.1}
\]

give a root of multiplicity (K+1).  If (K\ge\delta), then (g=0).
If (K<\delta), (1.3) shows exactly why those conditions do not propagate:
the first nonzero boundary jet enters immediately through (e_K).

Thus assuming homogeneous closure below the degree wall would be circular;
it is equivalent to eliminating the remaining directional derivative.

## 3. Translation gauge does not remove the leak

The full translation operator

\[
 \exp(tD_k)F(X)=F(X+tk)                               \tag{3.1}
\]

does form a flat unipotent system on the complete coefficient space.
However, pairing it with the translated carrier

\[
 F_t(X)=F(X-tk),\qquad X=a+tk,                        \tag{3.2}
\]

only propagates the tautology (F_t(a+tk)=F(a)=0).  This is the split
deck suspension of Note 2067 and returns to the original isolated
incidence after an exponential shear.

Keeping the polynomial (F) fixed instead produces (1.4), and its finite
jet system retains the boundary term in (1.3).  Hence a useful horizontal
kernel must cancel the boundary while keeping the relation coefficient
vector fixed; a moving translation gauge is not sufficient.

## 4. Match with the rank-one period border

The filtered Cayley determinant of Note 2171 and the exact two-sheet period
kernel of Note 2167 both have a rank-one period coefficient.  Note 2178
shows that such a border has the exact arithmetic content needed to survive
rational clearing.  Equation (1.3) now shows that its geometric rank is
also the only possible one needed by the theta chain.

This defines the next exact interface.

### RBC (rank-one boundary cancellation)

Construct the combined entry-level matrix so that its period-border
connection contribution is

\[
 -(K+1)j_{K+1}e_K,                                   \tag{4.1}
\]

with no additional boundary component and without translating the fixed
relation (F).  Then the total matrix obeys the homogeneous connection
identity of Note 2180.  A single arithmetic zero propagates to an
exceptional germ, and period-torsor Ax--Schanuel forces a weakly special
locus; in the algebraic-logarithm branch it equivalently supplies the
extra multiplicity required by Note 2047.

RBC is not yet proved.  But it is now a rank-one equality between two
explicit boundary vectors, rather than an unspecified compatibility of
large Ferrers matrices.  Column ordering and sign matter: the Cayley
border must land on the final jet row (e_K), and its scalar must equal the
first omitted divided jet.

## 5. Immediate computational target

For each finite order (K), form the theta--Cayley bordered matrix in the
jet basis and compute

\[
 R_K={dM_K\over dt}-A_KM_K-M_KB_K.                   \tag{5.1}
\]

The required certificate is

\[
 \operatorname {rank}R_K=1,
 \qquad\operatorname {im}R_K=\langle e_K\rangle,     \tag{5.2}
\]

followed by equality of its scalar with the negative of (1.3).  Any second
row in (R_K) disproves that packet and identifies the precise Ferrers
boundary that must be changed.

Run

    python tools/check-note2181-theta-jet-boundary.py

