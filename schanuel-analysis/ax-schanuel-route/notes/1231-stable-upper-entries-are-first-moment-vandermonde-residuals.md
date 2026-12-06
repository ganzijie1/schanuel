# Stable upper entries are first-moment Vandermonde residuals

The upper entry in each stable `2 by 2` diagonal block is governed by the
first moment of the same Vandermonde weights that produce the scalar unit
pivot in Note 1230.

## 1. Universal notation

Retain `R` from Note 1230 and put

\[
 T=\begin{cases}
 s,&\beta=0,\\
 s-x-1,&\beta=1.
 \end{cases}                                        \tag{1}
\]

Define

\[
 w_q={P\choose q}{R\choose P-q},                    \tag{2}
\]

\[
 H_q=2R(T-P)+2P^2-2(R+P)q.                         \tag{3}
\]

The raw upper entry of Note 1229 is

\[
 {R+P\choose P},2R(T-P).                           \tag{4}
\]

## 2. Actual Schur corrections

On a regular parity chain, the total correction contributed by the two
parity pivots at depth `q` is exactly

\[
                         w_qH_q,
 \qquad0\le q<P.                                    \tag{5}
\]

On an exceptional parity chain, (5) remains true for `q>=2`, while the
actual `q=0,1` corrections satisfy

\[
 C_0+C_1=w_0H_0+w_1H_1.                             \tag{6}
\]

Thus the exceptional boundary merely regroups the first two terms, just
as in the scalar calculation of Note 1230.

## 3. The first-moment identity

Vandermonde gives

\[
 \sum_{q=0}^{P}w_q={R+P\choose P}.                  \tag{7}
\]

To compute the first moment, mark `q` by a variable `y`:

\[
 \sum_{q=0}^{P}w_qy^q
 =[t^P](1+yt)^P(1+t)^R.                             \tag{8}
\]

Differentiate in `y` and put `y=1`.  This gives

\[
 \sum_{q=0}^{P}q,w_q
 =P{R+P-1\choose P-1}
 ={P^2\over R+P}{R+P\choose P}.                    \tag{9}
\]

Substitution of (7)--(9) into (3) yields

\[
 \sum_{q=0}^{P}w_qH_q
 ={R+P\choose P},2R(T-P),                          \tag{10}
\]

which is exactly the raw entry (4).

After the depths `q<P` are eliminated, the residual is the terminal term

\[
 w_PH_P=H_P=2R(T-2P).                               \tag{11}
\]

For the two branches this is respectively

\[
 2(2s+1)(s-2P),
 \qquad2(2s-x)(s-2P-x-1),                           \tag{12}
\]

precisely the upper entries in Note 1225.

## 4. Exact status

The scalar and upper diagonal values of every stable face are now reduced
to ordinary and first-moment Vandermonde identities.  What remains is to
prove that the actual elimination dependencies are (3), (6) at arbitrary
order.  Their formulas are checked against every individual Schur update,
not merely against the final residual.

Run

```text
python tools/check-primitive-wedge-upper-vandermonde.py 5 6 7 8
```

to reproduce the exact dependency audit.
