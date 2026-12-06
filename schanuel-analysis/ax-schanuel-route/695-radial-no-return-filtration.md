# 695. 径向 no-return 过滤

## 1. Exact column expansion

在 Newton amplitude 基和 centered Hahn spectral 基中，列 `(e,r,k,l)` 的精确形式为

```text
C_(e,r,k,l)(t,z)
 = c_(e,r,k,l)
   t^w z^m
   (1+t)^|e|(2+t)^r
   E_(N,k)(tz) E_(N,l)(t/z),
```

其中 `c_(e,r,k,l) != 0`，

```text
w=r+k+l,       m=e+k-l,
```

而 `E_(N,k)` 是常数项为非零的偶单位。

## 2. 无回流定理

对任意列，有

```text
[t^q z^n] C_(e,r,k,l) = 0       if q<w,
[t^w z^n] C_(e,r,k,l) = 0       if n!=m.
```

### 证明

括号中的三个因子都是 `t` 的非负阶级数，且两个 `E` 因子的常数项存在；外面的 `t^w z^m` 因此给出最低径向阶 `w`。在 `q=w` 时只能取三个单位的常数项，所以角指数只能是 `m`。QED。

## 3. 矩阵后果

若测试行按径向阶 `q` 分层，源列按 `w` 分层，则任何行阶 `q` 对所有 `w>q` 的列系数为零。因此 global jet matrix 在 radial associated graded 上是下三角的；其 `q=w` 对角层进一步按 `m` 分成单个 leading labels。

这严格证明了第 694 节条件 (a) 的第一部分：高 radial label 不会回流到低阶行。它还说明同一 `w` 层中不同 `m` 在首阶没有混合。

## 4. 尚未由此推出的部分

在 `q>w` 时，单位的正、负角位移会使不同 `m` 的列出现在同一行。因此仅凭 radial no-return 还不能证明整个 `(w,m)` collision partition 的全局块三角性。要完成第 694 节的条件 (a)，还需要一个二级 angular/Ferrers 过滤，使单位的角位移按 lower-set 顺序三角化。

这正是 Note 112 的 Ferrers Newton 消元所承担的角色：它在固定 `(w,m)` 内给出非零对角块；全局拼接还需要证明不同 `m` 的跨块项落在该消元顺序的严格上三角部分。

## 5. 对 AFT(q0) 的贡献

径向 no-return 使 finite jet endpoint 的 global matrix 至少具有明确的 leading valuation。结合 Note 693 的局部非消灭，可把剩余问题精确缩小为：证明 angular/Ferrers 消元与 terminal quota comb 相容，而不再需要重新处理 radial valuation 或首项系数。
