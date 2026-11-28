# T4 surviving Hasse homology and the extension obstruction

Date: 2026-11-26

## 1. Verdict

Evaluation of a Hasse-prolonged resolution is a chain specialization, but it
does not make the relation factor acyclic.  In both currently used exact
models at Hasse order two,

```text
non-tangent regular sequence  (v-u^2,w-uv) at (2,4,8),
three-generator Hilbert--Burch complex at (x,y)=(0,0),
```

the evaluated homology dimensions are

```text
(dim H_0,dim H_1,dim H_2)=(1,2,1).                    (1.1)
```

The evaluation/constant augmentation can remove the single `H_0` class.
It does not remove `H_1` or `H_2`.  Hence the reduced nonconstant relation
block is **not rationally acyclic**.

This does not prove that the missing actual extension `C_N` is obstructed:
that matrix has not yet been emitted.  It gives an exact, inexpensive test
which `C_N` must pass once it exists, and shows that its vanishing on
homology cannot be inferred from totalization or evaluation alone.

## 2. One-layer ker-to-coker criterion

Let

```text
P:V_1 -> V_0,       R:W_1 -> W_0,       C:W_1 -> V_0. (2.1)
```

Over `Q`, consider the required extension equation

```text
C=P X+Y R.                                              (2.2)
```

Choose a matrix `K_R` whose columns are a basis of `ker R`, and a matrix
`L_P` whose rows are a basis of the left kernel of `P`, equivalently the
dual of `coker P`.  Then

```text
C is in P Mat+Mat R    iff    L_P C K_R=0.              (2.3)
```

Indeed, the quotient of `Hom(W_1,V_0)` by the two terms in (2.2) is
canonically

```text
Hom(ker R,coker P),                                    (2.4)
```

and (2.3) is its coordinate matrix.  This is the exact rational obstruction;
no denominator can repair a nonzero value.  Integral solvability is a
strictly stronger Smith-lattice question and is tested only after (2.3)
vanishes.

The known transverse principal example has

```text
P=[[1],[0]],  R=[[0,0],[1,0]],  C=[[0,0],[0,1]],
L_P C K_R=[1].                                         (2.5)
```

It is therefore obstructed already over `Q`.

## 3. Full-complex projection formula

Let `A` and `B` be finite complexes over `Q`, and let a degree-zero chain
map `F:A->B` be given.  Choose splitting data

```text
id_A=i_A pi_A+d_A h_A+h_A d_A,
id_B=i_B pi_B+d_B h_B+h_B d_B.                          (3.1)
```

The surviving homology component is

```text
F_H=pi_B F i_A.                                        (3.2)
```

It vanishes in every degree if and only if `F` is null-homotopic.  More
generally, for an off-diagonal degree `-1` block satisfying the relevant
square-zero identity, the same formula is used with the shifted homology
degree.  An implementation need not construct the splittings: for cycles
`Z_A=ker d_A` and incoming boundaries `B_B=im d_B`, it checks

```text
F(Z_A) subset B_B                                      (3.3)
```

by a rank test.  Formula (2.3) is precisely the two-term instance.

For a production/relation tensor product over `Q`, Kunneth gives the useful
separation

```text
H(P tensor J_h(F)|_z)=H(P) tensor H(J_h(F)|_z).         (3.4)
```

Thus a returned production incidence `S` acting as `S tensor id` on the
relation fibre induces

```text
S_H tensor id_(H_relation).                             (3.5)
```

It is not killed merely because the relation generators vanish at `z`.

## 4. Actual Spencer collar calculation

Use the genuine successor

```text
(s,m,k) -> (s-1,m,k-1),       coefficient -s k.         (4.1)
```

For the existing actual production packet

```text
q=1 -> 2, modes=2, Euler orders=3,                      (4.2)
```

the forward collar has 12 labels.  Between its six added labels and six old
collar labels, the returned incidence has shape `6 x 6` and rank `4`.
On either evaluated relation model in (1.1), its induced ranks are therefore

```text
degree 0: 4,       degree 1: 8,       degree 2: 4.      (4.3)
```

In particular, deleting the constant class still leaves ranks `8` and `4`
on positive Hasse homology.  The smallest genuine witness already occurs at

```text
q=0 -> 1, modes=1, Euler orders=2,                      (4.4)
```

where the complete returned incidence is `[0,-1]`: the `k=0` added label has
zero return, while the nonzero active submatrix is the `1 x 1` matrix
`[-1]`.  Tensoring the active part with either surviving `H_1` or `H_2` is
nonzero.  This is a counterexample to
the inference

```text
evaluation + removal of constants => rational acyclicity. (4.5)
```

The Spencer return is an adjacent incidence, not by itself a chain
differential.  The calculation above does not call its kernel or cokernel
"Spencer homology" and does not assume that it is the missing `C_N`.

## 5. Test required of the future actual `C_N`

Once the complete signed actual endpoint emits matrices in one basis, check
the following in order:

1. verify the square-zero/intertwining identity typing `C_N` as the relevant
   off-diagonal chain block;
2. at every degree and every evaluated prime component, compute the induced
   projection `pi_P C_N i_R` (or the rank form (3.3));
3. require all these matrices to vanish over `Q`;
4. only then solve the integral equation after the allowed finite exponent
   and record Smith denominators and weighted norms.

For the one-layer equation already used in the CRC ledger, step 2 is simply

```text
L_(P_N) C_N K_(R_N)=0.                                  (5.1)
```

The current global-resolution production totalization supplies `P` and the
returned incidence fibrewise, but not the same-object `C_N`.  Consequently
(5.1) is now a complete criterion, not yet a completed verification.

## 6. Reproducible checker

Run

```text
python computations/t4_surviving_hasse_homology.py
```

It verifies (2.3) exhaustively on 3,645 small matrix triples, recomputes both
homology vectors in (1.1), evaluates the actual `q=1 -> 2` returned incidence,
checks the minimal witness (4.4), and rechecks (2.5).  All matrices are at
most `9 x 9`; the checker does not build the large production total complex.

```text
rational ker-to-coker criterion                         CLOSED;
surviving evaluated Hasse homology                      COMPUTED;
reduced nonconstant relation block rationally acyclic   FALSE;
actual C_N emitted                                      NO;
actual C_N homology projection                          OPEN;
integral/metric null-homotopy                           OPEN;
CRC-1 / Gate I / Schanuel                               OPEN.
```
