# The mod-3 Frobenius automaton of the tanh gauge

## 1. Exact functional identity

Use the 3-integral series from note 126,

```text
H(U)=h(12U)=tanh(sqrt(3U))/sqrt(3U).             (1.1)
```

### THEOREM 1.1 -- TANH-TRIPLE-ANGLE-FROBENIUS

Over `Z_3[[U]]`,

```text
H(U)+U H(U)^3
 =(1+3 tanh(sqrt(3U))^2) H(9U).                 (1.2)
```

Consequently, modulo `3`,

```text
H(U)=1-U H(U)^3=1-U H(U^3).                     (1.3)
```

### Proof

Put `y=sqrt(3U)` and `T=tanh(y)`.  The triple-angle identity gives

```text
tanh(3y)=(3T+T^3)/(1+3T^2).                     (1.4)
```

Since `H(9U)=tanh(3y)/(3y)`, multiplication by `1+3T^2` turns the right
side into

```text
T/y+T^3/(3y)=H(U)+U H(U)^3.                     (1.5)
```

This proves (1.2).  Note 126 proves `H in Z_3[[U]]`; hence
`H(9U)=1 mod 3`, and (1.3) follows.  The last equality is Frobenius in
characteristic three.

## 2. Lacunary solution

Equation (1.3) has the unique constant-one solution

```text
H(U)=sum_(j>=0)(-1)^j U^((3^j-1)/2) mod 3.      (2.1)
```

Indeed, if `a_0=0` and `a_(j+1)=3a_j+1`, then

```text
a_j=(3^j-1)/2.                                  (2.2)
```

Substitution in `1-UH(U^3)` alternates the signs and shifts `a_j` to
`a_(j+1)`.  Thus the beginning is

```text
H(U)=1-U+U^4-U^13+U^40-... mod 3.               (2.3)
```

All other coefficients vanish.  This converts every scaled tanh power
`H(U)^k` into a base-three automatic coefficient kernel.

## 3. Four amplitude residue states

For a row and column with leading labels `(q,n)` and `(w,m)`, a contributing
amplitude order `j` and spectral indices `(a,b)` satisfy

```text
j+2a+2b=q-w,
2a-2b=n-m.                                      (3.1)
```

All allowed values of `j` lie in one residue class modulo four.  Write

```text
j=d+4c,       0<=d<4.                           (3.2)
```

After the row scaling used in note 126, increasing `c` by one contributes
an extra factor `12^2`, hence raises 3-adic valuation by at least two.
The associated graded terminal map therefore has four residue states
`d=0,1,2,3`; within each state its spectral coefficients are governed by
the Frobenius automaton (1.3).

This explains two independent observations:

1. the local Ferrers minor only sees `d=0`, where note 126 proves its
   determinant is `1 mod 3`;
2. the global terminal allocation needs the nonzero residue states to
   separate repeated leading labels.

## 4. Truncated-amplitude rank evidence

The option `--tanh-amplitude-cutoff d` in
`tools/analyze-newton-staircase.py` retains only amplitude coefficients of
orders at most `d`.  Exact modular ranks over `1000003` are:

```text
cutoff 0:
 L=1:30/36, L=2:191/225, L=3:686/784, L=4:1810/2025;

cutoff 1:
 L=1:36/36, L=2:224/225, L=3:783/784, L=4:2005/2025;

cutoff 2:
 L=1:36/36, L=2:225/225, L=3:784/784,
 L=4:2025/2025, L=5:4356/4356.                  (4.1)
```

Cutoff three is also full through `L=4`.  Thus the constant spectral unit
alone is insufficient, while the quadratic amplitude data already realizes
the predicted terminal allocation in every computed degree.

These ranks are exact finite-field certificates, not an all-degree proof.

## 5. Refined global target

### TARGET FOUR-RESIDUE-TERMINAL-AUTOMATON

Construct the associated-graded lattice of the terminal matrix over the
ramified 3-adic filtration in which the four values of `d` in (3.2) are
separate states.  Prove that:

1. its `d=0` diagonal collision blocks are the units of note 126;
2. its `d=1,2,3` arrows are exactly the quadratic-cone
   Koszul--Veronese maps of notes 63--64;
3. the terminal even/odd quota comb selects a basis of this four-state
   complex.

Then the associated-graded determinant is nonzero over `F_3`.  Higher
orders `d+4c`, `c>=1`, have strictly greater 3-adic valuation and cannot
cancel it.  This proves finite-source saturation for every `L`.

