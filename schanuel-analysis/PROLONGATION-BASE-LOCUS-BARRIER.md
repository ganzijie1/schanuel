# First-prolongation base-locus barrier

## 1. The universal height-one claim is false

Let `C(T)` be an `(A+1) x (A+1)` coefficient pencil and let `S(C)` be its
first polynomial prolongation by the multipliers `{1,Z}`.  Choose distinct
numbers `lambda_i,t_i` and put

```text
V=(lambda_j^i)_(0<=i,j<=A),
C(T)^T=V diag(T-t_0,...,T-t_A) V^(-1).
```

At `T=t_i`, the left kernel of `C(T)` is the Veronese vector

```text
(1,lambda_i,...,lambda_i^A).
```

Thus every polynomial represented by the columns has the common root
`lambda_i`.  The input pencil has projective height one, but exact primitive
maximal-minor calculations give

```text
height defect of S_+ versus S = A.                         (1)
```

For `A=2`, an integral example is

```text
C(T)=[[T,0,0],[-1,T,2],[0,-1,T-3]],
det C=T(T-1)(T-2),
defect=2>1.
```

The same construction gives defects `1,2,3` for `A=1,2,3`.  Hence the
global primitive-Plucker one-Lipschitz statement in
`TROPICAL-PLUCKER-LIPSCHITZ-TARGET.md` is false for arbitrary coefficient
rows.

## 2. It also occurs for genuine consecutive D-jets

The failure is not an artifact of arbitrary rows.  The explicit affine
pencil `P_T(Z,W)` in
`computations/differential_prolongation_base_locus.py` has bidegree `(2,2)`.
For `D=partial_Z+W partial_W`, the four polynomials

```text
(D^k P_T)(Z,2),  0<=k<4,
```

have gcd one over `Q(T)[Z]`, but at each `T=0,1,2` they acquire a common root
`Z=T`.  Their first-prolongation primitive height defect is two although the
coefficient pencil has height one.  Thus even `K=A+2` and generic gcd one do
not imply the proposed additive estimate.

The obstruction is an isolated arithmetic base locus: reduction at primes
dividing `T(T-1)(T-2)` acquires a differential gcd even though the
characteristic-zero generic tuple does not.

## 3. Relation with the multiplicity-forest scale

For a pencil `P_0+T P_1` of bidegree `(A,B)`, there are

```text
2(A+1)(B+1)
```

scalar coefficients.  Requiring `K` consecutive `D`-jets to vanish at each
chosen fiber-point imposes at most `K` linear conditions.  Dimension count
therefore permits on the order of

```text
AB/K
```

isolated contact fibers.  This is the same scale as the differential-gcd
bound obtained from the multi-point multiplicity forest.  Consequently a
one-node primitive certificate can in general pay

```text
(AB/K) log H(P),
```

which restores the supercritical exponent `1+t_0+t_1-s_0`.  First
prolongation alone does not remove the resultant barrier.

## 4. Two fixed nodes are still insufficient

For the explicit differential counterexample, the exact defects are

```text
node c=2:       +2,
node c=3:       -1,
combined c=2,3: -1.
```

The base-locus factors engineered only at `W=2` disappear after the `W=3`
jet columns are adjoined.  This improvement is not uniform.  A second exact
construction has bidegree `(2,4)`, four jets, and three fibers `T=0,1,2` at
which both `W=2` and `W=3` acquire contact at the same additive root `Z=T`.
For this pencil,

```text
combined c=2,3 defect=2>height(P_T)=1.          (2)
```

Thus two fixed nodes merely reject contacts whose roots disagree.  Aligned
contacts still occur on the `AB/K` scale, so neither the one-node nor the
two-fixed-node additive Bezout statement is valid.

## 5. Why the growing orbit family is different

For the optimized Roy family, the number of translation nodes and jet order
have exponents

```text
M=N^mu,  K=N^kappa,
mu+kappa=1.825>t_0+t_1=1.7.
```

Forcing one coefficient pencil fiber to have a common contact at all `M`
nodes costs about `MK` linear conditions, exceeding the coefficient-space
dimension `AB`.  This agrees with the proved qualitative unit-ideal theorem
for the full family

```text
q_(m,k)(U,V)=D^kP(mU+V,3*2^m).
```

The remaining arithmetic target must therefore use the entire growing node
family on the hypothetical curve `G(U,V)=0`.  Fixed-node gcd estimates cannot
see the necessary overdetermination.
