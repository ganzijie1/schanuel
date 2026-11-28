# RH III2 geometry/covolume tower 七资产包

## 0. 范围与结论

本包整理 III2 的完整方法论，不把 `CovolumeBoundOfX` 这个结论本身当作整理完成。直接审计对象是：

- `LiftLambdaBound.lean` 中的量词与条件类型；
- compactification/proportionality/top-Chern 几何供应者；
- cover degree、component share、height、Hilbert--Samuel 和低斜率组装；
- `CovolXOfSteps.lean` 的一次预算 assembler；
- `EventualL3OfCovolume.lean` 的最终 `L3` consumer。

已闭合的是单一 family 内对所有 row/good cover/component 的量词统一、直接层接口和失败分型。仍未闭合的是跨约 `sqrt(X)` 长塔的共同 determinant line、跨层归一化、`m(X)` 代入、`L3` 全塔语义以及 compiled/axiom closure。

## 1. 资产一：因果链

### 1.1 几何到 component estimates

```text
toroidal compactification / local charts / log-KS
  -> proportionality_principle_compactification
     -> growthOn = topDeg and vZero > 0 on the same Y.U
  -> compactification_top_chern_eq_volume
     -> EqVolume Y.U across components of one cover
  -> covering_degree_eq_alt
     -> CoverDegree / DegAt
  -> share_alt_alt
     -> ShareCondition / ShareAt
  -> short_generator_norm_comparison + twisted_bundle_degree_lower_bound
     -> HeightCondition
  -> hilbertSamuel_of_component_estimates_alt
     -> CoverHeightSum / HSAt
  -> finite-component mean-height lower bound
     -> UniformLowerBound
```

### 1.2 row/cover 到 covolume consumer

```text
terminal row
  -> LowDefectCondition

interior row
  -> DeepExistence + DeepGoodness
  -> RingCondition + MapsCondition
  -> CoverRank + MinimalGenerator
  -> FlatnessCondition + UniformLowerBound

terminal/interior exhaustive split
  -> low_of_cover_hypotheses
  -> LiftLowBound

GramCondition + LiftRecursive + LiftTruncation + LiftBadSet
  + LiftLambdaBound + SizeCondition + CoreBound' + LiftLowBound
  -> covolX_of_lift_bounds_and_coreLe
  -> CovolumeBoundOfX
  -> eventual_L3_of_covolume_alt
  -> summandL3Bound consumer
```

这条链有两个不能混同的层次：几何供应者构造比例与 component estimates；covolume assembler 只消费已经正规化的八个 eventual conditions。

## 2. 资产二：四类对象与归一化账本

### 2.1 证明索引对象

```text
FamilyIndex = (Fm, x, iota, p, row i, cover Y, quotient weight u1, component Z)
```

`EventuallyAtAllPoints` 在 `x`、family point 和 row 之前选择一个 `x0`；`LiftsCondition` 先选 `C`，再量化 row；`CoversCondition` 再把 interior row、good cover 和 component 放在该选择之后。因此它给出 one-family row/cover/component uniformity，而不是 chain composition。

### 2.2 几何量

| 对象 | 角色 | 必须保持的身份 |
|---|---|---|
| `Y.U` | 同一 deep compactification/cover | proportionality、volume、component degree、metric 必须指向它 |
| `growthOn`, `topDeg`, `vZero` | top-Chern/参考体积 | `Proport Y.U` 与 `EqVolume Y.U` 只在同一 cover 内成立 |
| `dg` | component image degree | `DegAt`、`ShareAt`、`HSAt` 必须使用同一 `dg` |
| `rkC`, `degC`, `ht` | component rank/arithmetic degree/height | 不得更换 Petersson 或 flat-twist convention |
| `binT`, `lenT` | weight/jet combinatorics | share、height、HS 的乘子必须一致 |

### 2.3 格与余体积量

| 对象 | 角色 | 边界 |
|---|---|---|
| `latOn`, `normOn` | integral cusp lattice 与 Petersson norm | short generator 与 height consumer 必须用同一对 |
| `latTypeK`, `nrmK`, `muCore` | core lattice/metric/slope | `CoreAt` 与最终 low bound 的对象不能漂移 |
| `GramAt`, `RecAt`, `CutAt`, `BadAt` | Gram、递归、截断、坏秩 | 只在共同 saturated rational quotient 上可一次收费 |
| `lcv / D` | normalized log-covolume per rank/degree | `D`、cover degree 与 component average 必须同规 |

III2 继承 II2 的 determinant-line 原则：有限 index 与 archimedean Gram 只有在相同有理子空间、饱和格和共同 refinement 上才由乘积公式抵消。III2 本身尚未给出跨所有 tower level 的单一 chain-indexed determinant line。

### 2.4 误差与尺度量

`mainT` 是主斜率，`unitE` 是统一误差尺度，`kap*PP`、`binT*dg`、`lenT*ht` 是 cover/component 的归一化乘子。任何供应者若改用不同的 Haar、Petersson、flat degree、component average 或 cover degree convention，就必须先给交换定理，不能只比较数值形式。

## 3. 资产三：常数、阈值与塔预算

| 来源 | 常数/阈值 | 量词位置与用途 | 是否可能按层收费 |
|---|---|---|---|
| `CoversCondition` | 一个 `C,x0` | 在 row/good cover/component 前选择 | 单层统一；不自动证明合成无损 |
| twisted degree | `C=120` | 在 `D,T,j,Y,Lb,c1,weight,w,Z` 前选择 | component 内一次 flat-twist loss |
| short generator | `2000+Cb+C2` | 在 cover/component 前选择 | 依赖未完全 reconciliation 的 `Cb,C2` |
| cover wrapper | `C*693` | short-section family wrapper | 必须确认未在层间重复 |
| height | `C4+C6+C7+C0*C7` | short/geometric/multiplicity/error providers 合并 | 在一个 `HeightAt` 内一次 |
| Hilbert--Samuel | `10000+2*Cp` | 在 common threshold 和 component 前选择 | `Cp` 的深层来源仍开放 |
| interior low bound | `CU=2*(3*C1+C2+4)` | component estimates 合并 | 同一 cover 内一次 |
| terminal/interior split | `max CD (2*(CF+CU)+9)` | 一个常数覆盖所有 row branches | assembler 前一次 |
| final assembler | `C0=C1+C2+1` | 在 row `i` 之前选择；threshold `max x0 x1` | 源码无 `sum/product over i` |
| bad rank | `3*exp(-x^(ez/7))` | 吸收 polynomial Gram/height loss | 需 polynomial exponent/coefficient 同 family 统一 |

关键结论是双向的：

1. `covolX_of_lift_bounds_and_coreLe` 没有显式 row-count 乘子，不得人工加入 `m(X)`；
2. `forall i` 也不等于 m-step composition identity，不得据此宣称约 `sqrt(X)` 长塔无损。

真正仍缺的预算证书是：

```text
m(X) bound
  + one determinant line across the selected chain
  + normalization-commuting transition maps
  + joint-descent amortization identity
  -> final error after substituting m(X), with no hidden repeated charge.
```

## 4. 资产四：可复用接口

### 4.1 `NormalizedGeometryLevel`

```text
NormalizedGeometryLevel =
  { family_index,
    compactification Y.U,
    component set,
    reference volume/top degree,
    cover/component degree dg,
    rank/degree/height,
    integral lattice + Petersson metric,
    saturated determinant line,
    cover-degree and component-average normalization }
```

### 4.2 `QuantifierFirstCoverEstimate`

```text
exists C >= 0 and x0,
  forall x >= x0, family points, rows, good covers, quotient weights, components,
    estimate(NormalizedGeometryLevel, C)
```

它表达 uniform in objects，不表达 compositional in a chain。

### 4.3 `OneBudgetCovolumeAssembler`

```text
Gram + recursion + truncation + bad-rank
  + lambda + size + core + terminal/interior low bound
  -> lcv/D <= mainT + C0*unitE
```

要求每个 provider 有唯一收费类型：`EXACT`、`DET-LINE`、`RANK-SHARE`、`THRESHOLD` 或 `NUMERIC`。

### 4.4 `ChainCompositionCertificate`（仍开放）

```text
{ chain length m(X),
  common based determinant line,
  transition normalization identities,
  joint injectivity/energy identity,
  accumulated-error theorem,
  actual L3 consumer binding }
```

这是 III2 退出 partial 的必要接口；现有 `CoversCondition` 与 `CovolumeBoundOfX` 不替代它。

## 5. 资产五：失败证书

| 失败 | 应报告的证书 | 不允许的推论 |
|---|---|---|
| compactification/model 不同 | `Y.U` identity mismatch | 把两层 top-Chern/volume 直接相等 |
| volume equality 只在一层 | cross-cover `vZero` comparison missing | 宣称全塔共同 volume scale |
| degree/rank/height 归一化不同 | `dg/binT/lenT/component-average` mismatch | 将 componentwise 公式直接相加 |
| 格或 metric 漂移 | rational subspace/saturation/Petersson mismatch | 用乘积公式抵消换基 |
| threshold 依赖 row/cover/component | quantifier-order violation | 取一个全局 maximum threshold |
| bad-rank 衰减不够 | absorption inequality failure | 把 polynomial loss 忽略 |
| descent maps 非联合单射 | common-kernel witness | 自动推出 forbidden symmetry |
| row 不严格进展 | stagnating-row witness | 自动推出 extra endomorphism |
| assembler 后仍需逐层求和 | actual `L3` consumer with row aggregation | 在 assembler 层猜测塔长损失 |
| assembler 没有求和 | absence of row aggregation at this layer | 宣称下游也必然无损 |

失败只有在额外具备 equivariance 和分类/不可约性时才可能转化为对称性；III2 covolume 链本身只产出 unpaid metric cost、common kernel、stagnation 或 normalization mismatch。

## 6. 资产六：适用边界

可迁移部分：

- 有限 well-founded cover/row chain；
- 同一饱和 determinant line 上的 finite/archimedean 一次收费；
- component share 与 bad-rank dilution；
- joint injectivity 配合 summed squared-norm budget；
- constant/threshold 在对象量词之前的 quantifier-first ledger。

专用输入：unitary Shimura/toroidal compactification、Hodge bundle、top Chern 与 invariant volume、Petersson/Tamagawa 正规化、arithmetic Hilbert--Samuel、theta cover 与 `L3` package。

本包不外推到任意 cover tower、任意 metric family、非饱和 quotient、无限分支索引集，或没有共同 determinant line 的相邻窗口系统。

## 7. 资产七：形式化与计算工具

`computations/rh_iii2_geometry_covolume_seven_asset_audit.py` 使用固定源码清单而不是递归扫描或 Lean build。它检查：

1. `EventuallyAtAllPoints/LiftsCondition/CoversCondition` 的量词骨架；
2. `Proport`、`EqVolume`、`CoverDegree`、`ShareCondition`、`HeightCondition`、`CoverHeightSum` 的对象链；
3. `120`、`2000+Cb+C2`、`10000+2*Cp`、`max CD ...`、`C1+C2+1` 的来源；
4. final assembler 的八个 providers 和唯一 outer constant；
5. `eventual_L3_of_covolume_alt` 的实际 consumer 名称；
6. 七资产标题、registry/gap 同步和 full-tower/compiled closure 保持开放。

固定文件读取把内存占用限制为少量文本；它验证 source anchors 和认识边界，不声称获得 compiled proof-term closure。

## 8. 状态与退出条件

| 资产 | 状态 | 剩余缺口 |
|---|---|---|
| 因果链 | partial | direct supplier/consumer 已定位；深层 published leaves 与 compiled closure 开放 |
| 归一化账本 | partial | 单 cover 对象一致；cross-cover common determinant line 开放 |
| 常数/预算 | partial | 一次 assembler 无 row multiplier；`m(X)`/`L3` joint amortization 开放 |
| 复用接口 | closed | `ChainCompositionCertificate` 被明确定义但尚无实例 |
| 失败证书 | closed | 失败未被误报为 symmetry |
| 适用边界 | closed | 专用几何输入与可迁移骨架已分离 |
| 工具 | partial | fixed-file checker 闭合；compiled edge/axiom/deep-leaf reconciliation 开放 |

III2 只能在以下单一 theorem-level ledger 存在后退出 partial：

```text
outer family parameters
  -> one C and x0
  -> every admissible chain of length m(X)
  -> one normalized determinant line and commuting transitions
  -> final accumulated error with m(X) substituted
  -> the actual L3/final RH consumer.
```

## 9. F14 actual-consumer addendum

`RH-III2-F14-L3-TERMINAL-CONSUMER-AUDIT.md` fixes the direct consumer route.
`row_rRows_of_parts_alt` writes pointwise `hL3 ... i` to `covol` and the
independent row-multiplicity fact `hM ... i` to `miStar`; `ShapeOf` and
`HefunFunTop` only repackage those fields.  No L3 sum or row-count multiplier
occurs on that fixed route.  This negative fact does **not** instantiate
`ChainCompositionCertificate`: all six cross-tower fields remain absent, so
the exact classification is `NO_GO_TERMINAL_OMISSION`.

Machine evidence: `rh-iii2-f14-l3-terminal-consumer.json` and
`computations/rh_iii2_f14_l3_terminal_consumer_audit.py`.
