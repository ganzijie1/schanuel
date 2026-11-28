# Primitive grade transfer: abstract no-go and confluent replacement data

Date: 2026-11-28

## 0. Verdict

Let `C_q=Z/qZ`, let `W_a>=0` be masses on its residue layers, and put

```text
Phi_l=sum_(a in C_q) W_a exp(2 pi i l a/q).           (0.1)
```

Neither Parseval nor positive definiteness gives a lower bound for
`|Phi_1|` in terms of the largest primitive Fourier grade

```text
max_(gcd(l,q)=1)|Phi_l|.                              (0.2)
```

This remains false after imposing all of the extra properties available
for a lattice heat kernel: Gaussian spectral weights, Poisson summation,
strict positivity of every `Phi_l`, and the heat semigroup law.  There are
fixed-order cyclic phases for which

```text
Phi_1/max_(gcd(l,q)=1)Phi_l=exp(-c s^2+O(1)).         (0.3)
```

Thus no abstract primitive-grade transfer can supply the endpoint AAC
bound.  The confluent endpoint must contribute a quantitative relation
between the norm/energy and the distinguished character `alpha_s`, not just
cyclicity or primitivity of that character.

```text
PARSEVAL_PRIMITIVE_GRADE_TRANSFER:                   FALSE
POSITIVE_DEFINITE_PRIMITIVE_GRADE_TRANSFER:          FALSE
STRICTLY_POSITIVE_THETA_GRADE_TRANSFER:              FALSE
HEAT_KERNEL_PRIMITIVE_GRADE_TRANSFER_SUBEXP:         FALSE
FIXED_PHASE_ORDER_COUNTEREXAMPLE:                    q_EQUALS_5
CONFLUENT_ENDPOINT_NORM_PHASE_COMPATIBILITY:         REQUIRED_OPEN
ENDPOINT_PHASE_WEIGHTED_THETA_CVP:                   OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Parseval and positive definiteness allow exact failure

Take `q=5`, `zeta=exp(2 pi i/5)`, and

```text
W_a=2+zeta^(2a)+zeta^(-2a)
   =2+2 cos(4 pi a/5)
   =4 cos^2(2 pi a/5)>=0.                            (1.1)
```

Root-of-unity orthogonality gives

```text
Phi_0=10,   Phi_2=Phi_3=5,   Phi_1=Phi_4=0.          (1.2)
```

Both `1` and `2` are primitive modulo five.  Hence `Phi_1=0` while the
maximum primitive grade is five.

The sequence `l -> Phi_l` is positive definite on `C_5`, because it is the
Fourier transform of the nonnegative measure `W`.  Parseval holds with
equality, of course:

```text
sum_l |Phi_l|^2=5 sum_a W_a^2=150.                   (1.3)
```

Therefore Parseval and positive definiteness do not merely lose a constant;
they permit exact vanishing of the distinguished primitive grade.

If "primitive grade" instead means a physical residue layer `W_a` with
`gcd(a,q)=1`, the same issue remains: a nonnegative residue distribution can
have a large primitive layer while its first Fourier coefficient cancels.

## 2. A genuine lattice heat-kernel counterexample

Exact vanishing disappears for a shifted Gaussian lattice theta, but the
desired subexponential comparison is still false.  On the one-dimensional
dual lattice `L=Z`, take the order-five character

```text
alpha(n)=2n/5 mod Z                                  (2.1)
```

and Gaussian parameter `x>0`.  Its character powers are

```text
Phi_l(x)=sum_(n in Z) exp(-pi x^2 n^2)
                    exp(2 pi i l alpha(n)).           (2.2)
```

Poisson summation gives the strictly positive expression

```text
Phi_l(x)=x^(-1) sum_(k in Z)
 exp[-pi(k+2l/5)^2/x^2].                              (2.3)
```

Thus these are genuine circle heat-kernel values at the orbit points
`2l/5`; they satisfy the heat semigroup, positive definiteness, Parseval,
conjugation symmetry, and `Phi_l(x)>0` for every `l`.

Let

```text
d_l=dist(2l/5,Z).
```

For `l=1`, `d_1=2/5`; for the primitive grade `l=2`, `d_2=1/5`.  The nearest
term in (2.3), with the remaining terms separated by a fixed positive gap,
therefore gives

```text
log Phi_1(x)=-pi(2/5)^2/x^2-log x+O(1),
log Phi_2(x)=-pi(1/5)^2/x^2-log x+O(1),
log[Phi_1(x)/Phi_2(x)]=-3pi/(25x^2)+O(1).             (2.4)
```

Set `x=1/s`.  Then

```text
Phi_1(1/s)/max_(gcd(l,5)=1)Phi_l(1/s)
 <=exp[-(3pi/25)s^2+O(1)].                           (2.5)
```

The failure already occurs at fixed phase order five.  Growth of the actual
endpoint order `q_s` is not needed for the counterexample.

The mechanism is only a unit relabeling.  The character is primitive, but
the distinguished generator maps to residue `2/5`; another primitive power
maps closer to zero and has exponentially larger heat mass.  Abstract
cyclic-group structure has no canonical reason to prefer grade one.

## 3. What generic theta inequalities can prove

On a flat torus, heat-kernel Harnack inequalities compare two orbit points
with an exponential cost of the form

```text
exp[-dist(x,y)^2/(constant times heat_time)].         (3.1)
```

The example above realizes exactly this scale.  When inverse heat time is
of quadratic size, (3.1) is an `exp(-Theta(s^2))` loss, not the needed
`exp(-o(s^2))` loss.  Log-convexity in heat time does not compare distinct
cyclic orbit points, and positive definiteness gives upper bounds such as
`|Phi_l|<=Phi_0`, not a lower bound for a selected `l`.

Cyclotomic norm arguments also do not apply automatically.  Although the
grades are permuted by Galois automorphisms on roots of unity, the Gaussian
coefficients and the norm geometry need not be invariant under the
corresponding unit permutation.  Equations (2.2)--(2.5) are an explicit
failure of such invariance.

## 4. Minimal additional structure for the confluent endpoint

For the endpoint jet lattice, write

```text
L_s=Lambda_s^*,
alpha_s(P_s z)=(A_s z)^t(A_s A_s^t)^(-1)b_s mod Z,
Phi_l(t)=sum_(xi in L_s) exp(-pi t^2||xi||_2^2)
                         exp(2 pi i l alpha_s(xi)).    (4.1)
```

Poisson identifies `Phi_l(t)` with a positive shifted primal theta value at
the phase `l delta_s`.  Define the orbit energies

```text
E_l=dist_2(l delta_s,Lambda_s)^2.                    (4.2)
```

The heat counterexample shows that a transfer to grade one requires at
least one genuinely confluent input of the following kind.

### 4.1 Distinguished-phase energy control

One may prove directly

```text
E_1 <= min_(gcd(l,q_s)=1) E_l + o(relevant heat scale). (4.3)
```

Together with uniform near-minimizer multiplicity and tail bounds, (4.3)
would prevent the exponential separation in (2.4).  Primitivity of
`delta_s` alone does not imply (4.3).

### 4.2 Norm-compatible unit action

It would suffice to construct maps `T_l:L_s->L_s`, for primitive `l`, with

```text
alpha_s(T_l xi)=l alpha_s(xi),
log distortion(T_l)=o(s^2),                          (4.4)
```

and comparable lattice indices.  This is an approximate unit symmetry of
the *metric character pair* `(L_s,alpha_s)`, much stronger than an
automorphism of the abstract cyclic image.

### 4.3 Direct grade-one mass or endpoint rounding

One can bypass transfer entirely by proving a lower bound for `Phi_1`
through the literal formula for `A_s,b_s`, or by constructing a close
endpoint vector directly.  Such a proof must retain the endpoint phase and
cannot replace it by `max_l Phi_l`, an averaged primitive grade, or an
unshifted theta value.

### 4.4 Phase-layer energy and multiplicity data

On the dual side, define

```text
e_a=min {||xi||_2^2:alpha_s(xi)=a/q_s},
M_a(R)=#{xi:alpha_s(xi)=a/q_s, ||xi||_2<=R}.          (4.5)
```

A usable theorem needs structured comparisons of `e_a` and `M_a(R)` under
unit multiplication, plus signed-tail control in (4.1).  The phase order
`q_s`, Parseval, and the total theta mass do not determine these data.

## 5. Consequence

The abstract primitive-grade transfer route is closed.  The next valid
question is specific: does the confluent endpoint pair `(A_s,b_s)` force
one of (4.3), (4.4), or a direct grade-one lower bound?  Without such an
extra theorem, replacing `Phi_1` by the largest primitive grade is invalid.

No endpoint height bound or Schanuel proof follows from the abstract theta
properties audited here.
