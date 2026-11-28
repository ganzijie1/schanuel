# RH 全集语义 census 第 3 批：误差对象、局部亏损与格行列式接口

日期：2026-11-26

## 0. 范围和状态

本批继续使用 `RH-SHORT-MODULE-MANIFEST.json` 固定的权威可读全集：803 个模块、
477124 行。审计对象是 `New/Reduction` 中第 2 批尚未覆盖的全部 10 个模块，共
3341 行：

- `Data/FieldsAndPlaces.lean`、`Data/Sizes.lean`；
- `PrimeSums.lean`、`Zeros/PrimeError.lean`、`Zeros/PrimeNumberTheorem.lean`；
- `Lattices/Heights.lean`、`Lattices/Colength.lean`、`Lattices/TwistedLattice.lean`；
- `IntegralTargetForms.lean`、`ShortAndEnough.lean`。

连同第 2 批，固定读过的全集切片达到 23/803 个模块、7225/477124 行。这里的覆盖率
只表示逐模块语义审计，不表示剩余模块已经由 import 闭包自动审计。状态仍为
`full_census=false`、`mathematical_completion_claim=NONE`。

## 1. 活动供应链一：同一个误差对象的有限和与解析变换

`primeRemainder d q x` 不是单纯的“大 O 记号”，而是同时拥有两个可计算语义的对象：

1. `PrimeSums.totalRemainder_eq` 把有限素数和的总余项精确改写为三个
   `primeRemainder` 值；
2. `PrimeError.isPolar_primeRemainder` 把 `v -> primeRemainder d q (exp v)` 的
   Laplace 变换极点写成整函数 L 函数零点重数之差；
3. `PrimeNumberTheorem.eventually_abs_primeRemainder_le` 对同一对象应用 Tauberian
   定理，得到任意固定 `B` 的 `|R_q(y)| <= (log y)^(-B)`；
4. `OneSidedBound.primeRemainder_le` 实际消费 `totalRemainder_eq`，而
   `eventually_primeRemainder_natCast_le` 实际消费两个 modulus 上的
   `eventually_abs_primeRemainder_le`。

因此活动链不是“零点定理直接推出最终结论”，而是

```text
finite prime sums
  -> exact remainder identity
  -> transform/polar description
  -> Tauberian decay
  -> one-sided remainder bound
  -> nonvanishing/zero-line adapter
```

这是一个可迁移的新范式：先建立一个同时接受有限组合和解析变换的**双语义误差对象**，
再由一个精确恒等式连接两侧。对 Schanuel，候选对象必须同样同时携带“有限 jet/关系矩阵
语义”和“可产生小量的解析/adelic 语义”；只有其中一侧不构成桥。

## 2. 活动供应链二：局部亏损经对数预算汇总

`ShortAndEnough` 没有要求每个素数上的局部提升都无亏损。它定义

```text
divisibilityError(l) >= 0,
gainExponent(l) = floor(gain(l) - divisibilityError(l)),
invGainFactor = product_l l^(-gainExponent(l)).
```

随后发生三次严格的类型转换：

- `exists_colengthDvd_gaugeLe_divisibilityError` 把局部误差变成 colength 指数；
- `sum_divisibilityError_mul_log_le` 把所有局部误差压成一个对数预算
  `errorUnit = f a log^3 b`；
- `log_invGainFactor_le` 和 `norm_invGainFactor` 证明同一个有理正规化因子同时满足
  Archimedean 高度与每个 p-adic 范数所需的界。

这比“清除分母”更强：正规化因子由净增益的向下取整产生，而且其实部费用和所有有限位
费用由同一个乘积公式接口共同追踪。`normalizedPoincare` 消费该因子，继而供应
`span_short_integralRamified_eq_top` 与 `indexLe_normalizedPoincare`。

对 Schanuel 的直接工具要求是：不能只估计 Roy 系数的全局公分母 `D_N`；应寻找逐素数
的 `gain_p - defect_p`，构造单一 primitive compensator，并证明

```text
sum_p defect_p log p = boundary-scale,
log |compensator| = -sum_p gain_p log p + boundary-scale.
```

当前线性素理想 FFR 审计尚未给出这个 production-level defect，因此这里只是工具规格，
不是 `D_N` 已受控的结论。

## 3. 活动供应链三：`IndexLe + CovolumeLe + HeightLe`

格路线由三个互不等价的接口组成。

- `IndexLe`：有限位可积性的总亏损；`indexLe_of_colengthDvd` 把逐素数 colength 证书
  汇总成一个实数 `delta`。
- `CovolumeLe`：所有复嵌入下 Gram 行列式的上界；
  `covolumeLe_of_normSqAt_le` 从逐向量范数给出该上界。
- `HeightLe`：同一个代数量在 Archimedean 位和 p-adic 位的乘积公式预算；
  `heightLe_pow_mul_det_gram` 把 `IndexLe` 变成扭曲 Gram 行列式的高度界。

`TwistedLattice.covolume_add_index_nonneg` 是真正的汇合点。它同时要求 lift 单射、完整
线性无关族、允许的逐素数 twist、补空间的整性和短性、scalar/volume 两个高度证书，
才输出

```text
c + 2 delta + completion_cost + denominator_height + volume_height >= 0.
```

`IntegralTargetForms.targetLattice` 将抽象格实例化：`mem_integralVectors_targetLattice`
给出整性接口，`normSqAt_targetLattice` 给出范数接口，`volume_targetLattice` 把抽象
volume 识别为 chain determinant。`LongForms.integral_forms_long` 随后实际调用
`covolume_add_index_nonneg`；`MainInequality.star_inequality` 再实际调用
`integral_forms_long`。

因此可迁移方法不是单独的 determinant trick，而是一个三接口汇合器：

```text
local saturation -> IndexLe
Archimedean smallness -> CovolumeLe
common algebraic normalization -> HeightLe
                         |
                         v
           product-formula determinant inequality
```

这正是 Schanuel 并行线需要的结构，但 Roy 当前还缺 production FFR 对 `D_N` 的局部
亏损供应器，不能把抽象格汇合器视为已经可用。

## 4. 顶链中的实质消费者

本批核对了以下非注释消费边：

| 供应器 | 实际消费者 | 作用 |
|---|---|---|
| `totalRemainder_eq` | `OneSidedBound.primeRemainder_le` | 将总有限和余项改写为三个解析余项 |
| `eventually_abs_primeRemainder_le` | `eventually_primeRemainder_natCast_le` | 为两个 modulus 同时选择阈值 |
| `span_short_integralRamified_eq_top` | `MainInequality.star_inequality` | 构造短且生成的源族 |
| `enough_forms` | `MainInequality.star_inequality` | 选取少量 translates 覆盖几乎全部目标 |
| `indexLe_normalizedPoincare` | `MainInequality.star_inequality` | 供应有限位 index 预算 |
| `targetLattice` 三个接口 | `ShortAndEnough`、`LongForms` | 整性、范数、volume 的同对象识别 |
| `covolume_add_index_nonneg` | `LongForms.integral_forms_long` | 乘积公式下界 |
| `integral_forms_long` | `MainInequality.star_inequality` | 与短向量上界相撞 |

尤其 `tendsto_primeRemainder` 只由本模块内部从强衰减推出；顶链实际消费的是更强的
`eventually_abs_primeRemainder_le`。这一区分防止把一个漂亮但非承重的导出结论误列为
主证明工具。

## 5. 对 Schanuel 工具链的新增约束

本批提供三个可执行设计约束，而非 Schanuel 证明：

1. **双语义对象约束**：同一对象必须具有关系矩阵/有限 jet 恒等式和解析或 adelic
   小量语义，且二者由精确等式相连。
2. **局部亏损汇总约束**：`D_N` 的控制应来自逐素数 defect 的 `sum defect_p log p`
   边界界，而不是从全矩阵 Hadamard 界直接估计。
3. **三接口汇合约束**：饱和/primitive 信息只供应 `IndexLe`；还必须分别供应
   `CovolumeLe` 和同一代数量的 `HeightLe`，才能触发乘积公式矛盾。

它们把 Roy 线当前第一障碍进一步精确化为：构造绑定实际 multiplication/jet arrows 的
typed non-product Spencer incidence，从中读出逐素数 production defect，并把它送入
上述三接口，而不是外接一个可缩的 split four-face 因子。

## 6. 剩余范围

仍有 780/803 个模块、至少 469899 行没有完成本类逐声明语义 census。尤其
`New/Spanning`、`New/UpperBound`、`New/Congruences`、`New/Determinant` 的大多数模块，
以及 495 个 `Lib` 模块的具体消费者追踪仍未完成。下一批应从 `ShortAndEnough` 的真正
上游 `Spanning/SecondMoment` 与 `UpperBound/Size` 开始，而不是继续重复顶层 wrapper。

机器核验：`computations/rh_full_corpus_reduction_semantic_census_batch3.py`。

