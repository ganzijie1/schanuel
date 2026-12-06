# Relative ITL survives the finite wall through page five

The raw finite-window transport test in Note 1173 fails because shifted kernel
vectors spill across the right wall.  The correct relative test asks whether
the defect lies in the old-row image (O).  The checker
`tools/check-relative-itl.py` computes the full transpose coefficient map,
its modular kernel, applies the truncated label shifts (T,X,Y), and checks

\[
\operatorname{rank}[O,\partial U K]=\operatorname{rank}O.
\]

At (p=101) the result is:

```text
s=2:  shape 176x176,  kernel 70,   old rank 106
      T/X/Y failures 29/22/16, all outside-old ranks 0/0/0
s=3:  shape 570x570,  kernel 232,  old rank 338
      T/X/Y failures 77/64/52, all outside-old ranks 0/0/0
s=4:  shape 1392x1392, kernel 580,  old rank 812
      T/X/Y failures 161/140/120, all outside-old ranks 0/0/0
s=5:  shape 2870x2870, kernel 1220, old rank 1650
      T/X/Y failures 291/260/230, all outside-old ranks 0/0/0
```

For (s=1), the same statement was checked over (mathbf F_{1,000,003})
and also over exact rationals: the kernel has dimension 12, old image rank
18, and all three outside-old ranks are zero.

This is finite-field evidence for the relative intertwiner condition

\[
U_{\rm lab}(\ker\partial)\subseteq\ker\partial+\partial(C_{old}),
\]

which is precisely what is needed to define (T,X,Y) on the old-row
quotient.  It does not yet prove the all-page characteristic-zero statement,
and it does not establish the subsequent successor/radial saturation or
top-face flag conditions.  Those are now the next relative-quotient tests.

The same runs also show `old_image_closure_defect=0` for all three shifts at
(s=2,3,4,5). Thus, in these finite windows, the old image itself is stable
under the truncated (T,X,Y) actions after the row-image identification;
the only raw failures come from kernel representatives crossing the wall.
This is the configuration needed to define induced operators on the relative
quotient, and is stronger evidence than the kernel test alone.

Separately, the exact Hermite-dilation identity and its boundary support
formula were rechecked through `s=5` by
`tools/check-delta-hermite-dilation.py --maximum-s=5 --lambda-value 3/2`.
This verifies the raw virtual-dilation algebra, but not yet the finite
membership test (R_\lambda(	ext{old rows})\subset O+\Theta_n); that
membership is the next OSSL/PCL computation.
