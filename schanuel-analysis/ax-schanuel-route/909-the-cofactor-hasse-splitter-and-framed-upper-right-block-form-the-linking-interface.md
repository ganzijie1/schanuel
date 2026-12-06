# The cofactor Hasse splitter and framed upper-right block form the linking interface

## Status

- **THEOREM:** the cofactor value/first-Hasse-jet packet is a determinant-one
  two-channel splitter.
- **CANDIDATE:** the upper-right block (h_T) of the framed companion is the
  minimal linking column that can connect this splitter to the selected
  residual Plücker line.
- **TARGET:** verify a nonzero nonunit divided Bockstein/Toda class in the
  resulting three-step filtered complex.

## 1. The two-channel splitter

For a cofactor coordinate (t), a scalar two-channel section

  (F(t)=tu+v)

has Hasse packet

  ((H_t^0F,H_t^1F)=(tu+v,u).)

The coefficient map

  (P_t:(u,v)\longmapsto(tu+v,u)

has determinant (-1) in rank one and ((-1)^s) in rank (s). It is thus
integral and primitive on every etale chart.

## 2. Framed companion linking column

The full framed companion has the block form

  (widehat\Phi^T=
    \begin{pmatrix}1&h_T\\0&C^T\end{pmatrix},
    qquad h_T=u(I+C+\cdots+C^{T-1}).)

The column (h_T) is not part of the ordinary quotient determinant: it is the
extension datum that remains after the boundary unit is separated from the
Airy block. This is exactly the position of the normal-function column in
the Toda/Bockstein diagram of Note 501.

## 3. Candidate filtered complex

Let (delta_L) be the selected period-minus-cofactor cosection represented
by the cross-Fitting Plücker packet, and let (P_t) be the Hasse splitter.
The candidate three-step complex has graded pieces

  `cofactor line  ->  framed Airy block  ->  residual line`,

with middle differential (C^T), boundary extension column (h_T), and
secondary linking class

  `tau_(L,T) = [delta_L, h_T]_(Toda)`.                     (3.1)

The bracket means the integral divided Bockstein class after the first
Fitting layer is saturated; it is not the scalar (\delta_L C^{-T}h_T) before
integral saturation.

## 4. Local acceptance test

At a selected DVR, choose the filtered Smith form of (C^T). The proposed
class must satisfy:

1. the first divided pairing is not a unit (otherwise the residual is erased);
2. it is not zero modulo the image of the middle differential (otherwise the
   extension splits); and
3. its first nonzero divided numerator has the desired high order and is
   represented by the same cross-Fitting ideal (I_L).

These are finite matrix tests on the explicit framed model. The unit
upper-right entry guarantees the primitive endpoint, but does not by itself
prove (1)--(3).

## 5. Geometric consequence if the test passes

The Hasse splitter supplies both channel directions without a centre-distance
index. The linking class then places the Farey/Kummer two-channel determinant
on the same filtered determinant line as the Padé residual. A successful
divided Bockstein estimate would provide the exceptional-intersection section
needed by Note 907, while preserving the (T/6) quotient degree.

The remaining calculation is therefore explicit: evaluate (3.1) in the
local framed companion/Padé model and determine whether its first nonzero
divided page is a genuine nonunit.

