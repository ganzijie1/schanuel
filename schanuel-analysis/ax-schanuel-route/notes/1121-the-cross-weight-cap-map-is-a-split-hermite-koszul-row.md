# The cross-weight cap map is a split Hermite--Koszul row

## 1. Exact adjacent-cap symbols

Put

\[
 x=tw,\qquad T=e^t-1,
\]

and rewrite an endpoint source column as

\[
 g_{a,r,v}=w^a x^r(2+x)^r(1+x)^{-a}E^v,
 \qquad E=e^{xw}-1=e^{tw^2}-1.                \tag{1}
\]

Include the Newton source shift by writing a full column as `T^u g_(a,r,v)`.
There are three natural ways to raise the honest cap `a+r+2v` by one:

\[
\begin{array}{c|c|c}
\text{channel}&(u,a,r,v)\longmapsto&\text{exact multiplier}\\ \hline
S&(u+1,a+1,r,v)&\displaystyle
 \sigma={Tw\over1+x},\\[2mm]
R&(u,a,r+1,v)&\displaystyle
 \rho=x(2+x),\\[2mm]
H&(u,a-1,r,v+1)&\displaystyle
 \eta={1+x\over w}E.
\end{array}                                                   \tag{2}
\]

Indeed, direct division of the target column in (1) by the source column
gives every entry in (2).  Thus (2) is an identity of complete generating
functions, not merely a leading-order calculation.

The `H` arrow is used when `a>=1`.  The `S` arrow is always available away
from the terminal honest cap, and will provide the splitting below.

## 2. Common shift and the `1,2,1` cap vector

All three symbols have the common factor `x=tw`:

\[
 (\sigma,\rho,\eta)=x(U_S,U_R,U_H),           \tag{3}
\]

where

\[
 U_S={T/t\over1+x},\qquad
 U_R=2+x,\qquad
 U_H=(1+x){e^{tw^2}-1\over tw^2}.             \tag{4}
\]

Each entry in (4) is a unit of `Q[[t,w]]`, and

\[
 (U_S,U_R,U_H)\big|_{t=w=0}=(1,2,1).          \tag{5}
\]

Equation (5) is exactly the three-channel vector in the apex error of Note
1115.  That vector was not an accidental first-degree coincidence: it is the
constant term of the exact adjacent-cap row (4).

Multiplication by the common factor `x=tw` raises raw `t` degree and `w`
degree simultaneously by one.  It therefore preserves the label weight
`d-q`.  After `t=log(1+T)`, its `T`-matrix is lower triangular Toeplitz with
first subdiagonal one.  The remaining factors (4) are invertible Toeplitz
changes of coordinates.

## 3. Split Koszul differential

Let

\[
 \mathcal A=\mathbf Q[[t,w]]
\]

or any finite Ferrers truncation on which the displayed series act.  Remove
the common `x` shift and define

\[
 \bar d_1:\mathcal A^3\longrightarrow\mathcal A,
 \qquad
 \bar d_1(F_S,F_R,F_H)
 =U_SF_S+U_RF_R+U_HF_H.                       \tag{6}
\]

Since `U_S` is a unit, (6) has the explicit contracting section

\[
 \boxed{
 h(F)=(U_S^{-1}F,0,0),
 \qquad \bar d_1h=\operatorname{id}.}         \tag{7}
\]

Its kernel is free on the two Koszul generators

\[
 \boxed{
 K_R=(-U_S^{-1}U_R,1,0),
 \qquad
 K_H=(-U_S^{-1}U_H,0,1).}                    \tag{8}
\]

Equivalently, eliminating the source-shift channel gives the exact Schur
recurrence

\[
 \boxed{
 F_S=-U_S^{-1}(U_RF_R+U_HF_H).}               \tag{9}
\]

For the unnormalized adjacent-cap map

\[
 d_1=x\bar d_1,                               \tag{10}
\]

equation (7) contracts its image `xA`:

\[
 h_x(xF)=(U_S^{-1}F,0,0),
 \qquad d_1h_x(xF)=xF.                       \tag{11}
\]

Thus the three cap channels form a common Hermite shift times a split
unimodular row.  They are not a regular sequence of length three; treating
them as three unrelated obstructions would overcount by two.

## 4. Prefix-to-suffix interpretation

On a fixed label weight, multiplication by `x` sends

\[
 H_{q,d}\longmapsto H_{q+1,d+1}
\]

at the associated-graded level.  The Newton substitution replaces this
pure shift by a unit lower-triangular Toeplitz shift, because

\[
 t=\log(1+T)=T-{T^2\over2}+{T^3\over3}-\cdots. \tag{12}
\]

Consequently, on any successor-closed Ferrers string, (7)--(11) give an
explicit prefix-to-suffix homotopy:

1. remove the unit Newton Toeplitz factor in (12);
2. divide the adjacent-cap packet by its common shift `x`;
3. apply the section (7), or the Schur recurrence (9);
4. restore the unit factors.

Note 1120 proves that the actual ordinary rows are a full depth prefix and
that an odd boundary row is exactly the next successor cell.  Note 1119
proves that this boundary replacement changes the complete leading packet
only by the nonzero scalar `-q`.  Hence the local Ferrers strings required
by the above homotopy have no internal holes.

The only endpoint is the terminal honest cap.  There the three cap-raising
columns leave the source fan, so the error vanishes; equation (11) reduces to
the apex identity

\[
 H_{0,D}=-D^{-1}H_{1,D+1}.
\]

This supplies the terminal value for descending the split homotopy.

## 5. Scope of the containment conclusion

Equations (2)--(11) prove the symbolic single-step
cross-weight prefix-to-suffix lemma: every adjacent-cap error is a common
weight-preserving shift followed by a split unit row, with the explicit
contracting homotopy (7).  Combined with the all-`s` Ferrers matching of Note
1120, it gives the required local descent for every ordinary prefix and its
optional odd boundary cell.

To turn this local statement into a single displayed global expression for
each cascade row, one iterates (11) from cap `D` down to the desired cap.
Every iteration is finite because the cap increases strictly and terminates
at `D`.  No new source channel is created: the two possible syzygies are
exactly (8), and all Toeplitz factors are units.

For a fully packaged proof of `C_s subset row(E_s)`, two finite cutoffs must
be checked separately.  Note 1122 proves that the restored rows stay inside
`q<J,d<d0`.  The source cutoff is subtler: the section (7) uses the `S`
arrow, and at `u=B-1` this arrow leaves the honest source fan.  The resulting
terminal remainder must be classified by the two kernel generators (8).
Thus the local operator and homotopy are explicit in all orders, but global
containment remains conditional on terminal-source no-backflow.
