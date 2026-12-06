# Exact endpoint commutators and filtered inverse height

> **NATIVE-SHIFT CORRECTION (Note 997).**  Theorem 1.1 is correct for a
> same-cutoff operator, but the odd Hilbert--Burch source and target have
> native shifts `-L-1` and `-L+1`; their radial cutoffs differ by two.
> Therefore the actual complex has no outgoing endpoint leakage.  The
> theorem applies instead to the internal last-two-layer triangular block
> displayed in Note 997.  References below to a literal boundary map must
> be read in that corrected internal sense.

Status: THEOREM for the abstract endpoint and filtered-inverse lemmas;
REDUCTION for their application to the literal checkerboard endpoint map.

## 1. The exact finite-cutoff boundary matrix

Let `N_z=z d/dz`, let `Pi_T` retain the powers `z^n` with `n<T`, and
write a matrix-valued normal-ordered Weyl operator as

```text
A=sum_(j=-p)^q z^j a_j(N_z),                              (1.1)
```

where the `a_j` are matrices with coefficients in a characteristic-zero
field.  Only the positive shifts can cross the cutoff.  Put

```text
E_T=span(z^(T-q),...,z^(T-1)),
F_T=span(z^T,...,z^(T+q-1)).                              (1.2)
```

### THEOREM 1.1 -- ENDPOINT TRIANGULARITY

The crossing part `-(1-Pi_T) A Pi_T:E_T -> F_T` has entries

```text
B_(m,n)=-a_(m-n)(n),
T<=m<T+q,  T-q<=n<T,  1<=m-n<=q.                         (1.3)
```

After ordering the source as `T-q,...,T-1` and the target as
`T,...,T+q-1`, this is block triangular.  Its diagonal blocks are

```text
-a_q(T-q),...,-a_q(T-1),                                  (1.4)
```

and hence

```text
det B=product_(n=T-q)^(T-1) det(-a_q(n)).                 (1.5)
```

In particular, the lower normal-ordering terms cannot cancel a nonzero
top-shift pivot.

### Proof

Since `a_j(N_z)z^n=a_j(n)z^n`, the term with shift `j` sends `z^n` to
`z^(n+j)a_j(n)`.  It crosses the cutoff precisely when `n<T<=n+j`, which
gives (1.3).  Equality `m-n=q` gives (1.4); all smaller positive shifts lie
strictly on one side of that block diagonal.  The determinant formula is
the determinant of a block-triangular matrix. QED.

This is stronger than the informal assertion that an associated-graded
map cannot be cancelled: it identifies the literal finite-cutoff map.

## 2. Height of undoing a filtered perturbation

Let free filtered spaces have `d` nonzero graded layers.  In filtered
splittings suppose

```text
B=N+R=N(I+C),       C=N^(-1)R,                            (2.1)
```

where `N` preserves the grading and is invertible, while `R` strictly
lowers it.  Then `C^d=0`.

### THEOREM 2.1 -- NILPOTENT INVERSE LEDGER

One has the exact identity

```text
B^(-1)=(I-C+C^2-...+(-C)^(d-1))N^(-1).                   (2.2)
```

For every nonarchimedean operator norm,

```text
log^+ ||B^(-1)||_v
 <=log^+||N^(-1)||_v+(d-1)log^+||C||_v.                  (2.3)
```

For an archimedean submultiplicative norm the right side has the additional
term `log d`.  Therefore a literal filtered comparison has no hidden
ambient-row-rank multiplier: its inverse cost is controlled by the
filtration length `d`, provided the complete perturbation `R` is written
in one fixed integral splitting.

### Proof

The geometric series in (2.2) terminates because `C^d=0`.  Apply the
ultrametric triangle inequality at finite places and the ordinary triangle
inequality at infinite places. QED.

The theorem does not say that Smith data control height.  It says exactly
what extra data are sufficient: entrywise adelic bounds for `R`, bounds for
`N^(-1)`, and the true filtration length.

## 3. Corrected application to Notes 218--225

The entries of the Hilbert--Burch matrix in Note 217 are quadratic in the
commuting operators `Ehat,Dhat`.  In the lower chart these are
normal-ordered Weyl operators whose positive `z`-shift is at most one.
Consequently every entry of `H(Ehat,Dhat,1)` has positive shift at most two.
At one common cutoff Theorem 1.1 describes a nonzero leakage diagnostic,
but this is not the native Hilbert--Burch chain map.  If the source cutoff
is `T_1` and target cutoff is `T_0=T_1+2`, the shift bound makes outgoing
leakage zero.  The restriction from the last two source layers to the last
two target layers is triangular; its shift-two diagonal is precisely the
principal normal symbol `N_L`, while the normal-ordering terms form its
strict shift-one block.

Thus the following is now the exact local repair target.

### TARGET 3.1 -- NATIVE ENDPOINT COEFFICIENT LEDGER

In the simultaneous residue bases, write the shift-one coefficient block
`R_L` of every entry of the reflected pair of matrices
`H(Ehat,Dhat,1)`.  Prove, over one fixed ring of integers after the stated
divided-power normalization,

```text
sum_v n_v log^+ max(||R_L||_v,||N_L^(-1)||_v)=O_K(log L)
                                                               (3.1)
```

per filtration step, and prove that the number of steps is `O(L)`.  Then
Theorem 2.1 gives total comparison and inverse height `O_K(L log L)`, with
no number-of-rows multiplier.  This would repair the local height objection
of Note 994.

It would still not prove Note 221.  One must additionally construct the
global filtered map to the coordinate-edge Jacobi lattice, prove that it
intertwines the actual transfer operator with `J_L`, and identify the
anchor class with the endpoint moment.  Nor does the local lemma solve the
multicentre toric transition ledger of Note 993.

## 4. Verification

`tools/check_exact_endpoint_filtered_inverse.py` checks (1.3)--(1.5) for
many exact scalar operators and checks the terminating inverse identity for
random strictly filtered rational matrices.
