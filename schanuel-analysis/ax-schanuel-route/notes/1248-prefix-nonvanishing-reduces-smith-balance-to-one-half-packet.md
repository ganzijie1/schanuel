# Prefix nonvanishing reduces Smith balance to one half packet

Notes 1246--1247 prove that the first `L` residual packets are independent
for every order.  In the Krylov module of Note 1201 this says

\[
                         \nu_i\geq L
 \qquad(1\leq i\leq2s).                              \tag{1}

\]

Let

\[
 Q_s=s(2s^2-s+3).                                    \tag{2}
\]

Once the independent total-length certificate `dim M_s=Q_s` is supplied,
the remaining Smith argument is elementary.

## 1. Odd order

For odd `s`,

\[
 Q_s=2sL.
\]

Equation (1) and `sum nu_i=Q_s` force

\[
                         \nu_1=\cdots=\nu_{2s}=L.    \tag{3}
\]

Thus no further terminal-rank calculation is needed in odd order.

## 2. Even order

For even `s`,

\[
                         Q_s=2sL+s.                  \tag{4}
\]

Write `e_i=nu_i-L`.  Then `e_i>=0` and

\[
                         \sum_i e_i=s.               \tag{5}
\]

The rank contributed by packet `L` modulo the first `L` packets is exactly

\[
                         \#\{i:e_i>0\}.              \tag{6}

\]

Consequently a rank-`s` terminal half packet makes (5)--(6) possible only
when precisely `s` values of `e_i` equal one and the other `s` vanish.  This
gives

\[
 \nu_1=\cdots=\nu_s=L+1,
 \qquad
 \nu_{s+1}=\cdots=\nu_{2s}=L.                       \tag{7}
\]

## 3. Exact remaining local certificates

The local Smith theorem is therefore reduced to two items which must not be
conflated with prefix independence:

1. an all-order total-length/ambient-quotient certificate (2);
2. for even `s`, rank `s` of packet `L` modulo the proved prefix.

The arm-tail window of Note 1202 is precisely a candidate for item 2: its
audited leading block is `I_2` tensored with an `s/2`-cell arm prefix.  The
next step is to identify that block inside the explicit Schur/path basis of
Notes 1246--1247 and prove its determinant is a unit.
