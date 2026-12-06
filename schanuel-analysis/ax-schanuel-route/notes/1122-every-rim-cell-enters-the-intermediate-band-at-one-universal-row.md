# Every rim cell enters the intermediate band at one universal row

## 1. The diagonal path

Put

\[
 D=2s+1,\qquad B=s^2+3s+1,
 \qquad J=B+s=s^2+4s+1,
 \qquad d_0=2s^2+10s+2.                       \tag{1}
\]

Fix a cascade weight `2<=m<=D` and write `Q_m=D-m`.  An ordinary rim cell
at depth `j` has label

\[
 (q_0,d_0')=(Q_m-j,D-j).                     \tag{2}
\]

The common Hermite--Koszul factor `x=tw` of Note 1121 raises both indices by
one.  Hence its exact label path is

\[
 (q_\ell,d_\ell)
 =(Q_m-j+\ell,D-j+\ell),
 \qquad0\le\ell\le j+1.                      \tag{3}
\]

At the final step,

\[
 \boxed{(q_{j+1},d_{j+1})=(Q_m+1,D+1).}       \tag{4}
\]

Thus every ordinary cell of the same weight, independently of its rim
depth, enters the intermediate band at the same first row.

For an odd boundary cell

\[
 Y_q=H_{q-1,D-j-1}-qH_{q,D-j},
 \qquad q=Q_m-j,                              \tag{5}
\]

the first term has depth `j+1` and takes `j+2` shifts; the second has depth
`j` and takes `j+1` shifts.  Both again terminate at (4).  Therefore the
boundary replacement does not create a second terminal suffix.

## 2. The first terminal row is always admissible

The intermediate-band lower support condition is

\[
 q\ge\left\lceil{d-D\over2}\right\rceil.     \tag{6}
\]

At (4), the right side is one and

\[
 1\le Q_m+1=D-m+1\le D-1=2s.                 \tag{7}
\]

Moreover

\[
 2s<J=s^2+4s+1                              \tag{8}
\]

for every `s>=1`, and clearly

\[
 D< D+1<d_0.                                 \tag{9}
\]

Hence (4) is an actual intermediate Ferrers row on every page.

The transient labels in (3) with `ell<=j` have `d_ell<=D`; they are the
successive low-prefix states of the contraction, not claimed to be rows of
`E_s`.  The unique point where the path crosses the wall is (4), and it is
already admissible by (7)--(9).

## 3. The complete Newton Toeplitz tail stays inside the walls

Restoring the unit factors in Note 1121 produces rows on the same weight
diagonal:

\[
 (q,d)=(q,q+m),\qquad q\ge Q_m+1.             \tag{10}
\]

For `m<=D`, condition (6) becomes

\[
 q\ge\left\lceil{q+m-D\over2}\right\rceil,
\]

which follows from `q>=0` and `m<=D`.  Also `q>=Q_m+1` is exactly
`q+m>D`, so every row in (10) lies above the low wall.

Truncate at the actual source wall `q<J`.  Then

\[
 q_{\max}=J-1=s^2+4s,                        \tag{11}
\]

and, at fixed weight `m`,

\[
 d_{\max}(m)=J+m-1.                          \tag{12}
\]

Globally `m<=D`, so

\[
 d_{\max}=J+D-1=s^2+6s+1.                   \tag{13}
\]

The deficit wall has the strict margin

\[
 d_0-d_{\max}
 =(2s^2+10s+2)-(s^2+6s+1)
 =s^2+4s+1=J>0.                              \tag{14}
\]

Therefore the `q` wall always truncates the Toeplitz tail first.  Every
restored suffix row with `q<J` automatically satisfies `d<d_0`.

## 4. Finite-cutoff conclusion

There is no row-label wall exception and hence no need to alter the
`(q,d)` path by a Koszul kernel generator:

* an ordinary depth-`j` cell reaches `E_s` after exactly `j+1` common shifts;
* both terms of an odd boundary cell reach the same row (4);
* the first intermediate index obeys `q<=2s<J`;
* the complete Newton unit tail has
  `q<=s^2+4s` and `d<=s^2+6s+1<d_0`.

Combining this cutoff ledger with the split homotopy of Note 1121 and the
all-`s` Ferrers-prefix matching of Note 1120 closes the finite-support part
of the cross-weight prefix-to-suffix lemma.  In particular, the local
containment iteration never asks for an intermediate row outside the matrix
`E_s`.

There is one further finite wall which this label calculation does not
control.  The section in Note 1121 uses the source-shift arrow

\[
 S:(u,a,r,v)\longmapsto(u+1,a+1,r,v).
\]

At the terminal source block `u=B-1`, this arrow leaves the honest source
fan.  Consequently the infinite-series homotopy cannot simply be dualized
on the finite source module.  Equations (3)--(14) prove that no **row-label**
cutoff is crossed, but they do not prove that the source endpoint remainder
vanishes.

Thus containment remains conditional on the terminal-source no-backflow
statement: the endpoint remainder of the split homotopy must either vanish
or be reduced by the two kernel generators (8) of Note 1121.  This is the
same finite-wall issue measured by JNB/QRSB in the endpoint formulation.
The independent minor of Note 1111 still gives `dim C_s=c_s`, but neither
containment nor the matching intersection upper bound may be claimed until
this terminal remainder is classified.
