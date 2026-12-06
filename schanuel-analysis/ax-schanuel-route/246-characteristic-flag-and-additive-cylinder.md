# The characteristic flag terminates or produces an additive cylinder

## 1. Logarithmic characteristic order

Let `M:(h(Q)=0)` be the invariant image germ from note 243 and use the
logarithmic vector field

```text
A=sum_i a_i Q_i partial_(Q_i).                              (1.1)
```

Its integral curve through `1` is `Q(s)=exp(sa)`.  Define

```text
k=min{j>=1:A^j h(1)!=0},                                   (1.2)
```

with `k=infinity` if every derivative vanishes.  The characteristic branch
of note 243 is exactly `k>=2`.

## 2. Finite characteristic order

### THEOREM 2.1 -- WEIGHTED TANGENTIAL POLARIZATION

If `k<infinity`, the joint radial--tangential Rees symbol admits a weighted
frequency frame of full rank `m`.  After extracting a fixed factor depending
on the `k`-jet of `M`, its terminal comparison is the tensor Newton/Pascal
map of note 243.  The additional maximum slope is

```text
O_(W,k)(U+V+T),                                             (2.1)
```

with `k` fixed independently of the auxiliary parameters.

### Proof

Since `Ah(1)=0`, the vector `a` is tangent to `M`.  Choose a tangent vector
field `V` on `M` with `V(1)=a`, and let `q(s)` be its formal integral curve.
The curves `q(s)` and `exp(sa)` have the same first jet.  Because

```text
h(q(s))=0,
h(exp(sa))=c s^k+O(s^(k+1)),       c!=0,                   (2.2)
```

their jets first differ at some order at most `k` by a vector with nonzero
normal component.  In the Hasse expansion of `V^k(Q^nu)|_(Q=1)`, this
first transverse jet contributes a linear frequency form `w dot nu` not in
the algebra generated in weight one by the tangent forms.  Subtracting the
universal Faà di Bruno polynomials in the lower tangent jets isolates
`w dot nu` with coefficient `c`.

Give this new form weight `k`.  The `m-1` tangent forms together with
`w dot nu` form a basis of the frequency space.  Divided Hasse powers then
give the tensor binomial matrix exactly as in Theorem 2.1 of note 243.
All changes use only the fixed `k`-jet and triangular Faà di Bruno/Stirling
matrices.  Their denominators and conjugate sizes grow linearly with the
finite truncation, proving (2.1). QED.

The determinant-functor and boundary-torsion arguments of notes 244--245
therefore apply verbatim to every finite `k`.

## 3. Infinite characteristic order

Assume now

```text
A^j h(1)=0       for every j>=0.                            (3.1)
```

Then the formal curve `exp(sa)` lies in `M`.  Since `Psi|_W` is a formal
immersion, it has a unique formal lift through `p` of the form

```text
x_i(s)=a_i F(s),
y_i(s)=exp(a_i(F(s)+s)).                                   (3.2)
```

Put `u(s)=F(s)+s`.

### THEOREM 3.1 -- AX DICHOTOMY

The function `u(s)` is constant.  Consequently `W` is invariant under
translation by the additive line `L_a`, and

```text
W=L_a x Y                                                   (3.3)
```

for an irreducible `Y subset G_m^m` of dimension `m-2` defined over the
number field of `W`.

### Proof

Suppose `u` is nonconstant.  In the differential field of meromorphic
germs in `s`, put

```text
z_i=a_i u(s),       exp(z_i)=y_i(s).                        (3.4)
```

The rational independence of the algebraic numbers `a_i` makes the classes
of the `z_i` modulo constants have `Q`-rank `m`.  Differential
Ax--Schanuel gives

```text
trdeg_C C(z_1,...,z_m,y_1,...,y_m)>=m+1.                   (3.5)
```

On the other hand, `(x(s),y(s))` lies in `W`, so adjoining the parameter
`s` to its coordinate field gives transcendence degree at most

```text
dim W+1=(m-1)+1=m.                                         (3.6)
```

Since `z_i=x_i+a_i s`, the field in (3.5) is contained in the field of
(3.6), a contradiction.  Hence `u` is constant.

Now (3.2) has constant torus coordinate and additive coordinate moving on
`L_a`.  Its Zariski closure is contained in `W`.  Because `p` is the
generic point of `W`, additive translation by `L_a` preserves `W`.
The quotient by this free additive action is an irreducible torus variety
`Y`, and dimensions give `dim Y=m-2`, proving (3.3). QED.

## 4. Consequence for the minimal-envelope proof

Every minimal-envelope counterexample of arity `m>=3` now lies in exactly
one of the following classes:

1. noncharacteristic (`k=1`), excluded by notes 244--245;
2. finite characteristic order (`2<=k<infinity`), excluded by Theorem 2.1
   and the same determinant argument; or
3. the additive-cylinder branch (3.3).

Thus the higher-arity pointed Rees problem has been reduced to

```text
W=L_a x Y,       dim Y=m-2,
p=(alpha a,exp(alpha a)) generic in W.                      (4.1)
```

Equivalently,

```text
trdeg_Qbar Qbar(exp(a_1 alpha),...,exp(a_m alpha))=m-2,
alpha algebraically independent from Qbar(Y).              (4.2)
```

This is a strictly smaller arithmetic branch: all algebraic equations of
the counterexample locus are toric-coordinate equations, and the additive
coordinate is a free cylinder factor.

### TARGET 4.1 -- ADDITIVE-CYLINDER EXCLUSION

Exploit the translation symmetry in (4.1) to construct a toric-only
terminal determinant, or show that minimality of the original
counterexample is incompatible with a codimension-two torus locus `Y`
containing `exp(alpha a)`.

### Later reduction

Note 247 imposes the toric differential powers of
`D_a=sum a_i y_i partial_(y_i)` on `Y`.  The vector field is generically
transverse because its flow is Zariski dense in the full torus, while the
source/target ratio permits `T=V^2/omega`.  The codimension-two pointed
determinant comparison would have height `O_Y(V log V+T)`, below the
analytic gain `T log(T/V)`, once its first terminal quotient is integrally
self-dual and saturated.  Thus note 247 reduces the cylinder to the same
Self-Dual Boundary Saturation theorem; it does not assume that total
determinant cancellation bounds a maximum slope.

### Stabilizer reduction

Note 281 proves that a minimal-arity cylinder has finite toric stabilizer.
Quotienting any positive-dimensional stabilizer preserves the codimension-two
defect and produces a smaller-arity counterexample; the zero-dimensional
quotient is independently excluded by Baker's theorem.  Thus all torus-coset
or weakly special cylinder cases are closed before the pointed-height target.

### Later sharpening: the finite-order branch is empty

Note 318 applies the generic radial noncharacteristicity theorem of note
317 to the algebraic torus projection `Y=Zcl(pi(W))`.  When
`dim Y=m-1`, the projection is generically etale and
`a in T_1M` would imply `D_a(y) in T_yY`, which is impossible.  Hence
`k=1`.  When `dim Y=m-2`, the generic fibre is the whole additive line,
so `W=L_a x Y` and `k=infinity`.  Therefore the formal case
`2<=k<infinity` treated in Section 2 is a valid local construction but
does not arise from a minimal Schanuel counterexample.
