# RH 全集隐式接口 census 第 2 批：顶链记录、实例、强制转换与适配器

日期：2026-11-26

## 0. 范围与结论

本批以 `RH-SHORT-MODULE-MANIFEST.json` 为唯一全集清单：主闭包共有 **803 个模块、
477124 行**，源根为 `E:\schanuel\sources\grh-lean-short\grh-lean-main\grh`。这不是
约 7.6 万行紧凑版，也不沿用第 1 批所读的另一份旧路径。

本批沿 `Main.lean -> New.Main -> New.Reduction.OneSidedBound` 的承重顶链，定点审计
13 个模块、3884 行、39 个声明或隐式接口节点。新确认了四类活动通道：

1. `IsAdmissibleData -> Data.HasFields -> Data` 的 whole-record 投影；
2. `HasLogBound` 的实例合成进入 `star_inequality` 和 `primeRemainder_le`；
3. `MFoldTwist -> Twist -> TameChar` 的两级 coercion 使 `normQ` 等接口可调用；
4. `IsRegularFamily.toHasSmallRatios -> integral_forms_long -> star_inequality -> grh`
   的实质供应器--适配器--消费者链。

这些结论是全集逐批 census 的一个增量，不是全集 census 完成证书；不声称 RH 或
Schanuel 得到证明。

## 1. 固定模块切片

| 区段 | 模块 | 本批用途 |
|---|---|---|
| 顶层规格/导出 | `Statements.lean`, `Main.lean`, `New/Main.lean` | 规格、半平面结论到零点线、最终导出 |
| 一侧归约 | `Reduction/OneSidedBound.lean`, `MainInequality.lean`, `Zeros/Criterion.lean` | `star_inequality` 到 `New.grh` |
| 数据记录 | `Data/AdmissibleData.lean`, `Data/Existence.lean` | admissible record 到实际 `Data` |
| 隐式实例 | `Data/Magnitudes.lean` | `HasLogBound` synthesis |
| coercion | `Data/LevelAndTwists.lean` | `MFoldTwist -> Twist -> TameChar` |
| regular family | `Congruences/FitTwistsExist.lean`, `Determinant/Twist/FitTwists.lean`, `LongForms.lean` | regular family 供应及 Theorem C 消费 |

清单覆盖率只能按“本批读过的固定模块”报告为 `13/803`；行覆盖为
`3884/477124`。这两个比例不度量数学重要性，也不能外推为其余模块已审计。

## 2. W：whole-record 通道

### W2.1 正规化对象

`Parameters.IsAdmissibleData P x W m r s b T g alpha N beta : Prop` 是存在阶段的
约束记录。`Data.HasFields D x W m r s b T g alpha N beta : Prop` 是实际 `Data P`
与同一组对象之间的字段等同性记录。`IsAdmissibleData.exists_hasFields` 的正规化输出是

```text
exists D : Data P,
  D.HasFields x W m r s b T g alpha N beta /\
  W - 1 <= D.logX1 /\
  D.logB in [W^6, W^6 + 1].
```

供应器不是 record 名称本身，而是 `exists_hasFields` 的构造体。其消费者
`eventually_exists_data_of_isAdmissibleData` 保留整个 `HasFields` 记录；随后
`eventually_exists_data` 明确投影 `m_eq`、`r_eq`、`natB_eq`、`towerExp_eq`、
`natX_eq`、`natX1_eq`。其中前四个用于依赖类型重写，后二者进入最终存在结论。

因此这条 whole-record passage 达到 S3：有源类型、实质供应器、字段投影和顶链后继。
未在该消费者投影的 `bPlaces_heq`、`levelPrime_eq`、`piMBar_heq`、`N_eq`、
`piN_heq` 不能据此判死；它们已用于构造 `D`，但本批没有逐一追到更远消费者。

### W2.2 `IsRegularFamily` 的父记录适配

`IsRegularFamily theta : Prop extends HasSmallRatios theta`。供应器
`exists_isRegularFamily D` 构造完整记录，消费者
`exists_hasSmallRatios_heightLe_liftDeterminant_div` 明确调用
`hTheta.toHasSmallRatios`。这不是“同名 record 自动承重”，而是正规化父字段投影：

```text
IsRegularFamily theta -> HasSmallRatios theta
```

所得 `HasSmallRatios` 被 `integral_forms_long` 用于 determinant height 和 integral
completion；再由 `star_inequality` 直接调用 `integral_forms_long`。证据为 S3。

## 3. T：typeclass synthesis 通道

`HasLogBound D u F l` 的正规化内容是

```text
if u then abs F <= exp l else exp l <= F
```

其中 `l` 是 `outParam`。`HasLogBound.pos` 的隐藏输入是
`[D.HasLogLower F l]`；`Data.le_of_hasLogBound` 隐式要求一组 upper/lower 实例和严格
指数比较。固定消费者表如下。

| consumer occurrence | 合成目标 | source supplier | consequence |
|---|---|---|---|
| `primeRemainder_le`: `pos D` at `D.m` | lower bound for `D.m` | `HasLogBound ... D.m ...` | 可除以 `m` |
| 同处 at `D.a` | lower bound for `D.a` | `HasLogBound ... D.a ...` | 可除以 `a` |
| 同处 at `D.logB` | lower bound for `D.logB` | `HasLogBound ... D.logB ...` | 误差项符号 |
| `star_inequality`: `pos D` at `loss/errorUnit` | compound lower bound | mul/pow instances rooted in primitive bounds | 主项比较与 index 非负 |
| `star_inequality`: `D.le_of_hasLogBound` | expected inequality determines `F,G,l,l'` | registered bound algebra | `h_share` and `h_err` |

这些调用的 `F` 不出现在显式参数中，而由 expected type 反推，故文本参数 census 会漏掉。
本批确认这些固定 occurrence 为 `used/S3`；尚未取得 elaborator trace，不能升级为 S4，
也没有审计 `Magnitudes.lean` 中全部实例的全 corpus 消费。

## 4. C：两级 coercion 通道

源中注册了

```text
Coe D.Twist D.TameChar
Coe D.MFoldTwist D.Twist
```

而 `TameChar.normQ` 的正规化输入是 `D.TameChar`。在
`exists_mFoldTwist_hasDenominatorsLe` 和 `exists_isRegularFamily` 中，变量
`tau : D.MFoldTwist` 被直接写成 `tau.normQ`。该 occurrence 必须沿

```text
MFoldTwist --toTwist--> Twist --toTameChar--> TameChar --normQ--> Nat
```

解析。结果进入 `Nat.Coprime ell tau.normQ`，成为 `HasSmallRatios.coprime` 字段；
`LongForms` 再通过 `(theta iota).normQ` 计入高度与整性条件。因此两级 coercion 不是
装饰性接口，而是 regular-family 到 Theorem C 的活动对象运输，证据为 S3。

`MFoldTwist.powTwist` 是另一条显式适配器：它把 `n : LiftIndex D` 对应的
`TameChar.pow` 与 `pow_ne_one` 证书组合成 `Twist`。本批确认它被 denominator 和 ratio
消费者使用；没有 census 所有 coercion chain，也没有排除其他多步路径的歧义。

## 5. A：顶链 adapter 的实际连接

本批确认的调用 DAG 是：

```text
exists_isRegularFamily
  -> IsRegularFamily.toHasSmallRatios
  -> exists_hasSmallRatios_heightLe_liftDeterminant_div
  -> integral_forms_long
  -> star_inequality
  -> Data.primeRemainder_le
  -> eventually_primeRemainder_natCast_le
  -> eventually_primeRemainder_le_rpow
  -> LFunction_ne_zero_of_primeRemainder_le
  -> New.grh : DirichletLNonvanishingRightOfHalf
  -> New.zeros_on_line / New.zeta_zeros_on_line
  -> Main.lean exports
```

这里 `New.zeros_on_line` 与 `New.zeta_zeros_on_line` 只做从半平面非消失到零点线的
适配；其证明信用必须回溯到 `New.grh`，不能给薄 wrapper 独立数学信用。顶层
`riemannZeta_eq_zero_re` 又只是 `riemannHypothesis` 的别名式导出。该分类为
`adapter-only`，不是新的供应器。

`Statements.lean` 中 `[NeZero N]` 是规格的一部分，并在 `grh`、`zeros_on_line` 的
`intro ... _ ...` 中由实例参数传递。本批确认固定顶链上的传递，但没有 census 全部
`NeZero` 供应与冲突实例。

## 6. 本批计数和剩余边界

本批固定并复核 **39 个声明/接口节点**：4 个顶层规格、5 个顶层导出、2 个零点线
适配器、`grh` 归约链 7 个节点、数据 whole-record 链 6 个节点、
`HasLogBound` 链 5 个节点、twist/coercion 链 6 个节点、regular-family/LongForms 链
4 个节点。计数是审核索引，不表示这些模块的其余声明已经覆盖。

全集剩余边界至少包括：

1. `790/803` 个模块尚未进入本类定点 census；
2. 已读 13 个模块中，未列入 39 节点的声明仍未自动获得语义信用；
3. `Data.HasFields` 的其余依赖字段、所有大 record 的 whole-record consumers；
4. `Magnitudes.lean` 的完整 typeclass instance graph 与 focused elaboration trace；
5. 全部 coercion chain、notation、definitional equality、abbreviation 和高阶容器通道；
6. 从每个深层 published/mathlib supplier 到相应顶链 occurrence 的 provenance census；
7. 全 803 模块的 compiled descendant、axiom 与 semantic identity 联合账本。

状态：`full_census=false`，`compiled_trace=false`，
`mathematical_completion_claim=NONE`。本批不证明 RH，也不提供 Schanuel 证明。

## 7. 低内存复核

`computations/rh_full_corpus_hidden_channel_census_batch2.py` 只流式读取 manifest 头部，
并读取上述 13 个固定源文件；不扫描 `.lake`，不载入 803 模块内容，不调用 Lean。
PASS 只证明本报告列出的 source anchors、计数和边界仍与当前语料一致。
