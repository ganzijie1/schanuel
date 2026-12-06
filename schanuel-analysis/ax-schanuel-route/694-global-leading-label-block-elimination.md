# 694. 从 Ferrers 局部块到全局 terminal determinant

## 1. 目的

Note 693 已证明每个相关 Ferrers 碰撞块的 leading-label Hermite 矩阵非奇异。这里给出把它们拼成全局行列式所需的精确线性代数条件。这个定理是无条件的，但它的假设必须由 radial filtration 和 terminal quota 实际验证。

## 2. 分块设置

令 `C` 是有限 leading-label 集，并把源列和测试行分别分解为

```text
E = direct_sum_(c in C) E_c,
F = direct_sum_(c in C) F_c.
```

取 `C` 的一个线性延拓。设 `Phi:E->F` 满足：

1. `dim(E_c)=dim(F_c)` 对每个 `c` 成立；
2. 若 `c'` 严格晚于 `c`，则 `Phi(E_c)` 在 `F_{c'}` 中的分量为零；
3. 诱导的对角块
   `Phi_c:E_c -> F_c`
   正好是 Note 693 的 Ferrers Hermite 块，乘以已知的非零首项列因子；
4. 所有 row/column basis change 都是过滤保持的单位三角变换，或者其行列式已被单独记录。

## 3. 分块消元定理

> **定理（global leading-label elimination）**
> 在上述条件下，`Phi` 的矩阵在相同的线性延拓顺序下是块三角矩阵，并且
>
> ```text
> det(Phi)
> = sign(row-order) sign(column-order)
>   * det(unit changes)
>   * product_(c in C) det(Phi_c).
> ```
>
> 特别地，只要所有局部块非奇异，整体矩阵非奇异。

### 证明

过滤相容性给出严格上（或严格下）方的块为零。对块三角矩阵使用通常的 determinant product formula；单位三角变换的行列式为 `1`，一般已记录的基变换贡献其显式 determinant。行列和列顺序的改变各贡献对应置换的符号。QED。

## 4. 对当前路线的精确含义

这一定理把全局目标拆成三个可核验条件：

### (a) leading-label 过滤

需要证明 radial/angular row order 下的高标签项不会回流到早标签。这是 amplitude-compensated Casimir lift 的过滤命题，而不是单靠 raw scalar conjugation 得到的事实。

### (b) quota cardinality

每个碰撞标签的行数必须等于其列数。对于 terminal parity splitting，Note 99 的 `k_even,k_odd` 只给出全局偶/奇总数；还必须证明 parity-adapted quota comb 在过滤商中确实按 leading label 分配这些行。

### (c) diagonal identification

诱导对角块必须与 Note 693 的矩阵相同，允许的差异只能是已知的非零首项因子和单位三角变换。若出现 row-dependent factorial，必须放入 determinant ledger，不能当作单位。

## 5. 不能省略的反例检查

若 (a) 失败，即使所有局部块都非零，整体矩阵仍可能出现跨块抵消。若 (b) 失败，矩阵不是方阵或会留下未配对 terminal rows。若 (c) 只在 Hasse 坐标中成立而切换到 ordinary derivatives，则会出现

```text
product_(row s) s!
```

的有限处内容；Note 271 说明该内容不能被自动删去。

因此 Note 693 + 本定理目前闭合的是：

```text
filtered allocation verified
    => global leading-label determinant nonzero.
```

尚未闭合的是前件本身，特别是 amplitude-compensated filtration 和 terminal quota 的逐标签匹配。

## 6. AFT(q0) 接口

一旦 (a)--(c) 成立，AFT(q0) 的 endpoint faithfulness 可从局部 Ferrers 块的非零性提升到整个 finite jet module 的非零性。剩下的 arithmetic data 仍包括：

- branch-labelled comparison point；
- finite-place/Archimedean ledger；
- arithmetic vanishing functional；
- endpoint evaluation return square。

这些数据不由纯分块消元产生，仍需独立构造。

## 7. 回归计算

`tools/analyze-terminal-full-minor.py` 对规范 central rows 加 parity-adapted
quota comb 的精确计算给出：

| `L` | 矩阵阶数 | terminal gap | 行列式 | 规范顺序符号 |
|---:|---:|---:|---|---:|
| 1 | 36 | 9 | nonzero | `+` |
| 2 | 225 | 17 | nonzero | `+` |
| 3 | 784 | 23 | nonzero | `-` |

`L=2` 的整数化行列式有 791 位，`L=3` 有 7111 位。`L=3` 的负号再次说明，实际 determinant sign 不是由局部 Ferrers 非消灭或条目符号单独决定的；规范列排序和整体行变换必须在最终 ledger 中明确记录。
