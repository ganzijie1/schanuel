# Note 1567. The causal Newton cokernel has an exact Schur recurrence and explicit kernel packets

Note 1563 isolates the causal prefix cokernels

\[
 c_a=\dim\operatorname {coker}\left(
 A:\bigoplus_{v\le a+1}X_v\longrightarrow
       \bigoplus_{w\le a}Y_w\right).
\]

This note proves two all-parameter refinements.  First, the increment
\(c_a-c_{a-1}\) is an exact one-layer Schur quotient.  Second, alternating
central-Newton transition supplies an explicit subspace of the old prefix
kernel whose image in the new layer is a one-variable horizontal remainder
map.  This reduces the desired constant increment bound to a precise
Hermite--Pascal remainder statement.  That last statement is not proved
here.

## 1. Exact block-cokernel recurrence

Put

\[
 F= A:X_{\le a}\longrightarrow Y_{<a},\qquad
 G=A[a,X_{\le a}],\qquad H=A[a,X_{a+1}].
\]

The one-sided Hessenberg zero of Note 1549 writes the next causal prefix as

\[
 \Phi=\begin{pmatrix}F&0\\G&H\end{pmatrix}:
 X_{\le a}\oplus X_{a+1}\longrightarrow Y_{<a}\oplus Y_a. \tag{1.1}
\]

For an arbitrary block map of the form (1.1), projection to the first
factor gives an exact sequence

\[
 0\longrightarrow
 {Y_a\over H X_{a+1}+G\ker F}
 \longrightarrow\operatorname {coker}\Phi
 \longrightarrow\operatorname {coker}F\longrightarrow0.          \tag{1.2}
\]

Indeed, a class in the kernel of the last arrow has a representative
\((Fx,y)\).  Subtracting \(\Phi(x,0)\) leaves \((0,y-Gx)\).  Two such
representatives differ precisely by \(H X_{a+1}+G\ker F\).  Consequently

\[
 \boxed{c_a-c_{a-1}
 =\dim {Y_a\over H X_{a+1}+G\ker F}.}                             \tag{1.3}
\]

In particular the prefix cokernels are monotone.  Formula (1.3), rather
than a same-layer associated graded, is the exact local object.

## 2. Alternating transition gives explicit old-kernel packets

Let \(P_v\subset\mathbf F_p[K]\) be spanned by the retained source
monomials \(K^q\), \(q\in I_v^{(D)}\).  Let

\[
 R_a(f)=\pi_{J_a^{(D-1)}}
   \operatorname {rem}_{Q_{\sigma_a}}(\Delta_K f)                 \tag{2.1}
\]

be the high coefficients in target layer \(a\), before the triangular
relations spill the quotient into higher layers.  The central Newton
transition is

\[
 N_v^{(D)}=\widetilde N_v+a_{D,v}\widetilde N_{v-1},              \tag{2.2}
\]

where \(a_{D,v}=v\) exactly when \(v\equiv D\pmod2\), and is zero
otherwise.  Since \(p>D\), every displayed nonzero coefficient is a unit.

Apart from the even endpoint \(a=0\), there are two cases.

* If \(D\) is even and \(a=0\), the whole space \(P_0N_0\) is in the
  vacuous old kernel and its new-layer image is \(R_0(P_0)\).

* If \(a\not\equiv D\pmod2\), both \(P_aN_a\) and
  \(P_{a+1}N_{a+1}\) have no component below target layer \(a\).
  They therefore lie in \(\ker F\oplus X_{a+1}\), and their images in
  \(Y_a\) contain

  \[
              R_a(P_a+P_{a+1}).                                  \tag{2.3}
  \]

* If \(a\equiv D\pmod2\), then \(a_{D,a}=a\) and
  \(a_{D,a-1}=0\).  For every
  \(f\in P_a\cap P_{a-1}\), the source vector

  \[
                    fN_a-a fN_{a-1}                              \tag{2.4}
  \]

  has transition exactly \(f\widetilde N_a\).  Monic reduction beginning
  in layer \(a\) cannot create a lower layer, so (2.4) belongs to
  \(\ker F\), and its image in \(Y_a\) is \(R_a(f)\).

Thus, with

\[
 E_a=\begin{cases}
 P_0,&D\text{ even and }a=0,\\
 P_a+P_{a+1},&a\not\equiv D\pmod2,\\
 P_a\cap P_{a-1},&a>0\text{ and }a\equiv D\pmod2,
 \end{cases}                                                       \tag{2.5}
\]

the exact recurrence has the unconditional bound

\[
 \boxed{c_a-c_{a-1}\le\dim Y_a-\operatorname {rank}R_a|_{E_a}.}  \tag{2.6}
\]

All spaces in (2.5) are integer monomial intervals: the sum is their union
and the intersection is their overlap.  This is a genuine all-degree
kernel construction, not finite rank evidence.

## 3. Why endpoint counting alone is not yet a proof

Every source and target high interval has length less than \(p\).  Splitting
an interval at multiples of \(p\) therefore creates at most two Lucas
pieces, and the horizontal leading symbol has at most one \(p\)-critical
position per piece.  This strongly suggests a constant endpoint bound for
(2.6).

There are two qualifications.

First, the cutoffs in degrees \(D\) and \(D-1\) are separated by about
\(D/2\).  The target interval is not the source interval shifted by one;
the relevant coefficients form a distant Pascal/Hermite submatrix.
Second, \(R_a\) includes remainder modulo

\[
 Q_{\sigma_a}(K)=\prod_{j=0}^{\sigma_a}(K-j)^{D-\sigma_a},        \tag{3.1}
\]

so a proof must control confluent Hermite reduction, not merely the leading
arrow \(qK^{q-1}\).  Note 1551 already shows that projected layerwise
subresultants can have genuine large-prime torsion.  Hence counting interval
endpoints without a determinant or exact-sequence argument would repeat the
failed raw lift of Note 1560.

The explicit packet need not equal the full old-kernel contribution.  At
\((D,p,a)=(40,41,7)\), its image has rank five in an eight-dimensional new
layer, while the complete space \(H X_{a+1}+G\ker F\) has rank seven.
Thus the packet gives defect three but the true increment is only one.  The
older Schur state supplies two additional directions.

## 4. The remaining local theorem

A sufficient all-degree statement is the following filtered
Hermite--Pascal transfer theorem:

> The quotient in (1.3) is generated by a bounded number of classes
> supported at the endpoints of
> \(I_{a-1}^{(D)},I_a^{(D)},I_{a+1}^{(D)},J_a^{(D-1)}\) and at their at-most-one
> \(p\)-breaks.

Even a bound of eight or twelve generators would imply
\(\operatorname {coker}A=O(L_D)\), and then Note 1563 gives
\(\epsilon(D,p)=O(L_D)=O(D^{1/3})\).  Proving this statement requires
showing that the complete old kernel, not only the explicit packet (2.5),
transports every interior Hermite--Pascal pivot.  This is the exact filtered
comparison still missing.

The exact all-prime scan through \(D=20\) has
\(c_a-c_{a-1}\le3\), with the first value three at
\((16,71,5)\).  This is evidence only.  The checker
`tools/analyze-causal-newton-layer-transfer.py` resolves (1.3), verifies the
explicit packets, and records the distinction between packet defect and
the true Schur increment.
