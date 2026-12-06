# Note 1572. The amplitude associated graded has a linear cap, but the torus orbit makes the current prefix quadratic

Notes 1565--1571 rule out making the old quotient \(V_D/L_{D,T}\)
centre equivariant, even by passing to a mapping cone.  This note changes
the degree-zero packet rather than resolving that quotient.  The natural
amplitude Rees filtration does lower translation leakage, and it has an
explicit \(O(D)\) centre-stable terminal cap.  However, that cap annihilates
the present normality prefix.  More strongly, any subpacket of this
associated graded which is stable under the actual integer-centre torus
action and contains even \(U_1\) has dimension \(\Omega(D^2)\).

Thus the associated graded gives a genuine new small packet, but not one
which inherits the current leading-remainder theorem.

## 1. A filtration in which translation has degree minus one

Use the source-dual frame

\[
 e_{s,k,i}^*,\qquad
 0\le s\le D,\quad0\le k\le s,\quad0\le i\le D-s.                  \tag{1.1}
\]

Here \(i\) is the additive \(a\)-jet order.  Give this coordinate the
remaining-depth weight

\[
                              w(e_{s,k,i}^*)=D-i.                    \tag{1.2}
\]

The infinitesimal translation of Note 1566 is

\[
                         e_{s,k,i}^*N=(i+1)e_{s,k,i+1}^*.           \tag{1.3}
\]

Consequently

\[
                                  w(Nx)=w(x)-1.                     \tag{1.4}
\]

This is exactly the requested filtration drop.  The finite translation
\(G_c=\exp(cN)\) is filtered, and its degree-zero action on
\(\operatorname {gr}_wV_D\) is the identity.

At the integer dilation centre \(c\), the torus part remains diagonal:

\[
 e_{s,k,i}^*\longmapsto
       (2^{s-k}3^k)^c e_{s,k,i}^*
       +\text{terms of smaller }w.                                  \tag{1.5}
\]

Hence the associated-graded centre action is closed and completely
semisimple:

\[
 \boxed{\operatorname {gr}(G_c)e_{s,k,i}^*
       =(2^{s-k}3^k)^c e_{s,k,i}^*.}                                \tag{1.6}
\]

Unlike Notes 1566 and 1571, no stable closure is taken and no old quotient
appears as \(H_0\).

## 2. A genuinely new \(O(D)\) degree-zero packet

Put

\[
 h_D=\lceil D^{1/3}\rceil
\]

and retain the terminal amplitude cap

\[
 {\cal T}_D
 =\bigoplus_{0\le w\le h_D}\operatorname {gr}_wV_D.                 \tag{2.1}
\]

For \(w=j\), one has \(i=D-j\), so the allowed nodes satisfy
\(0\le s\le j\).  Therefore

\[
\begin{aligned}
 \dim {\cal T}_D
 &=\sum_{j=0}^{h_D}\sum_{s=0}^j(s+1)\\
 &=\sum_{j=0}^{h_D}{j+2\choose2}
 ={h_D+3\choose3}
 =O(D).                                                            \tag{2.2}
\end{aligned}
\]

For example, the dimensions at \(D=5,10,100,1000,10000\) are respectively
\(10,20,56,286,2300\).  A uniform coarse bound is

\[
                              \dim{\cal T}_D\le21D.                  \tag{2.3}
\]

Indeed \(h_D\le D^{1/3}+1\le2D^{1/3}\), so
\(h_D+3\le5D^{1/3}\), and (2.3) follows from (2.2).

Equations (1.6) and (2.1) prove that this packet is centre stable.  It is
the first concrete associated-graded candidate in the present route whose
size is on the required linear scale.

## 3. The current leading remainder vanishes in the cap

Recall

\[
 U_r(s,k,i)=\delta_{i,r},\qquad1\le r\le R_D,                       \tag{3.1}
\]

where

\[
 R_D=\left\lfloor{T_D-1\over D+1}\right\rfloor.
\]

The class of \(U_r\) lies entirely in amplitude grade \(i=r\), hence has
remaining depth \(D-r\).  For every \(D\ge5\),

\[
                              R_D<D-h_D.                            \tag{3.2}
\]

To see this without asymptotics,

\[
 R_D<{\tau_D\over D+1}
 \le {D\over4}+{3\over4}+{1\over4(D+1)}
 <{D\over4}+1,
\]

while \(\lceil D^{1/3}\rceil\le3D/4-1\) for \(D\ge5\).

Thus all present prefix rows have zero projection to \({\cal T}_D\):

\[
                              \boxed{U_r|_{{\cal T}_D}=0
                              \quad(1\le r\le R_D).}                 \tag{3.3}
\]

The first relevant failure is already

\[
 D=5,\qquad R_D=1,\qquad h_D=2,\qquad
 \dim{\cal T}_D=10.                                                 \tag{3.4}
\]

The cap contains amplitude orders \(i=3,4,5\), whereas \(U_1\) is in order
one.  Therefore the existing saturated-prefix theorem supplies no
nonzero leading remainder on this new packet.

## 4. Keeping \(U_1\) forces a quadratic torus orbit

Could one enlarge the cap only by the line spanned by \(U_1\)?  The actual
integer-centre action forbids this.  In grade \(i=r\), the support of \(U_r\)
contains every node

\[
                         0\le k\le s\le D-r.                         \tag{4.1}
\]

Their torus characters

\[
                              \lambda_{s,k}=2^{s-k}3^k              \tag{4.2}
\]

are pairwise distinct by unique factorization.  The centre iterates are

\[
 G_cU_r=\sum_{s,k}\lambda_{s,k}^c e_{s,k,r}^*
       +\text{lower-filtered terms}.                                \tag{4.3}
\]

For \(c=0,\ldots,b_{D,r}-1\), the coefficient matrix in (4.3) is the
Vandermonde matrix on the distinct \(\lambda_{s,k}\).  Hence the
centre-stable associated-graded span of \(U_r\) is the complete grade and
has dimension

\[
 b_{D,r}
 =\sum_{s=0}^{D-r}(s+1)
 ={D-r+2\choose2}.                                                  \tag{4.4}
\]

In particular,

\[
 \boxed{\dim\langle G_cU_1:c\in\mathbf Z\rangle
       ={D+1\choose2}=\Omega(D^2).}                                 \tag{4.5}
\]

Thus no centre-stable \(O(D)\) subpacket of the amplitude associated graded
can contain even the first row of the current normality prefix.  This is an
all-parameter obstruction, not a finite scan.

## 5. Scope and the remaining possible escape

The verdict is sharply split.

* **Positive:** the remaining-depth Rees filtration lowers every translation
  leakage by one and supplies the explicit centre-stable linear packet
  \({\cal T}_D\).
* **Negative:** its projection kills the existing leading remainder, while
  retaining that remainder and the true torus-centre action forces quadratic
  dimension before any height estimate.

This does not rule out a frequency-weighted degeneration in which only an
\(O(D)\) subset of the characters in (4.2) is initial.  Such a degeneration
would no longer inherit the current \(U_rB_D^{-1}|_H\) normality theorem.  It
would require a new leading-remainder construction supported on the selected
frequency boundary, plus a new arithmetic Fitting and height theorem.

Accordingly, the natural associated-graded route succeeds at making
translation filtered but fails at transporting the proved normality.  It is
not a Schanuel proof.

The checker tools/check-associated-graded-centre-cap.py verifies the
filtration drop, exact cap dimensions and linear bound through \(D=10000\),
the prefix separation (3.2), the first failure (3.4), and distinctness of
all torus characters in the audited range.
