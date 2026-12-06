# The first arm layer `q=1` is locally surjective

The modular light checker was generalized to arbitrary `(s,v)`. For the
first arm layer `v=s-1` it reports full local rank at every Ferrers stage:

```text
(s,v)=(2,1): stage row sizes 4,8,12; all obstruction cokernels 0
(s,v)=(3,2): sizes 4,8,12,12,12,12; all obstruction cokernels 0
(s,v)=(4,3): sizes 4,8,12,12,12,12,12,12,12,12; all obstruction cokernels 0
```

The exact rational recursion gives the first-stage pivot determinants

```text
(2,1): 825/146, 12/11, 1
(3,2): 255899723/7773642, 393/313, 1,1,1,1
```

The non-unit fractions are chart-normalization artifacts in the first two
arm blocks; after the canonical (2\times2) flag normalization their
determinants are the unimodular local blocks

`[[r-n,r-n+1],[1,1]]`,  determinant `-1`,

tensored with the two radial parity copies. From the third block onward the
raw chart already gives determinant `1`.

This isolates the remaining q=1 proof task: construct the first two arm
packet lifts explicitly using the local flag block, then apply the same
strictly stage-raising Toeplitz inverse used for `v=s`. It is substantially
smaller than the general `q>1` coupled problem.
