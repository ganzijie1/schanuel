# The terminal Mahler block is not a coordinate-free restricted principal part

## 1. The proposed compressed transport

Let

\[
 G=\mathbf G_a^2\times\mathbf G_m^2,
 \qquad
 \delta_i=\partial_{x_i}+y_i\partial_{y_i}.
\]

For a smooth curve \(V\subset G\) transverse to
\(\mathcal D=\langle\delta_1,\delta_2\rangle\), the coordinate-free
restricted principal-parts map in ambient degree \(D\) is

\[
 j^{<T}_{V,D}:\mathcal P_D\longrightarrow
 \bigoplus_{r<T}\mathcal O_V\otimes\operatorname {Sym}^r\mathcal D^*,
 \qquad
 F\longmapsto
 \left({\delta^\alpha F|_V\over\alpha!}\right)_{|\alpha|<T}.       \tag{1.1}
\]

Its kernel is exactly \(J_T\cap\mathcal P_D\).  Thus (1.1) is the right
coordinate-free object through which one might try to transport only the
one-dimensional even or two-dimensional odd terminal Mahler kernel, without
substituting a full order-\(T\) Frobenius chart.

This is the first nontrivial minimal-locus dimension: after quotienting the
two leaf directions, the transverse image of such a curve is a hypersurface
in the two-dimensional formal leaf quotient.

This note proves that such a terminal kernel is **not** determined by the
restricted Rees symbols, the first-order transverse conormal sequence, or
the one-jet of \(V\).  An excess-normal quadratic bend can destroy it while
leaving all of that first-order data unchanged.  The obstruction concerns
the ambient degree filtration; it is not a Spencer obstruction to formal
lifting.

## 2. Two curves with the same first-order data

For \(\kappa\in k\), over a characteristic-zero field, put

\[
 V_\kappa:\quad
 (x_1,x_2,y_1,y_2)=(u,u,1,1+\kappa u^2),               \tag{2.1}
\]

and restrict to the open set where \(1+\kappa u^2\ne0\).  Every
\(V_\kappa\) is smooth and

\[
                         T_{V_\kappa}\cap\mathcal D=0.  \tag{2.2}
\]

Indeed, the \(y_1\)-component of a vector in \(\mathcal D\) already forces
its \(\delta_1\)-coefficient to vanish if it is tangent to (2.1), and then
the \(x_1,x_2\) components force the remaining coefficients to vanish.

At

\[
                         p=(0,0,1,1),                  \tag{2.3}
\]

all curves have the same tangent line

\[
                         T_pV_\kappa=k(1,1,0,0).       \tag{2.4}
\]

Their first-order conormal maps
\(N^*_{V/G,p}\to\mathcal D_p^*\), and hence the exact sequence defining the
excess line, are identical.  The first difference occurs in the two-jet:

\[
 {d^2\over du^2}V_\kappa(0)-{d^2\over du^2}V_0(0)
                         =2\kappa\partial_{y_2}.        \tag{2.5}
\]

The class of \(\partial_{y_2}\) in

\[
 T_pG/(T_pV_0+\mathcal D_p)                            \tag{2.6}
\]

is nonzero.  Thus (2.5) is precisely an excess-normal component of the
second fundamental jet.  This is the smallest curvature datum invisible to
the symbol sequence of Note 1470.

## 3. Split degree two has terminal contact four

For \(\kappa=0\), the leaf through (2.1) is

\[
 (x_1,x_2,y_1,y_2)
 =(u+z_1,u+z_2,e^{z_1},e^{z_2}).                       \tag{3.1}
\]

Set

\[
                         L=x_2-x_1+y_1-y_2.             \tag{3.2}
\]

Then

\[
 L|_{(3.1)}=z_2-z_1+e^{z_1}-e^{z_2}
 ={z_1^2-z_2^2\over2}+O((z_1,z_2)^3).                 \tag{3.3}
\]

Consequently

\[
             0\ne L^2\in J_4(V_0)\cap\mathcal P_2.    \tag{3.4}
\]

This is the \(D=2\) even terminal Mahler vector; its order four equals
\(\lfloor(D+2)^2/4\rfloor\).

## 4. A quadratic bend destroys even order three

The leaf through the point of \(V_\kappa\) with parameter \(u\) is

\[
 (u+z_1,u+z_2,e^{z_1},(1+\kappa u^2)e^{z_2}).          \tag{4.1}
\]

Let \(A_2\) be the 15-dimensional space of polynomials of total degree at
most two in \(x_1,x_2,y_1,y_2\).  Consider the exact Hasse evaluation

\[
 \mathcal E_\kappa:A_2\longrightarrow
 k[u,z_1,z_2]/(z_1,z_2)^3                              \tag{4.2}
\]

defined by (4.1).  Coefficients remain polynomials in \(u\); the quotient
notation truncates only the total \(z\)-degree.

Order the columns by

\[
 1,y_2,y_2^2,y_1,y_1y_2,y_1^2,
 x_2,x_2y_2,x_2y_1,x_2^2,
 x_1,x_1y_2,x_1y_1,x_1x_2,x_1^2.                     \tag{4.3}
\]

Select coefficient rows \([u^rz_1^az_2^b]\) in the order

\[
\begin{split}
 &(0,0,0),(0,0,1),(0,0,2),(0,1,0),(0,1,1),(0,2,0),\\
 &(1,0,0),(1,0,1),(1,0,2),(1,1,0),(1,2,0),\\
 &(2,0,0),(2,0,1),(2,0,2),(2,1,0).
\end{split}                                             \tag{4.4}
\]

Direct expansion gives the 15 by 15 determinant

\[
                         \boxed{\det=-{\kappa^4\over2}.} \tag{4.5}
\]

This is a symbolic identity in \(k[\kappa]\), not a numerical rank sample.
It proves that for every \(\kappa\ne0\), (4.2) is injective.  Equivalently,

\[
 \boxed{J_3(V_\kappa)\cap\mathcal P_2=0
        \quad(\kappa\ne0).}                            \tag{4.6}
\]

Thus curves with identical point, tangent space, conormal-to-distribution
map, and formal restricted symbol sequence have incompatible degree-two
terminal kernels:

\[
 J_4(V_0)\cap\mathcal P_2\ne0,
 \qquad
 J_3(V_\kappa)\cap\mathcal P_2=0.                     \tag{4.7}
\]

## 5. Rees-algebra interpretation

Note 1470 proves, after completion and an unrestricted formal coordinate
change,

\[
                         \widehat J_T=(s)+(a_1,a_2)^T. \tag{5.1}
\]

Both families (2.1) therefore have isomorphic unfiltered restricted formal
models.  Formula (4.7) shows that the intersection with the ambient degree
filtration

\[
                         \mathcal R_{V,D,T}
 =\widehat J_T\cap\mathcal P_D                         \tag{5.2}
\]

is additional data.  The quadratic change needed to flatten (2.5) does not
preserve \(\mathcal P_2\); in the selected minor its failure is measured by
the fourth power of the excess curvature parameter.

Accordingly the terminal one- or two-dimensional Mahler block cannot be
defined functorially from only

\[
 (N^*_{V/G}\twoheadrightarrow\mathcal D^*,L_{\rm exc})
 \quad\text{and}\quad
 \operatorname {gr}J_\bullet.                          \tag{5.3}
\]

One must retain the **degree-filtered restricted principal-parts map**
(1.1), including the higher jets of its coefficients along \(V\).  This is
the precise positive interface left open by the counterexample.

## 6. Consequence for compressed arithmetic transport

There is no general theorem of the form

> the split terminal Mahler line/plane transports to every transverse
> \(V\) with the same ambient degree \(O(D)\) merely because the restricted
> Rees symbols agree.

It already fails at \(D=2\).  This does **not** say that a minimal Schanuel
locus must behave like \(V_\kappa\), and it does not exclude a theorem using
its exceptional-intersection geometry.  It says exactly what such a theorem
must add.  A viable compressed transport has to prove one of the following.

1. The excess-normal second and higher jets of the actual minimal locus obey
   identities forcing the relevant filtered minors to vanish as in the
   split model; or
2. after allowing controlled degree/height corrections, a low-dimensional
   kernel of (1.1) survives with the required quadratic contact and adelic
   content.

The first alternative is a genuine rigidity statement about the
logarithmic Gauss/second-fundamental data of the minimal locus.  The second
is a filtered Rees-module theorem, not formal Frobenius.  Either must still
be combined with the height, tangent-smallness, and base-locus interfaces of
Note 1485.

The obstruction here is deliberately distinguished from the Levi/Spencer
obstruction.  The exponential distribution is involutive, so every excess
conormal lifts formally through all orders.  Curvature only shows that the
lift need not remain inside the small ambient degree box in which the
Mahler cancellation occurs.

## 7. Exact checker

`tools/check-curved-terminal-mahler-obstruction.py` constructs (4.2) over
\(\mathbf Q[\kappa]\), proves the selected determinant (4.5), verifies the
split order-four vector, checks transversality and the common one-jet, and
confirms that the quadratic displacement has nonzero class in (2.6).
