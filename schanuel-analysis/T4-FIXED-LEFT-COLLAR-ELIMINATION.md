# Fixed integral elimination of the translated left collar

## Verdict

The recentered transition loses a left collar, but that collar is integrally
split by one fixed local elimination. For every \(q\ge0\), with zero source
columns displayed explicitly,

\[
 \Phi_{q+1}\sim
 \bigl[I_4\oplus\Phi_q\mid0_{*,2}\bigr],
\]

\[
 P_{q+1}\sim
 \bigl[I_4\oplus P_q\mid0_{*,32}\bigr],
\]

and

\[
 a_{1,q+1}\sim
 \bigl[3I_4\oplus a_{1,q}\mid0_{*,32}\bigr].
\]

Here \(P_q\) is the six-role stabilized raw block and \(a_{1,q}\) is the
actual conormal block. All equivalences use integral unimodular row and
column operations. The residual extension class is zero.

This is stronger than a Smith-pattern observation: the proof emits fixed
matrices and a no-tail identity valid for all \(q\).

## 1. Toeplitz presentation

Order the four target rows at each \(t\) by \((c,j)\), and the six production
columns at each \(s\) by \((m,k)\). Since ordinary order is one, the raw
matrix is block bidiagonal:

\[
 \Phi_q=
 \begin{pmatrix}
 A&&&\\
 B&A&&\\
  &B&A&\\
  &&\ddots&\ddots\\
  &&&B
 \end{pmatrix},
\]

where

\[
A=\begin{pmatrix}
1&0&0&1&0&0\\
0&1&0&0&1&0\\
1&1&1&2&2&2\\
0&1&2&0&2&4
\end{pmatrix},
\qquad
B=\begin{pmatrix}
0&0&0&0&0&0\\
0&0&0&1&0&0\\
0&0&0&0&0&0\\
0&0&0&2&2&2
\end{pmatrix}.
\]

Thus \(\Phi_{q+1}\) consists of a shifted copy of \(\Phi_q\), plus the new
left source block \(\binom AB\).

## 2. Fixed unimodular data

Choose pivot columns

\[
 P=(e_0,e_1,e_2,e_4)
\]

and integral kernel vectors

\[
 v_1=(1,-2,-1,-1,2,0)^T,
 \qquad
 v_2=(0,0,-2,0,0,1)^T.
\]

Put

\[
 V=(P,v_1,v_2).
\]

Direct calculation gives

\[
 \det V=1,
 \qquad \det(AP)=-1,
 \qquad AV=(AP,0,0).
\]

Hence \(U=(AP)^{-1}\) is integral and normalizes the first four columns to
\(I_4\).

The only possible residual extension is the image of the two kernel columns
under \(B\). It is killed by the fixed matrix

\[
X=\begin{pmatrix}
0&0\\
0&2\\
0&-2\\
0&0\\
-1&-2\\
1&2
\end{pmatrix},
\]

because

\[
 B(v_1,v_2)=AX,
 \qquad BX=0.
\]

The first identity says that the kernel-column residue is an integral
combination of the next shifted core's six columns. Subtracting those columns
kills it. The second identity says this subtraction creates no entry in the
following row block. Therefore the elimination stops after one collar and
does not propagate with \(q\).

After clearing the four entries of \(BP\) below the normalized pivots, the
literal result is

\[
 \begin{pmatrix}
 I_4&0&0\\
 0&0&\Phi_q
 \end{pmatrix}.
\]

This proves the raw recurrence for every \(q\), with two surplus zero source
columns.

## 3. Six-role raw stabilization

In \(P_q\), every production column has six role columns, only the first of
which is active. Grouping active columns is a permutation. The raw recurrence
adds six new production labels, hence 36 role columns. Its active part adds
four pivots and two zero columns; the other 30 role columns are already zero.
Thus

\[
 P_{q+1}\sim
 \bigl[I_4\oplus P_q\mid0_{*,32}\bigr].
\]

No denominator or nonprimitive image is introduced.

## 4. Actual conormal stabilization

The six-role actual coefficient row is

\[
 (3,-9,0,0,-3,9)=3(1,-3,0,0,-1,3).
\]

The primitive row is reduced by the fixed unimodular role change \(W\) whose
first row is

\[
 (1,3,0,0,1,-3)
\]

and whose remaining rows agree with the identity. It satisfies

\[
 (1,-3,0,0,-1,3)W=(1,0,0,0,0,0),
 \qquad \det W=1.
\]

Applying \(W\) independently to every production label turns \(a_{1,q}\)
into \([3\Phi_q\mid0]\), up to a column permutation. Scaling the raw fixed
elimination by 3 now gives

\[
 a_{1,q+1}\sim
 \bigl[3I_4\oplus a_{1,q}\mid0_{*,32}\bigr].
\]

Thus the actual left collar has Smith factors

\[
 (3,3,3,3),
\]

while the raw collar has \((1,1,1,1)\). This is exactly the same local
conormal content already seen in `Cone(3)->Cone(1)`; the collar must not be
silently called unimodular on the actual side.

## 5. Quantitative collar cost

All nonzero elimination matrices are fixed. Their largest entry has absolute
value 3. Block-diagonal repetition and column permutations have operator
height bounded independently of \(q\). Hence the basis-change cost per
adjacent collar is constant.

The arithmetic index of the actual collar is nevertheless

\[
 3^4.
\]

This is a fixed local primary charge, not zero. A global determinant tower
must assign it to the existing conormal/finite owner and prove it is paid
only once or canceled telescopically; repeating the charge independently at
every window would produce linear logarithmic accumulation. The present
audit proves fixed local splitness, not the global once-paid accounting.

## 6. Checker scope

The checker verifies the fixed identities \(AV=(AP,0)\),
\(B\ker A=AX\), and \(BX=0\), then applies the literal row/column operations
to \(\Phi_{q+1}\) for \(q=0,\ldots,4\). It separately verifies the role
normalization on the actual matrices and the count of 32 surplus zero source
columns.

Run:

```text
python computations/t4_fixed_left_collar_elimination.py
```

Expected marker:

```text
T4_FIXED_LEFT_COLLAR_ELIMINATION=PASS
```

