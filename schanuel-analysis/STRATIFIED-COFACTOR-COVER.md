# Stratified cofactor certificate cover

## 1. Pointwise construction

Let `M(P)=[B(P);c(P)]` be homogeneous and coefficient-linear. Fix nonzero
`P`, put `r=rank B(P)`, and assume

```text
rank M(P)=r+1.                                         (1)
```

Choose `r` independent rows `I` of `B(P)`. There is a set `J` of `r+1`
columns such that

```text
E_(I,J)(P)=det([B_I(P);c(P)]_J) != 0.                  (2)
```

The signed `r`-minors of `B_(I,J)(P)`, supported on `J`, form a vector
`x_(I,J)(P)` satisfying at this point

```text
B(P)x_(I,J)(P)=0,       c(P)x_(I,J)(P)=E_(I,J)(P).     (3)
```

The first identity need not hold as a polynomial identity off the rank
stratum; it holds because the selected rows span the row space at `P`.

## 2. Exact homogeneity on a stratum

The vector `x_(I,J)` has coefficient degree `r`, while `E_(I,J)` has degree
`r+1`. Hence on a quantitatively valid chart,

```text
covol Q(P)
 <= a(P) ||x_(I,J)(P)||/|E_(I,J)(P)|                  (4)
```

has the desired projective degree cancellation. Growing certificate degree
does not itself create a coefficient-height loss.

## 3. Rank jumps obstruct a bounded cover

The pointwise construction is not automatically a bounded projective cover.
A kernel direction appearing only on a lower-rank fibre may fail to lift to
neighbouring fibres. The exact homogeneous example

```text
B(t,s)=[t,0],       c(t,s)=[s,t]
```

satisfies `rank[B;c]=rank B+1` for every nonzero `(t,s)`. For `t!=0`, its
kernel is spanned by `e_2` and

```text
||e_2||/|c e_2|=1/|t|.
```

At `t=0`, the new vector `e_1` has certificate value `s`, but it does not
lift: every polynomial syzygy of `B` has first coordinate zero. Thus all
liftable certificate values are divisible by `t`, and the condition number
diverges along the unit circle as `t->0`, although (1) never fails.

This also proves that pointwise rank increase alone does not imply a
projectively basepoint-free family of global polynomial syzygies.

## 4. Corrected structural target

The remaining theorem must establish, for the actual orbit-jet matrix, that
its kernel sheaf is sufficiently saturated across rank jumps, or explicitly
bound the vertical torsion created there. Only after that flattening step can
one prove a structured arithmetic Lojasiewicz/Bezout estimate for adjacent
minors with logarithmic cost

```text
O_G(K log K+B^2 log(B+2)+L^2+h_orbit).                 (5)
```

The same identity would control both the adjacent Smith index and the
archimedean certificate ratio. Generic determinantal elimination is too
large; the bound must use the Krylov-orbit structure and the curve quotient.

For the actual curve Macaulay matrix this general obstruction disappears
once uniform projective basepoint-freeness has been established. A two-section
Koszul argument gives a common multiplier cutoff `E=D+O_G(1)` at which `M`
and `B` have constant full row ranks. Their kernels are then vector bundles,
and ordinary cofactor vectors are global polynomial syzygies. See
`UNIFORM-RANK-KERNEL-BUNDLE-LEMMA.md`. Thus this file records the obstruction
that the uniform-rank lemma must exclude; it is not an additional remaining
gap after that lemma's hypotheses are verified.
