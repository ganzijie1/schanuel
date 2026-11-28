# RH HiddenChannelInterfaceAudit：首批高风险通道

日期：2026-11-26

## 0. 范围与判定纪律

本批执行 `RH-END-TO-END-METHODOLOGY-SECOND-PASS.md` 的 A5，只审计五类隐藏通道的
首批固定锚点：承重 whole-record、typeclass synthesis、coercion、abbreviation 和
higher-order passage。它不是全 corpus census，也不声称 RH 方法论或证明闭合。

字段状态只允许：

- `used`：至少 S2，已看到具体 consumer consequence；
- `dead`：至少 S2，已看到 consumer 的 normalized body 用 `True`/`trivial` 或明确绕过
  该字段；`dead` 必须带作用域，不能从一个 consumer 外推全 corpus；
- `open`：只有 S0/S1，或 whole-record/typeclass/coercion/abbreviation/higher-order
  channel 尚未展开到具体 consequence。

**硬规则**：缺少文本投影只能得到 `open`，不能得到 `dead`。whole-record 传递、实例
合成、强制转换、可约缩写和函数参数都可能隐藏消费边。

证据等级沿用 S0--S4：S1 为 normalized source；S2 为 consumer-confirmed；S3 为 RH
关键 route-confirmed；S4 为 focused compiled closure。本批 checker 只读固定源码，
所以不会把自身 PASS 升格为 S4。

## 1. W1：`OpenLiteratureStatements` whole-record

固定源码：
`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean`。

该 Prop record 有且仅有三个字段。最终装配把 record 作为 `O` 传给大量 wrapper，但本批
不以 whole-record passage 证明字段活动，而以已经记录的精确投影和终端 consequence
判定。

| 字段 | 状态 | 等级 | 具体 consumer consequence | 许可 |
|---|---|---|---|---|
| `caraianiLocalGlobalDual` | `used` | S3 | dual local-global row/automorphy 路径投影并进入 final package | `restricted` |
| `localLanglandsExists` | `used` | S3 | `local_langlands_gl_recT_exists_of_literature O` 供应终端 `every_character...` 的 LLC 参数 | `restricted` |
| `galoisRepOfPolarizedPairLit` | `used` | S3 | `pair_u_of_literature` 的最后输入，经 `field_of_starFull_alt` 进入 polarized-pair row | `restricted` |

这里 `restricted` 表示只信用实际投影 consequence；不能把 record 名称扩张成数百个
published assumptions。很多 `..._of_literature O` wrapper 不使用 `O`，其结论信用应
归给内部 substantive supplier，而不是这三个字段。

## 2. W2：`TransportedAlt` whole-record 与 scoped dead field

固定源码：`Formalism/SharpRestriction/ParamsHeightRankConstant.lean`。

| 字段 | 状态 | 等级 | 具体 consumer consequence | 作用域 |
|---|---|---|---|---|
| `pre` | `used` | S2 | `FamP.Large` 第一 conjunct 与 `Large.mono` 的 `hK.1` | threshold architecture |
| `t` | `dead` | S2 | `FamP.Large` 第二 conjunct 是 literal `True`；`Large.mono`、`large_sup` 均以 `trivial` 返回该槽 | **仅 `FamP.Large` threshold consumer** |
| `mid` | `used` | S2 | `FamP.Large` 第三 conjunct 与 `Large.mono` 的 `hK.2.2.1` | threshold architecture |
| `last` | `used` | S2 | `FamP.Large` 第四 conjunct 与 `Large.mono` 的 `hK.2.2.2` | threshold architecture |

`TransportedAlt.le` 和 `.sup` 仍结构性地操作 `t`。因此本判定不是“字段从源码消失”，
而是“它对 `FamP.Large` 的数学 threshold consequence 不施加条件”。其他潜在 consumer
若使用 `K.t`，必须另开 ledger row，不能继承这里的 `dead`。

## 3. C1：`D7 -> TV.XV` coercion

固定源码：
`Formalism/SharpRestriction/ValuationFrobeniusEpsilon/InstLocalRingSymplecticCoefficients.lean`。

源码定义 `TV.XV` 的 `R`、`host` 两字段和 `CoeOut D7 XV`。在 `namespace VData` 中，
变量是 `{D : D7}`，而 `TV.condV` 的显式参数类型是 `XV`；`artA` 的类型含
`TV.condV D` 和 `TV.GalE D`，因此 elaboration 必须通过该 coercion 或定义等价运输。

| target 字段 | 状态 | 等级 | 具体 consumer consequence | 风险 |
|---|---|---|---|---|
| `TV.XV.R` | `used` | S2 | `condV` 读取 `D.R.n`，并决定 `ZMod (condV D)` | rank drift |
| `TV.XV.host` | `used` | S2 | `condV` 读取 `QS/q/d`；`GalE` 读取 `host.E` | host-field drift |

这只确认 coercion 在该 source consumer 中承载两个字段；尚未给出全下游 S3 route 或
focused compiled S4。不能据此推断所有 `D7 -> XV` coercion consumer 都已审计。

## 4. T1：`VDataX` 注册 typeclass 字段

同一固定源码把下列 record fields 重新注册为 instances：`instRing`、`instDomain`、
`instLocal`、`instAlg`、`instFin`，并继续注册 deformation/Selmer/symplectic coefficient
instances。声明和 `[instance]` attribute 是 S1 证据，但没有 focused elaboration trace
说明某个承重 consumer 最终选择了哪一个实例。

| 字段 | 状态 | 等级 | 当前已知 | 升级为 `used` 所需证书 |
|---|---|---|---|---|
| `VDataX.instRing` | `open` | S1 | 已注册 | consumer FQN + synthesized instance term |
| `VDataX.instDomain` | `open` | S1 | 已注册 | consumer FQN + synthesized instance term |
| `VDataX.instLocal` | `open` | S1 | 已注册 | consumer FQN + synthesized instance term |
| `VDataX.instAlg` | `open` | S1 | 已注册 | consumer FQN + synthesized instance term |
| `VDataX.instFin` | `open` | S1 | 已注册 | consumer FQN + synthesized instance term |

这里特别禁止以“无显式参数”判 `dead`：typeclass 的活动性恰好可能完全不出现文本投影。

## 5. A1：活动 abbreviation passage

同一 coercion 源码中的三个 abbreviation 进入 `VDataX`/`VData` 的字段类型和 `artA`
consumer。abbreviation 的判定基于展开后的类型 consequence，不按名称计功。

| abbreviation | 状态 | 等级 | 展开后 consumer consequence |
|---|---|---|---|
| `TV.GalE D` | `used` | S2 | `D.host.E ≃ₐ[ℚ] D.host.E`，是 `artG`/`artA` codomain |
| `TV.QbarL l` | `used` | S2 | `ConjugateSelfDual.Qbar l`，进入 `VDataX` 的系数环及多项结构 |
| `TV.Chi D` | `used` | S2 | `GalE D ->* Multiplicative (ZMod (4*D.R.n))`，进入 finite character family |

本批只证明这些 abbreviation 在固定源码内有真实类型后果；是否保持到 RH terminal
consumer 仍需 A4 active slice 与 A6 artifact join。

## 6. H1：higher-order predicate passage

`ParamsHeightRankConstant.lean` 定义
`Closed (C : FamClass) (P : forall ..., FamP eps -> Real -> Prop)`，并在 `Closed.and` 中把
两个 predicate `P,Q` 组合为 lambda consumer。

| 高阶输入 | 状态 | 等级 | 具体 consumer consequence |
|---|---|---|---|
| `P` | `used` | S2 | `Closed.and` 的输出 predicate 第一 conjunct，且由 `hP ...` 供应 |
| `Q` | `used` | S2 | `Closed.and` 的输出 predicate 第二 conjunct，且由 `hQ ...` 供应 |
| `FamClass` abbreviation | `used` | S2 | 展开为 `forall {eps}, FamP eps -> Prop`，`Closed` 通过 `C Fm` 实际调用 |

高阶 passage 说明“没有字段投影”不是“不使用”的证据：函数可以作为整体传入后再在
consumer 内应用。本批未追踪所有 `Closed` 实例到 `VWin`，故最高只记 S2。

## 7. 首批覆盖与开放边界

本批逐字段/逐输入登记共 20 行：`used=14`、`dead=1`、`open=5`。覆盖了五种隐藏
channel 的固定实例，但没有覆盖：

1. `published_results_eigen` 60 字段和其他大 record 的全部 whole-record consumers；
2. 全 corpus 的 synthesized instance term；
3. 所有 coercion chain 及多步 coercion ambiguity；
4. notation/definitional equality 造成的隐式 abbreviation passage；
5. records/functions 被装入更高阶容器后跨模块调用的路径；
6. focused compiled S4 和最终 R0--R4 route S3 join。

下一批应优先生成 `#synth`/elaboration 或 compiled-expression 级 instance trace，然后对
`published_results_eigen` 的实际 consumer 做 field-access census。未解析项保持 `open`；
本批 `dead` 结论永远携带 `FamP.Large` 作用域。

## 8. 状态边界

本批证明了隐藏通道审计可以给出正向活动证据，也可以在严格作用域内给出 dead
certificate；它没有完成 A5，更没有闭合 corpus fidelity、`E_END_TO_END` 或 RH。

`full_census=false`，`compiled_trace=false`，`mathematical_completion_claim=NONE`。
