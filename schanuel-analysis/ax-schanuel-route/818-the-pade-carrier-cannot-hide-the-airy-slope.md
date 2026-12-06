# The Padé carrier cannot hide the Airy slope

## Status

- **THEOREM:** away from the fixed primes dividing (2) and the node
  differences, the Padé--Hermite tensor carrier of Note 817 is unimodular at
  every finite place.
- **THEOREM:** an integral gauge equivalence from this carrier to the Airy
  two-level block would force the Airy determinant valuation to be bounded;
  hence it cannot preserve the (N/3+2N/3=N) Airy slope.
- **REDUCTION:** the desired comparison must be a filtered map with a
  nontrivial cokernel/extension class. It cannot be an ordinary locally
  invertible change of basis.
- **OPEN:** identify that filtered cokernel with the theta/circuit first
  Fitting layer while retaining the Airy second quotient.

## 1. Local determinant obstruction

Let (\mathcal O_v) be a DVR away from the node divisor and (2). By (1.1)
of Note 817, the Padé--Hermite carrier (C_{Gamma,n}) is in

\[
 \operatorname{GL}_{2M}(\mathcal O_v),
 \qquad v(\det C_{Gamma,n})=0.                \tag{1.1}
\]

At a good Airy fibre, the consecutive return block (K_N) has Smith
exponents

\[
 v(s_1(K_N))=N/3+O(1),
 \qquad
 v(s_2(K_N))=2N/3+O(1),
\]

so (v(\det K_N)=N+O(1)). Tensoring with a size-(M) carrier multiplies
this valuation by (M).

If there were (U_N,V_N\in\operatorname{GL}_{2M}(\mathcal O_v)) with

\[
 U_N C_{Gamma,n} V_N=H_N\otimes K_N,
\]

then taking determinants would give (0=MN+O(1)), impossible as
\(N\to\infty\). Thus the comparison cannot be an integral gauge.

## 2. Correct filtered form

The comparison must instead be a map

\[
 C_{Gamma,n}\longrightarrow H_N\otimes K_N
\]

whose cokernel has a growing elementary divisor. Equivalently, after
choosing filtered bases, its associated graded must contain a block of the
form

\[
 \begin{pmatrix}
   D_{\theta,N} & c_N\\
   0            & D_{\exp,N}
 \end{pmatrix},
\]

where (D_{\theta,N}) is the theta/circuit first layer and (c_N) is a
primitive Yoneda class. The Airy (2N/3) quotient is meaningful only after
the first layer has been identified with (D_{\theta,N}); otherwise the
determinant merely records the balanced total slope.

This local obstruction is independent of the choice of Ferrers shape and of
column ordering. It therefore isolates the exact global comparison theorem
still missing from the Ax--Schanuel route.

