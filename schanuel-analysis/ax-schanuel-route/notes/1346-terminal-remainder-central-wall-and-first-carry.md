# Terminal remainder, central wall labels, and the first amplitude carry

## 1. Exact terminal remainder

Put

\[
B=2L+1,\qquad
Q_L=\left\lfloor\frac{8L^2+11L+4}{4}\right\rfloor,
\qquad Q_L=LB+\rho_L,\qquad 0<\rho_L<B.
\]

For `L=4m+r`, direct Euclidean division gives

\[
\rho_{4m+r}=
\begin{cases}
7m+1,&r=0,\\
7m+2,&r=1,\\
7m+4,&r=2,\\
7m+6,&r=3.
\end{cases}                                         \tag{1}
\]

Thus the last retained radial row is

\[
q_*=Q_L-1=LB+\rho_L-1.                              \tag{2}
\]

This is a floor-sum identity, not rank evidence.

## 2. Exact central-wall labels

On the terminal partial period, `floor(q_*/B)=L`, so the central cutoff is

\[
c_* = \left\lfloor\frac{3L+1}{2}\right\rfloor.       \tag{3}
\]

For parity `epsilon`, the two Ferrers coordinates satisfy

\[
p+t+\epsilon=q_*,\qquad
p,t\ge h_\epsilon,qquad
h_\epsilon=\left\lceil\frac{c_*-L-\epsilon}{2}\right\rceil. \tag{4}
\]

Hence the two coordinate-wall endpoints on the terminal diagonal are

\[
(p,t)=(h_\epsilon,q_*-\epsilon-h_\epsilon),
\quad(q_*-\epsilon-h_\epsilon,h_\epsilon).           \tag{5}
\]

Substitution of `L=4m+r` gives

\[
(h_0,h_1)=
\begin{cases}
(m,m),&r=0,\\
(m+1,m),&r=1,\\
(m+1,m),&r=2,\\
(m+1,m+1),&r=3.
\end{cases}                                          \tag{6}
\]

Equations (1)--(6) recover the terminal remainder and the actual two-parity
central-wall labels independently of amplitude rank computations.

## 3. What the now-refuted four-class candidate said

Since

\[
B-\rho_L=
\begin{cases}
m,&r=0,\\m+1,&r=1,2,3,
\end{cases}                                          \tag{7}
\]

the proposed first carry was exactly

\[
d_L^{(1)}=\max\{0,B-\rho_L+\delta_r\},
\qquad(\delta_0,\delta_1,\delta_2,\delta_3)=(-1,1,0,-1). \tag{8}
\]

Equivalently,

\[
d_{4m+r}^{(1)}=
\bigl(\max(m-1,0),m+2,m+1,m\bigr).                  \tag{9}
\]

Thus the candidate's linear part came from the unused terminal period length
`B-rho_L`, and its additional content was the parity offset vector
`(-1,1,0,-1)`.  Note 1350 proves `d_6=0`, while (8) predicts 2.  Hence the
candidate is false: even its apparent baseline can be killed by the
earlier-face image.

## 4. Why the wall arithmetic does not prove the defect

The adjacent amplitude Casoratian is `(1-W)^(i+j)`.  Restricting it to the
two Ferrers boards localizes possible homology to the endpoints (5), but it
does not specify which endpoint jets have already been killed by earlier
amplitude faces.

Formally, let `E_L` be the endpoint-jet space selected by (5), and let
`U_L\subset E_L` be the image supplied by all earlier faces.  The first
carry is

\[
\dim E_L/U_L.                                        \tag{10}
\]

The row window, the operator `(1-W)^(i+j)`, and the values (1)--(6) fix
`E_L`, but do not determine `U_L`: subspaces of every possible codimension
have the same endpoint support data.  Therefore (9) cannot be deduced from
the terminal remainder and central walls alone.  The missing theorem is
exactly FILTERED LOG-TOEPLITZ CIRCUIT EXACTNESS from Note 1343, or the
equivalent LOG-CIRCUIT BIRTH THEOREM from Note 1344.

This logical obstruction is realized at `L=6`: the actual earlier-face image
kills all candidate endpoint classes, and formula (9) fails.  Equations
(1)--(7) remain exact arithmetic identities, but neither they nor the
Casoratian determine the rank.

## 5. Minimal exact checker

`tools/check-terminal-remainder-first-carry.py` checks the arithmetic form of
(1)--(9), the wall endpoints (5), and the historical matches
`2,1,0,0,3` for `L=1,...,5`.  It labels the rank formula as conjectural;
Note 1350 and the full matrix analyzer give its `L=6` counterexample.
